#!/usr/bin/env python3
"""Static site generator for prothomalo.tech. Run: python3 build.py  (writes into ./public)"""
import json, os, shutil, sys, datetime, html
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "data"))
from tools import CATS, T
import results  # noqa: F401  (adds result hub pages to T)

SITE = "https://prothomalo.tech"
NAME = "prothomalo.tech"
EMAIL = "contact@prothomalo.tech"
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "public")
TODAY = datetime.date.today().isoformat()
CAT = {c[0]: dict(slug=c[0], name=c[1], color=c[2], desc=c[3]) for c in CATS}
e = html.escape

def jd(o):
    return json.dumps(o, ensure_ascii=False).replace("</", "<\\/")

def write(path, content):
    p = os.path.join(OUT, path)
    os.makedirs(os.path.dirname(p), exist_ok=True)
    with open(p, "w", encoding="utf-8") as f:
        f.write(content)

def head(title, desc, path, extra="", robots="index,follow", scripts=""):
    url = SITE + path
    return f"""<!doctype html>
<html lang="en"><head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<title>{e(title)}</title>
<meta name="description" content="{e(desc)}">
<meta name="robots" content="{robots}, max-image-preview:large">
<link rel="canonical" href="{url}">
<link rel="icon" href="/favicon.ico" sizes="any"><link rel="apple-touch-icon" href="/apple-touch-icon.png">
<meta name="theme-color" content="#00e5ee">
<meta property="og:type" content="website"><meta property="og:site_name" content="{NAME}">
<meta property="og:title" content="{e(title)}"><meta property="og:description" content="{e(desc)}">
<meta property="og:url" content="{url}"><meta property="og:image" content="{SITE}/og-image.png">
<meta name="twitter:card" content="summary_large_image">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600&family=Noto+Sans+Bengali:wght@400;500;600;700&family=Plus+Jakarta+Sans:wght@600;700;800&display=swap">
<link rel="stylesheet" href="/assets/site.css">
<script>try{{var t=localStorage.getItem('po-theme');if(t)document.documentElement.dataset.theme=t}}catch(e){{}}</script>
{extra}
</head><body>
<a class="skip" href="#main">Skip to content</a>
<div id="announce" hidden></div>
"""


def svg(d, fill=False):
    return f'<svg width="20" height="20" viewBox="0 0 24 24" aria-hidden="true" fill="{"currentColor" if fill else "none"}" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">{d}</svg>'
I_THEME = svg('<circle cx="12" cy="12" r="9"/><path d="M12 3a9 9 0 0 1 0 18z" fill="currentColor"/>')
I_HOME = svg('<path d="M3 11l9-8 9 8"/><path d="M5 10v10h14V10"/>')
I_TOOLS = svg('<rect x="3" y="3" width="7" height="7" rx="1.5"/><rect x="14" y="3" width="7" height="7" rx="1.5"/><rect x="3" y="14" width="7" height="7" rx="1.5"/><rect x="14" y="14" width="7" height="7" rx="1.5"/>')
I_SEARCH = svg('<circle cx="11" cy="11" r="7"/><path d="M20 20l-3.5-3.5"/>')

def tools_in(cat):
    return [t for t in T if t["cat"] == cat]

def header():
    mega = "".join(
        f'<div class="mcol" style="--c:{c["color"]}"><h3><a href="/category/{c["slug"]}/">{e(c["name"])}</a></h3>'
        + "".join(f'<a class="t" href="/tools/{t["slug"]}/">{e(t["name"])}</a>' for t in tools_in(c["slug"]))
        + "</div>" for c in CAT.values())
    return f"""<header class="bar">
<a class="brand" href="/" aria-label="{NAME} home"><img src="/assets/logo-64.png" width="36" height="36" alt=""><span>prothomalo<b>.tech</b></span></a>
<nav class="primary" aria-label="Main">
<button class="tools-btn" data-act="tools" aria-expanded="false" aria-controls="mega"><i></i>All tools</button>
<a href="/category/taka-finance/">Taka &amp; Finance</a><a href="/category/bangla-language/">Bangla</a><a href="/category/date-religion/">Dates</a><a href="/category/education/">Education</a><a href="/category/results/">Results</a>
</nav>
<button class="search-btn" data-act="search" aria-label="Search tools"><span>Search tools</span><kbd>Ctrl K</kbd></button>
<button class="icon-btn" data-act="theme" aria-label="Switch light or dark theme">{I_THEME}</button>
</header>
<div id="mega" hidden>{mega}</div>
<dialog id="palette" aria-label="Search tools"><input id="q" type="search" placeholder="Search tools, e.g. tax, katha, GPA" autocomplete="off" aria-label="Search tools"><ul id="res"></ul></dialog>
"""

def footer():
    cols = "".join(
        f'<div><h4>{e(c["name"])}</h4>' + "".join(f'<a href="/tools/{t["slug"]}/">{e(t["name"])}</a>' for t in tools_in(c["slug"])) + "</div>"
        for c in CAT.values())
    return f"""<footer><div class="wrap">
<div class="fcols">{cols}</div>
<div class="fbase">
<div><a class="brand" href="/"><img src="/assets/logo-64.png" width="36" height="36" alt=""><span>prothomalo<b>.tech</b></span></a>
<p>Free calculators, converters and Bangla tools for everyday life in Bangladesh. No sign-up. Your inputs stay in your browser.</p>
<p><a href="mailto:{EMAIL}">{EMAIL}</a></p><ul id="social" hidden></ul></div>
<div><h4 style="color:#fff;font:700 14.5px var(--hf)">Quick links</h4><a href="/">Home</a><br><a href="/about/">About us</a><br><a href="/contact/">Contact us</a><br><a href="/category/taka-finance/">Taka &amp; Finance</a></div>
<div><h4 style="color:#fff;font:700 14.5px var(--hf)">Legal</h4><a href="/privacy-policy/">Privacy policy</a><br><a href="/terms/">Terms &amp; conditions</a><br><a href="/disclaimer/">Disclaimer</a></div>
</div>
<div class="copy">© {datetime.date.today().year} {NAME}. Results are estimates for general guidance.</div>
</div></footer>
<nav class="dock" aria-label="Quick navigation">
<a href="/"><span>{I_HOME}</span>Home</a>
<button id="dock-tools" data-act="tools" aria-expanded="false" aria-controls="mega"><span>{I_TOOLS}</span>Tools</button>
<button data-act="search"><span>{I_SEARCH}</span>Search</button>
<button data-act="theme"><span>{I_THEME}</span>Theme</button>
</nav>
<script src="/assets/site.js" defer></script>
<script src="/assets/words.js" defer></script>
"""

def page(path, title, desc, body, extra="", scripts="", robots="index,follow"):
    out = head(title, desc, path, extra, robots) + header() + body + footer() + scripts + "\n</body></html>\n"
    write(path.strip("/") + "/index.html" if path != "/" else "index.html", out)

# ---------- JSON-LD ----------
def org_ld():
    return {"@context": "https://schema.org", "@graph": [
        {"@type": "Organization", "@id": SITE + "/#org", "name": NAME, "url": SITE + "/", "logo": SITE + "/logo.png", "email": EMAIL},
        {"@type": "WebSite", "@id": SITE + "/#site", "url": SITE + "/", "name": NAME, "inLanguage": "en", "publisher": {"@id": SITE + "/#org"}}]}

def crumbs(items):
    return {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": i + 1, "name": n, "item": SITE + u} for i, (n, u) in enumerate(items)]}

def ld(*objs):
    return "".join(f'<script type="application/ld+json">{jd(o)}</script>\n' for o in objs)

DEPS = {"phonetic-bangla-typing": ["phonetic"], "banglish-to-bangla": ["phonetic"]}
APPCAT = {"taka-finance": "FinanceApplication", "education": "EducationalApplication"}

# ---------- panels ----------
def panel(c, full=True):
    ts = tools_in(c["slug"])
    lis = "".join(f'<li><a href="/tools/{t["slug"]}/">{e(t["name"])}</a></li>' for t in ts)
    return f'<div class="panel" style="--c:{c["color"]}"><h3><a href="/category/{c["slug"]}/">{e(c["name"])}</a></h3><p class="d">{e(c["desc"])}</p><ul>{lis}</ul></div>'

# ---------- home ----------
def build_home():
    popular = ["taka-in-words", "bijoy-unicode-converter", "phonetic-bangla-typing", "income-tax-calculator", "land-converter", "cv-generator", "ssc-hsc-gpa-calculator", "age-calculator"]
    chips = "".join(f'<a href="/tools/{s}/">{e(next(t["name"] for t in T if t["slug"]==s))}</a>' for s in popular)
    body = f"""<main id="main">
<div class="wrap hero">
<div><h1>Everyday Bangladesh tools, in one place.</h1>
<p class="lead">Calculators for taka, tax, loans and land. Converters for Bangla digits and dates. Grade calculators for SSC, HSC and university. Free, fast and made for phones.</p>
<div class="chips" aria-label="Popular tools">{chips}</div></div>
<div class="demo"><label for="demo-in">Try it: write an amount in words</label>
<input id="demo-in" inputmode="decimal" value="1250000.50" aria-describedby="demo-out" autocomplete="off">
<div class="out" id="demo-out" aria-live="polite"></div>
<p style="margin:12px 0 0;font-size:14px"><a href="/tools/taka-in-words/">Open the full Taka in Words tool</a></p></div>
</div>
<section class="sec"><div class="wrap"><h2>All tools</h2><p>{len(T)} free tools in {len(CAT)} categories. More are on the way.</p>
<div class="grid">{"".join(panel(c) for c in CAT.values())}</div></div></section>
<section class="sec"><div class="wrap content"><h2>Free online tools for Bangladesh</h2>
<p>{NAME} brings the calculators people in Bangladesh look for most into one fast website. Write taka in Bangla and English words for a cheque, estimate income tax from NBR slabs, work out a bank loan EMI, convert katha to square feet, check an age for a job circular, or work out your SSC or HSC GPA.</p>
<p>Every tool runs in your browser, so the numbers you type are not stored. Rates such as tax slabs and mobile banking charges are kept up to date by the site team.</p></div></section>
</main>"""
    page("/", "prothomalo.tech - Free Bangla Tools, Taka Calculators & Converters",
         "Free online tools for Bangladesh: taka in words, income tax, VAT, EMI, land converter, Bangla date converter, age, GPA and CGPA calculators.",
         body, extra=ld(org_ld()))

# ---------- category ----------
def build_cats():
    for c in CAT.values():
        ts = tools_in(c["slug"])
        rows = "".join(f'<li><a href="/tools/{t["slug"]}/"><span><strong>{e(t["name"])}</strong><br><span style="color:var(--muted);font-size:14px;font-weight:400">{e(t["short"])}</span></span></a></li>' for t in ts)
        body = f"""<main id="main" class="wrap"><nav class="crumb" aria-label="Breadcrumb"><a href="/">Home</a> / {e(c["name"])}</nav>
<div class="tool-head"><h1>{e(c["name"])} Tools</h1><p>{e(c["desc"])}</p></div>
<div class="panel" style="--c:{c["color"]}"><ul>{rows}</ul></div></main>"""
        page(f"/category/{c['slug']}/", f"{c['name']} Tools for Bangladesh | {NAME}", f"{c['desc']} Free {c['name'].lower()} calculators and converters.", body,
             extra=ld(crumbs([("Home", "/"), (c["name"], f"/category/{c['slug']}/")])))

# ---------- tools ----------
def build_tools():
    for t in T:
        c = CAT[t["cat"]]; p = f"/tools/{t['slug']}/"
        rel = [x for x in tools_in(t["cat"]) if x["slug"] != t["slug"]]
        rel += [x for x in T if x["cat"] != t["cat"]][: max(0, 5 - len(rel))]
        rel_html = "".join(f'<li><a href="/tools/{x["slug"]}/">{e(x["name"])}</a></li>' for x in rel[:6])
        faqs = "".join(f"<details><summary>{e(q)}</summary><p>{e(a)}</p></details>" for q, a in t["faqs"])
        body = f"""<main id="main" class="wrap">
<nav class="crumb" aria-label="Breadcrumb"><a href="/">Home</a> / <a href="/category/{c['slug']}/">{e(c['name'])}</a> / {e(t['name'])}</nav>
<div class="layout"><div>
<div class="tool-head"><h1>{e(t['name'])}</h1><p>{e(t['intro'])}</p></div>
<div class="toolbox" style="--c:{c['color']}"><div id="tool" data-slug="{t['slug']}"><noscript>This tool needs JavaScript. Please turn it on in your browser.</noscript></div></div>
<div class="adslot" data-slot="after-tool"></div>
<section class="content"><h2>How to use</h2><p>{e(t['how'])}</p><h2>Frequently asked questions</h2>{faqs}
<p class="note">{"Only the official site shows your final result. Always confirm there." if t.get("kind") == "result" else "Results are estimates for general information, not legal, tax or financial advice."}</p></section>
</div>
<aside class="side"><div class="panel" style="--c:{c['color']}"><h3>More tools</h3><ul>{rel_html}</ul></div><div class="adslot" data-slot="sidebar"></div></aside>
</div></main>"""
        extra = ld(
            {"@context": "https://schema.org", "@type": "WebApplication", "name": t["name"], "url": SITE + p, "description": t["desc"],
             "applicationCategory": APPCAT.get(t["cat"], "UtilityApplication"), "operatingSystem": "Any", "inLanguage": "en",
             "offers": {"@type": "Offer", "price": "0", "priceCurrency": "BDT"}, "publisher": {"@type": "Organization", "name": NAME, "url": SITE + "/"}},
            crumbs([("Home", "/"), (c["name"], f"/category/{c['slug']}/"), (t["name"], p)]),
            {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
                {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in t["faqs"]]})
        deps = "".join(f'<script src="/assets/{d}.js" defer></script>' for d in DEPS.get(t["slug"], []))
        scripts = deps + ('<script src="/assets/result-hub.js" defer></script>' if t.get("kind") == "result" else f'<script src="/assets/tools/{t["slug"]}.js" defer></script>')
        page(p, t["title"] + " | " + NAME if len(t["title"]) < 52 else t["title"], t["desc"], body, extra=extra, scripts=scripts)

# ---------- static pages ----------
def simple(path, title, desc, h1, inner):
    body = f'<main id="main" class="wrap"><article class="page"><h1>{e(h1)}</h1>{inner}</article></main>'
    page(path, f"{title} | {NAME}", desc, body, extra=ld(crumbs([("Home", "/"), (h1, path)])))

def build_static():
    simple("/about/", "About Us", f"About {NAME}, a free set of calculators and Bangla tools for Bangladesh.", "About us",
     f"""<p>{NAME} is a free collection of calculators, converters and Bangla text tools built for people in Bangladesh. We focus on things people actually need: writing taka in words, estimating tax, converting land units and calculating grades.</p>
<h2>How we work</h2><p>Tools run in your browser, so what you type stays on your device. Rates such as tax slabs and mobile banking charges are reviewed and updated by our team. If you spot a wrong figure, please write to us.</p>
<h2>Independent site</h2><p>{NAME} is an independent tools website. It is not affiliated with any newspaper, media company or government body.</p>
<h2>Contact</h2><p>Email <a href="mailto:{EMAIL}">{EMAIL}</a>.</p>""")
    simple("/contact/", "Contact Us", f"Contact {NAME} to report a wrong rate, suggest a tool or ask a question.", "Contact us",
     f"""<p>We read every message. Write to <a href="mailto:{EMAIL}">{EMAIL}</a> to:</p>
<ul><li>report a wrong rate, slab or figure</li><li>suggest a new tool</li><li>ask about advertising or partnerships</li></ul>
<p>Please include the tool name and a short description. We cannot give personal tax, legal or financial advice.</p>""")
    simple("/privacy-policy/", "Privacy Policy", f"How {NAME} handles data, cookies, analytics and advertising.", "Privacy policy",
     f"""<p>Last updated: {TODAY}.</p>
<h2>What you enter in tools</h2><p>Calculators run in your browser. We do not send or store the numbers, dates or text you type into a tool.</p>
<h2>Analytics and cookies</h2><p>We may use Google Analytics to understand which pages are used. It may set cookies and collect anonymous usage data such as pages viewed, device type and approximate location.</p>
<h2>Advertising</h2><p>We may show ads from Google AdSense. Google and its partners may use cookies to show ads based on your visits to this and other sites. You can manage ad personalisation at <a href="https://adssettings.google.com" rel="noopener">Google Ad Settings</a>.</p>
<h2>Third-party services</h2><p>Pages load fonts from Google Fonts. These services receive your IP address when they load.</p>
<h2>Your choices</h2><p>You can block cookies in your browser settings. Most tools keep working without them.</p>
<h2>Contact</h2><p>Questions about privacy: <a href="mailto:{EMAIL}">{EMAIL}</a>.</p>""")
    simple("/terms/", "Terms & Conditions", f"Terms of use for {NAME}.", "Terms & conditions",
     f"""<p>By using {NAME} you agree to these terms.</p>
<h2>Use of tools</h2><p>Tools are provided free for personal use, as is. We try to keep them accurate but do not guarantee results.</p>
<h2>No professional advice</h2><p>Nothing on this site is legal, tax, religious or financial advice. Check official sources or a qualified professional before you decide.</p>
<h2>Content</h2><p>You may link to our pages. Do not copy the site's content or code in bulk without permission.</p>
<h2>Changes</h2><p>We may change or remove tools and update these terms at any time.</p>
<h2>Contact</h2><p><a href="mailto:{EMAIL}">{EMAIL}</a></p>""")
    simple("/disclaimer/", "Disclaimer", f"Disclaimer for results and information on {NAME}.", "Disclaimer",
     f"""<p>Results on {NAME} are estimates for general information. Tax slabs, mobile banking charges, land measures and other rates change and can differ by region or provider.</p>
<p>Always confirm with the National Board of Revenue, your bank, your mobile financial service, your land office, your institution or a qualified expert before acting on a result.</p>
<p>{NAME} is an independent website and is not affiliated with any newspaper, media company, bank, mobile operator or government body. Brand names such as bKash, Nagad and Rocket belong to their owners and appear only to describe what a tool calculates.</p>""")
    write("404.html", head("Page not found | " + NAME, "This page does not exist.", "/404.html", robots="noindex") + header() +
          '<main id="main" class="wrap"><article class="page"><h1>Page not found</h1><p>This page may have moved. Search for a tool with <span class="kbd">Ctrl K</span> or go to the <a href="/">home page</a>.</p></article></main>' + footer() + "</body></html>")

# ---------- seo files ----------
def build_seo():
    urls = ["/"] + [f"/category/{c}/" for c in CAT] + [f"/tools/{t['slug']}/" for t in T] + ["/about/", "/contact/", "/privacy-policy/", "/terms/", "/disclaimer/"]
    pr = lambda u: "1.0" if u == "/" else "0.8" if u.startswith("/tools/") else "0.6" if u.startswith("/category/") else "0.3"
    write("sitemap.xml", '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' +
          "".join(f"<url><loc>{SITE}{u}</loc><lastmod>{TODAY}</lastmod><priority>{pr(u)}</priority></url>\n" for u in urls) + "</urlset>\n")
    write("robots.txt", f"User-agent: *\nAllow: /\nDisallow: /admin\nDisallow: /api/\n\nSitemap: {SITE}/sitemap.xml\n")
    write("_routes.json", json.dumps({"version": 1, "include": ["/*"], "exclude": ["/assets/*", "/logo.png", "/og-image.png", "/favicon.ico", "/apple-touch-icon.png", "/sitemap.xml", "/robots.txt"]}, indent=1))
    write("_headers", "/*\n  X-Content-Type-Options: nosniff\n  Referrer-Policy: strict-origin-when-cross-origin\n  X-Frame-Options: SAMEORIGIN\n/assets/*\n  Cache-Control: public, max-age=86400\n")
    idx = [{"n": t["name"], "u": f"/tools/{t['slug']}/", "c": CAT[t["cat"]]["name"], "k": t["kw"] + ", " + t["short"], "s": t["slug"], "t": t["title"], "d": t["desc"]} for t in T]
    write("assets/results.json", json.dumps({t["slug"]: {"name": t["name"], "url": t["url"], "group": t["group"], "fields": t["fields"], "rf": t["rf"], "fetchable": t["fetchable"], "captcha": t["captcha"], "verify": t["verify"], "note": t["note"]} for t in T if t.get("kind") == "result"}, ensure_ascii=False))
    write("assets/search-index.json", json.dumps(idx, ensure_ascii=False))

if __name__ == "__main__":
    for d in ("tools", "category", "about", "contact", "privacy-policy", "terms", "disclaimer"):
        shutil.rmtree(os.path.join(OUT, d), ignore_errors=True)
    build_home(); build_cats(); build_tools(); build_static(); build_seo()
    print("Built", len(T), "tool pages ->", OUT)
