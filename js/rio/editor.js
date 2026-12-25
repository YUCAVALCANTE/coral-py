// Coral.py, trilha do rio: o editor das missões. Um <textarea> comum por cima (teclado, celular e leitor de tela funcionam
// como em qualquer campo) e as cores e os números de linha por baixo. Vários arquivos viram abas.
window.CoralEditor = (() => {
const PAL = new Set('and as assert async await break case class continue def del elif else except finally for from global if import in is lambda match nonlocal not or pass raise return try while with yield True False None self cls'.split(' '));
const FUN = new Set('print input len range list dict set tuple int float str bool sum max min round abs sorted enumerate zip map filter any all open isinstance type repr next iter super property'.split(' '));
const RE = /(#.*)|([rbf]{0,2}"""[\s\S]*?(?:"""|$)|[rbf]{0,2}'''[\s\S]*?(?:'''|$)|[rbf]{0,2}"(?:[^"\\\n]|\\.)*"?|[rbf]{0,2}'(?:[^'\\\n]|\\.)*'?)|(\b\d[\d_]*(?:\.\d+)?\b)|(@[\w.]+)|([A-Za-zÀ-ÿ_]\w*)/gi;
const esc = s => String(s).replace(/[&<>"]/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]));
function colorir(src) {
  let out = '', i = 0;
  for (const m of src.matchAll(RE)) {
    const c = m[1] ? 'cm' : m[2] ? 'st' : m[3] ? 'nu' : m[4] ? 'bi' : PAL.has(m[5]) ? 'kw' : FUN.has(m[5]) ? 'bi' : '';
    out += esc(src.slice(i, m.index)) + (c ? `<span class="${c}">${esc(m[0])}</span>` : esc(m[0])); i = m.index + m[0].length;
  }
  return out + esc(src.slice(i));
}
const TECLAS = [['()', '( )'], ['[]', '[ ]'], ['{}', '{ }'], ['""', '" "'], [':', ':'], ['_', '_'], ['=', '=']];

// arqs: [{nome, texto, fixo}]. T: textos já no idioma. aoMudar(nome, texto); aoRodar(): Ctrl+Enter.
function criar(raiz, { arqs, T, aoMudar, aoRodar }) {
  let atual = Math.max(0, arqs.findIndex(a => !a.fixo)), marca = null, escapou = false;
  raiz.innerHTML = `<div class="ed-abas" role="tablist" aria-label="${T.arquivos}"></div><div class="ed-folha" id="ed-folha"><div class="ed-num" aria-hidden="true"></div><div class="ed-pilha"><pre class="ed-cor" aria-hidden="true"></pre><textarea class="ed-area" id="ed-area" wrap="off" spellcheck="false" autocapitalize="off" autocomplete="off" autocorrect="off" aria-describedby="ed-dica"></textarea></div></div><div class="ed-mais" hidden aria-hidden="true"><span>${T.mais} ▸</span></div><div class="ed-teclas" role="group" aria-label="${T.atalhos}"><button type="button" data-t="recuo">${T.recuo} →</button><button type="button" data-t="volta">← ${T.recuo}</button>${TECLAS.map(([v, r]) => `<button type="button" data-t="${esc(v)}">${esc(r)}</button>`).join('')}</div><p class="ed-dica" id="ed-dica">${T.dica}</p>`;
  const q = s => raiz.querySelector(s), abas = q('.ed-abas'), folha = q('.ed-folha'), num = q('.ed-num'), cor = q('.ed-cor'), area = q('.ed-area'), mais = q('.ed-mais'), teclas = q('.ed-teclas');
  const sobra = () => { mais.hidden = area.scrollLeft + area.clientWidth >= area.scrollWidth - 4; };
  const rola = () => { cor.scrollLeft = area.scrollLeft; cor.scrollTop = num.scrollTop = area.scrollTop; sobra(); };
  const pintar = () => {
    const a = arqs[atual], n = area.value.split('\n').length;
    cor.innerHTML = /\.py$/.test(a.nome) ? colorir(area.value) + '\n' : esc(area.value) + '\n';
    num.innerHTML = Array.from({ length: n }, (_, i) => marca && marca.nome === a.nome && marca.linha === i + 1 ? `<b>${i + 1}</b>` : i + 1).join('\n');
    area.rows = Math.min(Math.max(7, n + 1), 34); rola();
  };
  const mudou = () => { arqs[atual].texto = area.value; if (marca) marca = null; pintar(); aoMudar(arqs[atual].nome, area.value); };
  const abrir = (i, foco) => {
    atual = i; const a = arqs[i];
    abas.innerHTML = arqs.map((x, k) => `<button type="button" role="tab" id="aba-${k}" aria-controls="ed-folha" aria-selected="${k === i}" tabindex="${k === i ? 0 : -1}" data-k="${k}">${esc(x.nome)}${x.fixo ? `<span class="fixo">${T.fixo}</span>` : ''}</button>`).join('');
    folha.setAttribute('role', 'tabpanel'); folha.setAttribute('aria-labelledby', 'aba-' + i);
    area.value = a.texto; area.readOnly = !!a.fixo; area.setAttribute('aria-label', `${T.codigo}: ${a.nome}`); area.scrollLeft = area.scrollTop = 0;
    raiz.classList.toggle('so-ler', !!a.fixo); teclas.querySelectorAll('button').forEach(b => { b.disabled = !!a.fixo; }); pintar();
    if (foco) q('#aba-' + i).focus();
  };
  const poe = (txt, volta = 0) => { area.setRangeText(txt, area.selectionStart, area.selectionEnd, 'end'); if (volta) area.selectionStart = area.selectionEnd = area.selectionEnd - volta; mudou(); };
  // recua ou desrecua as linhas selecionadas (ou a linha do cursor)
  const recuar = d => {
    const v = area.value, a = area.selectionStart, b = area.selectionEnd;
    if (d > 0 && a === b) { poe('    '); return; }
    const ini = v.lastIndexOf('\n', a - 1) + 1, fimL = v.indexOf('\n', Math.max(a, b - (b > a ? 1 : 0))), fim = fimL < 0 ? v.length : fimL;
    const novo = v.slice(ini, fim).split('\n').map(l => d > 0 ? (l ? '    ' + l : l) : l.replace(/^ {1,4}/, '')).join('\n');
    const dif = novo.length - (fim - ini); area.setRangeText(novo, ini, fim, 'preserve');
    if (a === b) area.selectionStart = area.selectionEnd = Math.max(ini, a + dif); else { area.selectionStart = ini; area.selectionEnd = ini + novo.length; }
    mudou();
  };
  abas.addEventListener('click', e => { const b = e.target.closest('[data-k]'); if (b) abrir(+b.dataset.k); });
  abas.addEventListener('keydown', e => { const d = { ArrowRight: 1, ArrowLeft: -1 }[e.key]; if (d) { e.preventDefault(); abrir((atual + d + arqs.length) % arqs.length, true); } });
  teclas.addEventListener('pointerdown', e => e.preventDefault()); // o teclado do celular não fecha
  teclas.addEventListener('click', e => {
    const b = e.target.closest('[data-t]'); if (!b || area.readOnly) return; const t = b.dataset.t; area.focus({ preventScroll: true });
    if (t === 'recuo') recuar(1); else if (t === 'volta') recuar(-1); else poe(t, t.length === 2 ? 1 : 0);
  });
  area.addEventListener('input', mudou); area.addEventListener('scroll', rola); area.addEventListener('blur', () => { escapou = false; });
  area.addEventListener('keydown', e => {
    if ((e.ctrlKey || e.metaKey) && e.key === 'Enter') { e.preventDefault(); aoRodar(); return; }
    if (e.key === 'Escape') { escapou = true; e.stopPropagation(); return; }
    if (e.key === 'Tab') { if (escapou || area.readOnly) return; e.preventDefault(); recuar(e.shiftKey ? -1 : 1); return; }
    if (e.key !== 'Shift') escapou = false;
    if (area.readOnly) return;
    const i = area.selectionStart, antes = area.value.slice(area.value.lastIndexOf('\n', i - 1) + 1, i);
    if (e.key === 'Enter' && !e.shiftKey) { const r = antes.match(/^ */)[0] + (/:\s*(#.*)?$/.test(antes) ? '    ' : ''); if (r) { e.preventDefault(); poe('\n' + r); } }
    else if (e.key === 'Backspace' && i === area.selectionEnd && antes && /^ +$/.test(antes) && antes.length % 4 === 0) { e.preventDefault(); area.setRangeText('', i - 4, i, 'end'); mudou(); }
  });
  const ro = new ResizeObserver(sobra); ro.observe(area);
  abrir(atual);
  return {
    area, get arquivos() { return Object.fromEntries(arqs.map(a => [a.nome, a.texto])); },
    trocar(nome, texto) { const i = arqs.findIndex(a => a.nome === nome); if (i < 0) return; arqs[i].texto = texto; if (i === atual) { area.value = texto; pintar(); } },
    marcar(nome, linha) { const i = arqs.findIndex(a => a.nome === nome); marca = linha && i >= 0 ? { nome, linha } : null; if (marca && i !== atual) abrir(i); else pintar(); }
  };
}
return { criar, colorir };
})();
