// Cloudflare Pages Functions edge middleware.
//
// Purpose: short-URL rewrites for the dedicated Lounge subdomain.
// `lounge.thenextcigar.com/login` → serves `/lounge/login/` without changing the URL bar.
//
// Why a middleware and not `_redirects`?
// Cloudflare Pages does not reliably honor cross-subdomain 200 rewrites in
// `_redirects` for static projects. A Functions middleware is evaluated for
// every request on every custom domain and is the supported path for this.
//
// Anything on the apex (thenextcigar.com) passes straight through.

const SUBDOMAIN = "lounge.thenextcigar.com";

// Exact-path → canonical-path mapping for the subdomain.
// Both with-trailing-slash and without-trailing-slash variants are listed so
// either form works for a member who types the URL manually.
const ROUTES: Record<string, string> = {
  "/": "/lounge/app/",
  "/login": "/lounge/login/",
  "/login/": "/lounge/login/",
  "/signup": "/lounge/signup/",
  "/signup/": "/lounge/signup/",
  "/map": "/lounge/app/map/",
  "/map/": "/lounge/app/map/",
  "/members": "/lounge/app/directory/",
  "/members/": "/lounge/app/directory/",
  "/directory": "/lounge/app/directory/",
  "/directory/": "/lounge/app/directory/",
  "/travel": "/lounge/app/travel/",
  "/travel/": "/lounge/app/travel/",
  "/inbox": "/lounge/app/inbox/",
  "/inbox/": "/lounge/app/inbox/",
  "/profile": "/lounge/app/profile/",
  "/profile/": "/lounge/app/profile/",
  "/messages": "/lounge/app/messages/",
  "/messages/": "/lounge/app/messages/",
  "/welcome": "/lounge/app/welcome/",
  "/welcome/": "/lounge/app/welcome/",
  "/admin": "/lounge/app/admin/",
  "/admin/": "/lounge/app/admin/",
  "/member": "/lounge/app/member/",
  "/member/": "/lounge/app/member/",
};

// Public site pages. On the subdomain they are a second copy of the main site,
// so they redirect there (30 Dec 2026). App pages, sign-in, /lounge/download/,
// /api/*, the unsubscribe link and all assets are not listed and keep working.
const PUBLIC_PAGE =
  /^\/(blog|finder|category|author|edition|monday-file|tools|shop|watch|about|contact|subscribe|lounge\/map)(\/|$)/;
const KEEP_HERE = /^\/(finder\/unsubscribe|shop\/(cart|thank-you))(\/|$)/;
const HAS_FILE_EXTENSION = /\.[a-z0-9]+$/i;

export const onRequest: PagesFunction = async (context) => {
  const url = new URL(context.request.url);

  // Only act on the Lounge subdomain. The apex serves the magazine and must
  // be untouched.
  if (url.hostname !== SUBDOMAIN) {
    return context.next();
  }

  const mapped = ROUTES[url.pathname];
  if (mapped) {
    // Internal rewrite. Browser URL bar continues to display the short URL;
    // we serve the long-path asset.
    const rewritten = new URL(url.toString());
    rewritten.pathname = mapped;
    return context.env.ASSETS.fetch(new Request(rewritten.toString(), context.request));
  }

  const method = context.request.method;
  if (
    (method === "GET" || method === "HEAD") &&
    PUBLIC_PAGE.test(url.pathname) &&
    !KEEP_HERE.test(url.pathname) &&
    !HAS_FILE_EXTENSION.test(url.pathname)
  ) {
    return Response.redirect(`https://thenextcigar.com${url.pathname}${url.search}`, 301);
  }

  // Anything we don't have a short URL for (assets, /lounge/app/* deep links,
  // magic-link callbacks with ?code=...) falls through to static asset serving.
  return context.next();
};
