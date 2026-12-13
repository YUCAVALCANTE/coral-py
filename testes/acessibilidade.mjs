// Auditoria automática de acessibilidade do Coral.py com axe-core (regras WCAG 2.0, 2.1 e 2.2 A/AA e boas práticas).
// Abre as telas do jogo no Chromium, no computador, num celular emulado e numa tela de 320 px, e confere também
// rolagem horizontal (reflow) e alvos de toque menores que 24 px (links no meio do texto são exceção da WCAG 2.5.8).
// Não substitui teste com leitor de tela nem com pessoas. Detalhes em ACESSIBILIDADE.md.
//
// Uso, com o jogo servido localmente (python -m http.server 8000):
//   npm i --no-save playwright axe-core
//   node testes/acessibilidade.mjs [http://localhost:8000/]
import { createRequire } from 'node:module';
import { readFileSync } from 'node:fs';
const require = createRequire(import.meta.url);
const { chromium, devices } = require('playwright');
const AXE = readFileSync(require.resolve('axe-core/axe.min.js'), 'utf8');
const BASE = process.argv[2] || 'http://localhost:8000/';
const TAGS = ['wcag2a', 'wcag2aa', 'wcag21a', 'wcag21aa', 'wcag22aa', 'best-practice'];

let problemas = 0;
async function auditar(p, nome) {
  await p.waitForTimeout(300);
  await p.addScriptTag({ content: AXE });
  const v = await p.evaluate(async tags => (await axe.run(document, { runOnly: { type: 'tag', values: tags } })).violations.map(x => `${x.impact} ${x.id}: ${x.nodes.slice(0, 3).map(n => n.target.join(' ')).join(', ')}`), TAGS);
  const sobra = await p.evaluate(() => document.documentElement.scrollWidth - document.documentElement.clientWidth);
  const pequenos = await p.evaluate(() => [...document.querySelectorAll('button,a,summary,input,select,[role=button],[role=tab]')].filter(e => { const r = e.getBoundingClientRect(); const s = getComputedStyle(e); return r.width > 0 && s.visibility !== 'hidden' && (r.width < 24 || r.height < 24) && !e.closest('p, li, td, dd, figcaption'); }).map(e => (e.textContent || e.getAttribute('aria-label') || e.tagName).trim().slice(0, 30)));
  const erros = [...v, ...(sobra > 0 ? [`rolagem horizontal de ${sobra}px`] : []), ...pequenos.map(x => `alvo menor que 24px: ${x}`)];
  problemas += erros.length;
  console.log(`${erros.length ? '✗' : '✓'} ${nome}`); erros.forEach(e => console.log('    ' + e));
}
// O jogo sem rede de terceiros: CDNs (Supabase, fontes) ficam de fora, como quem joga sem conta.
async function novaPagina(b, opts) {
  const ctx = await b.newContext({ ...opts, bypassCSP: true });
  await ctx.route(u => !u.href.startsWith(BASE), r => r.abort());
  const p = await ctx.newPage();
  p.on('pageerror', e => { problemas++; console.log('    erro de JavaScript: ' + e.message); });
  return p;
}
const MODOS = [['computador', { viewport: { width: 1280, height: 900 } }], ['celular', devices['iPhone 13']], ['320 px', { viewport: { width: 320, height: 640 }, isMobile: true, hasTouch: true }]];

// Passa pela lição até o fim: escolhe a primeira opção ou o primeiro bloco quando o botão principal está desligado.
let viuAjuda = false;
async function avancar(p, vezes) {
  for (let i = 0; i < vezes; i++) {
    const pop = await p.$('[data-act=ajuda-nao]');
    if (pop) { if (!viuAjuda) { viuAjuda = true; await auditar(p, 'lição: a Coral oferece ajuda'); } await pop.click(); await p.waitForTimeout(150); continue; }
    const fim = await p.$('[data-act=home], [data-act=retry], [data-act=recarregar]');
    if (fim && !(await p.$('[data-act=main]'))) break;
    const go = await p.$('[data-act=main]:not([disabled])');
    if (go) { await go.click(); await p.waitForTimeout(150); continue; }
    const op = await p.$('[data-act=opt]:not([disabled]), [data-act=bank]:not([disabled])');
    if (op) { await op.click(); await p.waitForTimeout(100); continue; }
    const campo = await p.$('.lbody input[type=text]');
    if (campo) { await campo.fill('x'); continue; }
    break;
  }
}

const b = await chromium.launch();
for (const [modo, opts] of MODOS) {
  console.log(`\n== ${modo}`); viuAjuda = false;
  const p = await novaPagina(b, opts);
  await p.goto(BASE); await p.waitForSelector('[data-act=visitante], [data-act=open]');
  // A boas-vindas com login só aparece quando o Supabase carrega; sem ele, o jogo abre direto no mapa.
  if (await p.$('[data-act=visitante]')) { await auditar(p, 'boas-vindas'); await p.click('[data-act=visitante]'); }
  await p.waitForSelector('[data-act=open]'); await auditar(p, 'mapa');
  await p.click('[data-act=lembrete]'); await p.waitForSelector('#lemHora'); await auditar(p, 'lembrete diário');
  await p.click('[data-act=lembrete-fechar]');
  await p.click('[data-act=open]'); await p.waitForSelector('[data-act=quit]'); await auditar(p, 'lição: nova ideia');
  await avancar(p, 3); await auditar(p, 'lição: exercício');
  await avancar(p, 60); await auditar(p, 'lição: fim');
  await p.goto(BASE); await p.waitForSelector('[data-act=nivel]'); await p.click('[data-act=nivel]'); await p.waitForTimeout(500); await auditar(p, 'teste "Já sei um pouco"');
  await p.click('[data-act=lang][data-v=en]').catch(() => {});
  await p.goto(BASE); await p.waitForSelector('[data-act=open]'); await auditar(p, 'mapa em inglês');
  for (const pg of ['privacidade.html', 'termos.html', 'creditos.html', 'numeros.html', 'ementa/', 'mundos/variaveis/']) {
    await p.goto(BASE + pg); await p.waitForTimeout(500); await auditar(p, pg);
  }
}
await b.close();
console.log(problemas ? `\n${problemas} problema(s) de acessibilidade.` : '\nNenhum problema encontrado.');
process.exit(problemas ? 1 : 0);
