// Shared helpers for Pages Functions. Needs a D1 binding named DB.
export const json = (data, status = 200, headers = {}) =>
  new Response(JSON.stringify(data), { status, headers: { "content-type": "application/json; charset=utf-8", "cache-control": "no-store", ...headers } });

const SCHEMA = [
  `CREATE TABLE IF NOT EXISTS settings (key TEXT PRIMARY KEY, value TEXT NOT NULL, updated_at TEXT NOT NULL DEFAULT (datetime('now')))`,
  `CREATE TABLE IF NOT EXISTS admins (id INTEGER PRIMARY KEY AUTOINCREMENT, email TEXT UNIQUE NOT NULL, pass TEXT NOT NULL, created_at TEXT NOT NULL DEFAULT (datetime('now')))`,
  `CREATE TABLE IF NOT EXISTS sessions (token_hash TEXT PRIMARY KEY, admin_id INTEGER NOT NULL, expires INTEGER NOT NULL)`,
  `CREATE TABLE IF NOT EXISTS attempts (ip TEXT NOT NULL, ts INTEGER NOT NULL)`,
  `CREATE TABLE IF NOT EXISTS api_keys (name TEXT PRIMARY KEY, label TEXT, value TEXT NOT NULL, hint TEXT, updated_at TEXT NOT NULL DEFAULT (datetime('now')))`,
];
let ready;
export async function db(env) {
  if (!env.DB) throw new Error("D1 binding named DB is missing. Add it in Cloudflare Pages > Settings > Bindings.");
  ready ||= env.DB.batch(SCHEMA.map((s) => env.DB.prepare(s))).catch((e) => { ready = null; throw e; });
  await ready;
  return env.DB;
}

/* ---------- settings (cached 30s per isolate) ---------- */
let cache = null, cacheAt = 0;
export async function getSettings(env, force = false) {
  if (!force && cache && Date.now() - cacheAt < 30000) return cache;
  const d = await db(env);
  const { results } = await d.prepare("SELECT key,value,updated_at FROM settings").all();
  const out = { updated: {} };
  for (const r of results) { try { out[r.key] = JSON.parse(r.value); } catch { out[r.key] = null; } out.updated[r.key] = r.updated_at; }
  cache = out; cacheAt = Date.now();
  return out;
}
export async function setSetting(env, key, value) {
  const d = await db(env);
  await d.prepare("INSERT INTO settings(key,value,updated_at) VALUES(?1,?2,datetime('now')) ON CONFLICT(key) DO UPDATE SET value=?2,updated_at=datetime('now')").bind(key, JSON.stringify(value)).run();
  cache = null;
}

/* ---------- crypto ---------- */
const enc = new TextEncoder();
const b64 = (buf) => btoa(String.fromCharCode(...new Uint8Array(buf)));
const unb64 = (s) => Uint8Array.from(atob(s), (c) => c.charCodeAt(0));
export const hex = (buf) => [...new Uint8Array(buf)].map((x) => x.toString(16).padStart(2, "0")).join("");
export const sha256 = async (s) => hex(await crypto.subtle.digest("SHA-256", enc.encode(s)));
export async function safeEq(a, b) { const [x, y] = await Promise.all([sha256(String(a)), sha256(String(b))]); let d = 0; for (let i = 0; i < x.length; i++) d |= x.charCodeAt(i) ^ y.charCodeAt(i); return d === 0; }

export async function hashPassword(pw, saltB64) {
  const salt = saltB64 ? unb64(saltB64) : crypto.getRandomValues(new Uint8Array(16));
  const key = await crypto.subtle.importKey("raw", enc.encode(pw), "PBKDF2", false, ["deriveBits"]);
  const bits = await crypto.subtle.deriveBits({ name: "PBKDF2", hash: "SHA-256", salt, iterations: 100000 }, key, 256);
  return `${b64(salt)}$${b64(bits)}`;
}
export async function checkPassword(pw, stored) { const [salt] = stored.split("$"); return safeEq(await hashPassword(pw, salt), stored); }

async function aesKey(env) {
  if (!env.APP_SECRET) throw new Error("APP_SECRET is not set. Add it as a secret in Cloudflare Pages settings.");
  return crypto.subtle.importKey("raw", await crypto.subtle.digest("SHA-256", enc.encode(env.APP_SECRET)), "AES-GCM", false, ["encrypt", "decrypt"]);
}
export async function encrypt(env, text) {
  const iv = crypto.getRandomValues(new Uint8Array(12));
  const ct = await crypto.subtle.encrypt({ name: "AES-GCM", iv }, await aesKey(env), enc.encode(text));
  return b64(iv) + "." + b64(ct);
}
export async function decrypt(env, packed) {
  const [iv, ct] = packed.split(".");
  return new TextDecoder().decode(await crypto.subtle.decrypt({ name: "AES-GCM", iv: unb64(iv) }, await aesKey(env), unb64(ct)));
}
/** Use inside your own Functions to read a stored API key, e.g. const k = await getApiKey(env, "exchange_rates"). */
export async function getApiKey(env, name) {
  const d = await db(env);
  const row = await d.prepare("SELECT value FROM api_keys WHERE name=?").bind(name).first();
  return row ? decrypt(env, row.value) : null;
}

/* ---------- sessions ---------- */
export const COOKIE = "po_session";
export function readCookie(req, name) { const m = (req.headers.get("cookie") || "").match(new RegExp("(?:^|; )" + name + "=([^;]+)")); return m ? m[1] : null; }
export async function createSession(env, adminId) {
  const d = await db(env), token = hex(crypto.getRandomValues(new Uint8Array(32))), exp = Date.now() + 7 * 864e5;
  await d.prepare("DELETE FROM sessions WHERE expires<?").bind(Date.now()).run();
  await d.prepare("INSERT INTO sessions VALUES(?,?,?)").bind(await sha256(token), adminId, exp).run();
  return { token, maxAge: 7 * 86400 };
}
export async function getAdmin(env, req) {
  const t = readCookie(req, COOKIE); if (!t) return null;
  const d = await db(env);
  return d.prepare("SELECT a.id,a.email FROM sessions s JOIN admins a ON a.id=s.admin_id WHERE s.token_hash=? AND s.expires>?").bind(await sha256(t), Date.now()).first();
}
export const cookieHeader = (token, maxAge) => `${COOKIE}=${token}; Path=/; HttpOnly; Secure; SameSite=Strict; Max-Age=${maxAge}`;

export const KEY_SLOTS = [
  { name: "exchange_rates", label: "Exchange rate API key (currency and remittance tools, phase 2)" },
  { name: "google_vision", label: "Google Cloud Vision API key (Bangla OCR, phase 2)" },
  { name: "google_tts", label: "Google Cloud Text-to-Speech API key (Bangla voice, phase 2)" },
  { name: "result_worker_token", label: "Result worker secret token (sent as Bearer token to your Cloudflare Worker)" },
  { name: "gold_price", label: "Gold price API key (gold and vori converter, phase 2)" },
];
