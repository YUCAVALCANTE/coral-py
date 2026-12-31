// Confere a tela de fim de lição: o botão "Próxima lição" abre a seguinte, e os casos em que ele muda ou não aparece.
//
// Uso, com o jogo servido localmente (python -m http.server 8000):
//   npm i --no-save playwright && npx playwright install chromium
//   node testes/proxima.mjs [http://localhost:8000/]
import { createRequire } from 'node:module';
import { readFileSync } from 'node:fs';
const { chromium } = createRequire(import.meta.url)('playwright');
const BASE = process.argv[2] || 'http://localhost:8000/', KEY = 'trilha-python-v1';
const ler = c => JSON.parse(readFileSync(new URL('../conteudo/' + c, import.meta.url), 'utf8'));
const MUNDOS = ler('indice.json').mundos.map(n => ler('mundos/' + n)), LICOES = MUNDOS.flatMap(m => m.licoes);
const estado = (ids, lang = 'pt') => ({ lang, done: Object.fromEntries(ids.map(i => [i, true])), xp: 50, streak: 1, last: '', rev: {}, desafios: {}, nivelFeito: true });
const ate = n => LICOES.slice(0, n).map(l => l.id);
const MOTOR = readFileSync(new URL('../js/jogo.js', import.meta.url), 'utf8');

let ruins = 0;
const confere = (ok, nome, extra = '') => { if (!ok) ruins++; console.log(`${ok ? '✓' : '✗'} ${nome}${ok || extra === '' ? '' : ' · ' + JSON.stringify(extra)}`); };
const b = await chromium.launch();
async function pagina(ids, lang) {
  const ctx = await b.newContext({ viewport: { width: 390, height: 844 }, serviceWorkers: 'block', reducedMotion: 'reduce', bypassCSP: true });
  await ctx.route(u => !u.href.startsWith(BASE), r => r.abort());
  // O motor é fechado em si mesmo: só no teste, abre uma porta para ler o estado e montar os casos raros.
  await ctx.route('**/js/jogo.js', r => r.fulfill({ contentType: 'text/javascript', body: MOTOR.replace(/start\(\{\}\);\s*\}\s*$/, 'window.prova=c=>eval(c);\nstart({});\n}') }));
  await ctx.addInitScript(([k, e]) => { if (!localStorage.getItem(k)) localStorage.setItem(k, e); localStorage.setItem('trilha-python-visitante', '1'); }, [KEY, JSON.stringify(estado(ids, lang))]);
  const p = await ctx.newPage(); p.setDefaultTimeout(15000);
  p.on('pageerror', e => confere(false, 'sem erro de JavaScript', e.message));
  await p.goto(BASE); await p.waitForSelector('[data-act=open]');
  return p;
}
// Joga a lição pela tela, acertando tudo.
async function joga(p) {
  for (let i = 0; i < 80 && !(await p.locator('.tiles').count()); i++) {
    await p.evaluate(() => prova(`(() => {
      const it = R.q[0], q = it.q, clica = s => document.querySelector(s).click();
      if (it.intro || R.phase === 'fb') return clica('[data-act=main]');
      if (q.k === 'mc') R.sel = q.a; else if (q.k === 'tx') R.txt = q.ans;
      else if (q.k === 'py') { R.pyOk = true; return check(); }
      else { const usados = []; (q.k === 'gap' ? q.gaps : q.ans).forEach(x => usados.push(R.bank.findIndex((y, j) => y === x && !usados.includes(j)))); R.built = usados; }
      render(); clica('[data-act=main]');
    })()`));
  }
  await p.waitForSelector('.tiles');
}
// Vai direto ao fim da lição g, sem jogar os exercícios.
const termina = (p, g) => p.evaluate(n => prova(`startLesson(${n}); R.q = []; finish()`), g);
const proxima = p => p.locator('.btns [data-act=open]'), naLicao = p => p.evaluate(() => prova('R && !R.end ? R.l.id : null'));

{
  const p = await pagina([]); await p.click('[data-act=open]'); await joga(p);
  confere(await proxima(p).innerText().then(x => /próxima lição/i.test(x)), 'fim da 1ª lição: aparece "Próxima lição"');
  confere((await p.locator('.center').innerText()).includes(LICOES[1].titulo.pt), 'mostra o nome da próxima');
  await proxima(p).click();
  confere(await naLicao(p) === LICOES[1].id, 'o botão abre a 2ª lição', await naLicao(p));
  confere(await p.evaluate(() => scrollY) === 0, 'a lição abre no topo');
  confere((await p.evaluate(k => JSON.parse(localStorage.getItem(k)), KEY)).done[LICOES[0].id], 'a 1ª ficou salva como feita');
  await termina(p, 1); await p.click('.btns [data-act=home]');
  confere(await p.locator('.node').count() > 0, '"Voltar ao mapa" volta ao mapa');
  await p.context().close();
}
{
  const n = MUNDOS[0].licoes.length, p = await pagina(ate(n - 1)); await termina(p, n - 1);
  confere((await p.locator('.center').innerText()).includes(MUNDOS[1].titulo.pt), 'última do mundo 1: avisa que a próxima é do mundo 2');
  await proxima(p).click();
  confere(await naLicao(p) === MUNDOS[1].licoes[0].id, 'e abre a primeira do mundo 2');
  await p.context().close();
}
{
  const u = LICOES.length - 1, p = await pagina(ate(u)); await termina(p, u);
  const fim = await p.locator('.jornada').innerText();
  confere(await proxima(p).count() === 0 && /aprendeu python/i.test(fim) && fim.includes(`${LICOES.length}/${LICOES.length}`), 'última do curso: a tela de fim da jornada, com os totais', fim);
  await p.click('.jornada [data-act=cert]'); confere(await p.locator('#ceT').count() === 1, 'e o botão leva ao certificado');
  await p.keyboard.press('Escape'); await termina(p, u);
  confere(await p.locator('.jornada').count() === 0 && /continuar/i.test(await p.locator('.btns').first().innerText()), 'ao refazer a última, a tela comum, só com "Continuar"');
  await p.click('.btns [data-act=home]'); confere(await p.locator('[data-act=cert]').count() === 1, 'e o certificado está no mapa');
  await p.context().close();
}
{
  const p = await pagina(ate(10)); await termina(p, 2); await proxima(p).click();
  confere(await naLicao(p) === LICOES[3].id, 'ao refazer uma lição antiga, segue para a que vem depois dela');
  // A regra do mapa vale aqui: se a próxima estiver trancada, o botão não aparece.
  await p.evaluate(() => prova('startLesson(20); R.q = []; finish(); delete S.done[ALL[20].id]; render()'));
  confere(await proxima(p).count() === 0 && await p.locator('.btns [data-act=home]').count() === 1, 'próxima trancada: só "Continuar"');
  await p.evaluate(() => prova('startTreino(); R.q = []; finish()'));
  confere(await proxima(p).count() === 0, 'treino: só "Continuar"');
  await p.context().close();
}
{
  const p = await pagina([], 'en'); await termina(p, 0);
  confere(/next lesson/i.test(await proxima(p).innerText()) && /back to the map/i.test(await p.locator('.btns').first().innerText()), 'em inglês: "Next lesson" e "Back to the map"');
  await p.keyboard.press('Enter');
  confere(await naLicao(p) === LICOES[1].id, 'Enter abre a próxima');
  await termina(p, 1); await p.keyboard.press('Tab'); await p.keyboard.press('Enter');
  confere(await p.locator('.node').count() > 0, 'Tab e Enter voltam ao mapa');
  await termina(p, 2); await p.evaluate(() => document.activeElement.dispatchEvent(new KeyboardEvent('keydown', { key: 'Enter', repeat: true, bubbles: true, cancelable: true })));
  confere(await proxima(p).count() === 1, 'segurar o Enter não pula a tela de fim');
  await p.context().close();
}
await b.close();
console.log(ruins ? `\n${ruins} problema(s).` : '\nTudo certo.');
process.exit(ruins ? 1 : 0);
