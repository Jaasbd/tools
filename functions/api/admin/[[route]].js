import { json, db, getSettings, setSetting, hashPassword, checkPassword, safeEq, createSession, getAdmin, cookieHeader, COOKIE, sha256, encrypt, KEY_SLOTS } from "../../../lib/core.js";

const str = (v, max) => (typeof v === "string" ? v.trim().slice(0, max) : "");
const bad = (msg, status = 400) => json({ error: msg }, status);
class V extends Error {}

export async function onRequest({ request, env, params }) {
  const route = [].concat(params.route || []).join("/"), method = request.method;
  try {
    await db(env);
    if (method !== "GET") {
      if (request.headers.get("x-requested-with") !== "po-admin") return bad("Blocked request.", 403);
      const o = request.headers.get("origin"); if (o && o !== new URL(request.url).origin) return bad("Blocked request.", 403);
    }
    if (route === "login" && method === "POST") return await login(request, env);
    const admin = await getAdmin(env, request);
    if (route === "me") return admin ? json({ email: admin.email, secret_ok: !!env.APP_SECRET }) : bad("Not signed in.", 401);
    if (!admin) return bad("Not signed in.", 401);
    if (route === "logout" && method === "POST") {
      const t = (request.headers.get("cookie") || "").match(new RegExp(COOKIE + "=([^;]+)"));
      if (t) await env.DB.prepare("DELETE FROM sessions WHERE token_hash=?").bind(await sha256(t[1])).run();
      return json({ ok: true }, 200, { "set-cookie": cookieHeader("", 0) });
    }
    const body = method === "GET" || method === "DELETE" ? {} : await request.json().catch(() => ({}));
    switch (route) {
      case "site": return method === "GET" ? json((await getSettings(env, true)).site || {}) : await saveSite(env, body);
      case "tools": return method === "GET" ? json((await getSettings(env, true)).tools || {}) : await saveTools(env, body);
      case "rates": return method === "GET" ? json({ rates: (await getSettings(env, true)).rates || null }) : await saveRates(env, body);
      case "results": return method === "GET" ? json((await getSettings(env, true)).results || {}) : await saveResults(env, body);
      case "keys": return await keys(env, method, body, new URL(request.url));
      case "password": return await password(env, admin, body);
    }
    return bad("Not found.", 404);
  } catch (e) { return bad(e.message || "Server error", e instanceof V ? 400 : 500); }
}

async function login(req, env) {
  const ip = req.headers.get("cf-connecting-ip") || "unknown", d = env.DB, now = Date.now();
  await d.prepare("DELETE FROM attempts WHERE ts<?").bind(now - 900000).run();
  const n = (await d.prepare("SELECT COUNT(*) c FROM attempts WHERE ip=?").bind(ip).first()).c;
  if (n >= 5) return bad("Too many attempts. Try again in 15 minutes.", 429);
  const { email = "", password = "" } = await req.json().catch(() => ({}));
  const em = str(email, 200).toLowerCase();
  let admin = await d.prepare("SELECT id,pass FROM admins WHERE email=?").bind(em).first(), ok = false;
  if (admin) ok = await checkPassword(String(password), admin.pass);
  else if ((await d.prepare("SELECT COUNT(*) c FROM admins").first()).c === 0 && env.ADMIN_EMAIL && env.ADMIN_PASSWORD) {
    // First sign-in: the secrets ADMIN_EMAIL / ADMIN_PASSWORD create the first admin.
    if (em === String(env.ADMIN_EMAIL).toLowerCase() && (await safeEq(password, env.ADMIN_PASSWORD))) {
      const r = await d.prepare("INSERT INTO admins(email,pass) VALUES(?,?)").bind(em, await hashPassword(String(password))).run();
      admin = { id: r.meta.last_row_id }; ok = true;
    }
  }
  if (!ok) { await d.prepare("INSERT INTO attempts VALUES(?,?)").bind(ip, now).run(); return bad("Wrong email or password.", 401); }
  await d.prepare("DELETE FROM attempts WHERE ip=?").bind(ip).run();
  const s = await createSession(env, admin.id);
  return json({ ok: true }, 200, { "set-cookie": cookieHeader(s.token, s.maxAge) });
}

async function saveSite(env, b) {
  const o = {};
  for (const [k, max] of [["site_name", 60], ["tagline", 160], ["contact_email", 120], ["announcement", 240], ["adsense_slot", 20], ["head_code", 8000], ["body_code", 8000], ["ads_txt", 2000]]) o[k] = typeof b[k] === "string" ? b[k].trim().slice(0, max) : "";
  const chk = (k, re, msg) => { o[k] = str(b[k], 80); if (o[k] && !re.test(o[k])) throw new V(msg); };
  chk("ga4_id", /^G-[A-Z0-9]{4,20}$/, "Google Analytics ID must look like G-XXXXXXXXXX.");
  chk("adsense_client", /^ca-pub-\d{8,20}$/, "AdSense publisher ID must look like ca-pub-1234567890123456.");
  chk("gsc_verification", /^[\w\-.]{8,120}$/, "Search Console token should be letters, numbers, - or _ only.");
  chk("bing_verification", /^[\w\-.]{8,120}$/, "Bing token should be letters, numbers, - or _ only.");
  if (o.adsense_slot && !/^\d{6,20}$/.test(o.adsense_slot)) throw new V("AdSense slot ID must be digits only.");
  o.social = {};
  for (const k of ["facebook", "youtube", "telegram", "x", "instagram"]) { const v = str((b.social || {})[k], 300); if (v && !/^https:\/\/[^\s"<>]+$/.test(v)) throw new V(`${k} link must start with https://`); if (v) o.social[k] = v; }
  await setSetting(env, "site", o);
  return json({ ok: true });
}

async function saveTools(env, b) {
  const o = {};
  for (const [slug, v] of Object.entries(b || {})) {
    if (!/^[\w-]{2,80}$/.test(slug) || typeof v !== "object") continue;
    const e = {}; if (v.enabled === false) e.enabled = false;
    if (str(v.title, 120)) e.title = str(v.title, 120);
    if (str(v.description, 300)) e.description = str(v.description, 300);
    if (Object.keys(e).length) o[slug] = e;
  }
  await setSetting(env, "tools", o);
  return json({ ok: true });
}

async function saveResults(env, b) {
  const o = {}, url = (v, k) => { v = str(v, 300); if (v && !/^https:\/\/[^\s"<>]+$/.test(v)) throw new V(`${k} must start with https://`); return v; };
  for (const [slug, v] of Object.entries(b || {})) {
    if (!/^[\w-]{2,80}$/.test(slug) || typeof v !== "object") continue;
    const e = {}; if (v.enabled === false) e.enabled = false;
    const u = str(v.url, 300), w = url(v.worker_url, "Worker URL");
    if (u && !/^https?:\/\/[^\s"<>]+$/.test(u)) throw new V("Official URL must start with http:// or https://");
    if (u) e.url = u; if (w) { e.worker_url = w; e.fetch = v.fetch === true; }
    if (Object.keys(e).length) o[slug] = e;
  }
  await setSetting(env, "results", o);
  return json({ ok: true });
}

async function saveRates(env, b) {
  const r = b && b.rates;
  if (r === null) { await setSetting(env, "rates", {}); return json({ ok: true }); }
  if (!r || typeof r !== "object" || Array.isArray(r)) return bad("Rates must be a JSON object.");
  const raw = JSON.stringify(r); if (raw.length > 30000) return bad("Rates are too large.");
  const num = (x) => typeof x === "number" && isFinite(x);
  if (r.vat_rates && !(Array.isArray(r.vat_rates) && r.vat_rates.every(num))) return bad("vat_rates must be a list of numbers.");
  if (r.tax) {
    const t = r.tax;
    if (!Array.isArray(t.slabs) || !t.slabs.every((s) => Array.isArray(s) && (s[0] === null || num(s[0])) && num(s[1]))) return bad("tax.slabs must be a list like [[300000, 5], [null, 25]].");
    if (!t.free || !Object.values(t.free).every(num)) return bad("tax.free must contain numbers.");
    if (!t.min_tax || !Object.values(t.min_tax).every(num)) return bad("tax.min_tax must contain numbers.");
  }
  if (r.mfs && !(Array.isArray(r.mfs) && r.mfs.every((m) => typeof m.name === "string" && num(m.pct)))) return bad("mfs must be a list of {name, pct}.");
  r.updated = new Date().toISOString().slice(0, 10);
  await setSetting(env, "rates", r);
  return json({ ok: true });
}

async function keys(env, method, b, url) {
  const d = env.DB;
  if (method === "GET") {
    const { results } = await d.prepare("SELECT name,label,hint,updated_at FROM api_keys").all();
    const have = Object.fromEntries(results.map((r) => [r.name, r]));
    const list = KEY_SLOTS.map((s) => ({ ...s, set: !!have[s.name], hint: have[s.name]?.hint || "", updated_at: have[s.name]?.updated_at || "" }));
    for (const r of results) if (!KEY_SLOTS.some((s) => s.name === r.name)) list.push({ name: r.name, label: r.label || r.name, set: true, hint: r.hint, updated_at: r.updated_at, custom: true });
    return json({ keys: list, secret_ok: !!env.APP_SECRET });
  }
  if (method === "PUT") {
    const name = str(b.name, 40), value = str(b.value, 600);
    if (!/^[a-z0-9_]{2,40}$/.test(name)) return bad("Name: use lowercase letters, numbers and underscores (2 to 40).");
    if (value.length < 6) return bad("Enter the API key value.");
    const label = str(b.label, 120) || KEY_SLOTS.find((s) => s.name === name)?.label || name;
    await d.prepare("INSERT INTO api_keys(name,label,value,hint,updated_at) VALUES(?1,?2,?3,?4,datetime('now')) ON CONFLICT(name) DO UPDATE SET label=?2,value=?3,hint=?4,updated_at=datetime('now')")
      .bind(name, label, await encrypt(env, value), "…" + value.slice(-4)).run();
    return json({ ok: true });
  }
  if (method === "DELETE") { await d.prepare("DELETE FROM api_keys WHERE name=?").bind(str(url.searchParams.get("name"), 40)).run(); return json({ ok: true }); }
  return bad("Not found.", 404);
}

async function password(env, admin, b) {
  const row = await env.DB.prepare("SELECT pass FROM admins WHERE id=?").bind(admin.id).first();
  if (!(await checkPassword(String(b.current || ""), row.pass))) return bad("Current password is wrong.", 403);
  const n = String(b.next || ""); if (n.length < 12) return bad("New password must be at least 12 characters.");
  await env.DB.prepare("UPDATE admins SET pass=? WHERE id=?").bind(await hashPassword(n), admin.id).run();
  return json({ ok: true });
}
