-- Coral.py: banco de dados no Supabase.
-- O Silk.web (antigo Coral Web) usa o mesmo projeto (tabela progresso_web); a parte compartilhada (seções 2 e 3)
-- é idêntica em silk-web/supabase/esquema.sql, então a ordem em que os dois rodam não importa.
-- Rode tudo de uma vez no SQL Editor (New query -> cole -> Run). Pode rodar de novo sem problema:
-- cada comando só cria o que falta.

------------------------------------------------------------------------------------------
-- 1. Progresso de quem entra com Google ou GitHub (cada pessoa só lê e grava a própria linha)
------------------------------------------------------------------------------------------
create table if not exists public.progresso (
  user_id    uuid primary key references auth.users (id) on delete cascade,
  dados      jsonb not null default '{}'::jsonb,
  atualizado timestamptz not null default now(),
  -- limite de tamanho: o progresso de uma pessoa cabe com folga em 200 KB
  constraint progresso_tamanho check (pg_column_size(dados) < 200000)
);
alter table public.progresso drop constraint if exists progresso_tamanho;
alter table public.progresso add constraint progresso_tamanho check (pg_column_size(dados) < 200000);

grant select, insert, update, delete on public.progresso to authenticated;
alter table public.progresso enable row level security;

drop policy if exists "ler o proprio progresso" on public.progresso;
create policy "ler o proprio progresso" on public.progresso
  for select to authenticated using (auth.uid() = user_id);
drop policy if exists "criar o proprio progresso" on public.progresso;
create policy "criar o proprio progresso" on public.progresso
  for insert to authenticated with check (auth.uid() = user_id);
drop policy if exists "atualizar o proprio progresso" on public.progresso;
create policy "atualizar o proprio progresso" on public.progresso
  for update to authenticated using (auth.uid() = user_id) with check (auth.uid() = user_id);
drop policy if exists "apagar o proprio progresso" on public.progresso;
create policy "apagar o proprio progresso" on public.progresso
  for delete to authenticated using (auth.uid() = user_id);

------------------------------------------------------------------------------------------
-- 2. Apagar a própria conta (botão "Apagar minha conta" nos dois jogos).
--    Só apaga a conta de quem chamou: auth.uid() vem do token de login, não de um parâmetro.
--    O progresso dos dois jogos some junto (on delete cascade nas duas tabelas).
------------------------------------------------------------------------------------------
create or replace function public.apagar_minha_conta()
returns void language plpgsql security definer set search_path = '' as $$
begin
  if auth.uid() is null then
    raise exception 'é preciso estar logado';
  end if;
  delete from auth.users where id = auth.uid();
end;
$$;
revoke all on function public.apagar_minha_conta() from public, anon;
grant execute on function public.apagar_minha_conta() to authenticated;

------------------------------------------------------------------------------------------
-- 3. Métricas anônimas dos dois jogos: o que acontece no jogo, sem nome, e-mail, IP ou
--    identificador fixo. Qualquer visitante pode gravar um evento, mas ninguém lê a tabela
--    pela API: os números só saem agregados, pelas funções abaixo. A coluna jogo separa
--    o Coral.py ('py') do Coral Web ('web').
------------------------------------------------------------------------------------------
create table if not exists public.eventos (
  id        bigint generated always as identity primary key,
  criado    timestamptz not null default now(),
  tipo      text not null check (tipo in ('inicio', 'licao_inicio', 'licao_fim', 'resposta', 'desafio_ok', 'treino', 'nivel', 'erro')),
  licao     text check (char_length(licao) <= 20),
  exercicio text check (char_length(exercicio) <= 20),
  acertou   boolean,
  detalhe   text check (char_length(detalhe) <= 300),
  idioma    text check (idioma in ('pt', 'en'))
);
alter table public.eventos add column if not exists jogo text not null default 'py';
alter table public.eventos drop constraint if exists eventos_jogo;
alter table public.eventos add constraint eventos_jogo check (jogo in ('py', 'web'));
create index if not exists eventos_criado on public.eventos (criado);
create index if not exists eventos_tipo on public.eventos (tipo, criado);

grant insert on public.eventos to anon, authenticated;
alter table public.eventos enable row level security;
drop policy if exists "gravar evento anonimo" on public.eventos;
create policy "gravar evento anonimo" on public.eventos for insert to anon, authenticated with check (true);

-- Painel agregado (usado por numeros.html de cada jogo): só contagens, nada que identifique alguém.
drop function if exists public.painel(int);
create or replace function public.painel(dias int default 30, jogo text default 'py')
returns json language sql security definer set search_path = '' stable as $$
  with e as (select * from public.eventos ev
             where ev.criado > now() - make_interval(days => least(greatest(painel.dias, 1), 365))
               and ev.jogo = painel.jogo)
  select json_build_object(
    'dias', least(greatest(painel.dias, 1), 365),
    'jogo', painel.jogo,
    'visitas', (select count(*) from e where tipo = 'inicio'),
    'licoes', (select coalesce(json_agg(x order by x.licao), '[]') from (
        select licao, count(*) filter (where tipo = 'licao_inicio') as comecaram,
                      count(*) filter (where tipo = 'licao_fim') as terminaram
        from e where tipo in ('licao_inicio', 'licao_fim') and licao is not null group by licao) x),
    'mais_erradas', (select coalesce(json_agg(y), '[]') from (
        select exercicio, count(*) as respostas, round(100.0 * avg((not acertou)::int), 1) as pct_erro
        from e where tipo = 'resposta' and exercicio is not null group by exercicio
        having count(*) >= 5 order by avg((not acertou)::int) desc, count(*) desc limit 15) y),
    'desafios', (select coalesce(json_object_agg(licao, n), '{}') from (
        select licao, count(*) as n from e where tipo = 'desafio_ok' group by licao) z),
    -- acerto na 1ª tentativa, por lição (o id do exercício começa com o id da lição: u5c.4 -> u5c).
    -- Só respostas dadas dentro das lições (detalhe 'licao:1'); o painel junta as lições por mundo.
    'primeira', (select coalesce(json_agg(w order by w.licao), '[]') from (
        select split_part(exercicio, '.', 1) as licao, count(*) as respostas,
               round(100.0 * avg(acertou::int), 1) as pct_acerto
        from e where tipo = 'resposta' and detalhe = 'licao:1' and exercicio is not null
        group by split_part(exercicio, '.', 1)) w),
    -- Treinar (revisão espaçada): quantas rodadas e em quantas a pessoa não errou nada
    'treino', (select json_build_object('rodadas', count(*), 'pct_sem_erro', round(100.0 * avg(acertou::int), 1))
               from e where tipo = 'treino')
  );
$$;
grant execute on function public.painel(int, text) to anon, authenticated;

-- Saúde (usada pela verificação diária no GitHub): mantém o projeto ativo e conta erros recentes.
create or replace function public.saude()
returns json language sql security definer set search_path = '' stable as $$
  select json_build_object(
    'agora', now(),
    'eventos_24h', (select count(*) from public.eventos where criado > now() - interval '24 hours'),
    'erros_24h', (select count(*) from public.eventos where tipo = 'erro' and criado > now() - interval '24 hours'),
    'erros_recentes', (select coalesce(json_agg(d), '[]') from (
        select jogo || ': ' || detalhe as d from public.eventos where tipo = 'erro' and criado > now() - interval '24 hours'
        group by jogo, detalhe order by count(*) desc limit 5) t)
  );
$$;
grant execute on function public.saude() to anon, authenticated;

-- Eventos com mais de 13 meses não servem mais: apague de vez em quando com
--   delete from public.eventos where criado < now() - interval '13 months';
