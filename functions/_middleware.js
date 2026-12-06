import { getSettings } from "../lib/core.js";

const safe = (s) => String(s ?? "");
const gid = /^G-[A-Z0-9]{4,20}$/, pub = /^ca-pub-\d{8,20}$/, tok = /^[\w\-.]{8,120}$/;

export async function onRequest({ request, env, next }) {
  const url = new URL(request.url), p = url.pathname;
  if (p.startsWith("/api/")) return next();
  const res = await next();
  if (p === "/admin" || p.startsWith("/admin/")) {
    const h = new Response(res.body, res);
    h.headers.set("X-Robots-Tag", "noindex, nofollow"); h.headers.set("Cache-Control", "no-store");
    return h;
  }
  if (!(res.headers.get("content-type") || "").includes("text/html") || !env.DB) return res;
  let s; try { s = await getSettings(env); } catch { return res; }
  const site = s.site || {}, tools = s.tools || {};
  const m = p.match(/^\/tools\/([\w-]+)\/?$/), ov = m ? tools[m[1]] || {} : {};
  if (m && (ov.enabled === false || (s.results || {})[m[1]]?.enabled === false)) {
    const nf = await env.ASSETS.fetch(new URL("/404.html", url));
    return new Response(nf.body, { status: 404, headers: nf.headers });
  }
  let head = "";
  if (gid.test(safe(site.ga4_id))) head += `<script async src="https://www.googletagmanager.com/gtag/js?id=${site.ga4_id}"></script><script>window.dataLayer=window.dataLayer||[];function gtag(){dataLayer.push(arguments)}gtag('js',new Date());gtag('config','${site.ga4_id}');</script>`;
  if (pub.test(safe(site.adsense_client))) head += `<meta name="google-adsense-account" content="${site.adsense_client}"><script async src="https://pagead2.googlesyndication.com/pagead/js/adsbygoogle.js?client=${site.adsense_client}" crossorigin="anonymous"></script>`;
  if (tok.test(safe(site.gsc_verification))) head += `<meta name="google-site-verification" content="${site.gsc_verification}">`;
  if (tok.test(safe(site.bing_verification))) head += `<meta name="msvalidate.01" content="${site.bing_verification}">`;
  if (site.head_code) head += safe(site.head_code);

  let r = new HTMLRewriter();
  if (head) r = r.on("head", { element(e) { e.append(head, { html: true }); } });
  if (site.body_code) r = r.on("body", { element(e) { e.append(safe(site.body_code), { html: true }); } });
  if (site.announcement) r = r.on("#announce", { element(e) { e.removeAttribute("hidden"); e.setInnerContent(safe(site.announcement)); } });
  const soc = Object.entries(site.social || {}).filter(([, v]) => /^https:\/\//.test(safe(v)));
  if (soc.length) r = r.on("#social", { element(e) { e.removeAttribute("hidden"); e.setInnerContent(soc.map(([k, v]) => `<li><a href="${safe(v).replace(/"/g, "%22")}" rel="noopener me" target="_blank">${k[0].toUpperCase() + k.slice(1)}</a></li>`).join(""), { html: true }); } });
  if (ov.title) r = r.on("title", { element(e) { e.setInnerContent(safe(ov.title)); } }).on('meta[property="og:title"]', { element(e) { e.setAttribute("content", safe(ov.title)); } });
  if (ov.description) r = r.on('meta[name="description"]', { element(e) { e.setAttribute("content", safe(ov.description)); } }).on('meta[property="og:description"]', { element(e) { e.setAttribute("content", safe(ov.description)); } });
  if (pub.test(safe(site.adsense_client)) && site.adsense_slot && /^\d{6,20}$/.test(safe(site.adsense_slot)))
    r = r.on(".adslot", { element(e) { e.setInnerContent(`<ins class="adsbygoogle" style="display:block" data-ad-client="${site.adsense_client}" data-ad-slot="${site.adsense_slot}" data-ad-format="auto" data-full-width-responsive="true"></ins><script>(adsbygoogle=window.adsbygoogle||[]).push({});</script>`, { html: true }); } });
  return r.transform(res);
}
