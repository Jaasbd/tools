#!/usr/bin/env python3
"""Static site generator for prothomalo.tech. Run: python3 build.py  (writes into ./public)"""
import json, os, shutil, sys, datetime, html, importlib, hashlib
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "data"))
from tools import CATS, T
import results  # noqa: F401  (adds result hub pages to T)
from categories import CATX, HOME_FAQS

CONTENT = {}
for _m in ("content_fin1", "content_fin2", "content_bn", "content_bn2", "content_edu", "content_misc", "content_results"):
    CONTENT.update(importlib.import_module(_m).C)

SITE = "https://prothomalo.tech"
NAME = "prothomalo.tech"
EMAIL = "contact@prothomalo.tech"
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "public")
# Update this date only when content is genuinely reviewed, so freshness signals stay honest.
CONTENT_DATE = "2026-12-15"
_d = datetime.date.fromisoformat(CONTENT_DATE)
CONTENT_DATE_HUMAN = f"{_d.day} {_d.strftime('%B %Y')}"
YEAR = _d.year
CAT = {c[0]: dict(slug=c[0], name=c[1], color=c[2], desc=c[3]) for c in CATS}
e = html.escape

def _asset_ver(*names):
    h = hashlib.md5()
    for n in names:
        try:
            h.update(open(os.path.join(OUT, "assets", n), "rb").read())
        except OSError:
            pass
    return h.hexdigest()[:8]
# Version query string changes whenever the file changes, so browsers and Cloudflare never serve a stale copy.
V_CSS = _asset_ver("site.css")
V_JS = _asset_ver("site.js")
V_WORDS = _asset_ver("words.js")

def jd(o):
    return json.dumps(o, ensure_ascii=False).replace("</", "<\\/")

def write(path, content):
    p = os.path.join(OUT, path)
    os.makedirs(os.path.dirname(p), exist_ok=True)
    with open(p, "w", encoding="utf-8") as f:
        f.write(content)

# ---------- icons ----------
def svg(d, size=20, fill=False, sw=2):
    return f'<svg width="{size}" height="{size}" viewBox="0 0 24 24" aria-hidden="true" fill="{"currentColor" if fill else "none"}" stroke="currentColor" stroke-width="{sw}" stroke-linecap="round" stroke-linejoin="round">{d}</svg>'
ICON_D = {
 "taka-finance": '<rect x="3" y="6" width="18" height="13" rx="2"/><path d="M3 10h18M16 14.5h2"/>',
 "bangla-language": '<text x="12" y="17.5" text-anchor="middle" font-size="15" font-weight="700" fill="currentColor" stroke="none" font-family="Noto Sans Bengali,Nirmala UI,sans-serif">অ</text>',
 "land-property": '<path d="M4 4h16v16H4z"/><path d="M4 12h16M12 4v16"/>',
 "date-religion": '<rect x="3" y="5" width="18" height="16" rx="2"/><path d="M3 10h18M8 3v4M16 3v4"/>',
 "govt-daily": '<rect x="3" y="5" width="18" height="14" rx="2"/><circle cx="9" cy="11" r="2"/><path d="M6 16c.5-2 5.5-2 6 0M14 10h4M14 14h3"/>',
 "education": '<path d="M2 9l10-5 10 5-10 5z"/><path d="M6 11v5c3 2 9 2 12 0v-5"/>',
 "results": '<path d="M6 3h9l4 4v14H6z"/><path d="M9 14l2 2 4-4"/>',
}
def cicon(slug, size=22):
    return svg(ICON_D[slug], size)
I_THEME = svg('<circle cx="12" cy="12" r="9"/><path d="M12 3a9 9 0 0 1 0 18z" fill="currentColor"/>')
I_HOME = svg('<path d="M3 11l9-8 9 8"/><path d="M5 10v10h14V10"/>')
I_TOOLS = svg('<rect x="3" y="3" width="7" height="7" rx="1.5"/><rect x="14" y="3" width="7" height="7" rx="1.5"/><rect x="3" y="14" width="7" height="7" rx="1.5"/><rect x="14" y="14" width="7" height="7" rx="1.5"/>')
I_SEARCH = svg('<circle cx="11" cy="11" r="7"/><path d="M20 20l-3.5-3.5"/>')
I_ARROW = svg('<path d="M5 12h14M13 6l6 6-6 6"/>', 18)
I_CHECK = svg('<path d="M5 12.5l4.5 4.5L19 7.5"/>', 16, sw=2.5)

def tools_in(cat):
    return [t for t in T if t["cat"] == cat]
def tool(slug):
    return next(t for t in T if t["slug"] == slug)

# ---------- head / header / footer ----------
def head(title, desc, path, extra="", robots="index,follow", keywords=""):
    url = SITE + path
    kw = f'<meta name="keywords" content="{e(keywords)}">\n' if keywords else ""
    return f"""<!doctype html>
<html lang="en"><head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<title>{e(title)}</title>
<meta name="description" content="{e(desc)}">
{kw}<meta name="robots" content="{robots}, max-image-preview:large, max-snippet:-1">
<meta name="author" content="{NAME} editorial team">
<link rel="canonical" href="{url}">
<link rel="alternate" type="text/plain" href="/llms.txt" title="Site summary for AI assistants">
<link rel="icon" href="/favicon.ico" sizes="any"><link rel="apple-touch-icon" href="/apple-touch-icon.png">
<meta name="theme-color" content="#07182b">
<meta property="og:type" content="website"><meta property="og:site_name" content="{NAME}">
<meta property="og:title" content="{e(title)}"><meta property="og:description" content="{e(desc)}">
<meta property="og:url" content="{url}"><meta property="og:image" content="{SITE}/og-image.png">
<meta name="twitter:card" content="summary_large_image"><meta name="twitter:title" content="{e(title)}"><meta name="twitter:description" content="{e(desc)}">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600&family=Noto+Sans+Bengali:wght@400;500;600;700&family=Plus+Jakarta+Sans:wght@600;700;800&display=swap">
<link rel="stylesheet" href="/assets/site.css?v={V_CSS}">
<script>try{{var t=localStorage.getItem('po-theme');if(t)document.documentElement.dataset.theme=t}}catch(e){{}}</script>
{extra}
</head><body>
<a class="skip" href="#main">Skip to content</a>
<div id="announce" hidden></div>
"""

def header():
    mega = "".join(
        f'<div class="mcol" style="--c:{c["color"]}"><h3><a href="/category/{c["slug"]}/">{e(c["name"])}</a></h3>'
        + "".join(f'<a class="t" href="/tools/{t["slug"]}/">{e(t["name"])}</a>' for t in tools_in(c["slug"]))
        + "</div>" for c in CAT.values())
    return f"""<header class="bar">
<a class="brand" href="/" aria-label="{NAME} home"><img src="/assets/logo-64.png" width="36" height="36" alt=""><span>prothomalo<b>.tech</b></span></a>
<nav class="primary" aria-label="Main">
<button class="tools-btn" data-act="tools" aria-expanded="false" aria-controls="mega"><i></i>All tools</button>
<a href="/category/taka-finance/">Finance</a><a href="/category/bangla-language/">Bangla</a><a href="/category/date-religion/">Dates</a><a href="/category/education/">Education</a><a href="/category/results/">Results</a>
</nav>
<button class="search-btn" data-act="search" aria-label="Search tools">{I_SEARCH}<span>Search 43 tools</span><kbd>Ctrl K</kbd></button>
<button class="icon-btn" data-act="theme" aria-label="Switch light or dark theme">{I_THEME}</button>
</header>
<div id="mega" hidden>{mega}</div>
<dialog id="palette" aria-label="Search tools"><input id="q" type="search" placeholder="Search tools, e.g. tax, katha, GPA, bijoy" autocomplete="off" aria-label="Search tools"><ul id="res"></ul></dialog>
"""

POPULAR = ["taka-in-words", "bijoy-unicode-converter", "phonetic-bangla-typing", "income-tax-calculator", "land-converter", "cv-generator", "ssc-hsc-gpa-calculator", "age-calculator"]

def footer():
    cats = "".join(f'<a href="/category/{c["slug"]}/">{e(c["name"])}</a>' for c in CAT.values())
    pop = "".join(f'<a href="/tools/{s}/">{e(tool(s)["name"])}</a>' for s in POPULAR)
    return f"""<footer><div class="wrap">
<div class="fbase">
<div class="fabout"><a class="brand" href="/"><img src="/assets/logo-64.png" width="36" height="36" alt=""><span>prothomalo<b>.tech</b></span></a>
<p>Free calculators, converters and Bangla tools for everyday life in Bangladesh. No sign-up. Your inputs stay in your browser.</p>
<p><a href="mailto:{EMAIL}">{EMAIL}</a></p><ul id="social" hidden></ul></div>
<div><h4>Categories</h4>{cats}</div>
<div><h4>Popular tools</h4>{pop}</div>
<div><h4>Company</h4><a href="/about/">About us</a><a href="/editorial-policy/">Editorial policy</a><a href="/contact/">Contact us</a><a href="/privacy-policy/">Privacy policy</a><a href="/terms/">Terms &amp; conditions</a><a href="/disclaimer/">Disclaimer</a></div>
</div>
<div class="copy">© {YEAR} {NAME}. Independent site. Results are estimates for general guidance, not legal, tax or financial advice.</div>
</div></footer>
<nav class="dock" aria-label="Quick navigation">
<a href="/"><span>{I_HOME}</span>Home</a>
<button id="dock-tools" data-act="tools" aria-expanded="false" aria-controls="mega"><span>{I_TOOLS}</span>Tools</button>
<button data-act="search"><span>{I_SEARCH}</span>Search</button>
<button data-act="theme"><span>{I_THEME}</span>Theme</button>
</nav>
<script src="/assets/site.js?v={V_JS}" defer></script>
<script src="/assets/words.js?v={V_WORDS}" defer></script>
"""

def page(path, title, desc, body, extra="", scripts="", robots="index,follow", keywords=""):
    out = head(title, desc, path, extra, robots, keywords) + header() + body + footer() + scripts + "\n</body></html>\n"
    write(path.strip("/") + "/index.html" if path != "/" else "index.html", out)

# ---------- JSON-LD ----------
def org_ld():
    return {"@context": "https://schema.org", "@graph": [
        {"@type": "Organization", "@id": SITE + "/#org", "name": NAME, "url": SITE + "/", "logo": SITE + "/logo.png", "email": EMAIL,
         "description": "Free calculators, converters and Bangla text tools for Bangladesh."},
        {"@type": "WebSite", "@id": SITE + "/#site", "url": SITE + "/", "name": NAME, "inLanguage": ["en", "bn"], "publisher": {"@id": SITE + "/#org"}}]}

def crumbs(items):
    return {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": i + 1, "name": n, "item": SITE + u} for i, (n, u) in enumerate(items)]}

def faq_ld(faqs):
    return {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
        {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in faqs]}

def ld(*objs):
    return "".join(f'<script type="application/ld+json">{jd(o)}</script>\n' for o in objs)

DEPS = {"phonetic-bangla-typing": ["phonetic"], "banglish-to-bangla": ["phonetic"]}
APPCAT = {"taka-finance": "FinanceApplication", "education": "EducationalApplication"}

# ---------- components ----------
def tcard(t):
    c = CAT[t["cat"]]
    return (f'<a class="tcard" href="/tools/{t["slug"]}/" style="--c:{c["color"]}"><span class="ic">{cicon(t["cat"])}</span>'
            f'<span class="tx"><strong>{e(t["name"])}</strong><small>{e(t["short"])}</small></span><span class="go">{I_ARROW}</span></a>')

def panel(c):
    ts = tools_in(c["slug"])
    lis = "".join(f'<li><a href="/tools/{t["slug"]}/">{e(t["name"])}</a></li>' for t in ts)
    return (f'<div class="panel" style="--c:{c["color"]}"><h3><span class="ic">{cicon(c["slug"], 18)}</span><a href="/category/{c["slug"]}/">{e(c["name"])}</a></h3>'
            f'<p class="d">{e(c["desc"])}</p><ul>{lis}</ul></div>')

def faq_html(faqs):
    return "".join(f"<details><summary>{e(q)}</summary><p>{e(a)}</p></details>" for q, a in faqs)

def paras(lst):
    return "".join(f"<p>{e(p)}</p>" for p in lst)

def dtable(rows):
    if not rows:
        return ""
    head_ = "".join(f"<th>{e(x)}</th>" for x in rows[0])
    body = "".join("<tr>" + "".join(f"<td>{e(x)}</td>" for x in r) + "</tr>" for r in rows[1:])
    return f'<div class="scroll"><table class="dt"><thead><tr>{head_}</tr></thead><tbody>{body}</tbody></table></div>'

# ---------- home ----------
def shorten(title, limit=62):
    if len(title) <= limit:
        return title
    for sep in (" (", " - ", ": "):
        i = title.find(sep)
        if 25 < i <= limit:
            return title[:i]
    return title[:limit].rsplit(" ", 1)[0]

def build_home():
    chips = "".join(f'<a href="/tools/{s}/">{e(tool(s)["name"])}</a>' for s in POPULAR)
    cats = "".join(
        f'<a class="ccard" href="/category/{c["slug"]}/" style="--c:{c["color"]}"><span class="ic">{cicon(c["slug"], 26)}</span>'
        f'<strong>{e(c["name"])}</strong><small>{e(c["desc"])}</small><span class="n">{len(tools_in(c["slug"]))} tools {I_ARROW}</span></a>'
        for c in CAT.values())
    popular = "".join(tcard(tool(s)) for s in POPULAR)
    feats = [
     ("Free, no sign-up", "Open a tool and use it. There are no accounts, limits or hidden steps."),
     ("Private by design", "Calculators run in your browser, so numbers, dates and text you type are not sent to our servers."),
     ("Built for Bangladesh", "Lakh and crore, katha and bigha, Bangla digits, NBR style tax, SSC and HSC grading."),
     ("Fast on any phone", "Lightweight static pages with large inputs and a bottom navigation bar for one-hand use."),
    ]
    feat_html = "".join(f'<div class="feat"><span class="tick">{I_CHECK}</span><h3>{e(a)}</h3><p>{e(b)}</p></div>' for a, b in feats)
    searches = ["taka in words", "bijoy to unicode converter", "bangla typing online", "income tax calculator bd", "katha to square feet", "bangla date converter", "age calculator for job",
                "ssc gpa calculator", "hsc gpa calculator", "cgpa calculator", "emi calculator bangladesh", "vat calculator 15%", "zakat calculator", "bkash cash out charge", "vori to gram",
                "cv maker bangladesh", "chutir darkhasto", "nu result", "du admission result", "mbbs admission result"]
    sch = "".join(f"<li>{e(s)}</li>" for s in searches)
    body = f"""<main id="main">
<section class="hero"><div class="wrap herogrid">
<div><span class="pill">43 free tools &middot; Bangla &amp; English</span>
<h1>Free online tools for Bangladesh</h1>
<p class="lead">Taka in words, income tax, EMI, land converter, Bijoy to Unicode, Bangla typing, GPA, age and official result links. Fast, private and built for phones.</p>
<button class="bigsearch" data-act="search" aria-label="Search tools">{I_SEARCH}<span>Search tools, e.g. tax, katha, GPA, bijoy</span><kbd>Ctrl K</kbd></button>
<div class="chips" aria-label="Popular tools">{chips}</div></div>
<div class="demo"><label for="demo-in">Try it: write an amount in words</label>
<input id="demo-in" inputmode="decimal" value="1250000.50" aria-describedby="demo-out" autocomplete="off">
<div class="out" id="demo-out" aria-live="polite"></div>
<p style="margin:12px 0 0;font-size:14px"><a href="/tools/taka-in-words/">Open the full Taka in Words tool</a></p></div>
</div></section>
<section class="stats"><div class="wrap statgrid">
<div><b>{len(T)}</b><span>free tools</span></div><div><b>{len(CAT)}</b><span>categories</span></div><div><b>0</b><span>sign-ups needed</span></div><div><b>100%</b><span>runs in your browser</span></div>
</div></section>
<section class="sec"><div class="wrap"><div class="sechead"><h2>Browse by category</h2><p>Pick a topic to see every tool in it.</p></div>
<div class="cats">{cats}</div></div></section>
<section class="sec alt"><div class="wrap"><div class="sechead"><h2>Most used tools</h2><p>The calculators and converters people open every day.</p></div>
<div class="tcards">{popular}</div></div></section>
<section class="sec"><div class="wrap"><div class="sechead"><h2>All {len(T)} tools</h2><p>Every tool, grouped by category.</p></div>
<div class="grid">{"".join(panel(c) for c in CAT.values())}</div></div></section>
<section class="sec alt"><div class="wrap"><div class="sechead"><h2>Why people use {NAME}</h2></div><div class="feats">{feat_html}</div></div></section>
<section class="sec"><div class="wrap content wide">
<h2>Free online tools for Bangladesh: calculators, converters and Bangla utilities</h2>
<p>{NAME} brings the calculators and converters that people in Bangladesh search for most into one fast website. Instead of hunting for a different site for every task, you can write taka in words for a cheque, estimate income tax, work out a bank loan EMI, convert katha to square feet, convert Bijoy text to Unicode, type Bangla with an English keyboard, check an age for a job circular or work out your SSC and HSC GPA. Every tool is free and works on a phone.</p>
<h3>Money, tax and savings tools</h3>
<p>Our <a href="/category/taka-finance/">taka and finance tools</a> follow local conventions. <a href="/tools/taka-in-words/">Taka in Words</a> writes amounts in Bangla and English using lakh and crore. The <a href="/tools/emi-calculator/">loan EMI calculator</a> uses the reducing balance method common in Bangladeshi banks. The <a href="/tools/income-tax-calculator/">income tax calculator</a> shows tax slab by slab, and the <a href="/tools/vat-calculator/">VAT calculator</a> adds or removes VAT at 15%, 10%, 7.5%, 5% or your own rate. You can also estimate <a href="/tools/fdr-dps-calculator/">FDR and DPS maturity</a>, <a href="/tools/zakat-calculator/">zakat</a>, <a href="/tools/salary-overtime-pf-calculator/">overtime and provident fund</a>, <a href="/tools/mobile-banking-cash-out-calculator/">bKash, Nagad and Rocket cash out charges</a>, <a href="/tools/gold-vori-converter/">gold vori to gram</a> and <a href="/tools/faraid-calculator/">faraid inheritance shares</a>.</p>
<h3>Bangla typing and text tools</h3>
<p>Bangla text is still awkward on many devices. Use the <a href="/tools/bijoy-unicode-converter/">Bijoy to Unicode converter</a> to fix garbled text from old documents, the <a href="/tools/phonetic-bangla-typing/">phonetic Bangla typing</a> tool for Avro-style typing without installing anything, <a href="/tools/banglish-to-bangla/">Banglish to Bangla</a> conversion, the <a href="/tools/bangla-number-converter/">Bangla number converter</a>, the <a href="/tools/bangla-word-counter/">Bangla word counter</a>, <a href="/tools/bangla-stylish-text/">stylish text</a> for your Facebook bio and a <a href="/tools/bangla-typing-test/">Bangla typing speed test</a>.</p>
<h3>Land, dates and daily life</h3>
<p>The <a href="/tools/land-converter/">land converter</a> changes katha, bigha, decimal, ojut and acre into square feet, with an adjustable katha size for your district. The <a href="/tools/date-converter/">date converter</a> and <a href="/tools/bangla-calendar/">Bangla calendar</a> move between English, Bangla and Hijri dates, and the <a href="/tools/age-calculator/">age calculator</a> gives exact age for any cut-off date. The <a href="/tools/cv-generator/">CV maker</a> and <a href="/tools/application-generator/">application writer</a> create printable drafts in Bangla and English.</p>
<h3>Education, results and admission</h3>
<p>Students can use the <a href="/tools/ssc-hsc-gpa-calculator/">SSC and HSC GPA calculator</a>, the <a href="/tools/cgpa-calculator/">CGPA calculator</a>, the <a href="/tools/admission-marks-calculator/">admission marks calculator</a>, a <a href="/tools/class-routine-maker/">class routine maker</a>, an <a href="/tools/bangla-alphabet-chart/">alphabet chart</a> and a <a href="/tools/formula-sheet/">formula sheet</a>. When results are announced, the <a href="/category/results/">result link hub</a> takes you to official portals for National University, Dhaka University, medical, GST, agricultural cluster, RUET and Jagannath University.</p>
<h3>How we keep the tools trustworthy</h3>
<p>Tools use standard formulas and published rules. Values that change, such as tax slabs and mobile banking charges, are kept in editable settings and reviewed by the site team. Each tool page explains its assumptions and links to official sources. Read our <a href="/editorial-policy/">editorial policy</a> to see how we handle corrections.</p>
</div></section>
<section class="sec alt"><div class="wrap content wide"><h2>Frequently asked questions</h2>{faq_html(HOME_FAQS)}</div></section>
<section class="sec"><div class="wrap"><div class="sechead"><h2>Popular searches</h2><p>Things people look up on {NAME}.</p></div><ul class="tags">{sch}</ul></div></section>
</main>"""
    items = [{"@type": "ListItem", "position": i + 1, "name": t["name"], "url": SITE + f"/tools/{t['slug']}/"} for i, t in enumerate(T)]
    page("/", "prothomalo.tech - Free Bangla Tools, Taka in Words, Tax & EMI",
         "43 free online tools for Bangladesh: taka in words, income tax, VAT, EMI, land converter, Bijoy to Unicode, Bangla typing, date converter, age, GPA, CGPA and result links.",
         body, extra=ld(org_ld(), {"@context": "https://schema.org", "@type": "ItemList", "name": f"{NAME} tools", "itemListElement": items}, faq_ld(HOME_FAQS)),
         keywords="free tools bangladesh, taka in words, bijoy to unicode, bangla typing, income tax calculator bd, emi calculator, land converter, katha to sq ft, age calculator, gpa calculator, বাংলা টুলস, টাকা কথায়, বাংলা টাইপিং")

# ---------- category ----------
def build_cats():
    for c in CAT.values():
        ts = tools_in(c["slug"]); x = CATX[c["slug"]]
        cards = "".join(tcard(t) for t in ts)
        others = "".join(f'<a href="/category/{o["slug"]}/">{e(o["name"])}</a>' for o in CAT.values() if o["slug"] != c["slug"])
        body = f"""<main id="main" class="wrap"><nav class="crumb" aria-label="Breadcrumb"><a href="/">Home</a> / {e(c["name"])}</nav>
<div class="cathead" style="--c:{c["color"]}"><span class="ic">{cicon(c["slug"], 30)}</span><div><h1>{e(x["h1"])}</h1><p class="bn" lang="bn">{e(x["bn"])}</p><p class="lede">{e(c["desc"])} {len(ts)} free tools.</p></div></div>
<div class="tcards">{cards}</div>
<div class="content wide"><h2>About these tools</h2>{paras(x["intro"])}<h2>Frequently asked questions</h2>{faq_html(x["faqs"])}
<h2>Explore other categories</h2><p class="chips2">{others}</p></div></main>"""
        items = [{"@type": "ListItem", "position": i + 1, "name": t["name"], "url": SITE + f"/tools/{t['slug']}/"} for i, t in enumerate(ts)]
        page(f"/category/{c['slug']}/", shorten(f"{c['name']} Tools | {NAME}"), f"{c['desc']} {len(ts)} free tools: " + ", ".join(t["name"] for t in ts[:4]) + ".", body,
             extra=ld(crumbs([("Home", "/"), (c["name"], f"/category/{c['slug']}/")]),
                      {"@context": "https://schema.org", "@type": "CollectionPage", "name": x["h1"], "url": SITE + f"/category/{c['slug']}/", "description": c["desc"], "inLanguage": "en", "isPartOf": {"@id": SITE + "/#site"}},
                      {"@context": "https://schema.org", "@type": "ItemList", "itemListElement": items}, faq_ld(x["faqs"])),
             keywords=", ".join(x["kw"]))

# ---------- tools ----------
def tool_page(t):
    c = CAT[t["cat"]]; ct = CONTENT[t["slug"]]; p = f"/tools/{t['slug']}/"
    name = t["name"]; is_res = t.get("kind") == "result"
    all_faqs = list(t["faqs"]) + list(ct["faqs"])
    sections = []   # (id, title, html)
    sections.append(("what", f"How does the {name} page work?" if is_res else f"What is {name}?", paras(ct["what"])))
    sections.append(("how", f"How to use {name}", "<ol class=\"steps\">" + "".join(f"<li><strong>{e(a)}</strong><span>{e(b)}</span></li>" for a, b in ct["steps"]) + "</ol><p class=\"hint\">" + e(t["how"]) + "</p>"))
    f = ct.get("formula")
    if f:
        sections.append(("method", f["title"], paras(f.get("body", [])) + dtable(f.get("table"))))
    ex = ct.get("example")
    if ex:
        rows = "".join(f"<tr><th>{e(a)}</th><td>{e(b)}</td></tr>" for a, b in ex["rows"])
        sections.append(("example", ex["title"], f"<p>{e(ex['body'])}</p><div class=\"scroll\"><table class=\"dt kvt\"><tbody>{rows}</tbody></table></div>"))
    sections.append(("tips", "Tips and common mistakes", "<ul class=\"ticks\">" + "".join(f"<li>{e(x)}</li>" for x in ct["tips"]) + "</ul>"))
    sections.append(("uses", f"Who uses {name}?", "<ul class=\"ticks\">" + "".join(f"<li>{e(x)}</li>" for x in ct["usecases"]) + "</ul>"))
    sections.append(("faq", f"{name}: frequently asked questions", faq_html(all_faqs)))
    bn_chips = "".join(f"<li lang=\"bn\">{e(k)}</li>" for k in ct["bn_kw"])
    en_chips = "".join(f"<li>{e(k)}</li>" for k in ct["kw_extra"])
    sections.append(("searches", "People also search for", f'<p class="bnname" lang="bn"><strong>{e(ct["bn_name"])}</strong></p><ul class="tags" lang="bn">{bn_chips}</ul><ul class="tags">{en_chips}</ul>'))
    if ct["sources"]:
        sections.append(("sources", "Official sources", "<ul class=\"ticks\">" + "".join(f'<li><a href="{e(u)}" rel="noopener nofollow" target="_blank">{e(l)}</a></li>' for l, u in ct["sources"]) + "</ul>"))
    rel_slugs = [s for s in ct["related"] if s != t["slug"]][:4]
    rel_cards = "".join(tcard(tool(s)) for s in rel_slugs)
    sections.append(("related", "Related tools", f'<div class="tcards">{rel_cards}</div>'))
    sec_html = "".join(f'<section id="{i}" class="blk"><h2>{e(h)}</h2>{b}</section>' for i, h, b in sections)
    toc = "".join(f'<li><a href="#{i}">{e(h)}</a></li>' for i, h, b in sections)
    sib = [x for x in tools_in(t["cat"]) if x["slug"] != t["slug"]]
    sib += [x for x in T if x["cat"] != t["cat"]][: max(0, 5 - len(sib))]
    sib_html = "".join(f'<li><a href="/tools/{x["slug"]}/">{e(x["name"])}</a></li>' for x in sib[:6])
    note = "Only the official site shows your final result. This page is not an official result publisher. Always confirm on the official site." if is_res else "Results are estimates for general information, not legal, tax or financial advice."
    body = f"""<main id="main" class="wrap">
<nav class="crumb" aria-label="Breadcrumb"><a href="/">Home</a> / <a href="/category/{c['slug']}/">{e(c['name'])}</a> / {e(name)}</nav>
<div class="tool-head" style="--c:{c['color']}"><a class="eyebrow" href="/category/{c['slug']}/"><span class="ic">{cicon(c['slug'], 16)}</span>{e(c['name'])}</a>
<h1>{e(ct['h1'])}</h1><p class="lede">{e(t['intro'])}</p>
<ul class="meta"><li>{I_CHECK} Free</li><li>{I_CHECK} No sign-up</li><li>{I_CHECK} Runs in your browser</li><li>Reviewed {CONTENT_DATE_HUMAN}</li></ul></div>
<div class="layout"><div class="maincol">
<div class="toolbox" style="--c:{c['color']}"><div id="tool" data-slug="{t['slug']}"><noscript>This tool needs JavaScript. Please turn it on in your browser.</noscript></div></div>
<div class="adslot" data-slot="after-tool"></div>
<section class="answer" id="quick-answer"><h2>Quick answer</h2><p>{e(ct['tldr'])}</p></section>
<article class="content">{sec_html}
<p class="byline">Written by the {NAME} <a href="/editorial-policy/">editorial team</a>. Last reviewed {CONTENT_DATE_HUMAN}.</p>
<p class="note">{e(note)}</p></article>
</div>
<aside class="side"><div class="panel toc" style="--c:{c['color']}"><h3>On this page</h3><ol>{toc}</ol></div>
<div class="panel" style="--c:{c['color']}"><h3>More tools</h3><ul>{sib_html}</ul></div><div class="adslot" data-slot="sidebar"></div></aside>
</div></main>"""
    howto = {"@context": "https://schema.org", "@type": "HowTo", "name": f"How to use {name}", "description": t["intro"],
             "step": [{"@type": "HowToStep", "position": i + 1, "name": a, "text": b, "url": f"{SITE}{p}#how"} for i, (a, b) in enumerate(ct["steps"])]}
    app = {"@context": "https://schema.org", "@type": "WebApplication", "@id": SITE + p + "#app", "name": name, "url": SITE + p, "description": t["desc"],
           "applicationCategory": APPCAT.get(t["cat"], "UtilityApplication"), "operatingSystem": "Any", "inLanguage": ["en", "bn"], "isAccessibleForFree": True,
           "offers": {"@type": "Offer", "price": "0", "priceCurrency": "BDT"}, "publisher": {"@id": SITE + "/#org"}}
    webpage = {"@context": "https://schema.org", "@type": "WebPage", "@id": SITE + p + "#page", "url": SITE + p, "name": t["title"], "description": t["desc"],
               "dateModified": CONTENT_DATE, "inLanguage": "en", "isPartOf": {"@id": SITE + "/#site"}, "about": {"@id": SITE + p + "#app"},
               "speakable": {"@type": "SpeakableSpecification", "cssSelector": ["h1", "#quick-answer p"]}, "publisher": {"@id": SITE + "/#org"}}
    extra = ld(app, webpage, crumbs([("Home", "/"), (c["name"], f"/category/{c['slug']}/"), (name, p)]), faq_ld(all_faqs), howto)
    deps = "".join(f'<script src="/assets/{d}.js" defer></script>' for d in DEPS.get(t["slug"], []))
    scripts = deps + ('<script src="/assets/result-hub.js" defer></script>' if is_res else f'<script src="/assets/tools/{t["slug"]}.js" defer></script>')
    kws = ", ".join(dict.fromkeys([k.strip() for k in t["kw"].split(",")] + ct["kw_extra"][:14] + ct["bn_kw"][:8]))
    title = t["title"] + " | " + NAME if len(t["title"]) < 46 else shorten(t["title"])
    page(p, title, t["desc"], body, extra=extra, scripts=scripts, keywords=kws)

def build_tools():
    for t in T:
        tool_page(t)

# ---------- static pages ----------
def simple(path, title, desc, h1, inner):
    body = f'<main id="main" class="wrap"><article class="page"><h1>{e(h1)}</h1>{inner}</article></main>'
    page(path, f"{title} | {NAME}", desc, body, extra=ld(crumbs([("Home", "/"), (h1, path)])))

def build_static():
    simple("/about/", "About Us", f"About {NAME}, a free set of calculators and Bangla tools for Bangladesh.", "About us",
     f"""<p>{NAME} is a free collection of calculators, converters and Bangla text tools built for people in Bangladesh. We focus on things people actually need: writing taka in words, estimating tax, converting land units and calculating grades.</p>
<h2>How we work</h2><p>Tools run in your browser, so what you type stays on your device. Rates such as tax slabs and mobile banking charges are reviewed and updated by our team. If you spot a wrong figure, please write to us. Read our <a href="/editorial-policy/">editorial policy</a> for details.</p>
<h2>Independent site</h2><p>{NAME} is an independent tools website. It is not affiliated with any newspaper, media company or government body.</p>
<h2>Contact</h2><p>Email <a href="mailto:{EMAIL}">{EMAIL}</a>.</p>""")
    simple("/editorial-policy/", "Editorial Policy", f"How {NAME} builds, reviews and corrects its tools and guides.", "Editorial policy",
     f"""<p>This page explains how the tools and guides on {NAME} are made and how we handle mistakes.</p>
<h2>How tools are built</h2><p>Each calculator applies a standard formula or a published rule, for example reducing-balance EMI or progressive tax slabs. Worked examples on tool pages use clearly labelled sample numbers.</p>
<h2>Rates and rules that change</h2><p>Tax slabs, VAT treatment, mobile banking charges and similar values change. We keep them in editable settings, show which assumptions a tool uses and link to the official source. The review date on each page shows when its content was last checked.</p>
<h2>Sources</h2><p>Where a page relies on an official rule, we point to the official website, such as the National Board of Revenue, Bangladesh Bank, the Election Commission or the relevant university. Result pages are quick links to official portals and are not the publisher of any result.</p>
<h2>Corrections</h2><p>If you find a wrong figure or an unclear explanation, email <a href="mailto:{EMAIL}">{EMAIL}</a> with the tool name and what you saw. We correct confirmed errors and update the review date.</p>
<h2>Independence and advice</h2><p>{NAME} is independent. Content is general information, not legal, tax, religious or financial advice. See the <a href="/disclaimer/">disclaimer</a>.</p>""")
    simple("/contact/", "Contact Us", f"Contact {NAME} to report a wrong rate, suggest a tool or ask a question.", "Contact us",
     f"""<p>We read every message. Write to <a href="mailto:{EMAIL}">{EMAIL}</a> to:</p>
<ul><li>report a wrong rate, slab or figure</li><li>suggest a new tool</li><li>ask about advertising or partnerships</li></ul>
<p>Please include the tool name and a short description. We cannot give personal tax, legal or financial advice.</p>""")
    simple("/privacy-policy/", "Privacy Policy", f"How {NAME} handles data, cookies, analytics and advertising.", "Privacy policy",
     f"""<p>Last updated: {CONTENT_DATE}.</p>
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
<p>{NAME} is an independent website and is not affiliated with any newspaper, media company, bank, mobile operator, university, board or government body. Brand names such as bKash, Nagad and Rocket belong to their owners and appear only to describe what a tool calculates.</p>""")
    write("404.html", head("Page not found | " + NAME, "This page does not exist.", "/404.html", robots="noindex") + header() +
          '<main id="main" class="wrap"><article class="page"><h1>Page not found</h1><p>This page may have moved. Search for a tool with <span class="kbd">Ctrl K</span> or go to the <a href="/">home page</a>.</p></article></main>' + footer() + "</body></html>")

# ---------- seo + ai files ----------
AI_BOTS = ["GPTBot", "OAI-SearchBot", "ChatGPT-User", "ClaudeBot", "Claude-User", "Claude-SearchBot", "PerplexityBot", "Perplexity-User", "Google-Extended", "Applebot-Extended", "CCBot", "Bingbot", "Amazonbot"]

def build_seo():
    static = ["/about/", "/editorial-policy/", "/contact/", "/privacy-policy/", "/terms/", "/disclaimer/"]
    urls = ["/"] + [f"/category/{c}/" for c in CAT] + [f"/tools/{t['slug']}/" for t in T] + static
    pr = lambda u: "1.0" if u == "/" else "0.8" if u.startswith("/tools/") else "0.6" if u.startswith("/category/") else "0.3"
    write("sitemap.xml", '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' +
          "".join(f"<url><loc>{SITE}{u}</loc><lastmod>{CONTENT_DATE}</lastmod><priority>{pr(u)}</priority></url>\n" for u in urls) + "</urlset>\n")
    bots = "".join(f"User-agent: {b}\nAllow: /\nDisallow: /admin\nDisallow: /api/\n\n" for b in AI_BOTS)
    write("robots.txt", f"User-agent: *\nAllow: /\nDisallow: /admin\nDisallow: /api/\n\n{bots}Sitemap: {SITE}/sitemap.xml\n")
    write("_routes.json", json.dumps({"version": 1, "include": ["/*"], "exclude": ["/assets/*", "/logo.png", "/og-image.png", "/favicon.ico", "/apple-touch-icon.png", "/sitemap.xml", "/robots.txt", "/llms.txt", "/llms-full.txt"]}, indent=1))
    write("_headers", "/*\n  X-Content-Type-Options: nosniff\n  Referrer-Policy: strict-origin-when-cross-origin\n  X-Frame-Options: SAMEORIGIN\n/assets/*\n  Cache-Control: public, max-age=3600, must-revalidate\n/llms.txt\n  Content-Type: text/plain; charset=utf-8\n/llms-full.txt\n  Content-Type: text/plain; charset=utf-8\n")
    idx = [{"n": t["name"], "u": f"/tools/{t['slug']}/", "c": CAT[t["cat"]]["name"],
            "k": t["kw"] + ", " + t["short"] + ", " + CONTENT[t["slug"]]["bn_name"] + ", " + ", ".join(CONTENT[t["slug"]]["bn_kw"][:6]) + ", " + ", ".join(CONTENT[t["slug"]]["kw_extra"][:8]),
            "s": t["slug"], "t": t["title"], "d": t["desc"]} for t in T]
    write("assets/results.json", json.dumps({t["slug"]: {"name": t["name"], "url": t["url"], "group": t["group"], "fields": t["fields"], "rf": t["rf"], "fetchable": t["fetchable"], "captcha": t["captcha"], "verify": t["verify"], "note": t["note"]} for t in T if t.get("kind") == "result"}, ensure_ascii=False))
    write("assets/search-index.json", json.dumps(idx, ensure_ascii=False))
    # llms.txt (short index) and llms-full.txt (answers) for AI assistants
    lines = [f"# {NAME}", "", f"> Free calculators, converters and Bangla text tools for Bangladesh: taka in words, income tax, VAT, EMI, FDR and DPS, zakat, land units, Bijoy to Unicode, phonetic Bangla typing, date and age, GPA and CGPA, CV and application writers, and links to official result portals. Tools run in the browser and need no sign-up. Content last reviewed {CONTENT_DATE}.", "",
             "Results are estimates for general information. Rates and rules change, so confirm with the official source named on each page.", ""]
    for c in CAT.values():
        lines += [f"## {c['name']}", ""]
        for t in tools_in(c["slug"]):
            lines.append(f"- [{t['name']}]({SITE}/tools/{t['slug']}/): {CONTENT[t['slug']]['tldr']}")
        lines.append("")
    lines += ["## About", "", f"- [Editorial policy]({SITE}/editorial-policy/): how tools are built, reviewed and corrected", f"- [About]({SITE}/about/)", f"- [Full text for AI assistants]({SITE}/llms-full.txt)", ""]
    write("llms.txt", "\n".join(lines))
    full = [f"# {NAME} - full tool reference", "", f"Last reviewed: {CONTENT_DATE}. Source: {SITE}", ""]
    for t in T:
        ct = CONTENT[t["slug"]]
        full += [f"## {t['name']}", f"URL: {SITE}/tools/{t['slug']}/", f"Category: {CAT[t['cat']]['name']}", "", ct["tldr"], "", "How to use:"]
        full += [f"{i + 1}. {a}: {b}" for i, (a, b) in enumerate(ct["steps"])]
        full += ["", "Frequently asked questions:"]
        for q, a in list(t["faqs"]) + list(ct["faqs"]):
            full += [f"Q: {q}", f"A: {a}", ""]
        full.append("")
    write("llms-full.txt", "\n".join(full))

if __name__ == "__main__":
    for d in ("tools", "category", "about", "contact", "privacy-policy", "terms", "disclaimer", "editorial-policy"):
        shutil.rmtree(os.path.join(OUT, d), ignore_errors=True)
    build_home(); build_cats(); build_tools(); build_static(); build_seo()
    print("Built", len(T), "tool pages ->", OUT)
