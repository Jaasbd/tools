import { json, db, getSettings, getApiKey } from "../../../lib/core.js";

let defsCache = null;
async function defs(env, url) {
  if (defsCache && Date.now() - defsCache.at < 300000) return defsCache.v;
  const r = await env.ASSETS.fetch(new URL("/assets/results.json", url));
  defsCache = { v: await r.json(), at: Date.now() };
  return defsCache.v;
}
const clip = (v, n) => String(v ?? "").slice(0, n);

// Public endpoint: forwards a result lookup to the Cloudflare Worker saved in Admin > Results hub.
export async function onRequestPost({ request, env, params }) {
  const slug = String(params.slug || "");
  if (!/^[\w-]{2,80}$/.test(slug)) return json({ ok: false, error: "Not found." }, 404);
  try {
    const d = await db(env), s = await getSettings(env), ov = (s.results || {})[slug] || {};
    const def = (await defs(env, request.url))[slug];
    if (!def || ov.enabled === false || !ov.worker_url || !ov.fetch) return json({ ok: false, error: "Live lookup is not turned on for this result. Please use the official site." }, 404);
    // light rate limit: 15 lookups per minute per visitor
    const key = "r:" + (request.headers.get("cf-connecting-ip") || "x"), now = Date.now();
    await d.prepare("DELETE FROM attempts WHERE ts<? AND ip LIKE 'r:%'").bind(now - 60000).run();
    if ((await d.prepare("SELECT COUNT(*) c FROM attempts WHERE ip=?").bind(key).first()).c >= 15) return json({ ok: false, error: "Too many requests. Please wait a minute." }, 429);
    await d.prepare("INSERT INTO attempts VALUES(?,?)").bind(key, now).run();
    const body = await request.json().catch(() => ({})), fields = {};
    for (const f of def.fields) {
      const v = clip((body.fields || {})[f.id], 30).trim();
      if (f.req && !/^[A-Za-z0-9][A-Za-z0-9\-\/ ]{1,29}$/.test(v)) return json({ ok: false, error: `Please check: ${f.label}.` }, 400);
      fields[f.id] = v;
    }
    const headers = { "content-type": "application/json" };
    try { const t = await getApiKey(env, "result_worker_token"); if (t) headers.authorization = "Bearer " + t; } catch {}
    const res = await fetch(ov.worker_url, { method: "POST", headers, body: JSON.stringify({ slug, fields }), signal: AbortSignal.timeout(12000) });
    const j = await res.json().catch(() => null);
    if (!res.ok || !j) return json({ ok: false, error: "The result service did not answer. Please use the official site." }, 502);
    if (!j.ok) return json({ ok: false, error: clip(j.error || "No result found. Check your details or use the official site.", 200) });
    const rows = (Array.isArray(j.rows) ? j.rows : []).slice(0, 60).map((x) => [clip(x[0], 80), clip(x[1], 200)]);
    const tb = j.table && Array.isArray(j.table.rows) ? { head: (j.table.head || []).slice(0, 12).map((x) => clip(x, 60)), rows: j.table.rows.slice(0, 80).map((r) => (Array.isArray(r) ? r : []).slice(0, 12).map((x) => clip(x, 120))) } : null;
    return json({ ok: true, title: clip(j.title, 120), rows, table: tb, note: clip(j.note, 300) }, 200, { "cache-control": "no-store" });
  } catch (e) { return json({ ok: false, error: "Could not fetch the result right now. Please use the official site." }, 500); }
}
