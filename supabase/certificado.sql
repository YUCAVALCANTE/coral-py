-- Certificado com código de validação do Coral.py.
-- Rode no SQL Editor do Supabase DEPOIS do supabase/certificados.sql do hub Code Fauna
-- (github.com/YUCAVALCANTE/code-fauna), que cria as tabelas e as funções comuns.
-- O banco conta as lições em progresso.dados.done (um objeto { id_da_licao: true }).
-- Quando o número de lições mudar, atualize o mínimo aqui e rode de novo.
insert into public.certificado_cursos (jogo, sigla, curso_pt, curso_en, tabela, chave, campo_ok, minimo)
values ('py', 'CPY', 'Coral.py · Python e dados', 'Coral.py · Python and data', 'progresso', 'done', null, 48)
on conflict (jogo) do update set sigla = excluded.sigla, curso_pt = excluded.curso_pt, curso_en = excluded.curso_en,
  tabela = excluded.tabela, chave = excluded.chave, campo_ok = excluded.campo_ok, minimo = excluded.minimo;
