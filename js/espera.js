// O gesto de quem espera: se a pessoa fica um bom tempo sem mexer na tela, o bicho dá um oi e volta a ficar quieto.
// Um gesto curto, sem som, com intervalo cada vez maior e no máximo três por tela. Não aparece para quem pede menos movimento,
// com a aba escondida, com uma janela aberta por cima, com o bicho fora da tela nem enquanto a pessoa digita, clica ou rola.
(() => {
  const SINAIS = ['pointerdown', 'pointermove', 'keydown', 'wheel', 'touchstart'], DURA = 2600, VEZES = 3;
  const parado = () => matchMedia('(prefers-reduced-motion: reduce)').matches || document.documentElement.classList.contains('calmo');
  const aVista = el => { const r = el.getBoundingClientRect(); return r.height > 0 && r.bottom > 0 && r.top < innerHeight - 60; };
  // O bicho atento: inclina o corpo para a opção que a pessoa marca e fica ocupado enquanto o código roda. Uma vez só e sem som.
  // A tela é redesenhada a cada clique: o lugar da opção é lido antes, e o bicho é procurado depois do redesenho.
  let quemEspera = null, olhou = 0;
  const gesto = (id, b, quadros, tempo) => {
    if (!b || !b.isConnected || !b.animate || !aVista(b) || parado() || document.hidden) return null;
    const a = b.animate(quadros, { composite: 'add', ...tempo }); // soma com o que o bicho já estiver fazendo
    a.id = id; return a;
  };
  const olhar = o => requestAnimationFrame(() => {
    const b = quemEspera; if (!b || performance.now() - olhou < 250) return;
    olhou = performance.now();
    const r = b.getBoundingClientRect(), lado = o.left + o.width / 2 < r.left + r.width / 2 ? -1 : 1;
    const rotate = `${lado * (4 + Math.min(4, Math.max(0, (o.top - r.top) / 120)))}deg`; // quanto mais embaixo está a opção, mais ele se inclina
    gesto('olha', b, [{ rotate: '0deg' }, { rotate, offset: 0.22 }, { rotate, offset: 0.68 }, { rotate: '0deg' }], { duration: 1100, easing: 'ease-in-out' });
  });
  const marcou = (e, sel) => { const o = e.target.closest && e.target.closest(sel); if (o && !o.disabled && !e.target.closest('dialog, [role=dialog]')) olhar(o.getBoundingClientRect()); };
  document.addEventListener('click', e => marcou(e, 'button.opt, button.opcao, [role=radio]'), true);
  document.addEventListener('change', e => { if (e.target.matches && e.target.matches('input[type=radio], input[type=checkbox]')) marcou(e, 'label, input'); }, true);
  // Enquanto a promessa não responde, o bicho trabalha junto (no máximo 4,5 segundos).
  window.trabalhando = (promessa, onde) => {
    let a = null, fim = false;
    requestAnimationFrame(() => { if (!fim) a = gesto('trabalha', document.querySelector(onde), [{ rotate: '-2.5deg' }, { rotate: '2.5deg' }], { duration: 320, direction: 'alternate', easing: 'ease-in-out', iterations: 14 }); });
    Promise.resolve(promessa).catch(() => {}).then(() => { fim = true; if (a) a.cancel(); });
    return promessa;
  };
  let soltarAnterior = null;
  window.gestoDeEspera = (el, texto, acenar = null) => {
    if (soltarAnterior) soltarAnterior(); // a tela é redesenhada inteira: só um bicho espera por vez
    quemEspera = el;
    if (!el) return;
    let feitos = 0, tempo = null, ultimo = 0;
    const base = window.ESPERA_MS || 45000; // os testes encurtam a espera
    const marcar = () => { clearTimeout(tempo); if (feitos < VEZES) tempo = setTimeout(vez, base * 2 ** feitos); else soltar(); };
    const mexeu = () => { if (!el.isConnected) { soltar(); return; } if (Date.now() - ultimo < 500) return; ultimo = Date.now(); marcar(); };
    const soltar = () => { clearTimeout(tempo); SINAIS.forEach(s => removeEventListener(s, mexeu, true)); };
    function vez() {
      if (!el.isConnected) { soltar(); return; }
      if (document.hidden || parado() || document.querySelector('dialog[open], [aria-modal=true], .pop') || !aVista(el)) { marcar(); return; }
      feitos++;
      const oi = document.createElement('span'); oi.className = 'oi'; oi.setAttribute('aria-hidden', 'true'); oi.textContent = texto;
      el.append(oi); el.classList.add('acena'); if (acenar) acenar();
      setTimeout(() => { oi.remove(); el.classList.remove('acena'); }, DURA);
      marcar();
    }
    SINAIS.forEach(s => addEventListener(s, mexeu, { passive: true, capture: true }));
    soltarAnterior = soltar; marcar();
  };
})();
