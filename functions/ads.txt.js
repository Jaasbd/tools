import { getSettings } from "../lib/core.js";
export async function onRequestGet({ env }) {
  let t = ""; try { t = ((await getSettings(env)).site || {}).ads_txt || ""; } catch {}
  return new Response(t || "# ads.txt not set\n", { headers: { "content-type": "text/plain; charset=utf-8", "cache-control": "public, max-age=3600" } });
}
