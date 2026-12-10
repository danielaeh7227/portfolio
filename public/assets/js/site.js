// Renders content.js into the page and wires up the gallery viewer and speaker notes.
{
  const P = window.PORTFOLIO || { flashback: [], galleries: {}, notes: {} };
  const esc = s => String(s).replace(/[&<>"']/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]));
  const withImg = P.flashback.filter(f => f.img);

  // Hero timeline pins
  const pins = document.getElementById('pins');
  if (pins) pins.innerHTML = withImg.map(f =>
    `<a class="pin" href="#flashback"><img src="${esc(f.img)}" alt="${esc(f.title)}"><i>${esc(f.year)}</i><b>${esc(f.title)}</b></a>`).join('');

  // Flashback rail
  const track = document.getElementById('track');
  if (track) track.innerHTML = P.flashback.map((f, i) =>
    `<article class="fcard">${f.img ? `<img src="${esc(f.img)}" alt="${esc(f.title)}" data-fi="${i}" loading="lazy">` : '<div class="ph">myBen</div>'}` +
    `<div class="t"><i>${esc(f.year)}</i><h3>${esc(f.title)}</h3><p>${esc(f.text)}</p></div></article>`).join('');
  const step = d => { const c = track.querySelector('.fcard'); track.scrollBy({ left: d * ((c ? c.offsetWidth : 300) + 16), behavior: 'smooth' }); };
  document.getElementById('prev')?.addEventListener('click', () => step(-1));
  document.getElementById('next')?.addEventListener('click', () => step(1));

  // Case galleries
  document.querySelectorAll('.gal').forEach(g => {
    const set = P.galleries[g.dataset.set] || [];
    g.innerHTML = set.map((x, i) =>
      `<figure><img src="${esc(x.img)}" alt="${esc(x.caption)}" data-set="${esc(g.dataset.set)}" data-i="${i}" loading="lazy"><figcaption>${esc(x.caption)}</figcaption></figure>`).join('');
  });

  // Lightbox
  const lb = document.getElementById('lb'), lbi = document.getElementById('lbi'), lbc = document.getElementById('lbc');
  let cur = [], ci = 0;
  const show = () => { lbi.src = cur[ci].img; lbi.alt = cur[ci].caption; lbc.textContent = cur[ci].caption; };
  const open = (list, i) => { cur = list; ci = Math.max(0, i); show(); lb.classList.add('on'); lb.querySelector('.x').focus(); };
  const close = () => lb.classList.remove('on');
  const move = d => { ci = (ci + d + cur.length) % cur.length; show(); };
  const flist = withImg.map(f => ({ img: f.img, caption: `${f.year} · ${f.title}` }));
  document.addEventListener('click', e => {
    const im = e.target.closest('img');
    if (!im) return;
    if (im.dataset.set) open(P.galleries[im.dataset.set], +im.dataset.i);
    else if (im.dataset.fi !== undefined) { const f = P.flashback[+im.dataset.fi]; open(flist, flist.findIndex(x => x.img === f.img)); }
  });
  lb.querySelector('.x').addEventListener('click', close);
  lb.querySelector('.l').addEventListener('click', () => move(-1));
  lb.querySelector('.r').addEventListener('click', () => move(1));
  lb.addEventListener('click', e => { if (e.target === lb) close(); });

  // Speaker notes: press N, or the Notes button in the footer
  const notes = document.getElementById('notes'), nx = document.getElementById('nx'), nt = document.getElementById('nt');
  const secs = [...document.querySelectorAll('section[id]')].filter(s => P.notes[s.id]);
  let active = secs[0];
  const fill = () => {
    if (!active) return;
    const h = active.querySelector('h2');
    nt.textContent = 'Speaker notes · ' + (h ? h.textContent : 'Introduction');
    nx.textContent = P.notes[active.id];
  };
  const io = new IntersectionObserver(es => es.forEach(en => { if (en.isIntersecting) { active = en.target; fill(); } }), { rootMargin: '-40% 0px -55% 0px' });
  secs.forEach(s => io.observe(s));
  const toggle = () => { notes.classList.toggle('on'); fill(); };
  document.getElementById('nb')?.addEventListener('click', toggle);
  document.addEventListener('keydown', e => {
    if (lb.classList.contains('on')) {
      if (e.key === 'Escape') close();
      if (e.key === 'ArrowLeft') move(-1);
      if (e.key === 'ArrowRight') move(1);
      return;
    }
    if (e.target.closest('input, textarea')) return;
    if (e.key === 'n' || e.key === 'N') toggle();
  });
  fill();
}
