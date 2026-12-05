import { getSettings } from "../../lib/core.js";
// Public: rates and tool data used by the calculators. No secrets here.
export async function onRequestGet({ env }) {
  try {
    const s = await getSettings(env);
    return new Response(JSON.stringify({ rates: s.rates || {}, updated: s.updated?.rates || null }), { headers: { "content-type": "application/json", "cache-control": "public, max-age=300" } });
  } catch { return new Response(JSON.stringify({ rates: {} }), { headers: { "content-type": "application/json", "cache-control": "public, max-age=60" } }); }
}
