// O progresso não pode sumir por causa de outra aba, de outro aparelho ou do botão Sair.
// Supabase simulado (nenhuma requisição real sai daqui). O mais antigo grava sempre por último, que é o caso perigoso:
// 1) duas abas do mesmo navegador; 2) dois aparelhos na mesma conta; 3) sair com a conta fora do ar e com tudo salvo;
// 4) apagar o progresso com outro aparelho aberto; 5) aparelho dividido entre duas pessoas; 6) progresso estragado no armazenamento.
// Uso: node testes/aparelhos.mjs http://localhost:8000/   (servidor na raiz do repositório)
import { createRequire } from 'module';

const { chromium } = createRequire(import.meta.url)('playwright');
const BASE = (process.argv[2] || 'http://localhost:8000/').replace(/\/?$/, '/');
const CHAVE = 'trilha-python-v1', [UM, DOIS, TRES] = ['u1a', 'u1b', 'u1c'];
let falhas = 0, oks = 0;
const ok = (cond, msg) => { if (cond) oks++; else { falhas++; console.log('  FALHOU:', msg); } };
const espera = async (cond, ms = 8000) => { for (let i = 0; i < ms; i += 100) { if (await cond()) return true; await new Promise(r => setTimeout(r, 100)); } return false; };
const com = (...ids) => ({ lang: 'pt', done: Object.fromEntries(ids.map(i => [i, true])), xp: 10 });
const feitas = d => [UM, DOIS, TRES].map((id, i) => (d?.done?.[id] ? i + 1 : '')).join('');
const b = await chromium.launch();

// Um navegador próprio, com a conta em nuvem (null: ninguém entrou) e, se houver, o progresso que já estava no aparelho.
async function aparelho(nuvem, salvo, quem = 'u1') {
  const ctx = await b.newContext({ viewport: { width: 1280, height: 900 }, locale: 'pt-BR', serviceWorkers: 'block' });
  await ctx.route(u => !u.href.startsWith(BASE), r => r.abort());
  await ctx.exposeFunction('contaLer', () => (nuvem?.fora ? null : { dados: structuredClone(nuvem?.dados?.[ctx.quem]) }));
  await ctx.exposeFunction('contaGravar', (id, dados) => { if (nuvem.fora) return false; (nuvem.dados ||= {})[id] = dados; return true; });
  await ctx.exposeFunction('contaQuem', () => ctx.quem);
  ctx.quem = nuvem ? quem : '';
  await ctx.addInitScript(([k, s]) => {
    if (s && !localStorage.getItem('teste-pronto')) { localStorage.setItem('teste-pronto', '1'); localStorage.setItem(k, typeof s === 'string' ? s : JSON.stringify(s)); }
    const erro = { message: 'falha simulada' };
    window.supabase = { createClient: () => ({
      auth: { getSession: async () => { const id = await window.contaQuem(); return { data: { session: id ? { user: { id, app_metadata: { provider: 'github' }, user_metadata: { name: 'Teste' } } } : null } }; }, onAuthStateChange() {}, signOut: async () => ({}) },
      from: () => ({
        select: () => ({ eq: () => ({ maybeSingle: async () => { const r = await window.contaLer(); return r ? { data: r.dados ? r : null, error: null } : { data: null, error: erro }; } }) }),
        upsert: async x => ({ error: await window.contaGravar(x.user_id, x.dados) ? null : erro }),
      }),
      rpc: async () => ({}),
    }) };
  }, [CHAVE, salvo]);
  return ctx;
}
const abrir = async ctx => { const p = await ctx.newPage(); p.setDefaultTimeout(15000); p.on('pageerror', e => ok(false, `erro na página: ${e.message}`)); await p.goto(BASE); await p.waitForTimeout(1800); return p; };
const acao = (p, nome, v = '') => p.evaluate(([n, x]) => { const e = document.createElement('button'); e.dataset.act = n; e.dataset.v = x; document.body.append(e); e.click(); e.remove(); }, [nome, v]);
const salvar = async p => { await acao(p, 'lang', 'pt'); await p.waitForTimeout(1500); }; // trocar o idioma salva, como ao concluir uma lição
const local = async p => feitas(await p.evaluate(k => JSON.parse(localStorage.getItem(k)), CHAVE));

const testes = {
  async abas() {
    const ctx = await aparelho(null, com(UM)), velha = await abrir(ctx), nova = await abrir(ctx);
    await nova.evaluate(([k, s]) => localStorage.setItem(k, s), [CHAVE, JSON.stringify(com(UM, DOIS))]); await salvar(velha);
    ok(await local(velha) === '12', `duas abas: a antiga não apaga o que a outra fez (${await local(velha)})`);
  },
  async aparelhos() {
    const nuvem = {}, velho = await abrir(await aparelho(nuvem, com(UM)));
    ok(await espera(() => feitas(nuvem.dados?.u1) === '1'), 'o que foi feito sem conta sobe ao entrar');
    const novo = await abrir(await aparelho(nuvem, com(DOIS))); await espera(() => feitas(nuvem.dados.u1) === '12');
    await novo.close(); await salvar(velho);
    ok(await espera(() => feitas(nuvem.dados.u1) === '12'), `dois aparelhos: o que estava aberto não apaga o que o outro fez (${feitas(nuvem.dados.u1)})`);
  },
  async sairSemSubir() {
    const nuvem = {}, p = await abrir(await aparelho(nuvem, com(UM))); await espera(() => feitas(nuvem.dados?.u1) === '1');
    nuvem.fora = true; await acao(p, 'sair'); await p.getByText('Sair e manter o progresso aqui').first().waitFor();
    ok(await local(p) === '1', 'sair com a conta fora do ar: o progresso continua no aparelho e o jogo explica');
    await p.getByText('Sair e manter o progresso aqui').first().click(); await p.waitForTimeout(800);
    ok(await local(p) === '1' && await p.getByText('Sair e manter o progresso aqui').count() === 0, 'sair assim mesmo: sai e o progresso continua no aparelho');
  },
  async sairSalvo() {
    const nuvem = {}, p = await abrir(await aparelho(nuvem, com(UM))); await espera(() => feitas(nuvem.dados?.u1) === '1');
    await acao(p, 'sair'); ok(await espera(async () => await local(p) === '') && feitas(nuvem.dados.u1) === '1', 'sair com tudo salvo: limpa o aparelho e a conta fica inteira');
  },
  async apagar() {
    const nuvem = {}, outro = await abrir(await aparelho(nuvem, com(UM))); await espera(() => feitas(nuvem.dados?.u1) === '1');
    const p = await abrir(await aparelho(nuvem)); await espera(async () => await local(p) === '1');
    ok(await p.getByText('Apagar progresso neste aparelho e na conta').count() === 1, 'com a conta, o botão diz que apaga também nela');
    await acao(p, 'reset'); await acao(p, 'reset'); await p.waitForTimeout(700); ok(await local(p) === '1' && feitas(nuvem.dados.u1) === '1', 'apagar: duplo clique só pergunta, não apaga');
    await acao(p, 'reset'); ok(await espera(() => feitas(nuvem.dados.u1) === ''), 'apagar: a conta fica vazia');
    await salvar(outro); ok(feitas(nuvem.dados.u1) === '' && await local(outro) === '', `apagar: outro aparelho aberto não traz de volta (${feitas(nuvem.dados.u1)})`);
  },
  async outraPessoa() {
    const nuvem = { dados: { u1: com(UM), u2: com(DOIS) } }, ctx = await aparelho(nuvem, com(TRES)); const p = await abrir(ctx);
    await espera(() => feitas(nuvem.dados.u1) === '13'); ctx.quem = 'u2'; await p.reload(); await p.waitForTimeout(2500);
    ok(await local(p) === '2' && feitas(nuvem.dados.u2) === '2' && feitas(nuvem.dados.u1) === '13', `outra pessoa no mesmo aparelho: nada se mistura (${await local(p)} | ${feitas(nuvem.dados.u2)})`);
    nuvem.dados.u1 = com(UM); ctx.quem = 'u1'; await p.reload();
    ok(await espera(() => feitas(nuvem.dados.u1) === '13'), 'quando a primeira pessoa volta, o que era dela também volta');
  },
  async estragado() {
    const p = await abrir(await aparelho(null, '{"done":7,"rev":{"x":null},"desafios":null,"xp":"muito","dias":"x","hoje":null,"avancado":3,"lang":"zz"}')); await salvar(p);
    ok((await p.locator('body').innerText()).length > 200 && await p.evaluate(k => { const s = JSON.parse(localStorage.getItem(k)); return !!s.done; }, CHAVE), 'progresso estragado: o jogo abre e volta a salvar');
  },
};
const fila = Object.entries(testes);
await Promise.all([1, 2, 3].map(async () => { while (fila.length) { const [n, f] = fila.shift(); try { await f(); } catch (e) { ok(false, `${n}: ${e.message.slice(0, 300)}`); } } }));
await b.close();
console.log(`aparelhos: ${oks} verificações certas, ${falhas} falhas`);
process.exit(falhas ? 1 : 0);
