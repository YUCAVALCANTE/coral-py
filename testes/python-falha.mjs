// Confere o que a pessoa vê quando o download do Python (Pyodide, no jsDelivr) falha ou demora: aviso na hora,
// botão "Tentar de novo" que funciona, e nenhum coração ou tentativa a menos.
//
// Uso, com o jogo servido localmente (python -m http.server 8000):
//   npm i --no-save playwright && npx playwright install chromium
//   node testes/python-falha.mjs [http://localhost:8000/]
// PYODIDE=/pasta serve o Pyodide de uma pasta local. Sem a variável, ele vem do jsDelivr, como no jogo.
import { createRequire } from 'node:module';
import { existsSync, readFileSync } from 'node:fs';
const { chromium } = createRequire(import.meta.url)('playwright');
const BASE = process.argv[2] || 'http://localhost:8000/', KEY = 'trilha-python-v1', TIPOS = { js: 'text/javascript', wasm: 'application/wasm', json: 'application/json' };
const ler = c => JSON.parse(readFileSync(new URL('../conteudo/' + c, import.meta.url), 'utf8'));
const MUNDOS = ler('indice.json').mundos.map(n => ler('mundos/' + n)), LICOES = MUNDOS.flatMap(m => m.licoes);
const MOTOR = readFileSync(new URL('../js/jogo.js', import.meta.url), 'utf8');

let ruins = 0;
const confere = (ok, nome, extra = '') => { if (!ok) ruins++; console.log(`${ok ? '✓' : '✗'} ${nome}${ok || extra === '' ? '' : ' · ' + JSON.stringify(extra).slice(0, 400)}`); };
const b = await chromium.launch();
// rede: 'ok', 'cai' (nada chega), 'trava' (o pedido nunca responde) ou 'sem-pacotes' (só o Python básico chega)
async function pagina(rede, lang = 'pt') {
  const ctx = await b.newContext({ viewport: { width: 390, height: 844 }, serviceWorkers: 'block', reducedMotion: 'reduce', bypassCSP: true }), ctl = { rede };
  await ctx.route(u => !u.href.startsWith(BASE), r => {
    const u = new URL(r.request().url()), arq = u.pathname.split('/').pop();
    if (u.hostname !== 'cdn.jsdelivr.net' || !u.pathname.startsWith('/pyodide/') || ctl.rede === 'cai') return r.abort();
    if (ctl.rede === 'trava') return;
    if (ctl.rede === 'sem-pacotes' && /\.(whl|zip|tar)$/.test(arq) && arq !== 'python_stdlib.zip') return r.abort();
    if (!process.env.PYODIDE) return r.continue();
    const c = `${process.env.PYODIDE}/${arq}`;
    return existsSync(c) ? r.fulfill({ path: c, contentType: TIPOS[arq.split('.').pop()] || 'application/octet-stream', headers: { 'access-control-allow-origin': '*' } }) : r.abort();
  });
  // O motor é fechado em si mesmo: só no teste, abre uma porta para chegar ao exercício certo e ler o estado.
  await ctx.route('**/js/jogo.js', r => r.fulfill({ contentType: 'text/javascript', body: MOTOR.replace(/start\(\{\}\);\s*\}\s*$/, 'window.prova=c=>eval(c);\nstart({});\n}') }));
  await ctx.addInitScript(([k, e]) => { if (!localStorage.getItem(k)) localStorage.setItem(k, e); localStorage.setItem('trilha-python-visitante', '1'); },
    [KEY, JSON.stringify({ lang, done: Object.fromEntries(LICOES.map(l => [l.id, true])), xp: 50, streak: 1, last: '', rev: {}, desafios: {}, nivelFeito: true })]);
  const p = await ctx.newPage(); p.setDefaultTimeout(60000); p.ctl = ctl;
  p.on('pageerror', e => confere(false, 'sem erro de JavaScript', e.message));
  if (rede === 'trava') await p.clock.install();
  await p.goto(BASE); await p.waitForSelector('[data-act=open]');
  return p;
}
const exercicio = (p, id) => p.evaluate(i => prova(`(() => { const l = ALL.find(l => l.qs.some(q => q.id === '${i}')); startLesson(l.g); R.q = [{ q: l.qs.find(q => q.id === '${i}') }]; prep(); render(); })()`), id);
const solucao = id => LICOES.flatMap(l => l.exercicios).find(e => e.id === id).solucao, pt = x => x && typeof x === 'object' ? x.pt : x;
const DENOVO = '[data-act=py-denovo]';

{
  const p = await pagina('cai'); await exercicio(p, 'u1c.4'); await p.fill('#pyl', pt(solucao('u1c.4')));
  const t0 = Date.now(); await p.click('[data-act=main]'); await p.waitForSelector(DENOVO);
  confere(Date.now() - t0 < 5000, 'lição, sem rede: o aviso aparece na hora', Date.now() - t0);
  confere(/Python não baixou/.test(await p.locator('.pyaviso').innerText()), 'e diz o que houve');
  confere(await p.evaluate(() => document.querySelector('[data-act=py-denovo]').getBoundingClientRect().bottom <= document.querySelector('.bar').getBoundingClientRect().top), 'no celular, o botão fica à vista, acima da barra');
  confere(await p.evaluate(() => prova("R.hearts === 3 && R.wrong === 0 && R.phase === 'ask'")), 'nenhum coração a menos');
  confere(await p.inputValue('#pyl') === pt(solucao('u1c.4')), 'o código continua no editor');
  await p.click(DENOVO); await p.waitForFunction(() => prova("R.py === 'falha'"));
  confere(true, 'tentar de novo ainda sem rede: avisa outra vez');
  p.ctl.rede = 'ok'; await p.click(DENOVO); await p.waitForFunction(() => prova("R.phase === 'fb'"));
  confere(await p.evaluate(() => prova('R.ok')), 'com a rede de volta, o botão baixa, roda e confere a resposta');
  confere(await p.locator('.pyaviso').count() === 0, 'e o aviso some');
  await p.context().close();
}
{
  const p = await pagina('cai'); await p.evaluate(() => prova('abrirDesafio(0)')); await p.click('[data-act=conferir]'); await p.waitForSelector(DENOVO);
  confere(await p.evaluate(() => prova('DZ.tries')) === 0, 'desafio, sem rede: avisa, e não conta como tentativa');
  await p.fill('#cod', pt(MUNDOS[0].desafio.solucao)); p.ctl.rede = 'ok'; await p.click(DENOVO); await p.waitForFunction(() => prova("DZ.status !== ''"));
  confere(await p.evaluate(() => prova('DZ.status')) === 'ok', 'tentar de novo confere o código do editor, e o desafio passa');
  await p.fill('#cod', 'print(1/0)'); await p.click('[data-act=rodar]'); await p.waitForFunction(() => prova('!DZ.running'));
  confere(/ZeroDivisionError/.test(await p.locator('.saida').first().innerText()) && await p.locator('.pyaviso').count() === 0, 'erro no código continua sendo erro no código');
  await p.fill('#cod', 'print("oi"'); await p.click('[data-act=rodar]'); await p.waitForFunction(() => prova('!DZ.running'));
  confere(/SyntaxError/.test(await p.locator('.saida').first().innerText()), 'erro de escrita também');
  await p.context().close();
}
{
  const p = await pagina('sem-pacotes'); await exercicio(p, 'u9c.4'); await p.fill('#pyl', pt(solucao('u9c.4'))); await p.click('[data-act=main]'); await p.waitForFunction(() => prova('!R.running'));
  confere(await p.locator(DENOVO).count() === 1 && await p.evaluate(() => prova('R.hearts')) === 3, 'só o pacote (numpy) não baixou: o mesmo aviso, sem perder coração', await p.locator('.saida').first().innerText());
  if (!process.env.PYODIDE) { // a pasta local não tem os pacotes
    p.ctl.rede = 'ok'; await p.click(DENOVO); await p.waitForFunction(() => prova("R.phase === 'fb'"));
    confere(await p.evaluate(() => prova('R.ok')), 'com o pacote de volta, o código com numpy roda e passa');
  }
  await p.context().close();
}
{
  const p = await pagina('trava', 'en'); await exercicio(p, 'u1c.4'); await p.fill('#pyl', pt(solucao('u1c.4'))); await p.click('[data-act=main]');
  await p.clock.runFor(19000); confere(await p.locator('.pyaviso').count() === 0, 'download parado: antes de 20 segundos, só o "carregando"');
  await p.clock.runFor(2000); confere(/taking a while/.test(await p.locator('.pyaviso').innerText()), 'depois, avisa que está demorando (em inglês)');
  p.ctl.rede = 'cai'; await p.click(DENOVO); await p.waitForFunction(() => prova("R.py === 'falha'"), null, { polling: 100 }).catch(() => {});
  confere(/did not download/.test(await p.locator('.pyaviso').innerText()), 'tentar de novo larga o download parado e começa outro');
  await p.click('[data-act=quit]'); confere(await p.locator('.node').count() > 0, 'e dá para sair da lição');
  await p.context().close();
}
{
  const p = await pagina('cai'); await p.goto(`${BASE}#rio/a01`); await p.reload(); await p.waitForSelector('.lugar'); await p.click('.lugar[data-m=a01]'); await p.click('.pedra[data-p="1"]');
  await p.click('[data-rio=conferir]'); await p.waitForSelector('[data-rio=denovo]');
  confere(true, 'trilha do rio: o aviso também tem o botão');
  p.ctl.rede = 'ok'; await p.click('[data-rio=denovo]'); await p.waitForSelector('.provas li.nao, .provas li.sim, .rio-erro');
  confere(await p.locator('[data-rio=denovo]').count() === 0, 'e ele funciona quando a rede volta');
  await p.context().close();
}
await b.close();
console.log(ruins ? `\n${ruins} problema(s).` : '\nTudo certo.');
process.exit(ruins ? 1 : 0);
