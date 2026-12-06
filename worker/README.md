# Result worker: how live result lookup works

The website never talks to official result sites directly. It calls **your** Cloudflare Worker, and the Worker calls the official site.

```
Visitor -> prothomalo.tech/api/result/<slug> -> your Worker -> official result site
```

## 1. Which results can be fetched?

| Result | Live lookup |
|---|---|
| NU Honours 1st to 4th year (result.nu.ac.bd) | **Possible**, if the official page answers a plain request with roll, registration number and exam year and no captcha. |
| NU admission result (app55.nu.edu.bd form) | **Possible**, if the form needs no captcha or PIN. Check which fields it sends. |
| MBBS and BDS (DGHS) | **Possible**, if the official page answers a plain roll number request with no captcha. |
| DU, GST, agriculture cluster, RUET, JnU | **No.** They need a login (PIN or password). Redirect only. |

If an official site starts showing a captcha, switch that result back to the redirect flow. We do not bypass captchas.

## 2. Deploy the Worker

1. Cloudflare dashboard > Workers & Pages > Create > Create Worker > open the editor.
2. Paste `worker/result-worker.js` and deploy.
3. Worker > Settings > Variables and secrets > add secret `TOKEN` (a long random text).
4. Copy the worker URL (like `https://result-worker.yourname.workers.dev`).
5. Admin > API keys > "Result worker secret token" > paste the same `TOKEN`.
6. Admin > Results hub > open the result, paste the worker URL, tick "Show results on this site using the worker", Save.

## 3. Fill in the adapter (the part that needs the official site)

1. Open the official result page in Chrome. Press F12 > Network tab > tick "Preserve log".
2. Enter a roll number and press the result button.
3. Click the request that returns the result. Note: the **URL**, the **method** (GET or POST), the **form fields** (Payload tab) and whether the answer is HTML or JSON.
4. If the page shows a captcha or the answer needs a token that changes every time, stop. Use the redirect flow for that result.
5. Put those details in the adapter in `result-worker.js` (`ENDPOINT`, `METHOD`, `buildBody`). Two-column tables turn into result rows automatically. For other layouts, change the parsing lines.
6. Test with curl:

```
curl -X POST https://YOUR-WORKER-URL -H "authorization: Bearer YOUR_TOKEN" -H "content-type: application/json" -d '{"slug":"mbbs-bds-admission-result","fields":{"roll":"1234567"}}'
```
You should get `{"ok":true,"rows":[...]}`.

## 4. What the website expects back

```
{ "ok": true, "title": "Passed", "rows": [["Roll","1234567"],["Marks","81.25"]],
  "table": { "head": ["Subject","Grade"], "rows": [["Math","A"]] }, "note": "optional" }
{ "ok": false, "error": "No result found for this roll number." }
```

## 5. Good practice

- Keep the lookup polite: the site already limits each visitor to 15 lookups a minute.
- If the official site changes, the adapter may break. Visitors then see a message and an "Open the official site" button, so nothing is lost.
- Always show results as "check on the official site" because only the official site is final.
