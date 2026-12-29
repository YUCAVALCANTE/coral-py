// Roda o Python dos desafios (Pyodide) fora da página. Se o código travar num laço infinito,
// o jogo encerra este worker e cria outro, sem congelar a tela.
// O Pyodide e os pacotes (numpy, pandas...) vêm do jsDelivr só na primeira vez que alguém abre um desafio.
importScripts('https://cdn.jsdelivr.net/pyodide/v0.27.2/full/pyodide.js');

let pronto = null;
const carregar = () => (pronto = pronto || loadPyodide());

// Mostra só a parte do erro que interessa (a partir do código da pessoa).
function limparErro(msg) {
  const linhas = String(msg).split('\n');
  const i = linhas.findIndex(l => l.includes('File "<exec>"'));
  return (i >= 0 ? ['Traceback (most recent call last):'].concat(linhas.slice(i)) : linhas).join('\n').trim();
}

self.onmessage = async e => {
  const { id, code } = e.data;
  let out = '', py;
  // Baixar vem separado de rodar: se a rede falhar aqui, não é erro no código da pessoa.
  try {
    py = await carregar();
    const falhas = [];
    await py.loadPackagesFromImports(code, { errorCallback: m => falhas.push(m) });
    if (falhas.length) throw new Error(falhas.join(' '));
  } catch (err) {
    self.postMessage({ id, fase: 'falha', msg: String(err && err.message || err).slice(-400) });
    return;
  }
  try {
    py.setStdout({ batched: s => { out += s + '\n'; } });
    py.setStderr({ batched: s => { out += s + '\n'; } });
    self.postMessage({ id, fase: 'rodando' });
    const ns = py.globals.get('dict')();
    try {
      await py.runPythonAsync(code, { globals: ns });
    } finally {
      ns.destroy();
    }
    self.postMessage({ id, ok: true, out });
  } catch (err) {
    self.postMessage({ id, ok: false, out: out + limparErro(err && err.message || err) });
  }
};
