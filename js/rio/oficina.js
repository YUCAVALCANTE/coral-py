// Coral.py, trilha do rio: o Python das missões, fora da página (worker). Baixa o Pyodide 0.27.2 (Python 3.12) do jsDelivr
// só quando alguém abre uma etapa de código, e entrega o programa ao conferidor (js/rio/provas.py), o mesmo que o CI usa.
importScripts('https://cdn.jsdelivr.net/pyodide/v0.27.2/full/pyodide.js');

let pronto = null;
const carregar = () => (pronto = pronto || (async () => {
  const [py, fonte] = await Promise.all([loadPyodide(), fetch('provas.py').then(r => { if (!r.ok) throw new Error('provas.py ' + r.status); return r.text(); })]);
  py.FS.writeFile('/home/pyodide/provas.py', fonte);
  return py;
})().catch(e => { pronto = null; throw e; }));

self.onmessage = async e => {
  const { id, pedido, pacotes = [] } = e.data;
  try {
    const py = await carregar();
    if (pacotes.length) { // o import antes da corrida: ele demora, e não pode contar como tempo do programa
      self.postMessage({ id, fase: 'pacotes' });
      await py.loadPackage(pacotes);
      py.runPython('import ' + pacotes.join(', '));
    }
    if (!pedido) { py.runPython('import provas'); self.postMessage({ id, fase: 'fim', r: null }); return; }
    self.postMessage({ id, fase: 'rodando' });
    const r = py.pyimport('provas').atender(JSON.stringify(pedido));
    self.postMessage({ id, fase: 'fim', r: JSON.parse(r) });
  } catch (err) {
    self.postMessage({ id, fase: 'falha', msg: String(err && err.message || err).slice(-400) });
  }
};
