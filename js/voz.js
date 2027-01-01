// Coral.py: a voz do bicho, calculada na hora com Web Audio, sem arquivo. Tem controle próprio nos ajustes, separado dos sons
// do jogo. Toca quando a pessoa termina uma lição ou clica no bicho; nunca sozinha.
(() => {
  let ligada = true, a = null, saida = null;
  const vozLigada = () => ligada;
  function ligarVoz(v) { ligada = !!v; }

  const vezes = (n, f) => { for (let i = 0; i < n; i++) f(i); };
  function falar(t) {
    const sopro = (t, d, v, f, { ate = f, q = 1, ataque = 0.01, tipo = 'bandpass' } = {}) => {
      const n = Math.ceil(a.sampleRate * d), b = a.createBuffer(1, n, a.sampleRate), x = b.getChannelData(0); for (let i = 0; i < n; i++) x[i] = Math.random() * 2 - 1;
      const s = a.createBufferSource(), k = a.createBiquadFilter(), g = a.createGain(); s.buffer = b; k.type = tipo; k.Q.value = q; k.frequency.setValueAtTime(f, t); k.frequency.exponentialRampToValueAtTime(ate, t + d);
      g.gain.setValueAtTime(0.0001, t); g.gain.linearRampToValueAtTime(v, t + ataque); g.gain.exponentialRampToValueAtTime(0.0001, t + d);
      s.connect(k).connect(g).connect(saida); s.start(t);
    };
    sopro(t, .9, .6, 5200, { ate: 6800, q: .8, ataque: .18 }); vezes(3, i => sopro(t + 1 + i * .09, .04, .5, 4200, { q: 2 })); return 1.3;
  }
  let ultima = 0;
  function vozDoBicho() {
    if (!ligada || document.hidden || performance.now() - ultima < 900) return;
    try {
      if (!a) { a = new (window.AudioContext || window.webkitAudioContext)(); saida = a.createGain(); saida.gain.value = 0.13; saida.connect(a.destination); }
      if (a.state === 'suspended') a.resume();
      ultima = performance.now(); falar(a.currentTime + 0.02);
    } catch { /* sem áudio, sem problema */ }
  }
  window.VozDoBicho = { falar: vozDoBicho, ligar: ligarVoz, ligada: vozLigada };
})();
