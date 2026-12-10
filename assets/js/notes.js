// Speaker notes window. Follows the portfolio, and can move it with the arrow keys or buttons.
{
  const $ = id => document.getElementById(id);
  let chan = null;
  try { chan = new BroadcastChannel('da-deck'); } catch (e) { chan = null; }

  // Talk to the deck that opened this window; if it was reloaded or closed, use the channel instead
  const tell = cmd => {
    let sent = false;
    try { if (window.opener && !window.opener.closed) { window.opener.postMessage(cmd, '*'); sent = true; } } catch (e) {}
    if (!sent) { try { chan && chan.postMessage(cmd); } catch (e) {} }
  };

  const fmt = n => (Math.round(n * 10) / 10).toString();
  const render = m => {
    if (!m || m.type !== 'state') return;
    $('num').textContent = `${m.i + 1}/${m.total}`;
    $('title').textContent = m.title;
    $('min').textContent = `about ${fmt(m.min)} min`;
    $('left').textContent = `${fmt(m.left)} min left`;
    $('next').textContent = m.next || 'End of portfolio';
    $('notes').replaceChildren(...(m.notes.length ? m.notes : ['No notes for this page.']).map(t => {
      const p = document.createElement('p'); p.textContent = t; return p;
    }));
    document.title = `${m.i + 1}. ${m.title} · Speaker notes`;
  };

  addEventListener('message', e => { if (e.source === window.opener) render(e.data); });
  if (chan) chan.onmessage = e => render(e.data);

  // Elapsed timer, kept across reloads of this window
  let t0 = Date.now();
  try { t0 = +sessionStorage.getItem('da-t0') || t0; sessionStorage.setItem('da-t0', t0); } catch (e) {}
  const tick = () => {
    const s = Math.floor((Date.now() - t0) / 1000);
    $('elapsed').textContent = `${String(Math.floor(s / 60)).padStart(2, '0')}:${String(s % 60).padStart(2, '0')}`;
  };
  setInterval(tick, 1000); tick();
  $('reset').addEventListener('click', () => { t0 = Date.now(); try { sessionStorage.setItem('da-t0', t0); } catch (e) {} tick(); });

  $('prev').addEventListener('click', () => tell({ cmd: 'prev' }));
  $('fwd').addEventListener('click', () => tell({ cmd: 'next' }));
  addEventListener('keydown', e => {
    if (['ArrowRight', 'PageDown', ' '].includes(e.key)) { e.preventDefault(); tell({ cmd: 'next' }); }
    if (['ArrowLeft', 'PageUp'].includes(e.key)) { e.preventDefault(); tell({ cmd: 'prev' }); }
  });

  tell({ cmd: 'hello' });
}
