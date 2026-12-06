import { getSettings } from "../../lib/core.js";
// Public: rates and result-hub settings used by the pages. Never includes worker URLs or keys.
export async function onRequestGet({ env }) {
  try {
    const s = await getSettings(env), results = {};
    for (const [k, v] of Object.entries(s.results || {})) results[k] = { url: v.url || "", enabled: v.enabled !== false, fetch: !!(v.worker_url && v.fetch) };
    return new Response(JSON.stringify({ rates: s.rates || {}, results, updated: s.updated?.rates || null }), { headers: { "content-type": "application/json", "cache-control": "public, max-age=120" } });
  } catch { return new Response(JSON.stringify({ rates: {}, results: {} }), { headers: { "content-type": "application/json", "cache-control": "public, max-age=60" } }); }
}
