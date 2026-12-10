// Showcases: page navigation, two-layer in/out animation, parallax and the speaker notes window.
// Keys: → / Space / PageDown next · ← / PageUp previous · Home / End · P speaker notes · N Q&A notes · Esc home
{
  const stage = document.getElementById('stage');
  const pages = [...document.querySelectorAll('.ps')];
  const total = pages.length;
  // Pages can be grouped (data-group, e.g. one case study each): moving stays inside the group
  const grp = n => (pages[n] && pages[n].dataset.group) || '';
  const range = n => { const g = grp(n); if (!g) return [0, total - 1]; let a = n, b = n; while (a > 0 && grp(a - 1) === g) a--; while (b < total - 1 && grp(b + 1) === g) b++; return [a, b]; };
  const budget = +document.body.dataset.total || 30;
  const still = matchMedia('(prefers-reduced-motion: reduce)');
  let i = -1;

  // Fit the 1920 x 1080 Keynote frame into the window
  const fit = () => {
    const k = Math.min(innerWidth / 1920, innerHeight / 1080);
    stage.style.transform = `translate(-50%, -50%) scale(${k})`;
  };
  addEventListener('resize', fit); fit();

  // Match each text line to its width in the Keynote. Justified lines get word spacing,
  // other lines letter spacing, so the layout holds with Helvetica, Arial or anything else.
  const fitText = () => {
    document.querySelectorAll('.txt .l').forEach(l => {
      const target = +l.dataset.w;
      if (!target) return;
      const just = l.classList.contains('j');
      l.style.letterSpacing = just ? `calc(var(--ls) * 1px)` : '0px';
      l.style.wordSpacing = '0px';
      const w = l.offsetWidth;
      const t = l.textContent;
      if (just) {
        const gaps = (t.match(/ /g) || []).length;
        if (gaps) l.style.wordSpacing = `${(target - w) / gaps}px`;
      } else if (t.length > 1) {
        l.style.letterSpacing = `${Math.max(-1, (target - w) / t.length)}px`;
      }
    });
  };
  fitText();
  if (document.fonts && document.fonts.ready) document.fonts.ready.then(fitText);

  // Find a page from the hash: #5 or #wcp
  const fromHash = () => {
    const h = decodeURIComponent(location.hash.slice(1));
    if (!h) return 0;
    if (/^\d+$/.test(h)) return Math.min(Math.max(+h - 1, 0), total - 1);
    const n = pages.findIndex(s => s.dataset.id === h);
    return n < 0 ? 0 : n;
  };

  // What the notes window needs to show
  const state = () => {
    const s = pages[i];
    const [ga, gb] = range(i);
    const left = pages.slice(i, gb + 1).reduce((a, x) => a + (+x.dataset.min || 0), 0);
    return {
      type: 'state', i: i - ga, total: gb - ga + 1, budget,
      title: s.dataset.title || '', min: +s.dataset.min || 0, left,
      notes: [...s.querySelectorAll('.notes p')].map(p => p.textContent.trim()),
      next: i < gb ? pages[i + 1].dataset.title : ''
    };
  };

  // Notes window link: direct window reference, plus a channel so a reloaded page reconnects
  let win = null;
  let chan = null;
  try { chan = new BroadcastChannel('da-deck'); } catch (e) { chan = null; }
  const send = () => {
    const msg = state();
    try { if (win && !win.closed) win.postMessage(msg, '*'); } catch (e) {}
    try { chan && chan.postMessage(msg); } catch (e) {}
    if (ovlMode === 'speaker') renderOverlay(msg);
  };

  // Page change: the old page animates out while the new one animates in
  // Page change: the old page animates out while the new one animates in.
  // Pressing fast is safe: only one page can be leaving at a time, a pending entrance is
  // cancelled when you move on, and quick presses skip the exit so pages never stack up.
  const outT = new WeakMap();
  let enterT = 0, enterRaf = 0, lastGo = 0;
  const go = (n, push) => {
    n = Math.min(Math.max(n, 0), total - 1);
    if (n === i) return;
    const now = performance.now();
    const quick = now - lastGo < 450;
    lastGo = now;
    clearTimeout(enterT);
    cancelAnimationFrame(enterRaf);
    const old = pages[i];
    // clear every page except the one we're leaving
    pages.forEach(p => {
      if (p === old) return;
      clearTimeout(outT.get(p));
      p.classList.remove('on', 'out');
    });
    stage.style.setProperty('--dir', n > i ? 1 : -1);
    const animate = !still.matches && !quick;
    if (old) {
      old.classList.remove('on');
      clearTimeout(outT.get(old));
      if (animate) {
        old.classList.add('out');
        outT.set(old, setTimeout(() => old.classList.remove('out'), 1300));
      } else {
        old.classList.remove('out');
      }
    }
    i = n;
    const cur = pages[i];
    const enter = () => { enterRaf = requestAnimationFrame(() => { if (pages[i] === cur) cur.classList.add('on'); }); };
    // let the outgoing page start leaving before the new one arrives
    if (old && animate) enterT = setTimeout(enter, 220); else enter();
    const [ra, rb] = range(i);
    document.getElementById('count').textContent = `${i - ra + 1} / ${rb - ra + 1}`;
    document.querySelectorAll('[data-jump]').forEach(t => t.setAttribute('aria-selected', String(grp(i) === t.dataset.jump)));
    if (push !== false) history.replaceState(null, '', '#' + (cur.dataset.id || i + 1));
    send();
  };

  // Steps run straight through both cases. From the notes window, stepping past either end
  // of the deck opens the page before or after it (data-prev / data-next on <body>).
  const step = (d, fromNotes) => {
    const n = i + d, to = n < 0 ? document.body.dataset.prev : n > total - 1 ? document.body.dataset.next : null;
    if (n >= 0 && n <= total - 1) go(n);
    else if (fromNotes && to) location.href = to;
  };

  // Parallax: components drift with the pointer, nearer ones more
  let tx = 0, ty = 0, raf = 0;
  const apply = () => { raf = 0; stage.style.setProperty('--mx', tx.toFixed(1)); stage.style.setProperty('--my', ty.toFixed(1)); };
  addEventListener('pointermove', e => {
    if (still.matches || e.pointerType === 'touch') return;
    tx = (e.clientX / innerWidth - 0.5) * -28;
    ty = (e.clientY / innerHeight - 0.5) * -20;
    if (!raf) raf = requestAnimationFrame(apply);
  });
  document.addEventListener('pointerleave', () => { tx = ty = 0; if (!raf) raf = requestAnimationFrame(apply); });

  // In-page notes, used when a pop-up window is blocked
  const ovl = document.getElementById('ovl');
  function renderOverlay(m) {
    document.getElementById('oT').textContent = `${m.i + 1}. ${m.title} · about ${m.min} min`;
    document.getElementById('oL').textContent = `${Math.round(m.left * 10) / 10} min left`;
    const box = document.getElementById('oN');
    box.replaceChildren(window.DA_points(m.notes.length ? m.notes : ['No notes for this page.']));
  }

  // P opens the speaker notes window; N switches it to the Q&A notes.
  // If the browser blocks pop-ups, the same notes show in a panel on this page instead.
  let ovlMode = 'speaker';
  const showOverlay = mode => {
    if (ovl.classList.contains('on') && ovlMode === mode) { ovl.classList.remove('on'); return; }
    ovlMode = mode;
    ovl.classList.toggle('qa', mode === 'qa');
    if (mode === 'qa' && window.DA_renderQA) {
      document.getElementById('oT').textContent = 'Q&A notes';
      document.getElementById('oL').textContent = 'P for speaker notes';
      window.DA_renderQA(document.getElementById('oN'));
    } else renderOverlay(state());
    ovl.classList.add('on');
  };
  const openNotes = (mode = 'speaker') => {
    let w = null;
    try { w = window.open('notes.html#' + mode, 'da-notes', 'popup,width=760,height=680'); } catch (e) { w = null; }
    if (!w) { showOverlay(mode); return; }
    win = w;
    ovl.classList.remove('on');
    try { w.focus(); } catch (e) {}
    setTimeout(send, 300);
  };

  // Messages from the notes window
  const onMsg = d => {
    if (!d || typeof d !== 'object') return;
    if (d.cmd === 'hello') send();
    if (d.cmd === 'next') step(1, true);
    if (d.cmd === 'prev') step(-1, true);
    if (d.cmd === 'go' && Number.isInteger(d.i)) go(d.i);
  };
  addEventListener('message', e => {
    // The notes window, including one opened from another page of the site before this one loaded
    if (e.source !== win && !(e.origin === location.origin && e.data && e.data.from === 'notes')) return;
    win = e.source; onMsg(e.data);
  });
  if (chan) chan.onmessage = e => onMsg(e.data);

  // Keys
  addEventListener('keydown', e => {
    if (e.metaKey || e.ctrlKey || e.altKey) return;
    const k = e.key;
    if (['ArrowRight', 'ArrowDown', 'PageDown', ' ', 'Enter'].includes(k)) { e.preventDefault(); step(1); }
    else if (['ArrowLeft', 'ArrowUp', 'PageUp', 'Backspace'].includes(k)) { e.preventDefault(); step(-1); }
    else if (k === 'Home') go(range(i)[0]);
    else if (k === 'End') go(range(i)[1]);
    else if (k === 'p' || k === 'P') openNotes('speaker');
    else if (k === 'n' || k === 'N') openNotes('qa');
    else if (k === 'Escape') { if (ovl.classList.contains('on')) ovl.classList.remove('on'); else location.href = 'index.html'; }
  });

  // Buttons, swipe and wheel
  document.getElementById('prev').addEventListener('click', () => step(-1));
  document.getElementById('next').addEventListener('click', () => step(1));
  // Tabs that jump to a group (e.g. Case 1 / Case 2)
  document.querySelectorAll('[data-jump]').forEach(t => t.addEventListener('click', () => {
    const n = pages.findIndex((p, k) => grp(k) === t.dataset.jump);
    if (n >= 0) go(n);
  }));
  document.getElementById('notesBtn').addEventListener('click', () => openNotes('speaker'));
  const qaBtn = document.getElementById('qaBtn');
  if (qaBtn) qaBtn.addEventListener('click', () => openNotes('qa'));
  let x0 = null;
  addEventListener('touchstart', e => { x0 = e.touches[0].clientX; }, { passive: true });
  addEventListener('touchend', e => { if (x0 === null) return; const dx = e.changedTouches[0].clientX - x0; if (Math.abs(dx) > 50) step(dx < 0 ? 1 : -1); x0 = null; });
  let wheelLock = 0;
  addEventListener('wheel', e => {
    if (Math.abs(e.deltaY) < 30 || Date.now() < wheelLock) return;
    wheelLock = Date.now() + 700;
    step(e.deltaY > 0 ? 1 : -1);
  }, { passive: true });

  // Show controls while the mouse moves
  const ctrl = document.getElementById('ctrl');
  let hideT = 0;
  addEventListener('mousemove', () => { ctrl.classList.add('show'); clearTimeout(hideT); hideT = setTimeout(() => ctrl.classList.remove('show'), 2500); });

  addEventListener('hashchange', () => go(fromHash(), false));
  go(fromHash(), false);
}
