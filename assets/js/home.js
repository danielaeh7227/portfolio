// Home page tabs (Intro). Remembers the last tab in the URL hash.
{
  const tabs = [...document.querySelectorAll('[role=tab]')];
  const select = (tab, focus) => {
    tabs.forEach(t => {
      const on = t === tab;
      t.setAttribute('aria-selected', on);
      t.tabIndex = on ? 0 : -1;
      document.getElementById(t.getAttribute('aria-controls')).hidden = !on;
    });
    if (focus) tab.focus();
    history.replaceState(null, '', '#' + tab.id.slice(2));
  };
  tabs.forEach((t, i) => {
    t.addEventListener('click', () => select(t));
    t.addEventListener('keydown', e => {
      if (e.key === 'ArrowRight') select(tabs[(i + 1) % tabs.length], true);
      if (e.key === 'ArrowLeft') select(tabs[(i - 1 + tabs.length) % tabs.length], true);
    });
  });
  const start = document.getElementById('t-' + location.hash.slice(1));
  if (start) select(start);
}

// Presenting from the home page: P opens the speaker notes window, N switches it to the Q&A notes.
// The window keeps following you into the Intro, Case studies and Portfolio pages.
{
  const HOME = {
    type: 'state', home: true, i: 0, total: 1, budget: 45, min: 0.5, left: 0.5,
    title: 'Home',
    notes: [
      'Hi Annie, hi Karthik, thanks for having me. I’ve put together a short walkthrough: a quick intro, then two case studies.',
      'Plan: Intro (about 2 minutes), then the case studies: pick Case 1 or Case 2 with the tabs at the top. Close with keep, maintain, build for UOB TMRW (press N for the Q&A notes).',
      'Press → to start the Intro. Press N any time for the Q&A notes, and P to come back to these speaker notes.'
    ],
    next: 'Intro (press →)'
  };
  let win = null, chan = null;
  try { chan = new BroadcastChannel('da-deck'); } catch (e) { chan = null; }
  const send = () => {
    try { if (win && !win.closed) win.postMessage(HOME, '*'); } catch (e) {}
    try { chan && chan.postMessage(HOME); } catch (e) {}
  };
  // Right arrow in the notes window starts the Intro slides; the notes follow
  const onMsg = d => { if (!d) return; if (d.cmd === 'hello') send(); if (d.cmd === 'next') location.href = 'intro.html'; };
  addEventListener('message', e => {
    // The notes window, including one opened from another page of the site before this one loaded
    if (e.source !== win && !(e.origin === location.origin && e.data && e.data.from === 'notes')) return;
    win = e.source; onMsg(e.data);
  });
  if (chan) chan.onmessage = e => onMsg(e.data);

  // In-page panel, used when the browser blocks the pop-up window
  const ovl = document.getElementById('ovl');
  let mode = '';
  const panel = m => {
    if (!ovl) return;
    if (ovl.classList.contains('on') && mode === m) { ovl.classList.remove('on'); return; }
    mode = m;
    const body = document.getElementById('oN');
    document.getElementById('oT').textContent = m === 'qa' ? 'Q&A notes' : 'Speaker notes · Home';
    document.getElementById('oL').textContent = m === 'qa' ? 'P for speaker notes · Esc to close' : 'N for Q&A · Esc to close';
    if (m === 'qa' && window.DA_renderQA) window.DA_renderQA(body);
    else body.replaceChildren(window.DA_points(HOME.notes));
    ovl.classList.add('on');
  };
  const open = m => {
    let w = null;
    try { w = window.open('notes.html#' + m, 'da-notes', 'popup,width=760,height=680'); } catch (e) { w = null; }
    if (!w) { panel(m); return; }
    win = w;
    try { w.focus(); } catch (e) {}
    setTimeout(send, 300);
  };
  addEventListener('keydown', e => {
    if (e.metaKey || e.ctrlKey || e.altKey || /input|textarea|select/i.test(e.target.tagName)) return;
    if (e.key === 'p' || e.key === 'P') open('speaker');
    else if (e.key === 'n' || e.key === 'N') open('qa');
    else if (e.key === 'Escape' && ovl) ovl.classList.remove('on');
  });
  send();
}
