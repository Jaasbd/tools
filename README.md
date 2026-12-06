# prothomalo.tech

Free Bangladesh tools website. Static pages (fast, good for SEO) plus Cloudflare Pages Functions and D1 for the admin panel.

## What is in this folder

| Path | Purpose |
|---|---|
| `public/` | The website that gets published. Pages are generated, assets are hand-written. |
| `public/admin/index.html` | Admin dashboard at `/admin` |
| `functions/` | Server code: middleware (injects Analytics, AdSense, SEO overrides), `/api/config`, `/api/admin/*`, `/ads.txt` |
| `lib/core.js` | Shared server helpers (database, login, encryption) |
| `data/tools.py` | List of tools with titles, descriptions, FAQs (the SEO text) |
| `build.py` | Generates all HTML pages, sitemap and robots.txt into `public/` |

## Edit and rebuild

```
python3 build.py
```
Run this after you change `data/tools.py` or `build.py`, then commit. Tool logic lives in `public/assets/tools/<slug>.js`.

## Deploy (GitHub to Cloudflare)

1. Push this folder to a GitHub repo.
2. Cloudflare dashboard > Workers & Pages > Create > Pages > Connect to Git. Pick the repo.
3. Build settings: Framework preset **None**. Build command: **`python3 build.py`** (or leave empty, since generated files are already committed). Build output directory: **`public`**.
4. Create the database: Storage & databases > D1 > Create database (any name). Tables are created automatically on first use.
5. Pages project > Settings > Bindings > Add > D1 database. Variable name must be exactly **`DB`**. Add it for both Production and Preview.
6. Pages project > Settings > Variables and secrets (Production), add three **secrets**:
   - `ADMIN_EMAIL`: your admin email (for example contact@prothomalo.tech)
   - `ADMIN_PASSWORD`: a long password (12+ characters). Used once, on first sign-in, to create the admin account. After that, change it from Admin > Account.
   - `APP_SECRET`: a long random string (40+ characters). Encrypts API keys. Do not lose it. If it changes, saved API keys must be entered again.
7. Redeploy (Deployments > Retry, or push a commit).
8. Custom domain: Pages project > Custom domains > add `prothomalo.tech`.
9. Open `https://prothomalo.tech/admin` and sign in.

## Result link hub

Result pages live in `data/results.py` (one entry per page). After editing run `python3 build.py`. Official addresses can be changed without a rebuild in Admin > Results hub. For live lookup (for example medical results) see `worker/README.md`.

## After launch

1. Admin > SEO & tracking: add Google Analytics ID and Search Console token.
2. Submit `https://prothomalo.tech/sitemap.xml` in Google Search Console.
3. Admin > Rates & data: confirm tax slabs and mobile banking rates against official sources. Update them when they change.
4. Admin > Ads: add AdSense publisher ID, slot ID and ads.txt line once AdSense approves the site.

## Using a stored API key in new code

```js
import { getApiKey } from "../../lib/core.js";
const key = await getApiKey(env, "exchange_rates");
```
Call external APIs from a Function and return only the result to the browser.
