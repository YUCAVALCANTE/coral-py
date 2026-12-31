// Coral.py, nível avançado: a trilha do rio. A paisagem com os 15 lugares (js/rio/cena.js), a tela de cada missão e o progresso.
// O progresso mora em S.avancado, à parte das lições: não conta para o certificado, para a ordem nem para os selos do curso.
window.CoralRio = J => {
const C = window.CoralRioCena, E = window.CoralEditor, { app, esc, tr, snake, I, PX } = J;
const L = (pt, en) => J.S().lang === 'en' ? en : pt;
const TX = x => x == null ? '' : typeof x === 'string' ? x : L(x.pt, x.en);
const LIMITE = 30000; // ms de corrida antes de desligar o Python
let IND = null, tela = null, M = null, passo = 0, V = null, larg = 0, carregando = false;

// ---------- progresso ----------
// feitas: { 'a01.1': 1 } escrita pela pessoa; 2, quando ela abriu a solução antes de passar.
const av = () => { const S = J.S(); if (!S.avancado || typeof S.avancado !== 'object') S.avancado = {}; if (!S.avancado.feitas || typeof S.avancado.feitas !== 'object') S.avancado.feitas = {}; return S.avancado; };
const feita = id => av().feitas[id];
const mi = id => IND.missoes.find(m => m.id === id);
const nFeitas = m => m.etapas.filter(feita).length;
const pronta = m => nFeitas(m) === m.etapas.length;
const mundoFeito = n => J.UNITS()[n - 1].ls.every(l => J.S().done[l.id]);
const aberta = m => mundoFeito(m.mundo) || J.ALL().every(l => J.S().done[l.id]);
const estado = m => pronta(m) ? 'pronta' : nFeitas(m) ? 'meio' : aberta(m) ? 'aberta' : 'fechada';
const prontas = () => IND.missoes.filter(pronta).length;
const atual = () => IND.missoes.find(m => estado(m) === 'meio') || IND.missoes.find(m => estado(m) === 'aberta');
const trecho = m => IND.trechos.findIndex(t => t.missoes.includes(m.id));

// ---------- textos ----------
const inl = s => esc(s).replace(/`([^`]+)`/g, (_, c) => `<code${c.length < 25 ? ' class="c1"' : ''}>${c}</code>`).replace(/\*\*([^*]+)\*\*/g, '<b>$1</b>').replace(/(^|[^*])\*([^*\n]+)\*(?!\*)/g, '$1<i>$2</i>');
const rico = x => TX(x).split(/\n{2,}/).map(p => { const ls = p.split('\n'); if (ls.length > 1 && ls.every(l => /^`[^`]+`/.test(l))) return `<p class="linhas">${ls.map(inl).join('<br>')}</p>`; const it = ls.filter(l => /^- /.test(l)); return it.length ? (ls[0].startsWith('- ') ? '' : `<p>${inl(ls.filter(l => !/^- /.test(l)).join(' '))}</p>`) + `<ul>${it.map(l => `<li>${inl(l.slice(2))}</li>`).join('')}</ul>` : `<p>${inl(ls.join(' '))}</p>`; }).join('');
const pre = (c, cls = '', rot = L('Trecho de código', 'Code snippet')) => `<pre class="code ${cls}" tabindex="0" role="region" aria-label="${esc(rot)}"><code>${cls.includes('saida') ? esc(c) : E.colorir(c.replace(/\n$/, ''))}</code></pre>`;
const SELO = () => PX(['RRCKKCRR', 'RRCKKCRR', 'RRCKKCRR', 'R.CKKC.R', '...KK...', '..YYYY..', '.YYWYYY.', '.YYYYYY.', '..YYYY..'], { R: '#e8322b', C: '#fff1c9', K: '#120c1f', Y: '#ffd43b', W: '#fffbe8' }, 'ic selo-rio');
const ONDA = PX(['.cc...cc', 'c..c.c..', '....c...', '.cc...cc', 'c..c.c..', '....c...'], { c: 'currentColor' });
const LIVRO = PX(['ccc.ccc', 'c.ccc.c', 'c..c..c', 'c..c..c', 'c..c..c', 'ccc.ccc'], { c: 'currentColor' }), BANDEIRA = PX(['cccccc.', 'c....cc', 'c....c.', 'cccccc.', 'c......', 'c......', 'c......'], { c: 'currentColor' });
const nomeMundo = n => tr(J.UNITS()[n - 1].t);
const falta = m => L(`Abre com o mundo ${m.mundo}: ${nomeMundo(m.mundo)}`, `Opens with world ${m.mundo}: ${nomeMundo(m.mundo)}`);
const situacao = m => ({ pronta: () => L('Pronta', 'Done'), meio: () => L(`${nFeitas(m)} de ${m.etapas.length} etapas`, `${nFeitas(m)} of ${m.etapas.length} stages`), aberta: () => L(`${m.etapas.length} etapas · ${m.minutos} min`, `${m.etapas.length} stages · ${m.minutos} min`), fechada: () => L(`Mundo ${m.mundo}`, `World ${m.mundo}`) })[estado(m)]();

// ---------- a entrada, no mapa do curso ----------
function entradaMapa() {
  if (!IND) return '';
  const n = prontas(), a = IND.missoes.filter(aberta).length, m = atual() || IND.missoes[0];
  return `<div class="mundo rio-entrada" id="trilha-do-rio" style="--cen:url(${C.cenario(trecho(m), m.lugar, 'aberta')});--chao:#2a1a2e;--chao2:#40323c;--grama:#a89a4a"><div class="cena"><div class="wrap"><div class="unit" style="background:#0f5a70;color:#fff"><small>${L('Nível avançado', 'Advanced level')} · ${n}/${IND.missoes.length}</small><h2>${L('A trilha do rio', 'The river trail')}</h2><p>${L('15 missões de Python de trabalho, da nascente ao mar: texto, erros, testes, arquivos, classes, API, pandas e um projeto inteiro.', '15 missions of working Python, from the spring to the sea: text, errors, tests, files, classes, APIs, pandas and a whole project.')}</p></div></div></div><div class="trilha"><div class="wrap path"><button class="btn" data-rio="trilha">${n || nFeitas(m) ? L('Continuar pela margem', 'Continue along the bank') : L('Descer até o rio', 'Go down to the river')}</button><p class="small rio-regra">${a === IND.missoes.length ? L('Todas as missões estão abertas. Faça na ordem que quiser.', 'All the missions are open. Do them in any order.') : a ? L(`${a} de 15 missões abertas para você. As outras abrem conforme você conclui os mundos.`, `${a} of 15 missions open for you. The others open as you finish the worlds.`) : L('As primeiras 3 missões abrem quando você terminar o mundo 7. Já dá para ir olhar.', 'The first 3 missions open when you finish world 7. You can already go and look.')} ${L('É um extra: não muda o certificado.', 'It is an extra: the certificate does not change.')}</p></div></div></div>`;
}
// O ramal: no fim do mundo que abre missões, um atalho para elas
function ramal(n) {
  const ms = IND ? IND.missoes.filter(m => m.mundo === n) : []; if (!ms.length) return '';
  const ok = ms.every(pronta), ab = aberta(ms[0]), tx = L(`Trilha do rio: ${ms.length} missões`, `River trail: ${ms.length} missions`);
  return { act: `data-rio="trilha" data-alvo="${ms[0].id}"`, cls: `rio${ok ? ' done' : ab ? '' : ' lock'}`, icone: ok ? I.check : ONDA, tx, rot: `${tx}${ok ? ', ' + J.t('stDone') : ab ? '' : ', ' + L(`abre no fim deste mundo`, `opens at the end of this world`)}` };
}
const botaoHero = () => IND ? `<button class="btn mini rio-bt" data-rio="trilha">${ONDA}${L('Trilha do rio', 'River trail')} · ${prontas()}/${IND.missoes.length}</button>` : '';
const contagem = () => IND ? L(` + ${prontas()}/${IND.missoes.length} avançadas`, ` + ${prontas()}/${IND.missoes.length} advanced`) : '';
const selo = () => IND && prontas() === IND.missoes.length ? `<div class="rio-selo">${SELO()}<b>${L('Nível avançado', 'Advanced level')}</b></div>` : '';

// ---------- a trilha ----------
function telaTrilha() {
  const w = document.documentElement.clientWidth; larg = w;
  const estreita = w < 700, px = w >= 1700 ? 5 : w >= 1000 ? 4 : 3, W = Math.ceil(w / px), pl = C.planta(IND.trechos, W, estreita, 6);
  const n = prontas(), cur = atual(), x = v => `${v * px}px`, sob = W * px - w;
  let h = J.topBar() + `<section class="hero rio-hero" aria-labelledby="rioT">${J.scene()}<div class="wrap"><div><button class="lnk" data-rio="mapa">‹ ${L('Voltar ao mapa', 'Back to the map')}</button><h1 id="rioT" tabindex="-1">${L('A trilha do rio', 'The river trail')}</h1><p>${L('Depois do curso, o trabalho de verdade. Quinze lugares na margem, da nascente ao mar, cada um com um problema para resolver em Python.', 'After the course, the real work. Fifteen places on the bank, from the spring to the sea, each with a problem to solve in Python.')}</p><div class="meter" role="img" aria-label="${L(`${n} de 15 missões prontas`, `${n} of 15 missions done`)}"><i style="width:${n / IND.missoes.length * 100}%"></i></div><div class="small">${L(`${n} de ${IND.missoes.length} missões prontas`, `${n} of ${IND.missoes.length} missions done`)}</div>${selo()}</div>${snake()}</div></section>`;
  h += `<main class="rio-cena" style="height:${x(pl.h)};margin-left:${-sob}px;width:${x(W)}" aria-label="${L('Os lugares da trilha', 'The places on the trail')}"><canvas aria-hidden="true" style="width:${x(W)};height:${x(pl.h)}"></canvas>`;
  pl.niveis.forEach((v, i) => { const ant = pl.niveis[i - 1]; if (ant) h += `<i class="queda" aria-hidden="true" style="left:${x(v.rio - Math.floor(pl.larg / 2) + 2)};top:${x(ant.chao + 6)};width:${x(pl.larg - 4)};height:${x(v.chao - ant.chao - 8)};--rx:${px}"></i>`; });
  pl.niveis.forEach(v => {
    const T = IND.trechos[v.k];
    if (v.primeiro) h += `<div class="letreiro" style="top:${x(v.y0 + (v.k ? 11 : 9))}"><div><h2>${esc(TX(T.nome))}</h2><p>${esc(TX(T.assunto))}</p></div></div>`;
    v.lugares.forEach(l => {
      const m = mi(l.id), e = estado(m), eu = cur === m, meia = Math.min(estreita ? 46 : 52, l.x, W - l.x);
      h += `<button class="lugar ${e}" data-rio="${e === 'fechada' ? 'fechada' : 'missao'}" data-m="${m.id}" style="left:${x(l.x - meia)};width:${x(meia * 2)};top:${x(v.chao - 58)};height:${x(58 + C.SOLO - 2)};padding-top:${x(58 + 8)}">${eu ? `<span class="bub" style="top:${x(-2)}">${e === 'meio' ? L('Continue aqui', 'Continue here') : n ? L('A próxima', 'Next one') : L('Comece aqui', 'Start here')}</span>` : ''}<span class="tabua"><b>${esc(TX(m.titulo))}</b><small>${e === 'pronta' ? I.check : e === 'fechada' ? I.lock : ''}${situacao(m)}</small></span><span class="vh">. ${esc(TX(m.resumo))}${e === 'fechada' ? '. ' + falta(m) : ''}</span></button>`;
      const de = l.x < W / 2 ? l.x + 45 : W / 2 + 30, ate = l.x < W / 2 ? W / 2 - 29 : l.x - 46;
      if (eu && v.n && !estreita && v.k < 4 && (ate - de) * px >= 138) h += `<div class="rio-cobra" style="left:${x((de + ate) / 2)};top:${x(v.chao + 1)}">${snake()}</div>`;
    });
  });
  h += `</main><footer class="rio-fim"><div class="wrap"><p>${L('A trilha é um extra. O certificado, os mundos e tudo o que você já fez continuam iguais. Cada missão abre quando você termina o mundo indicado na placa, e quem terminou o curso encontra todas abertas.', 'The trail is an extra. The certificate, the worlds and everything you have done stay the same. Each mission opens when you finish the world shown on its sign, and anyone who finished the course finds them all open.')}</p><p>${L('O Python roda dentro do seu navegador: na primeira vez, são cerca de 10 MB. O código que você escreve fica só neste aparelho.', 'Python runs inside your browser: the first time, it is about 10 MB. The code you write stays on this device only.')}</p><button class="btn alt" data-rio="mapa">${L('Voltar ao mapa', 'Back to the map')}</button></div></footer>`;
  app.innerHTML = h;
  const est = {}, lug = {}; IND.missoes.forEach(m => { est[m.id] = estado(m); lug[m.id] = m.lugar; });
  C.trilha(app.querySelector('canvas'), pl, est, lug, estreita);
  document.documentElement.style.setProperty('--riscos', `url(${riscos = riscos || C.riscos()})`);
}
let riscos = null, tamT;
addEventListener('resize', () => { clearTimeout(tamT); tamT = setTimeout(() => { if (tela === 'trilha' && document.documentElement.clientWidth !== larg) { const y = scrollY / document.documentElement.scrollHeight; telaTrilha(); scrollTo(0, y * document.documentElement.scrollHeight); } }, 150); });

// ---------- o Python ----------
let PW = null, seq = 0, vivo = false; const espera = {};
function trabalhador() { if (!PW) { PW = new Worker('js/rio/oficina.js'); PW.onmessage = e => espera[e.data.id] && espera[e.data.id](e.data); PW.onerror = e => { e.preventDefault(); derruba(); }; } return PW; }
function derruba() { if (PW) { PW.terminate(); PW = null; } vivo = false; Object.values(espera).forEach(f => f({ fase: 'falha', msg: 'desligado' })); }
function corre(pedido, pacotes, aviso) {
  return new Promise(fim => {
    const id = ++seq; let tm = setTimeout(() => acaba({ semPython: true }, true), 180000);
    const acaba = (r, mata) => { if (!espera[id]) return; clearTimeout(tm); delete espera[id]; if (mata) derruba(); corre.parar = null; fim(r); };
    espera[id] = d => {
      if (d.fase === 'rodando') { vivo = true; clearTimeout(tm); tm = setTimeout(() => acaba({ parou: 'tempo' }, true), LIMITE); corre.parar = () => acaba({ parou: 'eu' }, true); aviso && aviso(d.fase); }
      else if (d.fase === 'pacotes') aviso && aviso(d.fase);
      else if (d.fase === 'fim') { vivo = true; acaba({ r: d.r }); }
      else acaba({ semPython: true, msg: d.msg }, true);
    };
    trabalhador().postMessage({ id, pedido, pacotes });
  });
}

// ---------- os erros, explicados ----------
const FALAS = {
  FileNotFoundError: () => L('Esse arquivo não existe na pasta do programa. Confira o nome e a extensão, e se ele já foi criado antes de ser lido.', 'That file is not in the program folder. Check the name and extension, and that it was created before being read.'),
  FileExistsError: () => L('O arquivo já existe, e o modo pedido só aceita criar um novo.', 'The file already exists, and the requested mode only accepts creating a new one.'),
  UnsupportedOperation: () => L('O arquivo foi aberto num modo que não permite isso: `"r"` só lê, `"w"` e `"a"` só escrevem.', 'The file was opened in a mode that does not allow this: `"r"` only reads, `"w"` and `"a"` only write.'),
  JSONDecodeError: () => L('O texto não é um JSON válido. A mensagem diz a linha e a coluna onde a leitura parou.', 'The text is not valid JSON. The message says the line and column where reading stopped.'),
  UnicodeDecodeError: () => L('Os bytes do arquivo não combinam com a codificação usada. Abra com `encoding="utf-8"`.', 'The bytes in the file do not match the encoding used. Open it with `encoding="utf-8"`.'),
  StopIteration: () => L('O gerador acabou, e o `next()` pediu mais um. Use um `for`, ou dê um valor padrão: `next(g, None)`.', 'The generator ran out and `next()` asked for one more. Use a `for`, or give a default: `next(g, None)`.'),
  AssertionError: () => L('Um `assert` não se confirmou: a condição escrita ali deu falso.', 'An `assert` did not hold: the condition written there was false.'),
  EOFError: () => L('O programa chamou `input()` mais vezes do que há respostas na caixa de entrada.', 'The program called `input()` more times than there are answers in the input box.'),
  NotImplementedError: () => L('Esta parte ainda está marcada como não escrita.', 'This part is still marked as not written.'),
  FrozenInstanceError: () => L('O objeto foi criado com `frozen=True` e não muda depois. Crie outro, com `dataclasses.replace`.', 'The object was created with `frozen=True` and does not change afterwards. Create another one with `dataclasses.replace`.'),
  MergeError: () => L('O `merge` encontrou chaves repetidas onde o `validate` prometia uma só.', '`merge` found repeated keys where `validate` promised just one.'),
  Coleta: () => L('O pytest não conseguiu nem carregar os testes. Leia a saída: quase sempre é um erro de escrita, ou um `import` que não achou o nome.', 'pytest could not even load the tests. Read the output: it is almost always a typing error, or an `import` that did not find the name.')
};
const daqui = e => e.tipo === 'KeyboardInterrupt' ? '' : e.tipo;
function explica(e) {
  if (e.tipo === 'LacoSemFim') { const v = Object.entries(e.locais || {}).slice(0, 5); return L('Este laço passou de um milhão de linhas e foi parado. O que precisa mudar a cada volta para ele terminar?', 'This loop went past a million lines and was stopped. What has to change on each turn for it to end?') + (v.length ? L(' Quando parou: ', ' When it stopped: ') + v.map(([k, x]) => `\`${k} = ${x}\``).join(', ') + '.' : ''); }
  if (e.tipo === 'MuitaSaida') return L('O programa escreveu texto demais e foi parado. Há um `print` dentro de um laço que não termina?', 'The program printed too much text and was stopped. Is there a `print` inside a loop that never ends?');
  if (e.tipo === 'ImportError' && /circular import/.test(e.msg)) return L('Dois arquivos precisam um do outro: um começou a ser lido, chamou o segundo, e o segundo pediu um nome que o primeiro ainda não tinha criado.', 'Two files need each other: one started being read, called the second, and the second asked for a name the first had not created yet.');
  if (e.tipo === 'ImportError' && /^cannot import name/.test(e.msg)) return L('O arquivo existe, mas não tem esse nome dentro dele. Confira a escrita e se a função já foi criada lá.', 'The file exists, but that name is not in it. Check the spelling and whether the function was created there.');
  if (e.tipo === 'ModuleNotFoundError') return L('O Python não achou esse módulo: nem um arquivo da missão, nem um pacote disponível aqui. Confira o nome no `import`, sem o `.py`.', 'Python did not find that module: neither a file in this mission nor a package available here. Check the name in the `import`, without the `.py`.');
  if (FALAS[e.tipo]) return FALAS[e.tipo]();
  return J.erroPt(`${e.tipo}: ${e.msg}`) || (e.msg ? L('Este erro foi levantado de propósito por um `raise`, e nada o capturou. A mensagem dele: ', 'This error was raised on purpose by a `raise`, and nothing caught it. Its message: ') + e.msg.split('\n')[0] : L('Este erro foi levantado de propósito por um `raise`, e nada o capturou.', 'This error was raised on purpose by a `raise`, and nothing caught it.'));
}
const erroHtml = e => `<div class="rio-erro"><p><b>${e.linha ? L(`Parou na linha ${e.linha}`, `Stopped at line ${e.linha}`) + (e.arquivo ? ` (${esc(e.arquivo)})` : '') : L('O programa parou', 'The program stopped')}${/^(LacoSemFim|MuitaSaida|Coleta)$/.test(e.tipo) ? '' : ` · ${esc(daqui(e))}`}</b></p><p>${inl(explica(e))}</p>${e.tb ? `<details><summary>${L('Ver o traceback do Python', 'See the Python traceback')}</summary>${pre(e.tb, 'saida cru', 'Traceback')}</details>` : ''}</div>`;

// ---------- a missão ----------
const RAS = id => J.KR + id;
const lerRas = id => { try { return JSON.parse(J.lsGet(RAS(id)) || 'null'); } catch (e) { return null; } };
async function abrirMissao(id, p) {
  const m = mi(id); if (!m || carregando) return;
  if (!aberta(m) && !nFeitas(m)) { J.toast(falta(m)); return; }
  carregando = true;
  try { const r = await fetch(`conteudo/avancado/${id}.json`); if (!r.ok) throw new Error(r.status); M = await r.json(); } catch (e) { J.toast(L('Não deu para abrir a missão. Confira a conexão e tente de novo.', 'Could not open the mission. Check your connection and try again.')); return; } finally { carregando = false; }
  const i = m.etapas.findIndex(e => !feita(e));
  tela = 'missao'; J.ev('licao_inicio', { licao: id });
  ir(p !== undefined ? p : !nFeitas(m) ? 0 : i < 0 ? M.etapas.length + 1 : i + 1);
}
function ir(p) { passo = p; V = null; telaMissao(); scrollTo(0, 0); const h = app.querySelector('.rio-tit'); if (h) h.focus({ preventScroll: true }); }
const total = () => M.etapas.length;
function pedras() { // o caminho de pedras: explicação, etapas e chegada
  const p = (i, dentro, rot, cls) => `<button data-rio="passo" data-p="${i}" class="pedra ${cls}${passo === i ? ' aqui' : ''}" ${passo === i ? 'aria-current="step"' : ''} aria-label="${esc(rot)}">${dentro}</button>`;
  return `<nav class="pedras" aria-label="${L('Etapas da missão', 'Mission stages')}">${p(0, LIVRO, L('A explicação', 'The explanation'), '')}${M.etapas.map((e, i) => p(i + 1, feita(e.id) ? I.check : i + 1, `${L('Etapa', 'Stage')} ${i + 1}: ${TX(e.titulo)}${feita(e.id) ? ', ' + J.t('stDone') : ''}`, feita(e.id) ? 'feita' : '')).join('')}${p(total() + 1, BANDEIRA, L('A chegada', 'The finish'), M.etapas.every(e => feita(e.id)) ? 'feita' : '')}</nav>`;
}
function moldura(corpo, barra, cls = '', cobra = true) {
  const m = mi(M.id), k = trecho(m);
  app.innerHTML = `<div class="lesson rio-m ${cls}" role="main"><h1 class="vh">${J.nome} · ${esc(TX(M.titulo))}</h1><div class="wrap lhead"><button class="xbtn" data-rio="trilha" aria-label="${L('Sair e voltar à trilha', 'Leave and go back to the trail')}">${I.x}</button>${pedras()}</div>${corpo}<div class="cenario" style="--cen:url(${C.cenario(k, M.lugar, estado(m) === 'pronta' ? 'pronta' : 'aberta')});--chao:${k === 4 ? '#1a4a60' : '#1c1622'}" aria-hidden="true">${cobra ? snake() : ''}</div><div class="bar"><div class="wrap">${barra}</div></div></div>`;
  J.ajustarBarra();
}
const kicker = tx => `<span class="kicker">${ONDA}${esc(tx)}</span>`;
function telaMissao() {
  if (!M) return;
  if (passo === 0) return telaGuia();
  if (passo > total()) return telaFim();
  const e = M.etapas[passo - 1];
  if (!V || V.id !== e.id) V = novaEtapa(e);
  return e.tipo === 'escolha' ? telaEscolha(e) : telaCodigo(e);
}
function telaGuia() {
  const m = mi(M.id); let nx = 0;
  const bl = b => b.tipo === 'texto' ? rico(b.texto) : b.tipo === 'nota' ? `<div class="dica">${rico(b.texto)}</div>` : `<figure class="rio-ex">${pre(TX(b.codigo), '', `${L('Exemplo', 'Example')} ${++nx}`)}${b.saida ? pre(TX(b.saida), 'saida', `${L('Saída do exemplo', 'Output of example')} ${nx}`) : ''}${b.legenda ? `<figcaption>${inl(TX(b.legenda))}</figcaption>` : ''}</figure>`;
  moldura(`<div class="rio-mesa leitura"><section class="rio-esq lbody" aria-label="${L('O caso', 'The case')}">${kicker(L(`${m.etapas.length} etapas · cerca de ${m.minutos} min`, `${m.etapas.length} stages · about ${m.minutos} min`))}<h2 class="rio-tit" tabindex="-1">${esc(TX(M.titulo))}</h2><div class="intro">${snake()}<div class="say">${rico(M.caso)}</div></div></section><section class="rio-dir lbody rio-guia" aria-label="${L('A explicação', 'The explanation')}"><h3 class="ch">${L('O que você vai usar', 'What you will use')}</h3>${M.guia.map(bl).join('')}${M.pontes.length ? `<h3 class="ch">${L('Quer mais fundo?', 'Want to go deeper?')}</h3><ul>${M.pontes.map(p => `<li><a href="${esc(p.url)}">${esc(TX(p.texto))}</a></li>`).join('')}</ul>` : ''}</section></div>`,
    `<div class="rio-acoes cod"><button class="btn" data-rio="passo" data-p="1">${nFeitas(m) ? L('Ir para a etapa 1', 'Go to stage 1') : L('Mão na massa', 'Get to work')}</button></div>`, 'rio-larga');
}
function telaFim() {
  const m = mi(M.id), ok = pronta(m), vistas = M.etapas.filter(e => feita(e.id) === 2).length, prox = IND.missoes.find(x => x !== m && /aberta|meio/.test(estado(x))), todas = prontas() === IND.missoes.length;
  if (!ok) { const f = M.etapas.findIndex(e => !feita(e.id)) + 1; moldura(`<div class="wrap lbody">${kicker(TX(M.titulo))}<h2 class="rio-tit" tabindex="-1">${L('Ainda falta um pedaço', 'There is still a stretch to go')}</h2><div class="intro">${snake()}<div class="say"><p>${L(`Você fez ${nFeitas(m)} de ${total()} etapas. A bandeira sobe quando todas passarem.`, `You finished ${nFeitas(m)} of ${total()} stages. The flag goes up when they all pass.`)}</p></div></div></div>`, `<button class="btn" data-rio="passo" data-p="${f}">${L(`Ir para a etapa ${f}`, `Go to stage ${f}`)}</button>`); return; }
  moldura(`<div class="wrap lbody rio-guia">${kicker(TX(M.titulo))}<h2 class="rio-tit" tabindex="-1">${todas ? L('A trilha inteira é sua', 'The whole trail is yours') : L('A bandeira subiu', 'The flag is up')}</h2>${todas ? `<div class="rio-selo grande">${SELO()}<div><b>${L('Selo: nível avançado', 'Badge: advanced level')}</b><p>${L('15 missões, da nascente ao mar.', '15 missions, from the spring to the sea.')}</p></div></div>` : ''}${vistas ? `<p>${L(`Em ${vistas} ${vistas === 1 ? 'etapa' : 'etapas'} você olhou a solução. Volte outro dia e refaça sem olhar.`, `In ${vistas} ${vistas === 1 ? 'stage' : 'stages'} you looked at the solution. Come back another day and redo it without looking.`)}</p>` : ''}<h3 class="ch">${L('Até onde isso vai', 'How far this goes')}</h3>${rico(M.limites)}<h3 class="ch">${L('No trabalho', 'At work')}</h3>${rico(M.trabalho)}${M.fontes.length ? `<h3 class="ch">${L('Para ler na fonte', 'Read the source')}</h3><ul>${M.fontes.map(f => `<li><a href="${esc(f.url)}" target="_blank" rel="noopener">${esc(f.texto)} ↗</a></li>`).join('')}</ul>` : ''}</div>`,
    `<div class="rio-acoes">${prox ? `<button class="btn" data-rio="missao" data-m="${prox.id}">${L('Próxima missão', 'Next mission')}</button>` : ''}<button class="btn${prox ? ' alt' : ''}" data-rio="trilha">${L('Voltar à trilha', 'Back to the trail')}</button></div>`);
}
const embaralha = n => { const a = Array.from({ length: n }, (_, i) => i); for (let i = n - 1; i; i--) { const j = Math.floor(Math.random() * (i + 1)); [a[i], a[j]] = [a[j], a[i]]; } return a; };
function novaEtapa(e) {
  const v = { id: e.id, dicas: 0, sol: false, erros: 0, ok: false, ocupado: false, fase: '', res: null, sel: null, ja: null };
  if (e.tipo === 'escolha') { v.ord = embaralha(e.opcoes.length); v.descartadas = new Set(); return v; }
  v.ras = lerRas(e.id) || {}; v.entrada = e.entrada ? e.entrada.join('\n') : null; v.meu = {};
  Object.entries(e.herda || {}).forEach(([arq, de]) => { const x = feita(de) && lerRas(de + '.ok'); if (x && x[arq]) v.meu[arq] = { de, texto: x[arq], usa: true }; });
  return v;
}
function passou(e) {
  const m = mi(M.id), antes = av().feitas[e.id], tudo = pronta(m), S = J.S(); V.ok = true;
  const vale = V.sol ? 2 : 1; if (!antes || vale < antes) av().feitas[e.id] = vale;
  if (!antes) S.xp += V.sol ? 5 : 10;
  if (!tudo && pronta(m)) { S.xp += 20; J.marcarDia(); J.ev('licao_fim', { licao: M.id, acertou: true }); J.confetti(); J.sfx('win'); } else J.sfx('ok');
  J.save(); const nav = app.querySelector('.pedras'); if (nav) nav.outerHTML = pedras();
}
const avisa = ok => J.ev('resposta', { licao: M.id, exercicio: V.id, acertou: ok, detalhe: `avancado:${V.erros || feita(V.id) ? 0 : 1}` });
const seguinte = () => `<button class="btn ok" data-rio="passo" data-p="${passo + 1}">${passo === total() ? L('Subir a bandeira', 'Raise the flag') : L('Próxima etapa', 'Next stage')}</button>`;

// etapa de decisão
function telaEscolha(e) {
  const fb = V.sel !== null && V.conf ? e.opcoes[V.sel] : null;
  moldura(`<div class="rio-mesa leitura decide"><section class="rio-esq lbody" aria-label="${L('A pergunta', 'The question')}">${kicker(L(`Etapa ${passo} de ${total()} · uma decisão`, `Stage ${passo} of ${total()} · a decision`))}<h2 class="rio-tit" tabindex="-1">${esc(TX(e.titulo))}</h2>${rico(e.pede)}${e.codigo ? pre(TX(e.codigo)) : ''}</section><section class="rio-dir lbody" aria-label="${L('As respostas', 'The answers')}"><div class="opts" role="group" aria-label="${L('Opções', 'Options')}">${V.ord.map((oi, n) => { const fora = V.descartadas.has(oi), cls = V.ok && oi === e.certa ? ' right' : fora ? ' wrong' : oi === V.sel ? ' sel' : ''; return `<button class="opt${cls}" data-rio="opcao" data-op="${oi}" aria-pressed="${oi === V.sel}" ${V.ok || fora ? 'disabled' : ''}><span class="k">${n + 1}</span><span>${inl(TX(e.opcoes[oi].texto))}</span></button>`; }).join('')}</div><div aria-live="polite">${V.ok ? `<div class="rio-ret ok"><p><b>${I.check}${L('É essa', 'That is the one')}</b></p>${rico(e.explica)}</div>` : fb ? `<div class="rio-ret nao"><p><b>${L('Ainda não', 'Not yet')}</b></p>${rico(fb.fb)}</div>` : ''}</div></section></div>`,
    `<div class="rio-acoes cod">${V.ok ? seguinte() : `<button class="btn" data-rio="decidir" ${V.sel === null || V.conf ? 'disabled' : ''}>${J.t('check')}</button>`}</div>`, 'rio-larga', !e.codigo);
}

// etapa de código
let ed = null, aquecendo = false;
const lingua = c => TX(c);
function telaCodigo(e) {
  const nomes = Object.keys(e.base), dados = Object.entries(e.dados || {}), fixos = Object.entries(e.fixos || {});
  const arqs = nomes.map(n => ({ nome: n, texto: V.ras[n] ?? lingua(e.base[n]) })).concat(fixos.map(([n, c]) => ({ nome: n, texto: V.meu[n] && V.meu[n].usa ? V.meu[n].texto : lingua(c), fixo: true })), dados.map(([n, c]) => ({ nome: n, texto: TX(c), fixo: true })));
  const meus = Object.entries(V.meu);
  moldura(`<div class="rio-mesa"><section class="rio-esq lbody" aria-label="${L('O pedido e o código', 'The request and the code')}">${kicker(L(`Etapa ${passo} de ${total()}`, `Stage ${passo} of ${total()}`) + (e.sozinho ? L(' · sem apoio', ' · on your own') : ''))}<h2 class="rio-tit" tabindex="-1">${esc(TX(e.titulo))}</h2><div class="rio-pede">${rico(e.pede)}</div>${meus.length ? `<p class="rio-meu">${meus.map(([n, x]) => `<button class="lnk" data-rio="meu" data-n="${esc(n)}" aria-pressed="${x.usa}"><code>${esc(n)}</code> ${x.usa ? L('é a sua, aprovada antes. Trocar pela do curso', 'is yours, approved earlier. Switch to the course one') : L('é a do curso. Voltar para a sua', 'is the course one. Go back to yours')}</button>`).join('')}</p>` : ''}<div class="ed"></div>${V.entrada !== null ? `<label class="rio-entra"><span>${L('O que será digitado (uma resposta por linha)', 'What will be typed (one answer per line)')}</span><textarea id="rio-entrada" class="editor" rows="${Math.min(5, V.entrada.split('\n').length + 1)}" spellcheck="false">${esc(V.entrada)}</textarea></label>` : ''}<div class="rio-dicas" aria-live="polite"></div></section><section class="rio-dir lbody" aria-label="${L('O que aconteceu', 'What happened')}"><p class="rio-esp" role="status"></p><div class="rio-volta" tabindex="-1"></div><div class="rio-sai"></div><div class="rio-prv"></div></section></div>`, '<div class="rio-acoes cod"></div>', 'rio-cod rio-larga', false);
  ed = E.criar(app.querySelector('.ed'), {
    arqs, T: { arquivos: L('Arquivos', 'Files'), codigo: L('Código', 'Code'), fixo: L('só leitura', 'read only'), mais: L('tem mais', 'more'), atalhos: L('Teclas de atalho', 'Shortcut keys'), recuo: L('recuo', 'indent'), dica: L('Tab recua. Para sair do editor pelo teclado, Esc e depois Tab. Ctrl + Enter roda.', 'Tab indents. To leave the editor with the keyboard, Esc then Tab. Ctrl + Enter runs.') },
    aoMudar: () => { guarda(); if (V.ok) { V.ok = false; pintaBarra(); } }, aoRodar: () => roda(false)
  });
  pintaBarra(); pintaDicas(); pintaVolta(); if (!vivo && !aquecendo) { aquecendo = true; corre(null, [], null).then(() => { aquecendo = false; }); } // adianta o download enquanto a pessoa lê o pedido
}
const guarda = () => { const e = M.etapas[passo - 1], a = ed.arquivos; Object.keys(e.base).forEach(n => { V.ras[n] = a[n]; }); J.lsSet(RAS(e.id), JSON.stringify(V.ras)); };
function pintaBarra() {
  const e = M.etapas[passo - 1], b = app.querySelector('.rio-acoes.cod'); if (!b) return; const n = e.dicas.length;
  b.innerHTML = V.ocupado ? `<button class="btn alt" data-rio="parar" ${V.fase === 'rodando' ? '' : 'disabled'}>${L('Parar', 'Stop')}</button>`
    : `<button class="btn alt" data-rio="dica">${V.dicas < n ? `${J.t('dica')} ${V.dicas + 1}/${n}` : V.sol ? L('Recomeçar', 'Start over') : L('Solução', 'Solution')}</button><button class="btn alt" data-rio="rodar">${J.t('rodar')}</button>${V.ok ? seguinte() : `<button class="btn" data-rio="conferir">${J.t('conferir')}</button>`}`;
  J.ajustarBarra();
}
function pintaDicas() {
  const e = M.etapas[passo - 1], d = app.querySelector('.rio-dicas'); if (!d) return;
  d.innerHTML = e.dicas.slice(0, V.dicas).map((x, i) => `<div class="dica"><b>${J.t('dica')} ${i + 1}</b>${rico(x)}</div>`).join('') + (V.sol ? `<h3 class="ch">${L('Uma solução possível', 'One possible solution')}</h3><p>${L('Leia, feche e escreva a sua. Outros caminhos também passam.', 'Read it, close it and write yours. Other ways pass too.')}</p>${Object.entries(e.solucao).map(([n, c]) => `<p class="rio-arq">${esc(n)}</p>${pre(lingua(c), '', n)}`).join('')}` : '');
}
const campo = (rot, v) => v == null ? '' : `<div class="rio-campo"><span>${rot}</span><pre tabindex="0" role="region" aria-label="${rot}">${esc(v)}</pre></div>`;
const denovo = () => `<button class="btn" data-rio="denovo">${J.t('retry')}</button>`;
function pintaVolta() {
  const e = M.etapas[passo - 1], x = V.res, volta = app.querySelector('.rio-volta'), sai = app.querySelector('.rio-sai'), prv = app.querySelector('.rio-prv'); if (!volta) return;
  const r = x && x.r, provas = r && V.conferiu && !r.erro ? r.provas : [], ruim = provas.find(p => !p.ok);
  let h = '';
  if (x && x.semPython) h = `<div class="rio-ret nao"><p><b>${L('O Python não abriu aqui', 'Python did not open here')}</b></p><p>${L('Pode ser a conexão, ou uma rede que bloqueia o jsDelivr, de onde ele vem. O seu código está guardado: a tentativa não conta como erro.', 'It may be the connection, or a network that blocks jsDelivr, where it comes from. Your code is saved, and this try does not count as a mistake.')}</p>${denovo()}</div>`;
  else if (x && x.parou) h = `<div class="rio-ret nao"><p><b>${x.parou === 'eu' ? L('Você parou o programa', 'You stopped the program') : L(`Parado depois de ${LIMITE / 1000} segundos`, `Stopped after ${LIMITE / 1000} seconds`)}</b></p><p>${L('Procure um laço que não termina, ou uma conta feita muitas vezes sem precisar.', 'Look for a loop that never ends, or a computation repeated many times without need.')}</p></div>`;
  else if (r && r.erro) h = `<div class="rio-ret nao">${erroHtml(r.erro)}</div>`;
  else if (r && V.conferiu && r.ok) h = `<div class="rio-ret ok"><p><b>${I.check}${J.praise()}</b></p>${rico(e.explica)}</div>`;
  else if (ruim) h = `<div class="rio-ret nao"><p><b>${L('Rodou, mas esta prova não passou', 'It ran, but this check did not pass')}: ${esc(TX(e.provas[provas.length - 1].nome))}</b></p><p>${inl(TX(ruim.fb))}</p>${campo(L('Dados do teste', 'Test data'), ruim.dados)}${campo(L('Chamada', 'Call'), ruim.chamada)}${campo(L('Veio', 'Got'), ruim.veio)}${campo(L('Esperado', 'Expected'), ruim.esperado)}${ruim.erro ? erroHtml(ruim.erro) : ''}</div>`;
  volta.innerHTML = h;
  const vazia = !x ? L('Rode o programa e a saída aparece aqui.', 'Run the program and its output shows up here.') : r && !r.erro ? L('O programa rodou e não escreveu nada na tela.', 'The program ran and printed nothing.') : '';
  sai.innerHTML = r && r.erro && !r.saida.trim() || x && !r ? '' : `<h3 class="ch">${J.t('saidaT')}</h3>${r && r.saida.trim() ? pre(r.saida.replace(/\s+$/, ''), 'saida', J.t('saidaT')) : `<p class="rio-vazia">${vazia}</p>`}${r && r.criados && Object.keys(r.criados).length ? Object.entries(r.criados).map(([n, c]) => `<p class="rio-arq">${L('Arquivo criado', 'File created')}: ${esc(n)}</p>${pre(c, 'saida', n)}`).join('') : ''}`;
  prv.innerHTML = `<h3 class="ch">${L('O que as provas conferem', 'What the checks look at')}</h3><ul class="provas">${e.provas.map((p, i) => { const q = provas[i], c = q ? (q.ok ? 'sim' : 'nao') : ''; return `<li class="${c}"><i aria-hidden="true">${c === 'sim' ? I.check : c === 'nao' ? I.x : ''}</i>${esc(TX(p.nome))}${c ? `<span class="vh">: ${c === 'sim' ? L('passou', 'passed') : L('não passou', 'did not pass')}</span>` : ''}</li>`; }).join('')}</ul>`;
  const er = r && (r.erro || (ruim && ruim.erro)); if (er && er.linha && er.arquivo in e.base) ed.marcar(er.arquivo, er.linha);
}
async function roda(conferir) {
  const e = M.etapas[passo - 1], v = V; if (v.ocupado) return;
  v.ocupado = true; v.conferiu = conferir; v.fase = ''; v.res = null; pintaBarra(); ed.marcar(null);
  const esp = () => app.querySelector('.rio-esp'), diz = s => { if (V === v && esp()) esp().textContent = s; };
  app.querySelector('.rio-volta').innerHTML = ''; diz(vivo ? J.t('rodando') : J.t('carregandoPy'));
  const dados = {}; Object.entries(e.dados || {}).forEach(([n, c]) => { dados[n] = TX(c); });
  const arquivos = Object.fromEntries(Object.entries(ed.arquivos).filter(([n]) => !(n in dados)));
  const pedido = { arquivos, principal: e.principal || 'programa.py', dados, entrada: v.entrada === null ? [] : v.entrada.replace(/\n+$/, '').split('\n'), preparo: e.preparo || '', provas: e.provas.map(p => p.codigo), conferir, semente: 1 + Math.floor(Math.random() * 1e9), pytest: !!e.pytest };
  const lento = setTimeout(() => { const vt = app.querySelector('.rio-volta'); if (V === v && v.ocupado && vt) vt.innerHTML = `<div class="rio-ret nao" role="status"><p>${J.t('pyLento')}</p>${denovo()}</div>`; }, 20000);
  const x = await corre(pedido, e.pacotes || [], f => { v.fase = f; if (f === 'rodando') { clearTimeout(lento); const vt = app.querySelector('.rio-volta'); if (V === v && vt) vt.innerHTML = ''; } diz(f === 'pacotes' ? L(`Carregando ${(e.pacotes || []).join(', ')}…`, `Loading ${(e.pacotes || []).join(', ')}…`) : J.t('rodando')); if (V === v) pintaBarra(); });
  clearTimeout(lento); v.ocupado = false; v.fase = ''; v.res = x; if (V !== v || tela !== 'missao') return;
  if (v.renovar) { v.renovar = false; if (x.semPython) { roda(conferir); return; } }
  diz(''); const ok = !!(conferir && x.r && x.r.ok);
  if (ok) { J.lsSet(RAS(e.id + '.ok'), JSON.stringify(Object.fromEntries(Object.keys(e.base).map(n => [n, arquivos[n]])))); avisa(true); passou(e); }
  else if (conferir && !x.semPython) { avisa(false); v.erros++; J.sfx('bad'); }
  pintaVolta(); pintaBarra();
  const alvo = app.querySelector('.rio-dir'), vt = app.querySelector('.rio-volta');
  if (getComputedStyle(app.querySelector('.rio-mesa')).display !== 'grid') alvo.scrollIntoView({ block: 'start', behavior: matchMedia('(prefers-reduced-motion: reduce)').matches ? 'auto' : 'smooth' });
  if (conferir) vt.focus({ preventScroll: true }); else { const b = app.querySelector('[data-rio=rodar]'); if (b && document.activeElement === document.body) b.focus({ preventScroll: true }); }
}

// ---------- cliques ----------
document.addEventListener('click', ev => {
  const b = ev.target.closest('[data-rio]'); if (!b || b.disabled) return; const a = b.dataset.rio;
  if (a !== 'conferir') J.sfx(a === 'missao' ? 'go' : 'tap');
  if (a === 'trilha') { const alvo = b.dataset.alvo || (M && M.id); abrir(alvo); }
  else if (a === 'mapa') { tela = null; M = null; J.render(); const x = document.getElementById('trilha-do-rio'); if (x) x.scrollIntoView({ block: 'start' }); const f = app.querySelector('.rio-entrada [data-rio]'); if (f) f.focus({ preventScroll: true }); }
  else if (a === 'missao') abrirMissao(b.dataset.m);
  else if (a === 'fechada') J.toast(falta(mi(b.dataset.m)));
  else if (a === 'passo') ir(+b.dataset.p);
  else if (a === 'opcao') { V.sel = +b.dataset.op; V.conf = false; telaMissao(); const f = app.querySelector(`[data-op="${V.sel}"]`); if (f) f.focus({ preventScroll: true }); }
  else if (a === 'decidir') { const e = M.etapas[passo - 1], ok = V.sel === e.certa; V.conf = true; avisa(ok); if (ok) passou(e); else { V.erros++; V.descartadas.add(V.sel); J.sfx('bad'); } telaMissao(); const r = app.querySelector('.rio-ret'); if (r) r.scrollIntoView({ block: 'nearest' }); const f = app.querySelector(ok ? '[data-rio=passo].btn' : '.opt:not([disabled])'); if (f) f.focus({ preventScroll: true }); }
  else if (a === 'rodar') roda(false);
  else if (a === 'conferir') roda(true);
  else if (a === 'denovo') { if (V.ocupado) { V.renovar = true; derruba(); } else roda(V.conferiu); }
  else if (a === 'parar') { if (corre.parar) corre.parar(); }
  else if (a === 'meu') { const x = V.meu[b.dataset.n]; x.usa = !x.usa; telaMissao(); app.querySelector('[data-rio=meu]').focus({ preventScroll: true }); }
  else if (a === 'dica') {
    const e = M.etapas[passo - 1];
    if (V.dicas < e.dicas.length) V.dicas++; else if (!V.sol) V.sol = true;
    else { V.ras = {}; J.lsSet(RAS(e.id), ''); V.sol = false; V.res = null; V.dicas = 0; telaMissao(); return; }
    pintaDicas(); pintaBarra(); const u = app.querySelector('.rio-dicas').lastElementChild; if (u) (V.sol ? app.querySelector('.rio-dicas .ch') : u).scrollIntoView({ block: 'nearest' }); app.querySelector('[data-rio=dica]').focus({ preventScroll: true });
  }
});
document.addEventListener('input', ev => { if (ev.target.id === 'rio-entrada' && V) V.entrada = ev.target.value; });
document.addEventListener('keydown', ev => {
  if (tela !== 'missao' || !M || ev.target.closest('textarea,input')) return;
  const e = M.etapas[passo - 1]; if (e && e.tipo === 'escolha' && V && !V.ok && /^[1-4]$/.test(ev.key)) { const b = app.querySelectorAll('.opt')[+ev.key - 1]; if (b && !b.disabled) b.click(); }
});
function abrir(alvo) {
  if (J.porta({ rio: alvo || '' })) return;
  if (!IND) { J.toast(L('A trilha do rio não carregou. Confira a conexão e recarregue a página.', 'The river trail did not load. Check your connection and reload the page.')); return; }
  tela = 'trilha'; M = null; V = null; J.render(); scrollTo(0, 0);
  const b = alvo && app.querySelector(`[data-m="${alvo}"]`); if (b) { b.scrollIntoView({ block: 'center' }); b.focus({ preventScroll: true }); } else { const h = document.getElementById('rioT'); if (h) h.focus({ preventScroll: true }); }
}
return {
  carregar: async () => { try { const r = await fetch('conteudo/avancado/indice.json'); if (r.ok) IND = await r.json(); } catch (e) { IND = null; } },
  juntar(a, b) { // une o que foi feito em cada aparelho; escrever sem ver a solução (1) vale mais que ter olhado (2)
    const x = (a && a.feitas) || {}, y = (b && b.feitas) || {}, f = {};
    [...new Set([...Object.keys(y), ...Object.keys(x)])].forEach(k => { f[k] = Math.min(x[k] || 9, y[k] || 9); });
    return { feitas: f };
  },
  desenhar: () => tela === 'trilha' ? telaTrilha() : telaMissao(),
  get aberto() { return !!tela && !!IND; }, fechar() { tela = null; M = null; }, abrir, abrirMissao, entradaMapa, ramal, botaoHero, contagem, selo
};
};
