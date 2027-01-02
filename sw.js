// Deixa o Coral.py jogável sem internet depois da primeira visita.
// Arquivos do próprio jogo: tenta a rede primeiro (para as atualizações chegarem) e usa a cópia guardada se estiver offline.
// Fontes e bibliotecas do jsDelivr: usa a cópia guardada e atualiza por trás. O banco (Supabase) nunca é guardado.
const VERSAO = 'coral-v9';
const BASICO = [
  "./",
  "index.html",
  "css/jogo.css",
  "js/cenarios.js",
  "js/cuidados.js",
  "js/espera.js",
  "js/voz.js",
  "js/caminho.js",
  "js/jogo.js",
  "js/rio/cena.js",
  "js/rio/editor.js",
  "js/rio/rio.js",
  "js/rio/oficina.js",
  "js/rio/provas.py",
  "manifest.webmanifest",
  "img/icone.svg",
  "img/icone-192.png",
  "conteudo/indice.json",
  "conteudo/dados.json",
  "conteudo/mundos/01-primeiros-passos.json",
  "conteudo/mundos/02-tipos.json",
  "conteudo/mundos/03-variaveis.json",
  "conteudo/mundos/04-decisoes.json",
  "conteudo/mundos/05-listas.json",
  "conteudo/mundos/06-dicionarios.json",
  "conteudo/mundos/07-funcoes.json",
  "conteudo/mundos/08-erros-e-classes.json",
  "conteudo/mundos/09-pacotes.json",
  "conteudo/mundos/10-numpy.json",
  "conteudo/mundos/11-pandas.json",
  "conteudo/mundos/12-matplotlib.json",
  "conteudo/mundos/13-seaborn.json",
  "conteudo/mundos/14-polars.json",
  "conteudo/mundos/15-series-temporais.json",
  "conteudo/mundos/16-arvore-de-decisao.json",
  "conteudo/avancado/indice.json",
  "conteudo/avancado/a01.json",
  "conteudo/avancado/a02.json",
  "conteudo/avancado/a03.json",
  "conteudo/avancado/a04.json",
  "conteudo/avancado/a05.json",
  "conteudo/avancado/a06.json",
  "conteudo/avancado/a07.json",
  "conteudo/avancado/a08.json",
  "conteudo/avancado/a09.json",
  "conteudo/avancado/a10.json",
  "conteudo/avancado/a11.json",
  "conteudo/avancado/a12.json",
  "conteudo/avancado/a13.json",
  "conteudo/avancado/a14.json",
  "conteudo/avancado/a15.json"
];

self.addEventListener('install', e => {
  e.waitUntil(caches.open(VERSAO).then(c => c.addAll(BASICO)).then(() => self.skipWaiting()));
});

self.addEventListener('activate', e => {
  e.waitUntil(caches.keys()
    .then(ks => Promise.all(ks.filter(k => k !== VERSAO).map(k => caches.delete(k))))
    .then(() => self.clients.claim()));
});

const guardar = (req, resp) => {
  if (resp && (resp.ok || resp.type === 'opaque')) {
    const copia = resp.clone();
    caches.open(VERSAO).then(c => c.put(req, copia));
  }
  return resp;
};

self.addEventListener('fetch', e => {
  const req = e.request;
  if (req.method !== 'GET') return;
  const url = new URL(req.url);
  if (url.origin === location.origin) {
    e.respondWith(fetch(req).then(r => guardar(req, r))
      .catch(() => caches.match(req, { ignoreSearch: true }).then(r => r || caches.match('index.html'))));
    return;
  }
  const externo = /(^|\.)(fonts\.googleapis\.com|fonts\.gstatic\.com|cdn\.jsdelivr\.net)$/.test(url.hostname);
  if (!externo) return;
  e.respondWith(caches.match(req).then(guardado => {
    const rede = fetch(req).then(r => guardar(req, r)).catch(() => guardado);
    return guardado || rede;
  }));
});
