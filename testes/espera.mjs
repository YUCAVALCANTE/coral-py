// O gesto de quem espera (js/espera.js): aparece com a pessoa parada, some sozinho, para na terceira vez,
// não aparece enquanto ela mexe na tela, com uma janela aberta nem para quem pede menos movimento.
// Confere também os níveis.
// Uso: node testes/espera.mjs http://localhost:8000/   (servidor na raiz do repositório)
import { createRequire } from 'module';
import { readFileSync } from 'fs';

const { chromium } = createRequire(import.meta.url)('playwright');
const BASE = (process.argv[2] || 'http://localhost:8000/').replace(/\/?$/, '/');
let oks = 0, falhas = 0;
const ok = (c, m) => { if (c) oks++; else { falhas++; console.log('  FALHOU:', m); } };
const b = await chromium.launch();
async function abrir(ms, opcoes = {}) {
  const p = await (await b.newContext({ locale: 'pt-BR', ...opcoes })).newPage();
  await p.addInitScript(ms => {
    window.ESPERA_MS = ms; window.OIS = 0;
    addEventListener('DOMContentLoaded', () => new MutationObserver(l => l.forEach(m => m.addedNodes.forEach(n => { if (n.classList?.contains('oi')) window.OIS++; }))).observe(document.body, { childList: true, subtree: true }));
  }, ms);
  await p.goto(BASE); await p.locator('[data-act=visitante]').click(); await p.locator('[data-act=open]').first().click(); await p.locator('.lesson .intro').waitFor();
  return p;
}
await Promise.all([
  (async () => {
    const p = await abrir(700);
    await p.locator('.oi').waitFor({ timeout: 5000 }); ok(await p.locator('.oi').textContent() === 'Oi!', 'o bicho diz oi');
    ok(await p.locator('.oi').getAttribute('aria-hidden') === 'true', 'o leitor de tela não é interrompido');
    ok(await p.evaluate(() => document.documentElement.scrollWidth <= innerWidth), 'o gesto não cria rolagem lateral');
    await p.waitForTimeout(9500); ok(await p.evaluate(() => window.OIS) === 3, `três gestos e para (${await p.evaluate(() => window.OIS)})`);
    ok(await p.locator('.oi, .acena').count() === 0, 'o gesto some sozinho');
  })(),
  (async () => {
    const p = await abrir(1500);
    for (let i = 0; i < 8; i++) { await p.keyboard.press('Shift'); await p.waitForTimeout(550); }
    ok(await p.evaluate(() => window.OIS) === 0, 'quem está mexendo na tela não vê o gesto');
    await p.evaluate(() => { const d = document.createElement('dialog'); document.body.append(d); d.showModal(); });
    await p.waitForTimeout(3500); ok(await p.evaluate(() => window.OIS) === 0, 'com uma janela aberta, nada de gesto');
  })(),
  (async () => { const p = await abrir(400, { reducedMotion: 'reduce' }); await p.waitForTimeout(2500); ok(await p.evaluate(() => window.OIS) === 0, 'com movimento reduzido, nada de gesto'); })(),
  (async () => {
    // os três níveis novos: ninguém perde nível, e o último chega perto do fim da campanha
    const fonte = readFileSync(new URL('../js/jogo.js', import.meta.url), 'utf8'), LV = JSON.parse(/const LV=(\[[^\]]+\])/.exec(fonte)[1]);
    ok(JSON.stringify(LV.slice(0, 9)) === '[0,25,60,110,180,270,380,520,700]' && LV.length === 12 && LV.every((x, i) => !i || x > LV[i - 1]), 'os nove primeiros níveis não mudaram e os três novos sobem em ordem');
    const nomes = [...fonte.matchAll(/(?:pt|en):\[('Ovo'|'Egg')[^\]]+\]/g)].map(m => m[0].split("','").length); ok(nomes.length === 2 && nomes.every(n => n === LV.length), 'cada nível tem nome em português e em inglês');
    const ler = c => JSON.parse(readFileSync(new URL('../conteudo/' + c, import.meta.url), 'utf8')), mundos = ler('indice.json').mundos.map(n => ler('mundos/' + n));
    const curso = mundos.flatMap(m => m.licoes).length * 15 + mundos.filter(m => m.desafio).length * 10;
    const rio = ler('avancado/indice.json').missoes.map(m => ler(`avancado/${m.id || m}.json`)).reduce((s, m) => s + m.etapas.length * 10 + 20, 0), parte = LV.at(-1) / (curso + rio);
    ok(LV[9] <= curso && parte > .85 && parte < .97, `o curso rende ${curso} XP e a trilha do rio, ${rio}; o último nível fica em ${Math.round(parte * 100)}%`);
    console.log(curso, rio, parte);
  })(),
]);
// os sons do jogo e a voz do bicho têm controles separados, e o bicho anda no mapa até o lugar da vez
{
  const abre = async (opcoes = {}, de) => {
    const p = await (await b.newContext({ locale: 'pt-BR', viewport: { width: 1280, height: 800 }, ...opcoes })).newPage();
    p.erros = []; p.on('pageerror', e => p.erros.push(e.message));
    await p.addInitScript(() => { window.TOQUES = 0; for (const c of [OscillatorNode, AudioBufferSourceNode]) { const o = c.prototype.start; c.prototype.start = function (...x) { window.TOQUES++; return o.apply(this, x); }; } });
    await p.goto(BASE + 'creditos.html');
    await p.evaluate(async ([de]) => {
      const J = u => fetch(u).then(r => r.json());
      const ids = (await Promise.all((await J('conteudo/indice.json')).mundos.slice(0, 2).map(m => J('conteudo/mundos/' + m)))).flatMap(m => m.licoes.map(l => l.id)); localStorage.setItem('trilha-python-v1', JSON.stringify({ lang: 'pt', done: Object.fromEntries(ids.slice(0, 5).map(x => [x, true])), xp: 50 })); localStorage.setItem('trilha-python-visitante', '1');
      if (de) localStorage.setItem('coral-py-caminho', '3');
    }, [de]);
    await p.goto(BASE); await p.locator('.hero .sn').first().waitFor(); await p.waitForTimeout(700); return p; // espera a conta responder: a tela é redesenhada
  };
  const p = await abre(); const toques = () => p.evaluate(() => window.TOQUES);
  ok(await toques() === 0, 'nada toca antes do primeiro toque');
  const fala = async () => { await p.waitForTimeout(950); await p.evaluate(() => { window.TOQUES = 0; }); await p.locator('.hero .sn').first().click({ force: true }); return toques(); };
  const toca = async () => { await p.evaluate(() => { window.TOQUES = 0; }); await p.locator('[data-act=lang][data-v=pt]').first().click(); return toques(); };
  const ajusta = async (qual, v) => { const x = p.locator(`[data-act=${qual}]`); if ((await x.getAttribute('aria-pressed') === 'true') !== v) await x.click(); };
  ok(await fala() > 0 && await toca() > 0, 'clicar no bicho faz ele falar, e os botões têm som');
  await ajusta('sons', false); ok(await fala() > 0 && await toca() === 0, 'só o som do bicho ligado');
  await ajusta('som-bicho', false); ok(await fala() === 0, 'os dois desligados: silêncio');
  await p.reload(); await p.locator('.hero .sn').first().waitFor(); ok(await fala() === 0 && await toca() === 0, 'a escolha fica guardada');
  const topo = p.locator('[data-act=som]'); await topo.click(); ok(await fala() > 0 && await toca() > 0, 'o botão do topo liga os dois');
  await topo.click(); ok(await fala() === 0 && await toca() === 0, 'o botão do topo cala os dois');
  ok(!p.erros.length, `sem erro na página ${p.erros}`);
  for (const viewport of [{ width: 1280, height: 800 }, { width: 390, height: 844 }]) {
    const q = await abre({ viewport }, true), anda = q.locator('.marco-anda');
    ok(await q.evaluate(s => document.querySelector(s).getAnimations().length, '.marco-anda') === 1 && await q.evaluate(() => localStorage.getItem('coral-py-caminho') === '3'), 'o bicho espera o lugar aparecer na tela');
    // anota o começo do caminho: numa máquina lenta, ele pode terminar antes de o teste olhar
    await q.evaluate(() => { window.ANDOU = false; new MutationObserver(l => l.forEach(m => { if (m.target.classList.contains('andando')) window.ANDOU = true; })).observe(document.body, { subtree: true, attributes: true, attributeFilter: ['class'] }); });
    await q.evaluate(s => document.querySelector(s).parentElement.scrollIntoView({ block: 'center', behavior: 'instant' }), '.marco-anda'); await q.waitForTimeout(400);
    ok(await q.evaluate(() => window.ANDOU), 'e então anda até lá'); await q.waitForTimeout(4700);
    ok(await anda.evaluate(x => !x.classList.contains('andando') && !x.getAnimations().length), 'chega e para');
    ok(await q.evaluate(() => document.documentElement.scrollWidth <= innerWidth), `sem rolagem lateral em ${viewport.width}`);
    await q.reload(); await anda.waitFor(); ok(await anda.evaluate(x => !x.getAnimations().length), 'não repete o caminho'); ok(!q.erros.length, `sem erro na página ${q.erros}`);
  }
  const r = await abre({ reducedMotion: 'reduce' }, true); ok(await r.locator('.marco-anda').evaluate(x => !x.getAnimations().length), 'com movimento reduzido, já aparece no lugar certo');
}
// o bicho olha para a opção marcada, trabalha enquanto o código roda, e a conquista nova entra com o gesto do jogo
{
  const gestos = (p, id) => p.evaluate(id => document.getAnimations().filter(a => a.id === id).length, id);
  const marca = p => p.evaluate(() => { const o = document.createElement('button'); o.className = 'opt'; (document.querySelector('.lesson') || document.body).append(o); o.click(); });
  const nova = p => p.evaluate(() => { const el = document.createElement('div'); el.innerHTML = `<div class="fb fbrow"><h3><span class="trofeu-novo">x</span></h3></div>`; el.id = 'nova'; (document.querySelector('.lesson') || document.body).append(el); return el.getAnimations({ subtree: true }).length; });
  const p = await abrir(60000); await p.waitForTimeout(600); p.on('pageerror', e => ok(false, e.message));
  await marca(p); await p.waitForFunction(() => document.getAnimations().some(a => a.id === 'olha'), null, { timeout: 3000 }).catch(() => {}); ok(await gestos(p, 'olha') === 1, 'o bicho olha para a opção marcada');
  ok(await p.waitForFunction(() => !document.getAnimations().some(a => a.id === 'olha'), null, { timeout: 5000 }).then(() => true, () => false), 'e volta ao normal'); // em volta do próprio corpo: o bicho se inclina, mas não sai do lugar
  await marca(p); await p.waitForFunction(() => document.getAnimations().some(a => a.id === 'olha'), null, { timeout: 3000 }).catch(() => {});
  ok(await p.evaluate(() => { const a = document.getAnimations().find(a => a.id === 'olha'); if (!a) return false; const e = a.effect.target, meio = () => { const r = e.getBoundingClientRect(); return r.left + r.width / 2; }; a.pause(); a.currentTime = 0; const m = meio(); a.currentTime = 500; const d = Math.abs(meio() - m) / e.getBoundingClientRect().width; a.cancel(); return d < 0.2; }), 'sem sair do lugar');
  ok(await nova(p) > 0, 'a conquista nova entra com o gesto dela');
  ok(await p.waitForFunction(() => document.getElementById('nova').getAnimations({ subtree: true }).every(a => a.playState === 'finished'), null, { timeout: 9000 }).then(() => true, () => false), 'uma vez só');
  const trabalha = await p.evaluate(async () => { const conta = () => document.getAnimations().filter(a => a.id === 'trabalha').length, quadro = () => new Promise(f => requestAnimationFrame(() => requestAnimationFrame(f))); let fim; const r = trabalhando(new Promise(f => { fim = f; }), '.cenario .sn,.intro .sn'); await quadro(); const durante = conta(); fim(7); return [durante, await r, await quadro().then(conta)]; });
  ok(String(trabalha) === '1,7,0', `trabalha enquanto o código roda e para quando ele responde (${trabalha})`);
  const q = await abrir(60000, { reducedMotion: 'reduce' }); await marca(q); await q.waitForTimeout(60); ok(await gestos(q, 'olha') === 0 && await nova(q) === 0, 'com movimento reduzido, nada se mexe');
}
await b.close();
console.log(`${oks} conferências ok, ${falhas} falharam`);
process.exit(falhas ? 1 : 0);
