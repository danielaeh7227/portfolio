// Deck: slide navigation, scaling, and the speaker notes window.
// Keys: → / Space / PageDown next · ← / PageUp previous · Home / End · N notes · Esc home
{
  const stage = document.getElementById('stage');
  const slides = [...document.querySelectorAll('.slide')];
  const total = slides.length;
  const budget = +document.body.dataset.total || 30;
  let i = 0;

  // Number the slide labels automatically, e.g. "02"
  slides.forEach((s, n) => { const b = s.querySelector('.label b'); if (b) b.textContent = String(n + 1).padStart(2, '0'); });

  // Career timeline along the foot of About slides, as in the printed portfolio.
  // data-era on a slide picks which point is active (0 = 2004 ... 6 = Present).
  const ERAS = [
    ['2004', '品牌与媒体', 'Branding & Media'],
    ['2010', '广告', 'Advertising'],
    ['2015', '智能硬件', 'IoT'],
    ['2017', '增值服务', 'Value Added Services'],
    ['2019', '社交娱乐', 'Social Entertainment'],
    ['2021', '金融科技', 'Financial Technology'],
    ['Present', '产品', 'Product']
  ];
  slides.filter(s => s.dataset.era !== undefined).forEach(s => {
    const on = +s.dataset.era;
    const tl = document.createElement('div');
    tl.className = 'stl';
    tl.setAttribute('aria-hidden', 'true');
    ERAS.forEach(([y, zh, en], k) => {
      const pt = document.createElement('div');
      const last = k === ERAS.length - 1;
      pt.className = 'pt' + (k === on ? ' on' : '') + (last ? ' end' : '');
      if (!last) pt.style.left = `${(k / (ERAS.length - 1)) * 100}%`;
      const yy = document.createElement('span'); yy.className = 'y'; yy.textContent = y;
      const z = document.createElement('span'); z.className = 'z';
      const b = document.createElement('b'); b.textContent = zh;
      const i = document.createElement('i'); i.textContent = en;
      z.append(b, i); pt.append(yy, z); tl.append(pt);
    });
    s.append(tl);
  });

  // Fit the 1600 x 900 stage into the window
  const fit = () => { const k = Math.min(innerWidth / 1600, innerHeight / 900); stage.style.transform = `translate(-50%, -50%) scale(${k})`; };
  addEventListener('resize', fit); fit();

  // Find a slide from the hash: #5 or #wcp
  const fromHash = () => {
    const h = decodeURIComponent(location.hash.slice(1));
    if (!h) return 0;
    if (/^\d+$/.test(h)) return Math.min(Math.max(+h - 1, 0), total - 1);
    const n = slides.findIndex(s => s.dataset.id === h);
    return n < 0 ? 0 : n;
  };

  // What the notes window needs to show
  const state = () => {
    const s = slides[i];
    const left = slides.slice(i).reduce((a, x) => a + (+x.dataset.min || 0), 0);
    return {
      type: 'state', i, total, budget,
      title: s.dataset.title || '', min: +s.dataset.min || 0, left,
      notes: [...s.querySelectorAll('.notes p')].map(p => p.textContent.trim()),
      next: slides[i + 1] ? slides[i + 1].dataset.title : ''
    };
  };

  // Notes window link: direct window reference, plus a channel so a reloaded deck reconnects
  let win = null;
  let chan = null;
  try { chan = new BroadcastChannel('da-deck'); } catch (e) { chan = null; }
  const send = () => {
    const msg = state();
    try { if (win && !win.closed) win.postMessage(msg, '*'); } catch (e) {}
    try { chan && chan.postMessage(msg); } catch (e) {}
    renderOverlay(msg);
  };

  const go = (n, push) => {
    i = Math.min(Math.max(n, 0), total - 1);
    slides.forEach((s, k) => s.classList.toggle('on', k === i));
    document.getElementById('count').textContent = `${i + 1} / ${total}`;
    document.getElementById('bar').style.width = `${((i + 1) / total) * 100}%`;
    const id = slides[i].dataset.id || String(i + 1);
    if (push !== false) history.replaceState(null, '', '#' + id);
    send();
  };

  // In-page notes, used when a pop-up window is blocked
  const ovl = document.getElementById('ovl');
  function renderOverlay(m) {
    document.getElementById('oT').textContent = `${m.i + 1}. ${m.title} · about ${m.min} min`;
    document.getElementById('oL').textContent = `${m.left} min left`;
    const box = document.getElementById('oN');
    box.replaceChildren(...m.notes.map(t => { const p = document.createElement('p'); p.textContent = t; return p; }));
  }

  const openNotes = () => {
    if (win && !win.closed) { win.focus(); return; }
    try { win = window.open('notes.html', 'da-notes', 'popup,width=760,height=640'); } catch (e) { win = null; }
    if (!win) { ovl.classList.toggle('on'); return; }
    ovl.classList.remove('on');
  };

  // Messages from the notes window
  const onMsg = d => {
    if (!d || typeof d !== 'object') return;
    if (d.cmd === 'hello') send();
    if (d.cmd === 'next') go(i + 1);
    if (d.cmd === 'prev') go(i - 1);
    if (d.cmd === 'go' && Number.isInteger(d.i)) go(d.i);
  };
  addEventListener('message', e => { if (e.source === win) onMsg(e.data); });
  if (chan) chan.onmessage = e => onMsg(e.data);

  // Keys
  addEventListener('keydown', e => {
    if (e.metaKey || e.ctrlKey || e.altKey) return;
    const k = e.key;
    if (['ArrowRight', 'PageDown', ' ', 'Enter'].includes(k)) { e.preventDefault(); go(i + 1); }
    else if (['ArrowLeft', 'PageUp', 'Backspace'].includes(k)) { e.preventDefault(); go(i - 1); }
    else if (k === 'Home') go(0);
    else if (k === 'End') go(total - 1);
    else if (k === 'n' || k === 'N') openNotes();
    else if (k === 'Escape') { if (ovl.classList.contains('on')) ovl.classList.remove('on'); else location.href = 'index.html'; }
  });

  // Buttons and swipe
  document.getElementById('prev').addEventListener('click', () => go(i - 1));
  document.getElementById('next').addEventListener('click', () => go(i + 1));
  document.getElementById('notesBtn').addEventListener('click', openNotes);
  let x0 = null;
  addEventListener('touchstart', e => { x0 = e.touches[0].clientX; }, { passive: true });
  addEventListener('touchend', e => { if (x0 === null) return; const dx = e.changedTouches[0].clientX - x0; if (Math.abs(dx) > 50) go(i + (dx < 0 ? 1 : -1)); x0 = null; });

  // Show controls while the mouse moves
  const ctrl = document.getElementById('ctrl');
  let hideT = 0;
  addEventListener('mousemove', () => { ctrl.classList.add('show'); clearTimeout(hideT); hideT = setTimeout(() => ctrl.classList.remove('show'), 2500); });

  addEventListener('hashchange', () => go(fromHash(), false));
  go(fromHash(), false);
}
