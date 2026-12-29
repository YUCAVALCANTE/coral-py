// O progresso salvo na conta não pode se perder quando a leitura da nuvem falha na abertura do jogo.
// Supabase simulado (nenhuma requisição real sai daqui):
// 1) a leitura falha: nada é gravado por cima do que está na conta;
// 2) a leitura volta: o progresso da conta é juntado ao do aparelho, e só então o jogo grava.
// Uso: node testes/nuvem.mjs http://localhost:8000/   (servidor na raiz do repositório)
import { createRequire } from 'module';

const { chromium } = createRequire(import.meta.url)('playwright');
const BASE = (process.argv[2] || 'http://localhost:8000/').replace(/\/?$/, '/');
const CAMPO = 'done', NA_CONTA = { lang: 'pt', done: { u1a: true }, xp: 10 };

let falhas = 0, oks = 0;
const ok = (cond, msg) => { if (cond) oks++; else { falhas++; console.log('  FALHOU:', msg); } };

const b = await chromium.launch();
const ctx = await b.newContext({ viewport: { width: 1280, height: 900 }, locale: 'pt-BR', serviceWorkers: 'block' });
await ctx.route(u => !u.href.startsWith(BASE), r => r.abort());
await ctx.addInitScript(dados => {
  const user = { id: 'u1', app_metadata: { provider: 'github' }, user_metadata: { name: 'Teste' } };
  const n = window.nuvem = { falha: true, dados, leituras: 0, gravacoes: [] };
  window.supabase = { createClient: () => ({
    auth: { getSession: async () => ({ data: { session: { user } } }), onAuthStateChange() {}, signOut: async () => {} },
    from: () => ({
      select: () => ({ eq: () => ({ maybeSingle: async () => { n.leituras++; return n.falha ? { data: null, error: { message: 'falha simulada' } } : { data: { dados: structuredClone(n.dados) }, error: null }; } }) }),
      upsert: async x => { n.dados = structuredClone(x.dados); n.gravacoes.push(n.dados); return { error: null }; },
    }),
    rpc: async () => ({}),
  }) };
}, NA_CONTA);
const p = await ctx.newPage(), erros = [];
p.on('pageerror', e => erros.push(e.message));
await p.goto(BASE);
ok(await p.waitForFunction(() => window.nuvem.leituras > 0, null, { timeout: 15000 }).then(() => true, () => false), 'com sessão, o jogo tenta ler o progresso da conta');
// Trocar o idioma salva no aparelho e dispara a gravação na nuvem, como ao concluir uma lição.
const salvar = async lingua => { await p.locator(`[data-act=lang][data-v=${lingua}]`).first().evaluate(b => b.click()); };

// 1) a leitura falhou
await p.waitForTimeout(1500);
await salvar('en');
await p.waitForTimeout(1500);
ok(await p.evaluate(() => window.nuvem.gravacoes.length) === 0, 'sem conseguir ler a conta, o jogo não grava por cima');

// 2) a leitura voltou
await p.evaluate(() => { window.nuvem.falha = false; window.nuvem.gravacoes.length = 0; });
await salvar('pt');
ok(await p.waitForFunction(() => window.nuvem.gravacoes.length > 0, null, { timeout: 10000 }).then(() => true, () => false), 'quando a leitura volta, o jogo grava');
ok(await p.evaluate(([c, d]) => window.nuvem.gravacoes.length > 0 && window.nuvem.gravacoes.every(g => Object.keys(d[c]).every(k => g[c]?.[k])), [CAMPO, NA_CONTA]), 'e o que estava na conta continua lá');
ok(!erros.length, `sem erros na página: ${erros.join(' | ')}`);

await b.close();
console.log(`nuvem: ${oks} verificações certas, ${falhas} falhas`);
process.exit(falhas ? 1 : 0);
