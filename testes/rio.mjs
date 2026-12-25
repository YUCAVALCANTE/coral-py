// Joga o nível avançado (a trilha do rio) no navegador, do jeito que a pessoa joga: abre o lugar, escreve no editor e confere,
// com o Python do Pyodide. Confere também que nada mudou para quem já tinha progresso: certificado, ordem, selos e conta.
//
// Uso, com o jogo servido localmente (python -m http.server 8000):
//   npm i --no-save playwright && npx playwright install chromium
//   node testes/rio.mjs [http://localhost:8000/] [--so=a05,a11] [--sem=a14]
// PYODIDE=/pasta serve o Pyodide de uma pasta local, para rodar sem internet. Sem a variável, ele vem do jsDelivr, como no jogo.
import { createRequire } from 'node:module';
import { existsSync, readFileSync } from 'node:fs';
const require = createRequire(import.meta.url);
const { chromium } = require('playwright');
const args = process.argv.slice(2), opcao = n => (args.find(a => a.startsWith(`--${n}=`)) || '').split('=')[1]?.split(',') || [];
const BASE = args.find(a => a.startsWith('http')) || 'http://localhost:8000/', SO = opcao('so'), SEM = opcao('sem');
const ler = c => JSON.parse(readFileSync(new URL('../conteudo/' + c, import.meta.url), 'utf8'));
const IND = ler('avancado/indice.json').missoes, MUNDOS = ler('indice.json').mundos.map(n => ler('mundos/' + n));
const KEY = 'trilha-python-v1', TIPOS = { js: 'text/javascript', wasm: 'application/wasm', json: 'application/json' };

let ruins = 0, boas = 0;
const confere = (ok, nome, extra = '') => { ok ? boas++ : ruins++; console.log(`${ok ? '✓' : '✗'} ${nome}${ok || extra === '' ? '' : ' · ' + JSON.stringify(extra).slice(0, 600)}`); };
const ate = n => ({ lang: 'pt', done: Object.fromEntries(MUNDOS.slice(0, n).flatMap(m => m.licoes).map(l => [l.id, true])), xp: 40 * n, streak: 3, last: '', rev: {}, desafios: {}, nivelFeito: true });
const pt = x => x && typeof x === 'object' ? x.pt : x;

async function pagina(b, { estado, nuvem, cel, semPython, ingles } = {}) {
  const ctx = await b.newContext({ viewport: cel ? { width: 390, height: 844 } : { width: 1280, height: 900 }, serviceWorkers: 'block', reducedMotion: 'reduce' });
  await ctx.route(u => !u.href.startsWith(BASE), r => {
    const u = new URL(r.request().url());
    if (semPython || u.hostname !== 'cdn.jsdelivr.net' || !u.pathname.startsWith('/pyodide/')) return r.abort();
    if (!process.env.PYODIDE) return r.continue();
    const arq = `${process.env.PYODIDE}/${u.pathname.split('/').pop()}`;
    return existsSync(arq) ? r.fulfill({ path: arq, contentType: TIPOS[arq.split('.').pop()] || 'application/octet-stream', headers: { 'access-control-allow-origin': '*' } }) : r.abort();
  });
  await ctx.addInitScript(([k, e]) => { if (location.origin === 'null') return; if (e && !localStorage.getItem(k)) localStorage.setItem(k, e); localStorage.setItem('trilha-python-visitante', '1'); }, [KEY, estado && JSON.stringify(ingles ? { ...estado, lang: 'en' } : estado)]);
  // uma conta de mentira, com o progresso que já estaria salvo nela
  if (nuvem) await ctx.addInitScript(dados => {
    window.gravado = []; const user = { id: 'u1', app_metadata: { provider: 'github' }, user_metadata: { name: 'Teste' } };
    window.supabase = { createClient: () => ({ auth: { getSession: async () => ({ data: { session: { user } } }), onAuthStateChange() {}, signOut: async () => {} },
      from: () => ({ select: () => ({ eq: () => ({ maybeSingle: async () => ({ data: { dados } }) }) }), upsert: async x => { window.gravado.push(JSON.parse(JSON.stringify(x.dados))); return {}; } }), rpc: async () => ({}) }) };
  }, nuvem);
  const p = await ctx.newPage(); p.setDefaultTimeout(60000);
  p.on('pageerror', e => confere(false, 'sem erro de JavaScript', e.message));
  p.salvo = () => p.evaluate(k => JSON.parse(localStorage.getItem(k)), KEY);
  return p;
}
const mapa = async p => { await p.goto(BASE); await p.waitForSelector('#trilha-do-rio'); };
const abre = async (p, id) => { // a página recarrega de verdade, para o endereço valer
  await p.goto('about:blank'); await p.goto(`${BASE}#rio/${id}`); await p.waitForSelector('.lugar'); await p.click(`.lugar[data-m="${id}"]`); await p.waitForSelector('.pedras'); };
async function escreve(p, arquivos) {
  const abas = p.locator('.ed [data-k]');
  for (const [nome, texto] of Object.entries(arquivos)) {
    if (await abas.count() > 1) await abas.filter({ hasText: nome }).first().click();
    await p.fill('.ed-area', pt(texto));
  }
}
async function aperta(p, acao) { await p.click(`[data-rio=${acao}]`); await p.waitForFunction(() => !document.querySelector('[data-rio=parar]'), null, { timeout: 200000 }); return p.locator('.rio-dir').innerText(); }

const b = await chromium.launch();

console.log('\n== quem terminou o curso antes do nível avançado existir');
{
  const antes = ate(16), p = await pagina(b, { estado: antes }); await mapa(p);
  confere(await p.locator('[data-act=cert]').count() === 1, 'o botão do certificado continua');
  confere(await p.locator('.node.lock').count() === 0, 'nada ficou trancado');
  confere(await p.locator('.rio-selo').count() === 0, 'o selo avançado ainda não aparece');
  confere(/48\/48/.test(await p.locator('.hero').innerText()) && /0\/15 avançadas/.test(await p.locator('.hero').innerText()), 'a contagem do curso é 48/48, e a avançada vem à parte');
  await p.click('.rio-entrada [data-rio=trilha]');
  confere(await p.locator('.lugar.aberta').count() === 15, 'as 15 missões estão abertas');
  await p.click('.rio-hero [data-rio=mapa]'); await p.waitForSelector('.rio-entrada');
  await p.click('[data-act=lang][data-v=en]').catch(() => {});
  const s = await p.salvo(); confere(JSON.stringify(s.done) === JSON.stringify(antes.done) && s.xp === antes.xp && s.streak === 3, 'lições, XP e sequência iguais');
  await p.context().close();
}

console.log('\n== quem está no meio, e quem acabou de chegar');
for (const [n, esperadas] of [[0, 0], [6, 0], [7, 3], [8, 10], [9, 13], [10, 13], [11, 15]]) {
  const p = await pagina(b, { estado: ate(n) }); await mapa(p);
  const feitas = MUNDOS.slice(0, n).flatMap(m => m.licoes).length, atual = await p.locator('.stop.cur .node').getAttribute('data-g');
  const livres = await p.locator('.node[data-act=open]:not(.lock)').count();
  await p.click('.rio-entrada [data-rio=trilha]'); const ab = await p.locator('.lugar.aberta').count();
  confere(+atual === feitas && livres === feitas + 1 && ab === esperadas, `${n} mundos: a lição atual é a mesma, e ${esperadas} missões abertas`, { atual, feitas, livres, ab });
  if (n === 6) {
    await p.click('.lugar[data-m=a01]'); confere(/Abre com o mundo 7/.test(await p.locator('.toast').innerText()), 'missão fechada diz o que falta');
    confere(await p.locator('.pedras').count() === 0, 'e não abre');
  }
  await p.context().close();
}

console.log('\n== a união com a conta');
{
  const aqui = { ...ate(7), avancado: { feitas: { 'a01.1': 1, 'a01.2': 2, 'a02.1': 1 } } }, la = { ...ate(8), avancado: { feitas: { 'a01.1': 2, 'a01.2': 1, 'a03.1': 1 } } };
  const p = await pagina(b, { estado: aqui, nuvem: la }); await mapa(p); await p.waitForFunction(() => window.gravado.length);
  const g = await p.evaluate(() => window.gravado.at(-1)), f = g.avancado.feitas;
  confere(f['a01.1'] === 1 && f['a01.2'] === 1 && f['a02.1'] === 1 && f['a03.1'] === 1 && Object.keys(f).length === 4, 'etapas dos dois lados, valendo a feita sem olhar a solução', f);
  confere(Object.keys(g.done).length === Object.keys(la.done).length, 'as lições também se unem');
  await p.context().close();
  const q = await pagina(b, { estado: aqui, nuvem: ate(16) }); await mapa(q); await q.waitForFunction(() => window.gravado.length);
  const h = await q.evaluate(() => window.gravado.at(-1)); confere(h.avancado.feitas['a02.1'] === 1 && Object.keys(h.done).length === 48, 'conta antiga, sem o campo novo, não apaga nada', h.avancado);
  confere(!Object.keys(h.done).some(k => /^a\d\d/.test(k)), 'as etapas avançadas ficam fora das lições que o certificado conta');
  await q.context().close();
}

console.log('\n== o editor e os erros');
{
  const p = await pagina(b, { estado: ate(16), cel: true }); await abre(p, 'a01'); await p.click('.pedra[data-p="1"]'); await p.waitForSelector('.ed-area');
  await p.fill('.ed-area', 'def limpar(codigo):\n    while True:\n        codigo = codigo\n\nlimpar("a")\n');
  confere(/milhão de linhas e foi parado/.test(await aperta(p, 'rodar')), 'laço infinito é parado e explicado');
  await p.fill('.ed-area', 'def limpar(codigo)\n    return codigo\n');
  confere(/linha 1/i.test(await aperta(p, 'conferir')) && /SyntaxError/.test(await p.locator('.rio-volta').innerText()), 'erro de escrita mostra a linha e a explicação');
  await p.fill('.ed-area', 'def limpar(codigo):\n    return codigo.upper()\n');
  const r = await aperta(p, 'conferir'); confere(/Veio/.test(r) && /Esperado/.test(r), 'resposta errada mostra a chamada, o que veio e o esperado');
  confere(!(await p.salvo()).avancado?.feitas?.['a01.1'], 'e não conta como feita');
  await p.fill('.ed-area', 'x = "' + 'a'.repeat(120) + '"\n'); await p.waitForTimeout(200);
  confere(await p.locator('.ed-mais').isVisible(), 'linha comprida tem o sinal de que continua');
  confere(await p.evaluate(() => { const c = s => document.querySelector(s).getBoundingClientRect(); return c('.ed-mais').top >= c('.ed-area').bottom - 1; }), 'e o sinal fica numa faixa só dele, fora do código');
  confere(await p.evaluate(() => { const a = document.querySelector('.ed-area'); a.scrollLeft = 200; return a.scrollLeft > 0 && document.documentElement.scrollWidth <= innerWidth; }), 'ela rola dentro do editor, sem a página andar para o lado');
  const v = await p.evaluate(() => { const c = s => document.querySelector(s).getBoundingClientRect(); return c('.rio-dir').top >= c('.rio-esq').bottom - 1; }); confere(v, 'no celular, a saída fica embaixo');
  await p.fill('.ed-area', ''); await p.focus('.ed-area'); await p.keyboard.type('def f():'); await p.keyboard.press('Enter'); await p.keyboard.type('return 1');
  confere(await p.inputValue('.ed-area') === 'def f():\n    return 1', 'Enter depois de dois pontos recua sozinho');
  await p.keyboard.press('Tab'); confere(/ {4}$/.test(await p.inputValue('.ed-area')), 'Tab recua');
  await p.keyboard.press('Escape'); await p.keyboard.press('Tab'); confere(await p.evaluate(() => document.activeElement.className !== 'ed-area'), 'Esc e Tab saem do editor');
  await abre(p, 'a01'); await p.click('.pedra[data-p="1"]'); confere(/return 1/.test(await p.inputValue('.ed-area')), 'o rascunho sobrevive a recarregar a página');
  await p.context().close();
  const q = await pagina(b, { estado: ate(16), semPython: true }); await abre(q, 'a01'); await q.click('.pedra[data-p="1"]');
  confere(/Python não abriu aqui/.test(await aperta(q, 'conferir')), 'sem o Pyodide, a tela diz o que houve');
  confere(await q.evaluate(() => { const c = s => document.querySelector(s).getBoundingClientRect(); return c('.rio-dir').left >= c('.rio-esq').right - 1; }), 'no computador, a saída fica ao lado');
  for (const [passo, nome] of [[0, 'explicação'], [3, 'decisão']]) {
    await q.click(`.pedra[data-p="${passo}"]`);
    confere(await q.evaluate(() => { const c = s => document.querySelector(s).getBoundingClientRect(), a = c('.rio-esq'), b = c('.rio-dir'); return b.left >= a.right - 1 && b.right - a.left > innerWidth * 0.85; }), `no computador, a ${nome} usa a largura da tela`);
  }
  await q.context().close();
}

console.log('\n== as missões, jogadas com o Python do navegador');
{
  const jogar = IND.filter(m => (!SO.length || SO.includes(m.id)) && !SEM.includes(m.id));
  if (jogar.length < IND.length) console.log(`(de fora nesta corrida: ${IND.filter(m => !jogar.includes(m)).map(m => m.id).join(', ')})`);
  const p = await pagina(b, { estado: ate(16) });
  for (const m of jogar) {
    const M = ler(`avancado/${m.id}.json`), falhas = [], t0 = Date.now(); await abre(p, m.id);
    for (const [i, e] of M.etapas.entries()) {
      await p.click(`.pedra[data-p="${i + 1}"]`);
      if (e.tipo === 'escolha') {
        const errada = p.locator(`.opt:not([data-op="${e.certa}"])`).first(); await errada.click(); await p.click('[data-rio=decidir]');
        if (!(await p.locator('.rio-ret.nao').innerText()).trim()) falhas.push(e.id + ': opção errada sem retorno');
        await p.click(`.opt[data-op="${e.certa}"]`); await p.click('[data-rio=decidir]');
      } else {
        if (i === 0) { await aperta(p, 'conferir'); if (await p.locator('.rio-ret.ok').count()) falhas.push(e.id + ': o código inicial passou'); }
        if (e.herda && !await p.locator('.rio-meu').count()) falhas.push(e.id + ': não trouxe o código da etapa anterior');
        await escreve(p, e.solucao); await aperta(p, 'conferir');
      }
      if (!await p.locator('.rio-ret.ok').count()) falhas.push(`${e.id}: ${(await p.locator('.rio-volta, .lbody').last().innerText()).slice(0, 300)}`);
    }
    await p.click('.btn[data-rio=passo]'); if (!/bandeira subiu|trilha inteira/.test(await p.locator('.rio-tit').innerText())) falhas.push('a chegada não apareceu');
    confere(!falhas.length, `${m.id} ${pt(m.titulo)}: ${M.etapas.length} etapas (${((Date.now() - t0) / 1000).toFixed(0)} s)`, falhas);
  }
  const s = await p.salvo(), todas = jogar.flatMap(m => m.etapas);
  confere(todas.every(x => s.avancado.feitas[x] === 1), 'todas as etapas jogadas ficaram salvas');
  confere(Object.keys(s.done).length === 48, 'e as lições do curso continuam 48');
  await p.context().close();
}

console.log('\n== o selo');
{
  const todas = Object.fromEntries(IND.flatMap(m => m.etapas).map(x => [x, 1])), so = async e => { const p = await pagina(b, { estado: e }); await mapa(p); const r = { selo: await p.locator('.hero .rio-selo').count(), cert: await p.locator('[data-act=cert]').count(), conta: /15\/15 avançadas/.test(await p.locator('.hero').innerText()) }; await p.context().close(); return r; };
  const cheio = await so({ ...ate(16), avancado: { feitas: todas } }); confere(cheio.selo === 1 && cheio.cert === 1 && cheio.conta, 'com as 15 prontas, selo próprio e contagem à parte', cheio);
  const { [IND[0].etapas[0]]: _, ...quase } = todas; const q = await so({ ...ate(16), avancado: { feitas: quase } }); confere(q.selo === 0 && q.cert === 1, 'faltando uma etapa, sem selo; o certificado não depende dele', q);
  const meio = await so({ ...ate(11), avancado: { feitas: todas } }); confere(meio.cert === 0, 'missão avançada não serve de atalho para o certificado', meio);
}
await b.close();
console.log(ruins ? `\n${ruins} problema(s) em ${boas + ruins} conferências.` : `\n${boas} conferências, nenhum problema.`);
process.exit(ruins ? 1 : 0);
