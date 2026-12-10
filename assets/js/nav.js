// Keep the site in one tab: links to the site's own pages (Intro, Showcases, Home) open
// in place instead of a new tab. Links to other sites (LinkedIn, Vimeo…) still open
// outside, and Ctrl/Cmd-click still opens a new tab when you want one.
{
  const own = a => {
    if (!a || a.target === '_blank' || a.hasAttribute('download')) return false;
    const href = a.getAttribute('href') || '';
    if (!href || href.startsWith('#') || /^[a-z][a-z0-9+.-]*:/i.test(href) || href.startsWith('//')) return false;
    return /\.html(#|$)/.test(href);
  };
  addEventListener('click', e => {
    if (e.defaultPrevented || e.button !== 0 || e.metaKey || e.ctrlKey || e.shiftKey || e.altKey) return;
    const a = e.target.closest && e.target.closest('a[href]');
    if (!own(a)) return;
    e.preventDefault();
    e.stopImmediatePropagation();
    location.assign(a.href);
  }, true);
}
