// A biblioteca de login (supabase-js) vem do próprio site. Se faltar, for trocada ou for barrada pela CSP, ninguém entra na conta e este
// teste falha. Só as respostas do Supabase são simuladas; qualquer outro endereço externo é barrado, como numa rede restrita.
// Uso: node testes/biblioteca.mjs http://localhost:8000/   (servidor na raiz do repositório)
import { createRequire } from 'module';
import { createHash } from 'crypto';
import { readFileSync } from 'fs';

const { chromium } = createRequire(import.meta.url)('playwright');
const BASE = (process.argv[2] || 'http://localhost:8000/').replace(/\/?$/, '/');
// Pacote @supabase/supabase-js 2.119.2 do npm, arquivo dist/umd/supabase.js. Ao atualizar a biblioteca, troque o valor.
const SHA256 = '8816af04d9915dbba1882d6f84f0b402dc40268063a63d9c66d24f52f371c263';
let falhas = 0;
const ok = (cond, msg) => { console.log(cond ? 'ok    ' : 'FALHOU', msg); if (!cond) falhas++; };
ok(createHash('sha256').update(readFileSync(new URL('../js/vendor/supabase.js', import.meta.url))).digest('hex') === SHA256, 'js/vendor/supabase.js é a cópia oficial');

const b = await chromium.launch();
for (const [provedor, nome] of [['google', 'Google'], ['github', 'GitHub'], ['azure', 'Microsoft']]) {
  const ctx = await b.newContext({ locale: 'pt-BR', serviceWorkers: 'block' });
  await ctx.route(u => !u.href.startsWith(BASE), r => {
    const u = r.request().url();
    if (u.includes('/auth/v1/settings')) return r.fulfill({ headers: { 'access-control-allow-origin': '*', 'access-control-allow-headers': '*' }, json: { external: { google: true, github: true, azure: true } } });
    if (u.includes('/auth/v1/authorize')) return r.fulfill({ contentType: 'text/html', body: 'login simulado' });
    return r.abort();
  });
  await ctx.addInitScript(() => { window.PORTA_FECHADA = true; });
  const p = await ctx.newPage(); p.setDefaultTimeout(15000);
  await p.goto(BASE);
  await p.locator('[data-act=nivel]').first().click();
  const janela = p.locator('.modal').filter({ hasText: 'Entre para continuar' }); await janela.waitFor();
  const botao = janela.getByRole('button', { name: nome }); await botao.waitFor().catch(() => {});
  ok(await botao.count() === 1, `o botão ${nome} aparece`);
  if (await botao.count()) {
    const pedido = p.waitForRequest(/\/auth\/v1\/authorize/).catch(() => null); await botao.click(); const u = new URL((await pedido)?.url() || 'http://x/');
    ok(u.searchParams.get('provider') === provedor && u.searchParams.get('redirect_to') === BASE, `${nome} leva ao login e volta para o jogo`);
  }
  await ctx.close();
}
await b.close();
console.log(falhas ? `${falhas} falhas` : 'Biblioteca de login: tudo certo.');
process.exit(falhas ? 1 : 0);
