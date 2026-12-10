// Cloudflare Worker for the portfolio.
// Serves the static site in /public. If the secrets SITE_USER and SITE_PASSWORD
// are set, visitors must sign in first (like a private prototype link).
// Without those secrets, the site is open to anyone with the URL.
//
//   npx wrangler secret put SITE_USER
//   npx wrangler secret put SITE_PASSWORD

const COOKIE = 'da_session';

async function token(env) {
  const data = new TextEncoder().encode(`${env.SITE_USER}:${env.SITE_PASSWORD}:portfolio`);
  const hash = await crypto.subtle.digest('SHA-256', data);
  return [...new Uint8Array(hash)].map(b => b.toString(16).padStart(2, '0')).join('');
}

function signInPage(error = '') {
  return new Response(`<!DOCTYPE html><html lang="en"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1"><title>Sign in · Ang Eng Hoo, Daniel</title>
<style>
body{margin:0;min-height:100vh;display:grid;place-items:center;background:#fff;color:#141414;font:16px/1.5 Inter,system-ui,sans-serif}
form{width:min(360px,calc(100vw - 32px));border:1px solid #e6e6e6;border-radius:12px;padding:28px}
h1{font:700 32px Georgia,serif;margin:0 0 4px}p{margin:0 0 18px;color:#5c5c5c;font-size:14px}
label{display:block;font-weight:600;font-size:14px;margin:12px 0 6px}
input{width:100%;box-sizing:border-box;font:16px Inter,sans-serif;padding:10px 12px;border:1px solid #ccc;border-radius:8px}
button{margin-top:18px;width:100%;min-height:44px;border:0;border-radius:999px;background:#141414;color:#fff;font:600 15px Inter,sans-serif;cursor:pointer}
.err{color:#d62a2a;margin-top:12px}
</style></head><body><form method="post" action="/signin">
<h1>Sign in</h1><p>Portfolio review · Ang Eng Hoo, Daniel</p>
<label for="u">Username</label><input id="u" name="username" autocomplete="username" required>
<label for="p">Password</label><input id="p" name="password" type="password" autocomplete="current-password" required>
<button type="submit">Sign in</button>${error ? `<p class="err">${error}</p>` : ''}
</form></body></html>`, { status: error ? 401 : 200, headers: { 'content-type': 'text/html; charset=utf-8' } });
}

export default {
  async fetch(request, env) {
    const gated = env.SITE_USER && env.SITE_PASSWORD;
    if (!gated) return env.ASSETS.fetch(request);

    const url = new URL(request.url);
    const expected = await token(env);

    if (url.pathname === '/signin' && request.method === 'POST') {
      const form = await request.formData();
      if (form.get('username') === env.SITE_USER && form.get('password') === env.SITE_PASSWORD) {
        return new Response(null, {
          status: 303,
          headers: { location: '/', 'set-cookie': `${COOKIE}=${expected}; Path=/; HttpOnly; Secure; SameSite=Lax; Max-Age=604800` }
        });
      }
      return signInPage('Wrong username or password.');
    }

    if (url.pathname === '/signout') {
      return new Response(null, { status: 303, headers: { location: '/', 'set-cookie': `${COOKIE}=; Path=/; Max-Age=0` } });
    }

    const cookie = request.headers.get('cookie') || '';
    if (cookie.split(/;\s*/).includes(`${COOKIE}=${expected}`)) return env.ASSETS.fetch(request);
    return signInPage();
  }
};
