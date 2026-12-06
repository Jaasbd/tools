// Cloudflare Worker that fetches results for prothomalo.tech.
// Deploy: Workers & Pages > Create > Worker > paste this file > Settings > Variables and secrets: add TOKEN (any long random text).
// Then paste the worker URL in Admin > Results hub, and the same TOKEN in Admin > API keys ("Result worker secret token").
//
// How a lookup works:
//   prothomalo.tech  --POST {slug, fields}-->  this Worker  --request-->  official result site
//   prothomalo.tech  <--JSON {ok, title, rows, table}--   this Worker  <--HTML/JSON--
//
// IMPORTANT: Only add an adapter for a site that has NO captcha and that allows automated lookups.
// Never try to bypass a captcha. For those sites keep the redirect flow.

const json = (d, s = 200) => new Response(JSON.stringify(d), { status: s, headers: { "content-type": "application/json" } });

/* ---------- helpers ---------- */
const strip = (h) => h.replace(/<script[\s\S]*?<\/script>|<style[\s\S]*?<\/style>/gi, "").replace(/<[^>]+>/g, " ").replace(/&nbsp;/g, " ").replace(/&amp;/g, "&").replace(/\s+/g, " ").trim();
// Turns every <tr> of the page into an array of cell texts.
export function tableRows(html) {
  const rows = [];
  for (const tr of html.match(/<tr[\s\S]*?<\/tr>/gi) || []) {
    const cells = (tr.match(/<t[dh][\s\S]*?<\/t[dh]>/gi) || []).map(strip).filter((x) => x !== "");
    if (cells.length) rows.push(cells);
  }
  return rows;
}
// Two-column tables (label, value) become rows for the website.
const pairs = (rows) => rows.filter((r) => r.length === 2).map((r) => [r[0].replace(/[:：]\s*$/, ""), r[1]]);

/* ---------- adapters: one per result slug ---------- */
// Each adapter gets { roll, reg, year, ... } and returns { ok, title?, rows?, table?, note? }.
// FILL THESE IN after you inspect the official site (see worker/README.md).
// Builds an adapter from a request description. Fill ENDPOINT, METHOD and body() after you inspect the official site.
const make = (cfg) => async (f) => {
  if (!cfg.endpoint) return { ok: false, error: "Live lookup is not set up yet. Please use the official site." };
  const body = cfg.method === "POST" ? new URLSearchParams(cfg.body(f)) : undefined;
  const url = cfg.method === "GET" ? cfg.endpoint + "?" + new URLSearchParams(cfg.body(f)) : cfg.endpoint;
  const res = await fetch(url, { method: cfg.method, body, headers: { "user-agent": "Mozilla/5.0 (compatible; prothomalo.tech result lookup)" }, signal: AbortSignal.timeout(10000) });
  const html = await res.text();
  const rows = pairs(tableRows(html));
  if (!rows.length) return { ok: false, error: "No result found for these details." };
  return { ok: true, title: cfg.title || "Result", rows, table: null, note: "Source: official site. Confirm on the official site." };
};

// One entry per result slug. Field names on the left of body() must match what the official form sends (Network tab > Payload).
const ADAPTERS = {
  "mbbs-bds-admission-result": make({ endpoint: "", method: "POST", body: (f) => ({ /* roll: f.roll */ }) }),
  "nu-honours-admission-result": make({ endpoint: "", method: "POST", body: (f) => ({ /* roll: f.roll */ }) }),
  "nu-honours-1st-year-result": make({ endpoint: "", method: "POST", body: (f) => ({ /* exam: "...", roll: f.roll, reg: f.reg, year: f.year */ }) }),
  "nu-honours-2nd-year-result": make({ endpoint: "", method: "POST", body: (f) => ({}) }),
  "nu-honours-3rd-year-result": make({ endpoint: "", method: "POST", body: (f) => ({}) }),
  "nu-honours-4th-year-result": make({ endpoint: "", method: "POST", body: (f) => ({}) }),
};

export default {
  async fetch(req, env) {
    if (req.method !== "POST") return json({ ok: false, error: "POST only" }, 405);
    if (env.TOKEN && req.headers.get("authorization") !== "Bearer " + env.TOKEN) return json({ ok: false, error: "Unauthorized" }, 401);
    const { slug, fields } = await req.json().catch(() => ({}));
    const run = ADAPTERS[slug];
    if (!run || !fields) return json({ ok: false, error: "Not supported." }, 404);
    try { return json(await run(fields, env)); }
    catch { return json({ ok: false, error: "The official site did not answer. Please try the official site." }); }
  },
};
