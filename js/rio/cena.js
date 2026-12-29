// Coral.py, nível avançado: a trilha do rio. Uma paisagem só, desenhada por código no mesmo pixel do jogo:
// o rio nasce no campo de altitude, atravessa a mata de neblina e as cachoeiras, passa pela baixada e chega ao mar,
// enquanto a noite vira manhã. Cada missão é um lugar na margem, e cada lugar mostra o assunto dela.
window.CoralRioCena = (() => {
const P = window.CoralCenarios.pincel, G = window.CoralCenarios.CHAO; // G: a linha do chão nos desenhos dos lugares
const { R, caixa, disco, tri, des, texto, letra, mix, cla, esc, sam, jucara, moita } = P;
const CREME = '#fff1c9', AMA = '#ffd43b', LUZ = '#ffe27a', PRETO = '#0d0819', VERM = '#e8322b', AZUL = '#4aa3ff', VERDE = '#5ee06a', MAD = '#7a4e33', MADE = '#4a2f22', MADC = '#a8703f';
const AGUA = ['#2f86b8', '#4aa8d8', '#9adcf4', '#e6f7ff'];
const ALTO = 66, SOLO = 32, FAIXA = 24; // altura do ar, da terra à vista e do letreiro de um trecho novo
const linha = (x1, y1, x2, y2, c, w = 1) => { const n = Math.max(Math.abs(x2 - x1), Math.abs(y2 - y1), 1); for (let i = 0; i <= n; i++) R(x1 + (x2 - x1) * i / n, y1 + (y2 - y1) * i / n, w, w, c); };
const aro = (cx, cy, r, c) => { for (let a = 0; a < 64; a++) R(cx + Math.cos(a / 32 * Math.PI) * r, cy + Math.sin(a / 32 * Math.PI) * r, 1, 1, c); };

// ---------- plantas e bichos da mata atlântica
const araucaria = (x, h, c) => { for (let y = 0; y < h; y++) R(x, G - y, 2, 1, y % 4 ? '#6a4a3a' : '#4a3428'); const a = G - h; [[13, 0], [9, -4], [5, -7]].forEach(([l, d]) => { for (let k = -l; k <= l; k++) { const y = a + d - Math.round(Math.abs(k) ** 1.6 / l * .55) + 2; R(x + k, y, 1, 2, k % 3 ? c : esc(c, .25)); if (k % 3 === 0) R(x + k, y - 1, 1, 1, cla(c, .2)); } }); };
const tronco = (x, y0, w, c) => { R(x, y0, w, G - y0, c); R(x, y0, 1, G - y0, cla(c, .14)); R(x + w - 1, y0, 1, G - y0, esc(c, .3)); R(x - 1, G - 4, w + 2, 4, c); R(x - 2, G - 2, w + 4, 2, c); };
const bromelia = (x, y) => { [[-1, 6], [1, 6], [-1, 3], [1, 3]].forEach(([d, k], m) => { for (let t = 0; t <= k; t++) R(x + d * t, y - 1 - Math.sin(t / k * 2.2) * 3 - t * .3, 1, 2, m < 2 ? '#2a7a4c' : '#58b868'); }); R(x, y - 7, 1, 6, '#ff4d6d'); R(x - 1, y - 6, 3, 1, '#ff7a5a'); };
const bananeira = (x, h) => { R(x, G - h, 3, h, '#8a9a4a'); R(x, G - h, 1, h, '#a8b868'); [[-1, .2], [1, .2], [-1, -.6], [1, -.6], [-.4, -1], [.5, -1]].forEach(([d, q], i) => { for (let k = 0; k <= 9; k++) R(x + 1 + d * k, G - h - Math.sin(k / 9 * 2) * 5 + (q + 1) * k * .35, 2, 3 - (k > 7), i % 2 ? '#4aa04a' : '#2f8a4c'); }); };
// mangue: a árvore da foz, que vive com as raízes dentro da água
const mangue = (x, h, r) => { R(x, G - 6 - h, 2, h, '#6a4a34'); [[-6, 0], [-3, 1], [4, 1], [7, 0]].forEach(([d, c]) => linha(x + (d > 0 ? 1 : 0), G - 9 + c, x + d, G + 1, c ? '#7a5a40' : '#6a4a34')); disco(x + 1, G - 8 - h, Math.round(r), '#2f7a4a'); disco(x + 5, G - 6 - h, Math.round(r * .6), '#266a40'); disco(x - 1, G - 10 - h, Math.round(r * .5), '#5ab868'); };
const BICHO = {
  sapo: [['.oo..', 'oKoo.', 'ooooo', 'o.o.o'], { o: '#ffb02e', K: PRETO }],
  saira: [['..gg...', '.gKgb..', 'ogggbbt', '.ggbb..', '..k.k..'], { g: '#3fd0b0', K: PRETO, b: '#3776ff', t: '#2a4ac0', o: PRETO, k: '#ffb02e' }],
  tucano: [['...kkk....', 'ooookKk...', 'ooookkkk..', '..rrkkkkk.', '...rrkkkk.', '....kkkk..', '.....k.kk.'], { k: '#1a1424', o: '#5ee06a', K: '#ffffff', r: '#ffb02e' }],
  garca: [['.ww......', 'yKw......', '..w......', '..w......', '..wwwww..', '...wwwwww', '....www..', '....k.k..', '....k.k..', '....k.k..'], { w: '#ffffff', y: AMA, K: PRETO, k: '#5a4a4a' }],
  capivara: [['...........ee.', '..bbbbbbb.bbbb', '.bbbbbbbbbbKbb', 'bbbbbbbbbbbbbd', 'bbbbbbbbbbbbd.', '.bbdbbbbbdb...', '.dd.dd..dd.dd.'], { b: '#a8703f', e: '#7a4e33', K: PRETO, d: '#7a4e33' }],
  guara: [['.rr......', 'dKr......', 'd.r......', '..rrrrr..', '...rrrrrk', '....rrr..', '....d.d..', '....d.d..'], { r: '#ff4a2e', K: PRETO, d: '#8a3a2a', k: PRETO }],
  caranguejo: [['b.......b', 'bb.k.k.bb', '.b.bbb.b.', '..bbbbb..', '.b.b.b.b.'], { b: '#c2564a', k: CREME }],
  andorinha: [['k.....k', '.kk.kk.', '...k...'], { k: '#0d1420' }],
  borboleta: [['bb..bb', 'BbkkbB', '.bkkb.', '..bb..'], { b: '#4aa3ff', B: '#9ad4ff', k: PRETO }]
};
const bicho = (n, x, y) => des(Math.round(x), Math.round(y), ...BICHO[n]);

// ---------- os trechos: céu, terra e o que há ao fundo
const TRECHO = [
  { ceu: ['#0b0a22', '#2b3a78'], terra: '#40323c', capim: '#a89a4a', longe: '#26305e' },
  { ceu: ['#12303c', '#3d7a78'], terra: '#2c2a30', capim: '#3f9a5e', longe: '#1f5058' },
  { ceu: ['#0f2636', '#2f6a80'], terra: '#2b3340', capim: '#2f8a6a', longe: '#1c4354' },
  { ceu: ['#3a2f66', '#d98a6a'], terra: '#4a3226', capim: '#7aa03a', longe: '#5a3f6a' },
  { ceu: ['#d9785a', '#ffdf9a'], terra: '#8a6238', capim: '#e6bc7c', longe: '#b8605a' }
];
const ondas = (w, y, a, f, o, h, c) => { for (let x = 0; x < w; x += 2) { const t = Math.round(y - a * Math.sin(x / f + o) - a * .5 * Math.sin(x / (f * .37) + o * 2)); R(x, t, 2, h - t, c); R(x, t, 2, 1, cla(c, .16)); } };
// O ar de um nível, com o chão em y=G. x vai de 0 a w. topo: quantas linhas de ar há acima do chão.
function fundo(k, w, topo, n) {
  const T = TRECHO[k], y0 = G - topo, passos = 12;
  for (let i = 0; i < passos; i++) R(0, y0 + Math.floor(i * topo / passos), w, Math.ceil(topo / passos) + 1, mix(T.ceu[0], T.ceu[1], (i / (passos - 1)) ** 1.2));
  const s = P.sorte;
  if (k === 0) {
    for (let i = 0; i < w / 5; i++) { const x = s() * w, y = y0 + s() * topo * .6; R(x, y, 1, 1, s() > .8 ? AMA : '#e9e1ff'); if (s() > .93) { R(x - 1, y, 3, 1, '#e9e1ff'); R(x, y - 1, 1, 3, '#e9e1ff'); } }
    ondas(w, G - 24, 9, 31, n, G, T.longe); ondas(w, G - 10, 4, 19, n * 2 + 1, G, '#3a4058');
    for (let i = 0; i < w / 3; i++) { const x = s() * w; R(x, G - 2 - s() * 3, 1, 4, s() > .5 ? '#c4b460' : '#8a8040'); }
  } else if (k === 1) {
    [['#2a5a60', 9, 3], ['#1d474c', 13, 4]].forEach(([c, p, l]) => { for (let x = s() * p; x < w; x += p + s() * p) { R(x, y0, l, topo, c); if (s() > .5) R(x - 3, y0 + s() * topo * .4, 9, 3, c); } });
    for (let j = 0; j < 3; j++) { const y = G - 14 - j * 16; for (let x = 0; x < w; x += 3) R(x, y + Math.round(3 * Math.sin(x / 17 + j * 2 + n)), 3, 6, '#cfeae44a'); }
    for (let x = 0; x < w; x += 5) { const r = 3 + Math.floor(s() * 4); disco(x, y0 + s() * 4, r, '#17393c'); }
  } else if (k === 2) {
    for (let x = 0; x < w; x += 7) { const h = 20 + Math.floor(s() * 30); R(x, G - h, 7, h, s() > .5 ? T.longe : '#234e60'); R(x, G - h, 7, 1, '#3f7a86'); if (s() > .6) R(x + 1, G - h + 1, 3, 4 + s() * 8, '#2f7a5a'); }
    for (let i = 0; i < w / 9; i++) R(s() * w, y0 + s() * topo, 1, 2, '#bfe8f455');
  } else if (k === 3) {
    ondas(w, G - 26, 8, 37, n, G, T.longe); ondas(w, G - 12, 4, 23, n + 2, G, '#4a4a4a');
    for (let i = 0; i < w / 11; i++) { const x = s() * w, y = G - 14 - s() * 8; R(x, y, 2, 1, LUZ); }
    P.nuvem(w * .12, y0 + 12, '#e8a08a'); P.nuvem(w * .74, y0 + 20, '#c98a8a');
  } else {
    const h = G - 22; disco(w * .5, h - 3, 13, '#ffe9b0'); disco(w * .5, h - 3, 10, '#fff8dc'); P.nuvem(w * .14, y0 + 14, '#ffc09a'); P.nuvem(w * .78, y0 + 22, '#ffd0a8');
    R(0, h, w, G - h, '#2f8aa8'); for (let i = 0; i < w * .7; i++) R(s() * w, h + 1 + s() * 20, 3 + s() * 5, 1, s() > .5 ? '#5ab8cc' : '#23708e'); for (let i = 0; i < 9; i++) R(w * .5 - 14 + i * 1.3, h + 1 + i * 2, 28 - i * 2.6, 1, '#ffe9b0');
  }
}
// A terra à vista embaixo do capim, com pedras e raízes. Ela escurece até sumir na sombra da próxima encosta.
function solo(k, w, alto) {
  const T = TRECHO[k], s = P.sorte;
  for (let i = 0; i < 8; i++) R(0, G + Math.floor(i * alto / 8), w, Math.ceil(alto / 8) + 1, esc(T.terra, i * .085));
  for (let i = 0; i < w * .55; i++) { const y = G + 5 + s() * (alto - 7); R(s() * w, y, 1 + s() * 3, 1, s() > .5 ? cla(T.terra, .16) : esc(T.terra, .45)); }
  for (let i = 0; i < w / 26; i++) { const x = s() * w, y = G + 9 + s() * (alto - 16), r = 1 + Math.floor(s() * 3); disco(x, y, r, esc(T.terra, .38)); R(x - r + 1, y - r, r, 1, cla(T.terra, .22)); }
  if (k < 4) for (let i = 0; i < w / 14; i++) { let x = s() * w; const n = 4 + s() * 10; for (let y = 0; y < n; y++) { R(x, G + 3 + y, 1, 1, k === 2 ? '#3f6a5a' : '#7a5a48'); if (s() > .6) x += s() > .5 ? 1 : -1; } }
  R(0, G, w, 2, T.capim); R(0, G + 2, w, 1, esc(T.capim, .35));
  for (let x = 0; x < w; x += 3) { if (s() > .45) R(x, G + 2, 2, 1 + s() * 2, k === 4 ? '#c49a68' : T.capim); if (k < 4 && s() > .6) R(x, G - 1 - s() * 2, 1, 3, cla(T.capim, .15)); }
}

// ---------- os 15 lugares. Cada um é desenhado em volta de x=0, com o chão em y=G, em até 72 × 52 pixels.
const caminhao = (x, y, c, n) => { caixa(x, y - 9, 11, 8, c); caixa(x + 10, y - 7, 6, 6, '#cfc4ee'); R(x + 12, y - 6, 3, 2, '#2a4a7a'); [2, 7, 12].forEach(k => { R(x + k, y - 2, 3, 3, PRETO); R(x + k + 1, y - 1, 1, 1, CREME); }); if (n) letra(x + 4, y - 8, n, PRETO); };
const saco = (x, y, c) => { R(x - 3, y - 7, 7, 7, c); R(x - 4, y - 5, 9, 5, c); R(x - 1, y - 9, 3, 2, esc(c)); R(x - 3, y - 6, 1, 4, cla(c, .35)); };
const pessoa = (x, y, c, pele = '#8a5a3f') => { R(x, y - 10, 4, 3, '#2a1a1a'); R(x, y - 8, 4, 3, pele); R(x - 1, y - 5, 6, 4, c); R(x, y - 1, 1, 2, '#2a2440'); R(x + 3, y - 1, 1, 2, '#2a2440'); };
const LUGAR = {
  // a transportadora: o mesmo volume com três etiquetas diferentes
  etiquetas() {
    caixa(-32, G - 36, 64, 36, '#6a5044'); for (let i = 0; i < 8; i++) R(-35 + i, G - 37 - i, 70 - i * 2, 1, i % 3 ? '#3f6a9a' : '#5a8ac0'); R(-28, G - 30, 56, 30, '#241a2c');
    [G - 18, G - 5].forEach(y => R(-28, y, 56, 2, MADC));
    [[-26, 'r'], [-12, 'R'], [2, 'r'], [16, 'E']].forEach(([x], i) => { caixa(x, G - 29, 11, 11, ['#d9a05b', '#c58a4a', '#d9a05b', '#b87a3f'][i]); R(x + 3, G - 25, 6, 4, CREME); R(x + 4, G - 24, 1 + i, 1, PRETO); R(x + 4, G - 22, 4 - i, 1, PRETO); });
    [[-24], [-9], [6]].forEach(([x], i) => { caixa(x, G - 16, 12, 11, ['#d9a05b', '#c58a4a', '#d9a05b'][i]); R(x + 2, G - 13, 8, 5, CREME); R(x + 3, G - 12, [6, 4, 6][i], 1, VERM); R(x + 3, G - 10, [4, 6, 3][i], 1, PRETO); });
    pessoa(22, G - 6, AZUL); caixa(-34, G - 5, 68, 6, MADC); R(-8, G - 46, 18, 7, PRETO); texto(-6, G - 45, 'x==y', AMA);
  },
  // a balsa na lagoa, com a fila de caminhões esperando
  balsa() {
    R(-36, G - 4, 74, 6, AGUA[0]); for (let i = 0; i < 22; i++) R(-36 + P.sorte() * 70, G - 4 + P.sorte() * 5, 4, 1, AGUA[i % 2 + 1]);
    linha(-36, G - 27, 37, G - 27, '#cfc4ee'); [-35, 36].forEach(x => R(x, G - 30, 2, 30, MAD)); R(-8, G - 27, 1, 17, '#cfc4ee'); R(28, G - 27, 1, 17, '#cfc4ee');
    R(-14, G - 7, 50, 5, MADC); R(-14, G - 7, 50, 1, cla(MADC, .35)); R(-12, G - 2, 46, 1, PRETO); for (let x = -12; x < 36; x += 6) R(x, G - 6, 1, 3, MADE);
    caminhao(-11, G - 7, VERM, '4'); caminhao(8, G - 7, AMA, '3'); R(-14, G - 12, 1, 5, CREME); R(35, G - 12, 1, 5, CREME);
    R(-36, G - 3, 15, 5, '#5a4a4a'); caminhao(-38, G - 3, VERDE, '5'); R(24, G - 24, 10, 7, PRETO); texto(26, G - 23, '10', AMA);
  },
  // a banca de sementes, separadas e ordenadas
  sementes() {
    [-32, 30].forEach(x => R(x, G - 34, 3, 34, MAD)); for (let i = 0; i < 9; i++) { R(-35 + i * 8, G - 42, 8, 9, i % 2 ? CREME : '#3f9a58'); R(-35 + i * 8, G - 33, 7, 2, i % 2 ? '#d9cba0' : '#2f7a45'); }
    R(-29, G - 24, 59, 2, MADC); [[-27, '#c2410c'], [-16, AMA], [-5, '#8a5a3a'], [6, VERDE], [17, '#ff9e64']].forEach(([x, c], i) => { R(x, G - 31, 9, 7, '#cfe8f4'); R(x + 1, G - 30 + i % 3, 7, 6 - i % 3, c); R(x + 1, G - 32, 7, 1, MAD); });
    caixa(-32, G - 13, 64, 13, MADC); [[-29, 9, '#c2410c'], [-16, 7, '#8a5a3a'], [-3, 5, AMA], [10, 3, VERDE], [22, 1, '#ff9e64']].forEach(([x, h, c]) => { R(x, G - 12, 9, 11, '#3a2418'); R(x, G - 1 - h, 9, h, c); R(x, G - 1 - h, 9, 1, cla(c, .4)); });
  },
  // a árvore de raízes à mostra, com o defeito preso no meio e a lanterna de quem procura
  raizes() {
    tronco(-6, G - 50, 13, '#6a4a34'); [[-14, -44], [2, -50], [15, -43], [-4, -38]].forEach(([x, y], i) => { disco(x, G + y, 10, i % 2 ? '#2f7a4a' : '#256a42'); disco(x - 3, G + y - 4, 4, '#4fa05e'); });
    [[-4, -20, -34, 0], [-4, -13, -22, 0], [5, -20, 33, 0], [5, -12, 21, 0], [0, -16, -10, 0], [3, -14, 10, 0]].forEach(([a, b, c, d], i) => { linha(a, G + b, c, G + d, i % 2 ? '#8a6244' : '#6a4a34', 3); linha(a, G + b, c, G + d, i % 2 ? '#a87a58' : '#8a6244'); });
    des(-17, G - 11, ['.k..k.', '..kk..', 'kRRRRk', '.RLRR.', 'kRRRRk', '.RRRR.', 'k....k'], { k: PRETO, R: '#ff4d6d', L: '#fff' });
    pessoa(20, G, '#c58ae0'); R(16, G - 5, 3, 2, AMA); for (let i = 0; i < 16; i++) R(15 - i, G - 5 - Math.floor(i / 4), 1, 2 + Math.floor(i / 2), '#ffe27a3a');
  },
  // a comporta: só passa o que faz sentido
  comporta() {
    caixa(-34, G - 26, 20, 26, '#7a7a8a'); caixa(15, G - 26, 20, 26, '#7a7a8a'); for (let y = 0; y < 4; y++) for (let x = 0; x < 3; x++) [-33, 16].forEach(a => R(a + x * 6 + y % 2 * 2, G - 24 + y * 6, 5, 1, '#5a5a6e'));
    R(-14, G - 16, 13, 16, AGUA[0]); R(-14, G - 16, 13, 1, AGUA[3]); R(2, G - 5, 13, 5, AGUA[1]); R(-34, G - 34, 69, 5, MAD); R(-34, G - 34, 69, 1, MADC);
    caixa(-2, G - 30, 5, 28, VERM); for (let y = G - 26; y < G - 4; y += 5) R(-1, y, 3, 1, '#ff8a80'); R(3, G - 4, 8, 3, AGUA[2]);
    aro(0, G - 41, 6, AMA); aro(0, G - 41, 5, '#d9a020'); linha(-5, G - 41, 5, G - 41, AMA); linha(0, G - 46, 0, G - 36, AMA); R(-31, G - 45, 14, 10, PRETO); texto(-29, G - 43, 'x<0', '#ff7a8a'); R(-25, G - 35, 2, 2, MAD);
  },
  // o ninho: um ovo diferente dos outros, e a escada de quem confere
  ovos() {
    tronco(-22, G - 56, 11, '#5a4436'); R(-11, G - 23, 42, 4, '#5a4436'); R(-11, G - 23, 42, 1, '#7a5e4a'); linha(-12, G - 12, 2, G - 20, '#5a4436', 3); bromelia(-25, G - 34); [[-20, -52], [-8, -56], [-30, -48]].forEach(([x, y]) => disco(x, G + y, 8, '#22604a'));
    [[-2, CREME], [6, CREME], [14, '#ff9e8a'], [22, CREME]].forEach(([x, c]) => { R(x, G - 35, 5, 7, c); R(x + 1, G - 37, 3, 2, c); R(x - 1, G - 33, 7, 4, c); R(x, G - 34, 1, 3, '#ffffff'); }); [[14, -33], [16, -34], [17, -32]].forEach(([x, y]) => R(x, G + y, 1, 2, '#8a2a2a'));
    for (let i = 0; i < 46; i++) R(-7 + P.sorte() * 34, G - 29 + P.sorte() * 6, 4, 1, ['#8a6a44', '#a88858', '#6a4e34'][i % 3]); [25, 31].forEach(x => linha(x + 3, G, x - 1, G - 26, MADC, 1)); for (let y = 4; y < 26; y += 5) R(26 + Math.round((26 - y) / 8) - 2, G - y, 6, 1, MADC);
    bicho('saira', 2, G - 45); R(-10, G - 8, 9, 7, PRETO); texto(-8, G - 7, '3', VERDE); R(1, G - 8, 9, 7, PRETO); texto(3, G - 7, '1', '#ff7a8a');
  },
  // a estação da chuva: o pluviômetro e o arquivo de gavetas
  arquivo() {
    caixa(-32, G - 32, 46, 32, '#5a6a7a'); for (let i = 0; i < 9; i++) R(-36 + i * 2, G - 33 - i, 54 - i * 4, 1, i % 3 ? '#8a3f2a' : '#b3552f'); R(-28, G - 28, 38, 28, '#1a1a2c');
    for (let c = 0; c < 3; c++) { caixa(-27 + c * 12, G - 26, 12, 26, '#7a8a9a'); for (let l = 0; l < 4; l++) { R(-26 + c * 12, G - 20 + l * 6, 10, 1, '#4a5a6a'); R(-23 + c * 12, G - 23 + l * 6, 4, 1, l === 1 && c === 1 ? VERM : CREME); } } R(-15, G - 14, 13, 6, '#9aaaba'); R(-13, G - 16, 9, 3, CREME); R(-12, G - 15, 5, 1, PRETO);
    R(25, G - 20, 2, 20, CREME); R(21, G - 34, 10, 14, '#cfe8f4'); R(22, G - 28, 8, 7, AZUL); R(20, G - 36, 12, 2, CREME); [2, 5, 8, 11].forEach(k => R(27, G - 34 + k, 3, 1, PRETO)); [[18, -44], [24, -48], [30, -42], [34, -50], [27, -40]].forEach(([x, y]) => R(x, G + y, 1, 3, '#9adcf4'));
  },
  // as saúvas: cada uma com uma folha
  formigas() {
    disco(22, G - 2, 14, '#7a4a30'); disco(20, G - 5, 11, '#94603e'); R(0, G, 40, 1, '#7a4a30'); disco(22, G - 7, 3, PRETO); R(6, G - 1, 34, 2, '#7a4a30'); for (let i = 0; i < 20; i++) R(12 + P.sorte() * 20, G - 13 + P.sorte() * 12, 2, 1, i % 2 ? '#b87a50' : '#5a3424');
    linha(-34, G, -30, G - 34, '#4a7a3a', 2); [[-30, -34], [-24, -28], [-36, -26], [-26, -40], [-34, -44]].forEach(([x, y], i) => { disco(x, G + y, 5, i % 2 ? '#3f9a4a' : '#2f7a3f'); R(x - 2, G + y, 5, 1, '#7ad06a'); }); R(-22, G - 30, 3, 3, TRECHO[1].ceu[1]);
    [-27, -17, -7, 3, 12].forEach((x, i) => { const y = G - 2 - (i > 3 ? 5 : 0); R(x, y, 2, 2, '#a83a1c'); R(x + 2, y, 2, 1, '#a83a1c'); R(x + 4, y - 1, 2, 2, '#c2502a'); R(x, y + 2, 1, 1, PRETO); R(x + 3, y + 2, 1, 1, PRETO); disco(x + 2, y - 5, 2, ['#5ec06a', '#3f9a4a', '#8ad06a'][i % 3]); R(x + 1, y - 6, 3, 1, '#c8f0a0'); });
  },
  // os casulos: a mesma lagarta, vestida por fora
  casulos() {
    tronco(-34, G - 54, 9, '#4a3a34'); linha(-28, G - 42, 34, G - 48, '#5a4a3e', 3); linha(-28, G - 42, 34, G - 48, '#7a6450'); [[-30, -54], [-18, -52], [10, -54], [26, -52]].forEach(([x, y]) => { disco(x, G + y, 7, '#1f5a4a'); disco(x - 2, G + y - 3, 3, '#3f8a62'); });
    [[-17, 12, AZUL], [-2, 17, AMA], [14, 13, '#ff7ab0'], [28, 16, VERDE]].forEach(([x, h, c], i) => { const y = G - 42 - i; R(x + 3, y, 1, 7, CREME); for (let k = 0; k < h; k++) { const m = Math.round(4 * Math.sin((k + 1) / (h + 1) * Math.PI)) + 1; R(x + 3 - m, y + 7 + k, m * 2 + 1, 1, k % 4 === 3 ? esc(c) : c); R(x + 4 - m, y + 7 + k, 1, 1, cla(c, .5)); } }); R(1, G - 20, 1, 1, PRETO);
    bicho('borboleta', -14, G - 14); bicho('borboleta', 20, G - 12); R(-4, G - 8, 12, 7, PRETO); texto(-3, G - 7, '@f', '#ff9e64');
  },
  // a colmeia: muitas células feitas do mesmo molde
  colmeia() {
    tronco(-30, G - 50, 8, '#5a3f30'); linha(-26, G - 46, 20, G - 50, '#6a4e3a', 3); R(6, G - 48, 2, 6, MAD); for (let l = 0; l < 6; l++) for (let c = 0; c < 6; c++) { const x = -14 + c * 7 + l % 2 * 3, y = G - 43 + l * 6; if ((l === 0 || l === 5) && (c === 0 || c === 5)) continue; const cheia = (l * 5 + c * 3) % 7; R(x + 1, y, 5, 7, '#d98a1f'); R(x, y + 1, 7, 5, '#d98a1f'); R(x + 1, y + 1, 5, 5, cheia ? (cheia > 4 ? '#7a4310' : AMA) : '#ffe9a0'); R(x + 1, y + 1, 2, 1, '#fff1c9'); }
    [[-24, -30], [33, -36], [28, -14], [-20, -12]].forEach(([x, y]) => { R(x, G + y, 3, 2, AMA); R(x + 1, G + y, 1, 2, PRETO); R(x + 1, G + y - 1, 2, 1, '#ffffff'); }); [[-28, 0], [-20, 0], [30, 0]].forEach(([x]) => { R(x, G - 5, 1, 5, '#3f9a58'); R(x - 1, G - 7, 3, 3, '#ff7ab0'); R(x, G - 6, 1, 1, AMA); });
  },
  // a oficina: peças separadas que se encaixam
  oficina() {
    caixa(-34, G - 34, 68, 34, '#6a4a5a'); for (let i = 0; i < 10; i++) R(-37 + i * 2, G - 35 - i, 74 - i * 4, 1, i % 3 ? '#4a4a6a' : '#6a6a94'); R(-30, G - 28, 60, 28, '#1f1828'); R(-6, G - 28, 1, 28, '#6a4a5a');
    [[-27, -26, AZUL], [-21, -24, AMA], [-15, -26, VERM]].forEach(([x, y, c]) => { R(x, G + y, 2, 8, '#b8acd9'); R(x - 1, G + y + 8, 4, 4, c); });
    caixa(-29, G - 10, 21, 10, MADC); [[-27, VERDE], [-20, AZUL], [-13, '#ff9e64']].forEach(([x, c]) => { R(x, G - 15, 6, 5, c); R(x + 2, G - 17, 2, 2, c); R(x, G - 15, 6, 1, cla(c, .4)); });
    [[0, -24, AZUL], [13, -24, VERDE], [0, -12, AMA], [13, -12, '#ff7ab0']].forEach(([x, y, c]) => { caixa(x, G + y, 13, 12, c); R(x + 4, G + y + 4, 5, 4, CREME); }); R(12, G - 19, 3, 3, PRETO); R(12, G - 7, 3, 3, PRETO); R(6, G - 13, 3, 3, PRETO); R(19, G - 13, 3, 3, PRETO);
    disco(0, G - 40, 5, '#d9a020'); [[0, -7], [0, 5], [-6, -1], [6, -1]].forEach(([x, y]) => R(x - 1, G - 40 + y, 2, 3, '#d9a020')); disco(0, G - 40, 2, PRETO); P.nuvem(12, G - 56, '#8a94a8');
  },
  // a antena que conversa com a cidade
  antena() {
    caixa(-32, G - 20, 32, 20, '#e0d6c0'); R(-34, G - 23, 36, 3, '#c2410c'); caixa(-28, G - 15, 11, 9, AZUL); R(-23, G - 15, 1, 9, PRETO); R(-11, G - 13, 7, 13, MADE); R(-6, G - 7, 1, 1, AMA); texto(-29, G - 30, '200', VERDE);
    for (let y = 0; y < 50; y++) { const m = Math.round((50 - y) / 7); R(18 - m, G - y, 1, 1, '#ff6a5a'); R(19 + m, G - y, 1, 1, '#ff6a5a'); if (y % 8 === 0) R(18 - m, G - y, m * 2 + 2, 1, y % 16 ? CREME : '#ff6a5a'); if (y % 8 && y % 8 < 7) R(18 - m + Math.round((y % 8) / 8 * m * 2), G - y, 1, 1, '#c24a3f'); } R(18, G - 55, 2, 6, CREME); disco(19, G - 55, 1, VERM);
    [6, 10, 14].forEach((r, i) => { for (let a = -9; a <= 9; a++) [0, Math.PI].forEach(o => R(19 + Math.cos(a / 14 + o) * r, G - 54 + Math.sin(a / 14 + o) * r, 1, 1, [LUZ, '#ffe27aaa', '#ffe27a66'][i])); });
  },
  // o bicicletário, com uma vaga vazia
  bicicletario() {
    R(-35, G - 34, 70, 3, '#3776ab'); R(-35, G - 34, 70, 1, '#6aaae0'); [-33, 0, 32].forEach(x => R(x, G - 31, 2, 31, '#8a94a8'));
    const bici = (x, c) => { [x, x + 13].forEach(a => { aro(a, G - 5, 4, '#1a1a28'); R(a, G - 5, 1, 1, CREME); }); linha(x, G - 5, x + 4, G - 11, c); linha(x + 4, G - 11, x + 11, G - 11, c); linha(x + 11, G - 11, x + 6, G - 5, c); linha(x + 6, G - 5, x, G - 5, c); linha(x + 4, G - 11, x + 6, G - 5, c); linha(x + 11, G - 13, x + 13, G - 5, c); R(x + 2, G - 13, 4, 1, PRETO); R(x + 10, G - 14, 4, 1, PRETO); };
    bici(-27, VERM); bici(-9, AMA); bici(17, VERDE); [-20, -2, 24].forEach(x => R(x, G - 2, 3, 2, '#8a94a8')); R(9, G - 2, 3, 2, VERM); disco(-15, G - 24, 6, CREME); R(-15, G - 28, 1, 5, PRETO); R(-15, G - 24, 4, 1, PRETO); R(8, G - 28, 22, 9, PRETO); texto(10, G - 26, '08:15', AMA);
  },
  // o porto das canoas, com as cargas para conferir
  canoas() {
    R(-37, G - 3, 76, 5, AGUA[0]); for (let i = 0; i < 26; i++) R(-37 + P.sorte() * 72, G - 3 + P.sorte() * 5, 4, 1, AGUA[i % 2 + 1]);
    R(-6, G - 9, 42, 3, MADC); [-4, 10, 24, 33].forEach(x => R(x, G - 9, 2, 10, MADE));
    const canoa = (x, y, c) => { for (let i = 0; i < 5; i++) R(x + i, y + i, 30 - i * 2, 1, i ? c : cla(c, .3)); R(x - 1, y - 1, 3, 1, c); R(x + 28, y - 1, 3, 1, c); }; [[-31, AMA], [-25, AMA], [-19, '#8a5a3a']].forEach(([x, c], i) => { if (i < 2) { R(x, G - 13, 6, 3, c); R(x + 1, G - 14, 3, 1, c); R(x + 5, G - 14, 1, 1, '#5a7a2a'); } else saco(x + 2, G - 8, '#c9a873'); }); canoa(-37, G - 9, '#a83a2a');
    caixa(2, G - 21, 12, 12, '#d9a05b'); R(4, G - 23, 8, 3, AMA); caixa(15, G - 21, 12, 12, '#c58a4a'); R(17, G - 23, 8, 2, VERDE); saco(32, G - 9, '#c9a873'); R(4, G - 16, 8, 4, CREME); R(5, G - 15, 5, 1, PRETO); R(17, G - 16, 8, 4, CREME); R(18, G - 15, 3, 1, VERM); bicho('garca', -14, G - 21);
  },
  // a régua no pilar da ponte, onde o rio encontra o mar
  regua() {
    for (let x = -36; x <= 36; x++) { const y = G - 36 - Math.round(5 * Math.cos(x / 24)); R(x, y, 1, 4, '#c9bfa8'); R(x, y, 1, 1, CREME); if (x % 7 === 0) R(x, y - 5, 1, 5, '#8a7a68'); } linha(-36, G - 43, 36, G - 43, '#8a7a68');
    R(-6, G - 40, 14, 42, '#a99f88'); R(-6, G - 40, 2, 42, CREME); R(6, G - 40, 2, 42, '#7a7060'); caixa(-3, G - 34, 8, 34, '#ffffff'); for (let i = 0; i < 8; i++) { R(-2, G - 31 + i * 4, i % 2 ? 3 : 6, 1, i === 2 ? VERM : PRETO); }
    R(-36, G - 6, 74, 8, '#2f8aa8'); for (let i = 0; i < 26; i++) R(-36 + P.sorte() * 70, G - 6 + P.sorte() * 7, 5, 1, i % 2 ? '#7ad0dc' : '#23708e'); R(-9, G - 7, 20, 1, '#e6f7ff');
    pessoa(-24, G - 41, '#ff9e64'); [[24, 14], [31, 10]].forEach(([x, h]) => { R(x, G - 6 - h, 2, h, '#6a4a34'); linha(x, G - 10, x - 5, G - 1, '#6a4a34'); linha(x + 1, G - 10, x + 6, G - 1, '#6a4a34'); disco(x + 1, G - 8 - h, 5, '#2f7a4a'); disco(x - 1, G - 10 - h, 2, '#5ab868'); }); bicho('guara', -34, G - 14);
  }
};
// lanterna do lugar: apagada, acesa, ou acesa com a bandeira da coral
const lanterna = (x, est) => { R(x, G - 20, 2, 20, MADE); R(x - 1, G - 21, 6, 1, MADE); if (est !== 'fechada') { R(x + 1, G - 21, 7, 9, '#ffe27a30'); R(x - 1, G - 23, 11, 13, '#ffe27a1c'); } R(x + 3, G - 20, 3, 5, est === 'fechada' ? '#2a2440' : LUZ); R(x + 3, G - 20, 3, 1, PRETO); if (est === 'pronta') { R(x, G - 34, 1, 14, CREME); [[VERM, 0], [CREME, 2], [PRETO, 4], [CREME, 6], [VERM, 7]].forEach(([c, d], i) => R(x + 1 + d, G - 34 + i % 2 * 0, i === 4 ? 2 : 2, 6, c)); } };

const tela = (w, h) => { const c = document.createElement('canvas'); c.width = w; c.height = h; return c; };
const L = 92, A = 70;
function lugar(ctx, nome, cx, chao, est, n) { // desenha numa tela à parte, para o lugar fechado ficar na penumbra sem escurecer o fundo
  const c = tela(L, A), x = c.getContext('2d'); x.translate(L / 2, A - 6 - G);
  P.com(x, n, () => { LUGAR[nome](); });
  if (est === 'fechada') { x.setTransform(1, 0, 0, 1, 0, 0); x.globalCompositeOperation = 'source-atop'; x.fillStyle = '#141a38b8'; x.fillRect(0, 0, L, A); }
  ctx.drawImage(c, Math.round(cx - L / 2), Math.round(chao - A + 6));
}
// Água que cai: a queda parada no desenho (a animação fica por conta de uma faixa por cima, no CSS)
const queda = (x, y0, y1, w) => { // beiradas irregulares, sombra nas laterais, pedras na boca e névoa embaixo
  const e = x - Math.floor(w / 2); let a = 0, b = 0;
  for (let y = y0; y < y1; y++) { if (P.sorte() > .72) a = Math.round(P.sorte() * 2); if (P.sorte() > .72) b = Math.round(P.sorte() * 2); R(e - a, y, w + a + b, 1, AGUA[0]); R(e - a, y, 2, 1, '#256f9c'); R(e + w + b - 2, y, 2, 1, '#256f9c'); }
  for (let i = 2; i < w - 2; i += 2) { const c = i % 6 === 2 ? AGUA[2] : AGUA[1]; for (let y = y0; y < y1;) { const n = 6 + P.sorte() * 22; R(e + i, y, 1, Math.min(n, y1 - y), c); y += n + 1 + P.sorte() * 5; } for (let y = y0 + P.sorte() * 9; y < y1 - 4; y += 9 + P.sorte() * 16) R(e + i, y, 1, 2 + P.sorte() * 3, AGUA[3]); }
  R(e - 1, y0, w + 2, 2, AGUA[2]); [[-3, 4], [w - 2, 5]].forEach(([d, l]) => { R(e + d, y0 - 3, l, 6, '#5a5a6a'); R(e + d, y0 - 3, l, 1, '#a8a8bc'); R(e + d + 1, y0 + 2, l - 2, 1, '#3a3a48'); });
  for (let i = 0; i < w * 2.2; i++) { const d = P.sorte(); R(e - 1 + P.sorte() * w, y1 - 1 - d * d * 9, 1 + P.sorte() * 2, 1, d > .6 ? '#e6f7ff88' : i % 3 ? AGUA[3] : AGUA[2]); }
};
const corrente = (a, b, y, w) => { const x0 = Math.min(a, b) - w / 2 - 1, l = Math.abs(a - b) + w + 2; R(x0, y - 1, l, 6, AGUA[0]); R(x0, y - 1, l, 1, AGUA[2]); for (let i = 0; i < l / 3; i++) R(x0 + P.sorte() * (l - 5), y + P.sorte() * 4, 4, 1, AGUA[1 + i % 2]); };

// Planta da paisagem: quais lugares ficam em cada nível, onde o rio cai e onde vai cada placa.
function planta(trechos, w, estreita, ceu = 14) { // ceu: linhas a mais de noite no alto, onde fica o título
  const niveis = []; let i = 0, y = 0;
  trechos.forEach((t, k) => { const por = estreita ? 1 : 2; for (let j = 0; j < t.missoes.length; j += por) { const ms = t.missoes.slice(j, j + por), primeiro = j === 0, topo = ALTO + (primeiro ? FAIXA : 0) + (k === 0 && primeiro ? ceu : 0); niveis.push({ k, ms, primeiro, y0: y, topo, chao: y + topo, n: i }); y += topo + SOLO; i++; } });
  const meio = w / 2, borda = meio - 9;
  niveis.forEach((v, n) => {
    if (estreita) { const s = n % 2 ? 1 : -1; v.rio = Math.round(meio - s * borda); v.lugares = [{ id: v.ms[0], x: Math.round(meio + s * 7) }]; }
    else { const s = n % 2 ? 1 : -1; v.rio = Math.round(meio + s * 17); const d = Math.min(112, meio - 50); v.lugares = v.ms.length > 1 ? [{ id: v.ms[0], x: Math.round(meio - d) }, { id: v.ms[1], x: Math.round(meio + d) }] : [{ id: v.ms[0], x: Math.round(meio + (v.k === 4 ? 0 : -s * d)) }]; if (v.k === 4) v.rio = Math.round(meio - 84); }
  });
  return { niveis, w, h: y, larg: estreita ? 12 : 22 };
}
// enfeites de cada nível: plantas e bichos longe das placas e dos lugares
function enfeites(v, w, estreita) {
  const s = P.sorte, m = w / 2, livre = x => v.lugares.every(l => Math.abs(l.x - x) > 44) && Math.abs(v.rio - x) > 20, xs = [];
  for (let x = 6; x < w - 4; x += 13 + s() * 9) if (livre(x)) xs.push(x);
  xs.forEach((x, i) => { const q = s();
    if (v.k === 0) q > .55 ? araucaria(x, 22 + q * 18, '#3a6a4a') : q > .25 ? sam(x, 8, '#8a9a4a') : moita(x, '#7a8a4a');
    else if (v.k === 1) q > .6 ? (tronco(x, G - 60, 5 + q * 3, '#3a3634'), bromelia(x + 2, G - 26 - q * 12)) : q > .2 ? sam(x, 10 + q * 8, '#3a9a62') : moita(x, '#3f9a68');
    else if (v.k === 2) q > .5 ? jucara(x, 24 + q * 16, '#2f8a5c') : q > .2 ? sam(x, 11, '#2f9a6a') : (disco(x, G - 3, 5, '#4a5a68'), R(x - 3, G - 7, 5, 1, '#8aa0a8'));
    else if (v.k === 3) q > .55 ? bananeira(x, 12 + q * 10) : q > .3 ? jucara(x, 26 + q * 10, '#4a9a4a') : P.casa(x, 20, 12, ['#d9a08a', '#8ab0c0', '#e0c080'][i % 3], '#a8482a');
    else mangue(x, 9 + q * 9, 4 + q * 2); });
  const L2 = { 0: ['sapo', 4], 1: ['saira', 40], 2: ['andorinha', 52], 3: ['capivara', 7], 4: ['caranguejo', 4] }[v.k], x = xs.length ? xs[Math.floor(xs.length / 2)] + 9 : estreita ? (v.rio > m ? v.rio - 22 : v.rio + 14) : m - 60;
  if (v.k === 2) [[0, 0], [12, -5], [-10, -8]].forEach(([a, b]) => bicho('andorinha', v.rio + 18 + a, G - 46 + b)); else if (v.k !== 1 || !estreita) bicho(L2[0], Math.min(w - 16, Math.max(2, x)), G - L2[1]);
}
// o teto de cada andar é a encosta de cima, com pedras penduradas
const beiral = (w, y, c) => { for (let x = 0; x < w;) { const l = 2 + Math.floor(P.sorte() * 5), h = 1 + Math.floor(P.sorte() ** 2 * 7); R(x, y, l, h, c); R(x, y + h - 1, l, 1, cla(c, .1)); x += l; } };
function nivel(ctx, v, ant, w, larg, estados, lugares, estreita) {
  ctx.setTransform(1, 0, 0, 1, 0, v.chao - G);
  P.com(ctx, 131 + v.n * 17, () => { fundo(v.k, w, v.topo, v.n); if (v.k === 0 && v.primeiro) { const x = estreita ? w * .74 : w * .5 + 60; disco(x, G - v.topo + 30, 7, LUZ); disco(x - 2, G - v.topo + 28, 2, '#fff6cf'); R(x + 2, G - v.topo + 32, 2, 2, '#e0c060'); } });
  if (ant && v.k !== 1) P.com(ctx, 311 + v.n * 7, () => beiral(w, G - v.topo, esc(TRECHO[ant.k].terra, .6)));
  P.com(ctx, 977 + v.n * 13, () => { enfeites(v, w, estreita); solo(v.k, w, SOLO); });
}
// Desenha a trilha inteira numa tela. estados: {a01:'aberta'|'fechada'|'meio'|'pronta'}; lugares: {a01:'etiquetas'...}
function trilha(canvas, pl, estados, lugares, estreita) {
  canvas.width = pl.w; canvas.height = pl.h; const ctx = canvas.getContext('2d'); ctx.imageSmoothingEnabled = false;
  pl.niveis.forEach((v, n) => nivel(ctx, v, pl.niveis[n - 1], pl.w, pl.larg, estados, lugares, estreita));
  ctx.setTransform(1, 0, 0, 1, 0, 0);
  // o rio por cima das encostas, da nascente ao mar
  P.com(ctx, 4242, () => pl.niveis.forEach((v, n) => { const prox = pl.niveis[n + 1], ant = pl.niveis[n - 1];
    if (!ant) { const x = v.rio; for (let i = 0; i < 5; i++) { disco(x - 9 + i * 4.5, v.chao - 5 - (i % 2) * 4, 5, ['#6a6a7a', '#7a7a8c', '#5a5a6a'][i % 3]); R(x - 11 + i * 4.5, v.chao - 9 - (i % 2) * 4, 4, 1, '#a8a8bc'); } R(x - 2, v.chao - 6, 5, 6, AGUA[2]); R(x - 1, v.chao - 6, 2, 6, AGUA[3]); }
    if (ant) queda(v.rio, ant.chao + 3, v.chao + 2, pl.larg);
    if (prox) corrente(v.rio, prox.rio, v.chao, pl.larg); else { R(0, v.chao + 1, pl.w, SOLO, '#1f6f92'); for (let i = 0; i < pl.w * .8; i++) R(P.sorte() * pl.w, v.chao + 2 + P.sorte() * (SOLO - 3), 3 + P.sorte() * 5, 1, i % 3 ? '#2f8aa8' : '#7ad0dc'); } }));
  pl.niveis.forEach(v => v.lugares.forEach((l, i) => { lugar(ctx, lugares[l.id], l.x, v.chao + (v.k === 4 ? 1 : 0), estados[l.id], 7 + v.n * 3 + i); if (v.k === 4) { ctx.setTransform(1, 0, 0, 1, 0, 0); P.com(ctx, 3, () => { for (let x = 0; x < pl.w; x += 3) R(x, v.chao + Math.round(Math.sin(x / 6)), 3, 2, '#e6f7ff'); }); } ctx.setTransform(1, 0, 0, 1, 0, v.chao - G); P.com(ctx, 1, () => lanterna(l.x + (l.x < pl.w / 2 && !estreita ? 40 : -46), estados[l.id])); ctx.setTransform(1, 0, 0, 1, 0, 0); }));
}
// O lugar sozinho, na mesma tela de 480×90 dos cenários do curso: vai para o fundo da missão e para a entrada no mapa.
const prontos = {};
function cenario(k, nome, est) {
  const chave = [k, nome, est].join(); if (prontos[chave]) return prontos[chave];
  const w = 480, h = 90, cx = 240, c = tela(w, h), ctx = c.getContext('2d'), v = { k, topo: G, chao: G, n: Object.keys(LUGAR).indexOf(nome) + 3, primeiro: false, rio: cx + 60, lugares: [{ x: cx }] };
  nivel(ctx, v, null, w, 0, {}, {}, false);
  if (k < 4) P.com(ctx, 9, () => { queda(v.rio, -2, G + 2, 14); corrente(v.rio, v.rio + 22, G, 14); });
  else P.com(ctx, 9, () => { R(0, G + 1, w, 14, '#1f6f92'); for (let i = 0; i < 160; i++) R(P.sorte() * w, G + 2 + P.sorte() * 12, 3 + P.sorte() * 5, 1, i % 3 ? '#2f8aa8' : '#7ad0dc'); });
  for (let y = 0; y < 26; y++) { ctx.fillStyle = `rgba(20,12,40,${(1 - y / 26) ** 1.4})`; ctx.fillRect(0, y, w, 1); } // some na noite que fica por trás
  lugar(ctx, nome, cx, G, est, 7 + v.n); ctx.setTransform(1, 0, 0, 1, 0, 0);
  if (k === 4) P.com(ctx, 3, () => { for (let x = 0; x < w; x += 3) R(x, G + Math.round(Math.sin(x / 6)), 3, 2, '#e6f7ff'); });
  P.com(ctx, 1, () => lanterna(cx + 40, est));
  return prontos[chave] = c.toDataURL();
}
// O risco de água que corre por cima das quedas (textura que se repete)
function riscos() { const c = tela(22, 24), x = c.getContext('2d'); P.com(x, 5, () => { for (let i = 0; i < 16; i++) R(P.sorte() * 22, P.sorte() * 24, 1, 4, i % 2 ? '#ffffffcc' : '#e6f7ff88'); }); return c.toDataURL(); }
return { planta, trilha, cenario, riscos, ALTO, SOLO, FAIXA, TRECHO, LUGARES: Object.keys(LUGAR) };
})();
