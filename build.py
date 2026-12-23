"""Builds the static site into ./public from site.json and guides/*.md.

Run:  python3 build.py
No dependencies beyond the Python standard library.
"""
import html
import json
import re
import shutil
from urllib.parse import quote
from datetime import date
from pathlib import Path

ROOT = Path(__file__).parent
OUT = ROOT / "public"
CFG = json.loads((ROOT / "site.json").read_text(encoding="utf-8"))
URL = CFG["site_url"].rstrip("/")


def go_path(slug, src):
    """Tracked partner link /go/<slug>?src=<channel>. The channel tag tells the click counter
    (functions/go/[offer].js) where the click came from: guide, site or checklist on this site."""
    assert slug in CFG.get("go_links", {}), f"unknown go slug {slug}"
    return f"/go/{slug}?src={src}"


def out_link(item, key="url"):
    """Outbound offer link: the tracked /go/<slug> path when the item has one, else its raw URL."""
    slug = item.get("go")
    if slug:
        return go_path(slug, "site")
    return item.get(key, "")
TODAY = date.today().isoformat()
VERSION = TODAY.replace("-", "")
e = html.escape

ICONS = {
    "spark": '<path d="M12 3v4M12 17v4M3 12h4M17 12h4M6 6l2.5 2.5M15.5 15.5 18 18M6 18l2.5-2.5M15.5 8.5 18 6"/>',
    "pay": '<rect x="3" y="6" width="18" height="12" rx="2"/><circle cx="12" cy="12" r="2.5"/>',
    "stack": '<path d="M12 3 3 8l9 5 9-5-9-5Z"/><path d="m3 13 9 5 9-5"/>',
    "bank": '<path d="M3 10h18L12 4 3 10Z"/><path d="M5 10v8M9.5 10v8M14.5 10v8M19 10v8M3 20h18"/>',
    "flow": '<path d="M4 16c3-6 5 2 8-4s5 2 8-4"/><path d="M4 20h16"/>',
    "calc": '<rect x="5" y="3" width="14" height="18" rx="2"/><path d="M8 7h8M8 12h2M14 12h2M8 16h2M14 16h2"/>',
    "receipt": '<path d="M6 3h12v18l-3-2-3 2-3-2-3 2V3Z"/><path d="M9 8h6M9 12h6"/>',
    "card": '<rect x="3" y="6" width="18" height="12" rx="2"/><path d="M3 10h18M7 15h3"/>',
    "person": '<circle cx="12" cy="8" r="4"/><path d="M4 21c1.5-4 4.5-6 8-6s6.5 2 8 6"/>',
    "clock": '<circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/>',
}


def icon(name):
    return (
        '<svg class="ico" viewBox="0 0 24 24" fill="none" stroke="currentColor" '
        'stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">'
        + ICONS.get(name, ICONS["spark"])
        + "</svg>"
    )


def page(path, title, description, body, schema=None, og_type="website", extra=""):
    canonical = URL + path
    schemas = schema if isinstance(schema, list) else ([schema] if schema else [])
    ld = "".join(f'<script type="application/ld+json">{json.dumps(x)}</script>' for x in schemas)
    t = {x["slug"]: x for x in CFG["tiles"]}
    foot_problems = "".join(
        f'<a href="/fix/{s}/">{e(t[s]["short"])}</a>'
        for s in ["build-ai-automation", "payroll-takes-forever", "cash-flow", "need-an-accountant", "receipts-and-expenses"]
    )
    doc = f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(title)}</title>
<meta name="description" content="{e(description)}">
<link rel="canonical" href="{canonical}">
<meta name="theme-color" content="#0f766e">
<link rel="icon" href="/favicon.svg" type="image/svg+xml">
<link rel="icon" href="/favicon-32.png" sizes="32x32" type="image/png">
<link rel="apple-touch-icon" href="/apple-touch-icon.png">
<meta property="og:site_name" content="{e(CFG['site_name'])}">
<meta property="og:title" content="{e(title)}">
<meta property="og:description" content="{e(description)}">
<meta property="og:url" content="{canonical}">
<meta property="og:type" content="{og_type}">
<meta property="og:image" content="{URL}/og.png">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:locale" content="en_US">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{e(title)}">
<meta name="twitter:description" content="{e(description)}">
<meta name="twitter:image" content="{URL}/og.png">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@400;600;700;800&display=swap">
<link rel="stylesheet" href="/style.css?v={VERSION}">
{ld}
</head>
<body>
<header class="top"><div class="wrap">
<a class="brand" href="/"><img src="/favicon.svg" width="30" height="30" alt="" style="border-radius:8px"><span>Understand<b>AI</b>withMe</span></a>
<nav aria-label="Main"><a href="/tools/">Free tools</a><a href="/guides/">Guides</a><a href="/about/">About</a><a class="nav-cta" href="/fix/build-ai-automation/">Get it built</a></nav>
</div></header>
<main>{body}</main>
<footer><div class="wrap">
<div class="cols">
<div><b>UnderstandAIwithMe</b><p>{e(CFG['tagline'])} Practical fixes for the admin that eats your week.</p>
<p><a href="{CFG['youtube']}" rel="noopener">YouTube</a> &middot; <a href="{CFG['tiktok']}" rel="noopener">TikTok</a></p></div>
<div><b>Fix a problem</b>{foot_problems}<a href="/">All problems</a></div>
<div><b>Site</b><a href="/tools/quote-follow-up/">Quote follow-up writer</a><a href="/tools/admin-time-calculator/">Admin time calculator</a><a href="/tools/ai-readiness-quiz/">AI readiness quiz</a><a href="/guides/">Guides</a><a href="/recommended-tools/">Recommended tools</a><a href="/about/">About</a><a href="/disclosure/">Disclosure</a><a href="/privacy/">Privacy</a></div>
</div>
<p class="small">Some links on this site are affiliate or referral links: we may earn a commission at no cost to you. We are not financial advisers. &copy; {date.today().year} UnderstandAIwithMe</p>
</div></footer>
{extra}
</body>
</html>
"""
    target = OUT / path.strip("/") / "index.html" if path != "/" else OUT / "index.html"
    if path.endswith(".html"):
        target = OUT / path.strip("/")
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(doc, encoding="utf-8")
    return path


def crumbs(*items):
    return {
        "@context": "https://schema.org",
        "@type": "BreadcrumbList",
        "itemListElement": [
            {"@type": "ListItem", "position": i + 1, "name": n, "item": URL + u}
            for i, (n, u) in enumerate([("Home", "/")] + list(items))
        ],
    }


ORG = {
    "@context": "https://schema.org",
    "@type": "Organization",
    "name": CFG["site_name"],
    "url": URL + "/",
    "logo": URL + "/apple-touch-icon.png",
    "sameAs": [CFG["youtube"], CFG["tiktok"]],
}


def tile_card(t):
    cls = "tile featured" if t.get("featured") else "tile"
    return (
        f'<a class="{cls}" href="/fix/{t["slug"]}/">{icon(t["icon"])}'
        + ('<span class="tag">Done for you</span>' if t.get("featured") else "")
        + f'<span>{e(t["label"])}</span></a>'
    )


def offer_block(t):
    signup = CFG["email_signup_url"]
    kind = t["offer_type"]
    if kind == "live":
        return (
            f'<div class="offer"><p>Our pick: <b>{e(t["offer_name"])}</b>.</p>'
            f'<a class="btn" href="{e(out_link(t, "offer_url"))}" rel="sponsored nofollow noopener">{e(t["cta"])}</a>'
            + (f'<p class="small">Available to {e(t["offer_region"])}.</p>' if t.get("offer_region") else "")
            + '<p class="small">Affiliate link: we may earn a commission at no cost to you.</p></div>'
        )
    if kind == "enquiry":
        return enquiry_form()
    if kind == "email":
        return (
            f'<div class="offer"><a class="btn" href="{signup}">{e(t["cta"])}</a>'
            '<p class="small">Free. Unsubscribe any time.</p></div>'
        )
    # pending: partner not yet approved -> capture the visitor instead
    return (
        f'<div class="offer"><p>We have not picked a provider to recommend for this yet, so there is no pick here. '
        f'In the meantime, the free Admin Fix email series shows where your admin time goes and what to fix first.</p>'
        f'<a class="btn" href="{signup}">Get the free series</a>'
        '<p class="small">Free. Unsubscribe any time.</p></div>'
    )


def enquiry_form():
    action = CFG.get("enquiry_form_action", "")
    disabled = "" if action else " disabled"
    note = (
        ""
        if action
        else f'<p class="small">Enquiries open shortly. Meanwhile, <a href="{CFG["email_signup_url"]}">join the list</a> and we will be in touch.</p>'
    )
    return f"""<form class="offer form" method="post" action="{e(action)}">
<p>Describe the task. We pass an anonymous summary to a vetted AI automation partner, who replies with whether it fits and a rough estimate. No obligation.</p>
<input type="text" name="website" tabindex="-1" autocomplete="off" style="position:absolute;left:-9999px" aria-hidden="true">
<label>Your name<input name="name" required{disabled}></label>
<label>Work email<input type="email" name="email" required{disabled}></label>
<label>Team size<select name="team_size"{disabled}><option>1-10</option><option>11-50</option><option>51-200</option><option>200+</option></select></label>
<label>The task you want automated<textarea name="task" rows="4" required{disabled}></textarea></label>
<label>Hours it takes per week (rough)<input name="hours"{disabled}></label>
<label>Budget, if known<select name="budget"{disabled}><option>Not sure yet</option><option>Under $5k</option><option>$5k-$15k</option><option>$15k-$50k</option><option>$50k+</option></select></label>
<label>When do you need it?<select name="timing"{disabled}><option>This month</option><option>Next 3 months</option><option>Just exploring</option></select></label>
<button class="btn" type="submit"{disabled}>Send my enquiry</button>
<p class="small">We only use your details to respond to this enquiry. We may earn a referral fee from the partner. See <a href="/privacy/">Privacy</a>.</p>
{note}
</form>
<div class="offer" style="border-top-color:var(--teal)"><p><b>Prefer to talk to the build team directly?</b> Digital One Agency builds custom AI automations, apps and websites for businesses worldwide.</p><a class="btn ghost" href="{go_path("digital-one", "site")}" rel="sponsored nofollow noopener">Contact Digital One</a><p class="small">Referral link: we may earn a fee if you become a client, at no cost to you.</p></div>"""


def build_tile_pages():
    paths = []
    tiles = CFG["tiles"]
    for t in tiles:
        tips = "".join(f"<li>{e(x)}</li>" for x in t["tips"])
        finance = (
            '<p class="small">We are not financial advisers. Check the provider\'s terms and costs before applying.</p>'
            if t.get("finance")
            else ""
        )
        related = [g for g in GUIDES if g[2].get("tile") == t["slug"]]
        rel_html = ""
        if related:
            items = "".join(f'<li><a class="g" href="/guides/{s}/"><b>{e(m["title"])}</b><span>{e(m.get("description",""))}</span></a></li>' for _, s, m, _ in related[:3])
            rel_html = f'<h2>Read next</h2><ul class="guides">{items}</ul>'
        others = "".join(tile_card(o) for o in tiles if o["slug"] != t["slug"])
        body = f"""<section class="hero narrow"><div class="wrap">
<p class="eyebrow"><a href="/">&larr; All problems</a></p>
<h1>{e(t["headline"])}</h1>
<p class="lead">{e(t["intro"])}</p>
</div></section>
<section class="wrap narrow">
<h2>Three things to do first</h2>
<ol class="tips">{tips}</ol>
<h2>The fastest fix</h2>
{offer_block(t)}
{finance}
<p class="small">Not sure this is your biggest time sink? <a href="/tools/admin-time-calculator/">Work out where your admin hours go</a> in two minutes.</p>
{rel_html}
</section>
<section class="wrap"><h2 class="muted">Something else eating your time?</h2><div class="grid small-grid">{others}</div></section>"""
        paths.append(page(f"/fix/{t['slug']}/", f"{t['short']}: the fastest fix | UnderstandAIwithMe", t["intro"][:155], body, crumbs((t["short"], f"/fix/{t['slug']}/"))))
    return paths


def build_home():
    grid = "".join(tile_card(t) for t in CFG["tiles"])
    latest = "".join(
        f'<li><a class="g" href="/guides/{s}/"><b>{e(m["title"])}</b><span>{e(m.get("description",""))}</span></a></li>'
        for _, s, m, _ in GUIDES[:3]
    )
    body = f"""<section class="hero home"><div class="wrap">
<a class="pill" href="/tools/admin-time-calculator/"><span class="dot"></span>New: free admin time calculator &rarr;</a>
<h1>What&rsquo;s eating your <em>time</em> this week?</h1>
<p class="lead">Pick your biggest admin headache. You&rsquo;ll get a short, practical fix: an AI workflow, the right tool, or the right person. Built for small businesses and solo founders.</p>
<div class="actions"><a class="btn" href="/tools/admin-time-calculator/">Calculate my admin hours</a><a class="btn ghost" href="/tools/ai-readiness-quiz/">Take the 2-minute AI quiz</a></div>
<div class="grid">{grid}</div>
</div></section>
<section class="band"><div class="wrap">
<p class="eyebrow">How it works</p>
<h2>From &ldquo;where does my week go?&rdquo; to fixed, in three steps</h2>
<div class="steps">
<div class="step"><h3>Spot the time sink</h3><p>Pick a problem above, or use the calculator to see which admin task costs you most per year.</p></div>
<div class="step"><h3>Get the practical fix</h3><p>Three plain-English steps you can do today, plus the one tool or partner we&rsquo;d actually use.</p></div>
<div class="step"><h3>Automate what&rsquo;s left</h3><p>For bigger jobs, describe the task and a vetted AI automation partner replies with a rough estimate.</p></div>
</div></div></section>
<section class="wrap">
<p class="eyebrow">Free tools</p>
<h2>Two minutes, real numbers</h2>
<div class="tools">
<a class="tool-card" href="/tools/quote-follow-up/"><span class="kicker">New &middot; Writer</span><h3>Quote follow-up writer</h3><p>Sent a quote and heard nothing? Get three ready-to-send messages: with the quote, day 3 and a polite last note.</p><span class="go">Write my messages &rarr;</span></a>
<a class="tool-card" href="/tools/admin-time-calculator/"><span class="kicker">Calculator</span><h3>Admin time calculator</h3><p>Enter rough hours for invoicing, payroll, receipts and emails. See what admin costs you each year and what to fix first.</p><span class="go">Work it out &rarr;</span></a>
<a class="tool-card" href="/tools/ai-readiness-quiz/"><span class="kicker">Quiz</span><h3>Is your business ready for AI?</h3><p>Eight quick questions. Get a readiness score and the single next step that makes sense for you.</p><span class="go">Take the quiz &rarr;</span></a>
</div>
</section>
<section class="wrap">
<p class="eyebrow">Latest guides</p>
<h2>Plain-English, step by step</h2>
<ul class="guides">{latest}</ul>
<p><a href="/guides/">All guides &rarr;</a></p>
</section>
<section class="wrap split" style="margin-top:32px">
<div><img class="photo" src="/constantin-160.webp" width="88" height="88" alt="Constantin" loading="lazy"><p class="eyebrow">Who&rsquo;s behind this</p><h2 style="margin-top:0">Practical AI for real work</h2>
<p>I&rsquo;m Constantin. I build AI workflows and explain them in plain English on <a href="{CFG['youtube']}" rel="noopener">YouTube</a> and <a href="{CFG['tiktok']}" rel="noopener">TikTok</a>. This site turns those videos into step-by-step guides, and points you to tools I&rsquo;d actually use.</p>
<p><a class="btn ghost" href="/about/">More about this site</a></p></div>
<div class="card signup"><h3>Not sure where to start?</h3><p>Join the free list for a short series on finding the admin tasks that cost you most, and what to fix first.</p><a class="btn" href="{CFG['email_signup_url']}">Get the free series</a><p class="small">Free. Unsubscribe any time.</p></div>
</section>"""
    schema = [
        {"@context": "https://schema.org", "@type": "WebSite", "name": CFG["site_name"], "url": URL + "/"},
        ORG,
    ]
    return page("/", "UnderstandAIwithMe | Practical AI and tools to cut admin", "Pick your biggest admin problem and get a practical fix: an AI workflow, the right software, or the right person. Free admin time calculator and AI readiness quiz for small businesses.", body, schema)


def md_to_html(md):
    out, in_list = [], None
    for line in md.splitlines():
        s = line.rstrip()
        m_ul = re.match(r"^[-*] (.+)", s)
        m_ol = re.match(r"^\d+\. (.+)", s)
        kind = "ul" if m_ul else "ol" if m_ol else None
        if in_list and kind != in_list:
            out.append(f"</{in_list}>")
            in_list = None
        if kind:
            if not in_list:
                out.append(f"<{kind}>")
                in_list = kind
            out.append(f"<li>{inline((m_ul or m_ol).group(1))}</li>")
        elif s.startswith("### "):
            out.append(f"<h3>{inline(s[4:])}</h3>")
        elif s.startswith("## "):
            out.append(f"<h2>{inline(s[3:])}</h2>")
        elif s:
            out.append(f"<p>{inline(s)}</p>")
    if in_list:
        out.append(f"</{in_list}>")
    return "\n".join(out)


def inline(s):
    s = e(s)
    s = re.sub(r"\*\*(.+?)\*\*", r"<b>\1</b>", s)
    s = re.sub(r"\*(.+?)\*", r"<em>\1</em>", s)
    s = re.sub(r"\[(.+?)\]\((.+?)\)", md_link, s)
    return s


def md_link(m):
    """Markdown link. /go/<slug> partner links must exist in go_links and carry rel="sponsored"."""
    text, href = m.group(1), m.group(2)
    if href.startswith("/go/"):
        slug = href[4:].split("?")[0].strip("/")
        assert slug in CFG.get("go_links", {}), f"guide links to unknown /go/ slug: {href}"
        return f'<a href="{go_path(slug, "guide")}" rel="sponsored nofollow noopener">{text}</a>'
    if href.startswith(("http://", "https://")) and not href.startswith(URL):
        return f'<a href="{href}" rel="noopener">{text}</a>'
    return f'<a href="{href}">{text}</a>'


GUIDES = []  # (date, slug, meta, body_md), newest first


def load_guides():
    """Guides are guides/<slug>.md with a front-matter block:
    ---
    title: ...
    description: ...
    date: YYYY-MM-DD
    tile: <tile slug the guide points to>
    ---
    """
    gdir = ROOT / "guides"
    for f in sorted(gdir.glob("*.md")) if gdir.exists() else []:
        raw = f.read_text(encoding="utf-8")
        m = re.match(r"^---\n(.*?)\n---\n(.*)$", raw, re.S)
        if not m:
            continue
        meta = dict(line.split(": ", 1) for line in m.group(1).splitlines() if ": " in line)
        GUIDES.append((meta.get("date", ""), f.stem, meta, m.group(2)))
    GUIDES.sort(key=lambda g: (g[0], g[1]), reverse=True)


def video_block(meta):
    vid = meta.get("video", "").strip()
    if not vid:
        return ""
    live = meta.get("video_live", "").strip()
    return f"""<div class="video" id="guide-video" data-id="{e(vid)}" data-live="{e(live)}" hidden><p class="eyebrow" style="margin-bottom:8px">Prefer video?</p><div class="frame"></div></div>
<script>(function(){{var b=document.getElementById("guide-video");var l=b.getAttribute("data-live");if(l&&Date.now()<Date.parse(l))return;b.querySelector(".frame").innerHTML='<iframe src="https://www.youtube-nocookie.com/embed/'+b.getAttribute("data-id")+'" title="Watch the video" loading="lazy" allow="accelerometer; encrypted-media; gyroscope; picture-in-picture" allowfullscreen></iframe>';b.hidden=false;}})();</script>"""


def signup_card():
    """Admin Fix email opt-in shown at the end of every guide (27 Nov 2026).
    Copy matches the approved opt-in page v2: no promises the series does not keep."""
    return f'''<div class="card signup"><p class="eyebrow">Free email series</p><h3>Want the next fix in your inbox?</h3><p>Six short emails over two weeks, each with one admin fix you can set up the same day: ready-to-copy follow-up and reminder messages, and the free tool for each job.</p><a class="btn" href="{CFG['email_signup_url']}">Send me the free series</a><p class="small">Free. Unsubscribe in one click. Some emails recommend tools we may earn a commission from; it never changes your price.</p></div>'''


def build_guides():
    paths = []
    tiles = {t["slug"]: t for t in CFG["tiles"]}
    for d, slug, meta, md in GUIDES:
        t = tiles.get(meta.get("tile", "not-sure"), tiles["not-sure"])
        words = len(md.split())
        mins = max(2, round(words / 220))
        cta = f'<div class="card cta"><p class="eyebrow" style="color:#7dd3c8">Your next step</p><h3>{e(t["label"])}?</h3><p>{e(t["intro"])}</p><a class="btn" href="/fix/{t["slug"]}/">See the fastest fix</a></div>'
        more = "".join(
            f'<li><a class="g" href="/guides/{s}/"><b>{e(m["title"])}</b><span>{e(m.get("description",""))}</span></a></li>'
            for _, s, m, _ in [g for g in GUIDES if g[1] != slug][:3]
        )
        body = f"""<article class="wrap narrow guide" style="padding-top:44px">
<p class="eyebrow"><a href="/guides/">Guides</a></p>
<h1>{e(meta['title'])}</h1>
<p class="meta">By <a href="/about/">Constantin</a> &middot; {e(d)} &middot; {mins} min read</p>
{video_block(meta)}
{md_to_html(md)}
{(kit_card() + chr(10)) if kit_live() and slug in CFG.get('kit', {}).get('guides', []) else ''}{fix_card('guide')}
{signup_card()}
{cta}
{pack_card(slug)}<p class="small">Quote gone quiet? The <a href="/tools/quote-follow-up/">free quote follow-up writer</a> gives you three ready-to-send messages in a minute. Want numbers for your own business? Try the <a href="/tools/admin-time-calculator/">admin time calculator</a> or the <a href="/tools/ai-readiness-quiz/">AI readiness quiz</a>.</p>
<h2>More guides</h2>
<ul class="guides">{more}</ul>
</article>"""
        schema = [
            {
                "@context": "https://schema.org",
                "@type": "Article",
                "headline": meta["title"],
                "description": meta.get("description", ""),
                "datePublished": d or TODAY,
                "dateModified": meta.get("updated", d or TODAY),
                "image": URL + "/og.png",
                "mainEntityOfPage": URL + f"/guides/{slug}/",
                "author": {"@type": "Person", "name": "Constantin", "url": URL + "/about/"},
                "publisher": {"@type": "Organization", "name": CFG["site_name"], "logo": {"@type": "ImageObject", "url": URL + "/apple-touch-icon.png"}},
            },
            crumbs(("Guides", "/guides/"), (meta["title"], f"/guides/{slug}/")),
        ]
        paths.append(page(f"/guides/{slug}/", meta["title"] + " | UnderstandAIwithMe", meta.get("description", ""), body, schema, og_type="article", extra=FIX_JS))
    items = "".join(
        f'<li><a class="g" href="/guides/{s}/"><b>{e(mt["title"])}</b><span>{e(mt.get("description",""))} &middot; {e(d)}</span></a></li>'
        for d, s, mt, _ in GUIDES
    ) or "<li>First guides are on the way.</li>"
    paths.append(page("/guides/", "Guides: practical AI and admin fixes | UnderstandAIwithMe", "Practical, plain-English guides to using AI and better tools to cut admin in a small business.", f'<section class="hero narrow"><div class="wrap"><p class="eyebrow">Guides</p><h1>Plain-English guides to cutting admin</h1><p class="lead">Step-by-step, no jargon. Each guide ends with the one fix we&rsquo;d try first.</p></div></section><section class="wrap narrow"><ul class="guides">{items}</ul></section>', crumbs(("Guides", "/guides/"))))
    return paths


def build_legal():
    disclosure = """<section class="wrap narrow"><h1>Affiliate disclosure</h1>
<p>Some links on this site are affiliate or referral links. If you sign up, book a demo or buy through them, we may earn a commission or referral fee. It costs you nothing extra.</p>
<p>We only recommend tools and partners we believe fit the problem described. Commission never changes the price you pay.</p>
<p>We are not financial advisers. Finance products are subject to the provider's own eligibility checks and terms.</p></section>"""
    privacy = """<section class="wrap narrow"><h1>Privacy</h1>
<p><b>Who we are:</b> UnderstandAIwithMe is run by Constantin Obreja. Contact: <a href="mailto:hello@understandaiwithme.com">hello@understandaiwithme.com</a>. Postal address: 29 Brickett Close, Ruislip, HA4 7YE, United Kingdom.</p>
<p><b>What we collect:</b> if you join our email list or send an enquiry, we store the details you give us (such as your name, email address and the task you describe).</p>
<p><b>Why:</b> to send you the emails you asked for, or to respond to your enquiry (legal basis: your consent and our legitimate interest in answering you). For build enquiries we may introduce you to a vetted partner, such as Digital One Agency; we only share your contact details with your agreement.</p>
<p><b>Who processes it:</b> email sign-ups and enquiries are stored with our email provider, systeme.io. The site is hosted on Cloudflare. Some of these providers may process data outside your country under their own safeguards.</p>
<p><b>Messages you email us to write or rewrite:</b> we use them only to write your reply. They sit in our email account (Google), and we draft with an AI assistant (Claude, made by Anthropic). Please take out your customers&rsquo; names, addresses and phone numbers first. Ask us to delete your messages at any time and we will.</p>
<p><b>Analytics:</b> we use Cloudflare Web Analytics, which counts visits without cookies and without tracking you across sites. When you click a partner link we count the click (the date, which link and which page of this site it was on). We do not store your IP address or anything that identifies you. On the quote follow-up writer, what you type stays in your browser; we only count how many times its button is pressed each day.</p>
<p><b>How long:</b> we keep your details until you unsubscribe or ask us to delete them.</p>
<p><b>Your rights:</b> you can unsubscribe at any time from any email, and ask us to see, correct or delete your data by emailing hello@understandaiwithme.com. If you are in the UK or EU you can also complain to your data protection authority (in the UK, the ICO).</p>
<p>This site does not use advertising cookies. Affiliate partners may set their own cookies when you click through to their sites.</p></section>"""
    return [
        page("/disclosure/", "Affiliate disclosure | UnderstandAIwithMe", "How UnderstandAIwithMe earns money from affiliate and referral links.", disclosure),
        page("/privacy/", "Privacy | UnderstandAIwithMe", "How UnderstandAIwithMe handles your data.", privacy),
    ]


CALC_TASKS = [
    ("cash-flow", "Invoicing and chasing payments", "Raising invoices, sending reminders, matching payments"),
    ("payroll-takes-forever", "Payroll, rotas and HR paperwork", "Pay runs, holiday requests, contracts, new starters"),
    ("receipts-and-expenses", "Receipts and expenses", "Collecting receipts, expense claims, reconciling cards"),
    ("need-an-accountant", "Bookkeeping and tax prep", "Categorising transactions, VAT, getting ready for year-end"),
    ("build-ai-automation", "Repetitive emails, quotes and reports", "Same-shape emails, quotes, weekly reports, data entry"),
    ("too-many-tools", "Re-keying data between tools", "Copying the same info between apps and spreadsheets"),
]

QUIZ = [
    ("Where does most of your business information live?", [("On paper or in people's heads", 0), ("In spreadsheets", 1), ("In a few cloud apps", 2), ("In cloud apps that talk to each other", 3)]),
    ("Do you have tasks that follow the same steps every time?", [("Not really", 0), ("One or two", 1), ("Several a week", 2), ("Lots, every day", 3)]),
    ("Could you write down, step by step, how one of those tasks is done?", [("No, it changes every time", 0), ("Roughly", 1), ("Yes, easily", 2), ("It's already documented", 3)]),
    ("How do you use AI tools like ChatGPT or Claude today?", [("Never tried them", 0), ("Tried once or twice", 1), ("Most weeks", 2), ("Every day, for real work", 3)]),
    ("How do you write customer emails and quotes?", [("From scratch every time", 0), ("Copy and edit an old one", 1), ("Mostly from templates", 2), ("Templates plus some automation", 3)]),
    ("What do you use for your accounts?", [("Nothing formal yet", 0), ("A spreadsheet", 1), ("Accounting software, entered by hand", 2), ("Accounting software linked to the bank", 3)]),
    ("Roughly how many hours a week go on admin across the team?", [("Under 2", 0), ("2 to 5", 1), ("5 to 10", 2), ("More than 10", 3)]),
]


def build_tools():
    tiles = {t["slug"]: t for t in CFG["tiles"]}
    rows = "".join(
        f'<div class="row"><label for="t-{slug}">{e(lbl)}<span>{e(hint)}</span></label>'
        f'<input id="t-{slug}" type="number" inputmode="decimal" min="0" step="0.5" placeholder="0" data-task="{slug}" data-label="{e(lbl)}" data-short="{e(tiles[slug]["short"])}"></div>'
        for slug, lbl, hint in CALC_TASKS
    )
    calc_body = f"""<section class="hero narrow"><div class="wrap">
<p class="eyebrow"><a href="/tools/">Free tools</a></p>
<h1>Admin time calculator</h1>
<p class="lead">How many hours, and how much money, does admin really cost your business each year? Enter rough numbers. Nothing you type leaves your browser.</p>
</div></section>
<section class="wrap narrow">
<form id="calc" class="tool" novalidate>
<div class="row"><label for="people">People doing admin<span>Including you</span></label><input id="people" name="people" type="number" inputmode="numeric" min="1" step="1" value="1"></div>
<div class="row"><label for="currency">Currency<span>Used for the cost figures</span></label><select id="currency" name="currency" class="cur"><option value="USD">$ USD</option><option value="GBP">&pound; GBP</option><option value="AUD">A$ AUD</option><option value="EUR">&euro; EUR</option><option value="CAD">C$ CAD</option></select></div>
<div class="row"><label for="rate">Cost of an hour<span>Your hourly rate, or wage plus overheads</span></label><input id="rate" name="rate" type="number" inputmode="decimal" min="0" step="1" value="25"></div>
<h3 style="margin:22px 0 4px">Hours per person, per week</h3>
{rows}
<button class="btn" type="submit" style="margin-top:18px">Show my results</button>
<div id="calc-out" class="result hidden" aria-live="polite">
<p>Every year, admin takes about</p>
<div class="big" data-o="hours">0 hours</div>
<p>costing roughly <b data-o="cost"></b></p>
<div class="stats">
<div class="stat"><b data-o="weekly"></b><span>per week across the team</span></div>
<div class="stat"><b data-o="days"></b><span>working days a year</span></div>
<div class="stat"><b data-o="saved"></b><span>back each year if you cut it by 40%</span></div>
</div>
<p>Biggest time sink: <b data-o="top"></b></p>
<div class="bar"><i data-o="topshare" style="width:0"></i></div>
<p class="small" style="color:rgba(255,255,255,.7)" data-o="toppct"></p>
<a class="btn" data-o="fix" href="/">See the fastest fix</a>
<p class="small" style="color:rgba(255,255,255,.7);margin-top:14px">Want a plan for the rest? <a href="{CFG['email_signup_url']}">Get the free admin-time series</a>.</p>
</div>
</form>
<h2>How the numbers work</h2>
<p>Yearly hours = hours per person per week &times; people &times; 46 working weeks (52 minus holidays and bank holidays). Cost = yearly hours &times; your hourly cost. The &ldquo;cut by 40%&rdquo; figure is an illustration, not a promise: how much you save depends on the task and the fix.</p>
<p>If you are not sure of the hourly cost, use what you would pay someone else to do the work, or your own charge-out rate. For staff, wage plus around 20 to 30% for employer costs is a reasonable starting point.</p>
<h2>What to do with the result</h2>
<ol class="tips"><li>Start with the biggest time sink only. Fixing one thing properly beats tinkering with five.</li><li>Check whether the task needs a tool (software), a process (a template or checklist) or a person.</li><li>Re-run the calculator in a month to see what changed.</li></ol>
</section>"""
    app = lambda name, desc, path: {
        "@context": "https://schema.org", "@type": "WebApplication", "name": name, "description": desc,
        "url": URL + path, "applicationCategory": "BusinessApplication", "operatingSystem": "Any",
        "offers": {"@type": "Offer", "price": "0", "priceCurrency": "GBP"},
    }
    paths = [page("/tools/admin-time-calculator/", "Admin Time Calculator: what does admin cost your business? | UnderstandAIwithMe",
                  "Free calculator for small businesses: see how many hours and how much money admin costs you each year, and which task to fix first.",
                  calc_body, [app("Admin time calculator", "See how many hours and how much money admin costs your business each year.", "/tools/admin-time-calculator/"), crumbs(("Free tools", "/tools/"), ("Admin time calculator", "/tools/admin-time-calculator/"))],
                  extra='<script src="/tools.js?v=' + VERSION + '" defer></script>')]

    qhtml = ""
    for i, (q, opts) in enumerate(QUIZ):
        o = "".join(f'<label><input type="radio" name="q{i}" value="{v}"> {e(t)}</label>' for t, v in opts)
        qhtml += f'<fieldset class="q" style="border:0;margin:0;padding:18px 0"><h3>{i+1}. {e(q)}</h3><div class="opts">{o}</div></fieldset>'
    pain = "".join(
        f'<label><input type="radio" name="pain" value="{t["slug"]}" data-short="{e(t["short"])}"> {e(t["label"])}</label>'
        for t in CFG["tiles"]
    )
    qhtml += f'<fieldset class="q" style="border:0;margin:0;padding:18px 0"><h3>{len(QUIZ)+1}. Which of these would you fix first?</h3><div class="opts">{pain}</div></fieldset>'
    total = len(QUIZ) + 1
    quiz_body = f"""<section class="hero narrow"><div class="wrap">
<p class="eyebrow"><a href="/tools/">Free tools</a></p>
<h1>Is your business ready for AI?</h1>
<p class="lead">{total} quick questions, about two minutes. You get a readiness score and the one next step that makes sense for you. Nothing is stored or sent anywhere.</p>
</div></section>
<section class="wrap narrow">
<form id="quiz" class="tool" novalidate>
<div class="progress"><span id="quiz-count">0 of {total} answered</span><div class="bar"><i id="quiz-bar" style="width:0"></i></div></div>
{qhtml}
<button class="btn" type="submit" style="margin-top:12px">See my result</button>
<div id="quiz-out" class="result hidden" aria-live="polite">
<p>Your AI readiness score</p>
<div class="big" data-o="score">0/100</div>
<div class="bar"><i data-o="bar" style="width:0"></i></div>
<div data-band="basics"><h3 style="margin-top:16px">Start with the basics</h3><p>AI works best on tidy, repeatable work. Your quickest wins are simpler: get information out of paper and heads into one place, and pick one tool for money in and out. Then AI has something to work with.</p></div>
<div data-band="quick"><h3 style="margin-top:16px">Ready for quick wins</h3><p>You have repeatable tasks and some systems in place. Pick one task you could write down step by step, and use AI or a better tool on that alone for a month. Expect hours back, not a revolution.</p></div>
<div data-band="ready"><h3 style="margin-top:16px">Ready to automate</h3><p>Your processes are clear and your tools are connected. A small custom AI workflow, built around one high-volume task, is likely to pay back quickly. Start with a scoped pilot rather than a big project.</p></div>
<a class="btn" data-o="fix" href="/">Your next step</a>
<p class="small" style="color:rgba(255,255,255,.7);margin-top:14px">Want the numbers? Try the <a href="/tools/admin-time-calculator/">admin time calculator</a>.</p>
</div>
</form>
<h2>What &ldquo;ready for AI&rdquo; actually means</h2>
<p>Being ready has less to do with technology than with how repeatable your work is. A task that follows the same steps every time, with information already in a digital tool, is a good candidate. A task that changes every time, or lives in someone&rsquo;s head, needs a process before it needs AI.</p>
<p>A low score is useful too: it tells you that a simple tool or a checklist will save more time right now than any AI project.</p>
</section>"""
    paths.append(page("/tools/ai-readiness-quiz/", "Is Your Business Ready for AI? Free 2-Minute Quiz | UnderstandAIwithMe",
                      "Free quiz for small businesses: get an AI readiness score and the one practical next step that fits your business.",
                      quiz_body, [app("AI readiness quiz", "Score how ready your business is to use AI and get one practical next step.", "/tools/ai-readiness-quiz/"), crumbs(("Free tools", "/tools/"), ("AI readiness quiz", "/tools/ai-readiness-quiz/"))],
                      extra='<script src="/tools.js?v=' + VERSION + '" defer></script>'))
    paths.append(build_quote_tool())

    index = """<section class="hero narrow"><div class="wrap"><p class="eyebrow">Free tools</p><h1>Free tools to find your time back</h1><p class="lead">Quick, private, no sign-up. Everything runs in your browser.</p></div></section>
<section class="wrap narrow"><div class="tools">
<a class="tool-card" href="/tools/quote-follow-up/"><span class="kicker">New &middot; Writer</span><h3>Quote follow-up writer</h3><p>Sent a quote and heard nothing? Get three ready-to-send messages: with the quote, day 3 and a polite last note.</p><span class="go">Write my messages &rarr;</span></a>
<a class="tool-card" href="/tools/admin-time-calculator/"><span class="kicker">Calculator</span><h3>Admin time calculator</h3><p>See how many hours and how much money admin costs you each year, and which task to fix first.</p><span class="go">Work it out &rarr;</span></a>
<a class="tool-card" href="/tools/ai-readiness-quiz/"><span class="kicker">Quiz</span><h3>Is your business ready for AI?</h3><p>A readiness score and the one next step that makes sense for you.</p><span class="go">Take the quiz &rarr;</span></a>
<a class="tool-card" href="/recommended-tools/"><span class="kicker">Shortlist</span><h3>Recommended tools</h3><p>One tool or partner per job: AI, marketing, money and done-for-you builds.</p><span class="go">See the list &rarr;</span></a>
</div></section>"""
    paths.append(page("/tools/", "Free tools for small business admin | UnderstandAIwithMe", "Free, private tools for small businesses: a quote follow-up writer for tradespeople, an admin time calculator and an AI readiness quiz.", index, crumbs(("Free tools", "/tools/"))))
    return paths


QF_PATH = "/tools/quote-follow-up/"


def build_quote_tool():
    """Quote follow-up writer (19 Dec 2026, Owner approved; thread "Build the free quote follow-up
    writer tool"). Three ready-to-send messages (with the quote, day 3, day 7 or 10) filled in from
    tried wording in the browser (assets/quote-follow-up.js). No AI call, no sign-up, nothing typed
    leaves the browser; /api/tool-use counts button presses only. Soft next step: the free fix
    email, then the Trade Admin Setup via /go/setup?src=tool."""
    mail = "hello@understandaiwithme.com"
    st = CFG.get("setup", {})
    price, later = e(st.get("price", "£97")), e(st.get("later_price", "£197"))
    msg = lambda i: f'''<div class="qf-msg" data-msg="{i}"><h3 data-when></h3><p class="subj" data-subject hidden></p>
<textarea aria-label="Message {i + 1}, edit it if you like" rows="5"></textarea>
<div class="acts"><button class="btn" type="button" data-copy>Copy</button><a class="btn ghost" href="#" data-open>Open in WhatsApp</a><span class="count" data-count></span></div></div>'''
    body = f"""<section class="hero narrow"><div class="wrap">
<p class="eyebrow"><a href="/tools/">Free tools</a> &middot; For UK tradespeople</p>
<h1>Quote follow-up writer</h1>
<p class="lead">Sent a quote and heard nothing? Type the job and price, pick a tone, and get three ready-to-send messages: one to go with the quote, a day 3 check-in and a polite last note. Free, no sign-up, and nothing you type leaves your phone.</p>
</div></section>
<section class="wrap narrow">
<form id="qf" class="tool qf" novalidate>
<div class="field"><label for="qf-job">What's the job?<span class="hint">A few words, as you'd say it to the customer. For example: new combi boiler, back door replacement, rewire of a 3-bed house.</span></label>
<input id="qf-job" name="job" type="text" maxlength="80" autocomplete="off" placeholder="e.g. bathroom refit">
<p class="err" id="qf-job-err" hidden>Add the job first, then press the button again.</p></div>
<div class="field"><details><summary>Got the quote written already? Paste it and we'll pick out the total</summary>
<label for="qf-paste" class="hint" style="margin-top:8px;font-weight:400;font-size:14px">Paste the quote text. It stays on this page: only the &pound; total is used. Leave out names and addresses anyway.</label>
<textarea id="qf-paste" name="paste" rows="4" placeholder="Paste your quote here"></textarea><p class="note" id="qf-paste-note" aria-live="polite"></p></details></div>
<div class="field"><label for="qf-price">Price<span class="hint">Optional. e.g. 2450 or &pound;2,450 inc VAT</span></label><input id="qf-price" name="price" type="text" maxlength="40" autocomplete="off" inputmode="text" placeholder="e.g. 2450"></div>
<div class="field"><label for="qf-add">Anything to add in the day 3 message?<span class="hint">Optional, and only if it's true. For example: the grey finish is no extra cost, or I can start the week of 11 January.</span></label><input id="qf-add" name="add" type="text" maxlength="140" autocomplete="off" placeholder="e.g. the grey finish is no extra cost"></div>
<div class="two">
<div class="field"><label for="qf-name">Customer's first name<span class="hint">Optional. Stays on this page; leave blank for [name]</span></label><input id="qf-name" name="name" type="text" maxlength="40" autocomplete="off" placeholder="[name]"></div>
<div class="field"><label for="qf-sign">Sign off as<span class="hint">Optional. Your first name or business name</span></label><input id="qf-sign" name="sign" type="text" maxlength="60" autocomplete="off" placeholder="e.g. Dan, DJ Plumbing"></div>
</div>
<fieldset><legend>Tone</legend><div class="chips">
<label><input type="radio" name="tone" value="friendly" checked> Friendly</label>
<label><input type="radio" name="tone" value="direct"> Short and direct</label>
<label><input type="radio" name="tone" value="formal"> Formal</label></div></fieldset>
<fieldset><legend>How do you send quotes?</legend><div class="chips">
<label><input type="radio" name="channel" value="text" checked> Text or WhatsApp</label>
<label><input type="radio" name="channel" value="email"> Email</label></div></fieldset>
<div class="field"><label class="check"><input type="checkbox" name="big"> <span>Big job (people often compare a few quotes): send the last note on day 10 instead of day 7</span></label></div>
<button class="btn" type="submit" style="margin-top:14px">Write my messages</button>
<div id="qf-out" class="result hidden" aria-live="polite">
<p style="margin-top:0">Here are your three messages. Edit any word, then copy and send.</p>
{msg(0)}{msg(1)}{msg(2)}
<div class="qf-tools"><button class="btn ghost" type="button" id="qf-again">Another wording</button><a class="btn ghost" href="#" id="qf-ics">Add both reminders to my calendar</a></div>
<p class="small" style="color:rgba(255,255,255,.75)"><b>Your check before sending:</b> the price, the job name and any date are right, and nothing promises what you can&rsquo;t do. The moment they reply, stop the follow-ups and answer them yourself.</p>
<div class="qf-habit"><p style="margin:0;color:#fff"><b>One habit that makes this work:</b> after you send a quote, set a phone reminder for day 3 and day <span data-o="lastday2">7</span>. Do it now for the last quote that went quiet.</p></div>
<div class="card signup" style="margin-top:18px;color:var(--ink)"><p class="eyebrow">Rather not write any of this yourself?</p><h3>Every customer message, written for your trade</h3><p>Writing customer texts in the van at 9pm? We write the whole set for your trade once: quote chasers, payment reminders, review replies and your Google profile text. You answer 12 questions once, and it arrives by email within 5 working days.</p><a class="btn" href="{go_path('setup', 'tool')}">See the Trade Admin Setup</a><p class="small">{price} for the first 5 tradespeople, then {later}. One-off, 14-day money back. Not ready? Send us your own after-quote text and we&rsquo;ll <a href="{FIX_PATH}" style="color:var(--teal)">rewrite it free</a> within one working day.</p></div>
</div>
</form>
<h2>How the three messages work</h2>
<ol class="tips">
<li><b>With the quote (today):</b> thank them, give the total and make it easy to ask questions.</li>
<li><b>Day 3:</b> check the quote arrived, or answer something they asked. Never just &ldquo;following up&rdquo;.</li>
<li><b>Day 7 (day 10 for a big job):</b> one last note that makes &ldquo;no thanks&rdquo; easy to say. Then stop.</li>
</ol>
<p>A quote that goes quiet is often not a no. It&rsquo;s a busy customer who forgot. A short, polite reminder is service, not pressure, as long as it names the job, has no fake deadlines and stops the moment they reply. Our <a href="/guides/quote-follow-up-system-for-tradespeople/">quote follow-up guide</a> explains the timing, shows a pushy message next to a good one, and sets up a free automatic version by email.</p>
<h2>Questions</h2>
<h3>Is this AI?</h3>
<p>No AI runs on this page. It fills your details into tried wording from our guide and the messages we rewrite for tradespeople, so it&rsquo;s instant and works on a phone with a weak signal. Want AI to go further? The prompt in the <a href="/guides/quote-follow-up-system-for-tradespeople/">guide</a> writes it in your own voice.</p>
<h3>Do you keep what I type?</h3>
<p>No. Everything stays in your browser and is gone when you close the page. We only count how many times the button is pressed each day, as a number, so we know if the tool is worth improving.</p>
<h3>Text or email?</h3>
<p>Send it the way you sent the quote. Pick Email and you also get a subject line for each message; &ldquo;Open in email&rdquo; starts a new email with the text filled in.</p>
<h3>Does the calendar button work on my phone?</h3>
<p>It downloads a small calendar file with two reminders (day 3 and the last note), each with the message inside. On an iPhone, tap it to add both to Calendar. On Android, open it with your calendar app.</p>
</section>"""
    app = {"@context": "https://schema.org", "@type": "WebApplication", "name": "Quote follow-up writer",
           "description": "Free tool for UK tradespeople: three ready-to-send quote follow-up messages (with the quote, day 3, day 7) in your tone.",
           "url": URL + QF_PATH, "applicationCategory": "BusinessApplication", "operatingSystem": "Any",
           "offers": {"@type": "Offer", "price": "0", "priceCurrency": "GBP"}}
    return page(QF_PATH, "Quote Follow-Up Message Writer for Tradespeople (Free) | UnderstandAIwithMe",
                "Free quote follow-up writer for UK tradespeople: type the job and price, pick a tone, get three ready-to-send messages (with the quote, day 3, day 7). No sign-up.",
                body, [app, crumbs(("Free tools", "/tools/"), ("Quote follow-up writer", QF_PATH))],
                extra='<script src="/quote-follow-up.js?v=' + VERSION + '" defer></script>')


def build_recommended():
    cards = "".join(
        f'<div class="tool-card"><span class="kicker">{e(r["cat"])}</span><h3>{e(r["name"])}</h3><p><b>{e(r["what"])}</b></p><p>{e(r["who"])}</p>'
        f'<a class="btn" style="margin-top:8px;align-self:flex-start" href="{e(out_link(r))}" rel="sponsored nofollow noopener">{e(r["cta"])}</a></div>'
        for r in CFG.get("recommended", [])
    )
    body = f"""<section class="hero narrow"><div class="wrap"><p class="eyebrow">Recommended tools</p><h1>Tools worth paying for</h1>
<p class="lead">A short list of tools and partners that fix common admin and marketing problems. One per job, no endless comparisons.</p></div></section>
<section class="wrap"><div class="tools">{cards}</div>
<p class="small" style="margin-top:24px">These are affiliate or referral links: we may earn a commission if you sign up, at no extra cost to you. See the <a href="/disclosure/">disclosure</a>. Not sure which you need? Try the <a href="/tools/admin-time-calculator/">admin time calculator</a> first.</p></section>"""
    return [page("/recommended-tools/", "Recommended tools for small business admin and AI | UnderstandAIwithMe", "A short list of AI, marketing and admin tools for small businesses, with one recommendation per job.", body, crumbs(("Recommended tools", "/recommended-tools/")))]


def build_about():
    body = f"""<section class="hero narrow"><div class="wrap">
<p class="eyebrow">About</p>
<h1>Practical AI for real work. No coding, no hype.</h1>
<p class="lead">UnderstandAIwithMe helps small businesses and busy professionals get hours back from admin, using AI where it genuinely helps and better tools or people where it doesn&rsquo;t.</p>
</div></section>
<section class="wrap narrow">
<div class="card" style="margin-top:8px"><img class="photo" src="/constantin-400.webp" width="120" height="120" alt="Constantin, founder of UnderstandAIwithMe">
<h2 style="margin-top:0">Hi, I&rsquo;m Constantin</h2>
<p>I build AI workflows and explain them in plain English on <a href="{CFG['youtube']}" rel="noopener">YouTube</a> and <a href="{CFG['tiktok']}" rel="noopener">TikTok</a>. Most of the people I talk to don&rsquo;t need an &ldquo;AI strategy&rdquo;. They need the invoice reminders to go out on time, payroll to stop eating a day, and fewer copy-and-paste jobs.</p>
<p>This site is where the videos turn into step-by-step guides, plus a short list of tools and partners I&rsquo;d actually use.</p></div>
<h2>How this site works</h2>
<ol class="tips"><li>Pick the problem that costs you most time. Each one has a page with three things to do first.</li><li>Where a tool or partner is the fastest fix, we name one. Some of those links are affiliate links.</li><li>For bigger jobs, you can describe a task and a vetted AI automation partner replies with a rough estimate.</li></ol>
<h2>Our rules</h2>
<ul><li><b>Useful first.</b> Every guide must contain steps you can do today, even if you never click a link.</li><li><b>One recommendation per problem.</b> Not a list of twenty. If we wouldn&rsquo;t use it, it isn&rsquo;t here.</li><li><b>Clear about money.</b> We may earn a commission when you sign up through a link. It never changes your price. See the <a href="/disclosure/">disclosure</a>.</li><li><b>Not financial advice.</b> For finance products, always check the provider&rsquo;s own terms and costs.</li></ul>
<div class="card cta"><h3>Start with your biggest time sink</h3><p>Two minutes with the calculator shows which admin task to fix first.</p><a class="btn" href="/tools/admin-time-calculator/">Open the calculator</a></div>
</section>"""
    person = {"@context": "https://schema.org", "@type": "AboutPage", "url": URL + "/about/", "mainEntity": {"@type": "Person", "name": "Constantin", "url": URL + "/about/", "image": URL + "/constantin-400.jpg", "sameAs": [CFG["youtube"], CFG["tiktok"]]}}
    return [page("/about/", "About UnderstandAIwithMe | Practical AI for small businesses", "Who is behind UnderstandAIwithMe, how the site works and how it makes money.", body, [person, crumbs(("About", "/about/"))])]


KIT_PATH = "/kit/self-assessment/"


def kit_live():
    return bool(CFG.get("kit", {}).get("checkout_url"))


def kit_card():
    """Own-product card (14 Dec 2026): shown on the Self Assessment guides listed in
    site.json kit.guides and on the countdown page, only once kit.checkout_url is set."""
    if not kit_live():
        return ""
    price = e(CFG["kit"].get("price", ""))
    return f'''<div class="card signup kit"><p class="eyebrow">Our own kit &middot; {price}</p><h3>Your box numbers, worked out for you</h3><p>The Tradesperson&rsquo;s Self Assessment Kit: one spreadsheet that turns your income and costs into the numbers for each box on the form, shows roughly what you&rsquo;ll pay on 31 January and 31 July (payments on account included), and comes with copy-paste AI prompts to sort a year of bank lines. Excel or Google Sheets.</p><a class="btn" href="{KIT_PATH}">See what&rsquo;s inside</a><p class="small">{price} one-off. 14-day money back. Not tax advice.</p></div>'''


def build_kit():
    """Sales page for our own product (14 Dec 2026, CEO replacement bet R1). Built only when
    site.json kit.checkout_url is set, so merging this changes nothing until checkout works."""
    if not kit_live():
        return []
    k = CFG["kit"]
    price = e(k.get("price", ""))
    buy = e(k["checkout_url"])
    body = f"""<article class="wrap narrow guide" style="padding-top:44px">
<p class="eyebrow">For UK sole-trader tradespeople &middot; 2025-26 return, due 31 January 2027</p>
<h1>The Tradesperson&rsquo;s Self Assessment Kit</h1>
<p class="lead">A shoebox of receipts, a bank app full of Screwfix lines, and a form full of box numbers. This kit turns that into the numbers you type in, and tells you roughly what leaves your account in January before HMRC does.</p>
<p><a class="btn" href="{buy}" rel="nofollow">Get the kit for {price}</a></p>
<p class="small">Prefer to read it? <a href="/go/ebook-tax?src=kit" rel="nofollow">The book, £2.99 PDF</a>: the same steps written out, with the AI prompts.</p>
<p class="small">One-off payment. Instant download. 14-day money back: email hello@understandaiwithme.com and you get a full refund.</p>
<h2>How it works</h2>
<ol>
<li><b>Download it</b> straight after checkout. Open it in Excel or Google Sheets.</li>
<li><b>Add your year.</b> Type in your income and costs, or paste a bank export and let the copy-paste AI prompts sort it into categories.</li>
<li><b>Copy the numbers across.</b> The kit shows the number for each box on the form. You type them into your return on GOV.UK.</li>
</ol>
<h2>What&rsquo;s inside</h2>
<ul>
<li><b>Income log</b> with a column for CIS deductions, so subcontractors get the right turnover and box 38.</li>
<li><b>Expenses log</b> with a drop-down that matches the boxes on the short self-employment page (SA103S 2025-26): materials, van and travel, phone, insurance, professional fees and the rest. Part-personal costs (like your phone) take a business-use %.</li>
<li><b>Mileage log</b> for the flat-rate method (45p a mile for the first 10,000 business miles, 25p after), with the rule about not also claiming fuel.</li>
<li><b>Your box numbers</b>: boxes 9 to 22 and 38 filled in for you, plus a list of anything you still need to sort (lines with no category, big buys to check).</li>
<li><b>Tax estimate</b>: income tax and Class 4 National Insurance at 2025-26 rates, minus CIS already taken, then payments on account: what you pay on 31 January 2027 and 31 July 2027. This is the bit that surprises first-year filers.</li>
<li><b>Tax pot</b>: how much of every &pound;100 to put aside from now on.</li>
<li><b>Copy-paste AI prompts</b> for free ChatGPT, Gemini or Copilot: sort a bank export into the kit&rsquo;s categories, spot missing costs, explain your bill, and write the note HMRC asks for when figures are estimated.</li>
<li><b>January checklist</b>: what to have ready before you log in, and the dates and penalties from GOV.UK.</li>
</ul>
<h2>Who it&rsquo;s for</h2>
<p>Plumbers, electricians, decorators, joiners, cleaners and other sole traders filing their own return, especially the first one. It works in Excel and Google Sheets.</p>
<h2>Who it isn&rsquo;t for</h2>
<p>If you&rsquo;re VAT registered, a limited company or a partnership, use Scottish income tax rates, bought a van or expensive kit you need to work out allowances for, or have a job or rental income on top, the kit gives you tidy numbers but the tax estimate won&rsquo;t be the whole picture. Get those checked. If you&rsquo;d rather hand it all over, our <a href="/guides/do-i-need-an-accountant-as-a-sole-trader/">accountant guide</a> explains the options honestly.</p>
<h2>Questions people ask</h2>
<h3>I&rsquo;ve never done a tax return.</h3>
<p>That&rsquo;s who it&rsquo;s built for. Each tab says what goes in it, and the January checklist tells you what to have ready before you log in.</p>
<h3>I&rsquo;ve lost some receipts.</h3>
<p>Your bank statement covers most of them. The prompts help you sort it, and the kit flags lines you still need to check. Our <a href="/guides/no-receipts-self-assessment/">no-receipts guide</a> explains what HMRC expects.</p>
<h3>What if it&rsquo;s not for me?</h3>
<p>Email hello@understandaiwithme.com within 14 days for a full refund.</p>
<h2>Honest small print</h2>
<p>This is a spreadsheet and a set of instructions, not tax advice, and we are not accountants or financial advisers. Rates and box numbers were checked on GOV.UK on 14 December 2026. You file your own return on GOV.UK. Prefer to do it free? Our <a href="/guides/first-self-assessment-as-a-sole-trader/">first Self Assessment guide</a> walks through the same steps without the spreadsheet.</p>
<p><a class="btn" href="{buy}" rel="nofollow">Get the kit for {price}</a></p>
</article>"""
    schema = [
        {
            "@context": "https://schema.org",
            "@type": "Product",
            "name": "The Tradesperson's Self Assessment Kit (2025-26)",
            "description": "Spreadsheet kit for UK sole-trader tradespeople: income, expenses and mileage logs, SA103S box numbers, tax and payments on account estimate, AI prompts.",
            "brand": {"@type": "Organization", "name": CFG["site_name"]},
            "offers": {"@type": "Offer", "price": k.get("price", "").lstrip("£"), "priceCurrency": "GBP", "availability": "https://schema.org/InStock", "url": URL + KIT_PATH},
        },
        crumbs(("Self Assessment Kit", KIT_PATH)),
    ]
    return [page(KIT_PATH, "The Tradesperson's Self Assessment Kit (UK, 2025-26) | UnderstandAIwithMe",
                 "One spreadsheet for UK sole-trader tradespeople: your SA103S box numbers, what you'll pay on 31 January and 31 July, and AI prompts to sort a year of bank lines. " + k.get("price", "") + ", 14-day money back.", body, schema)]


SETUP_PATH = "/setup/"


# ---- Free fix (20 Dec 2026, thread "Push the best growth ideas forward") ----
# The free fix (email your after-quote text, get it rewritten within a working day) is the lead
# magnet for the £10k plan (ceo-notes/10k-plan.md), and nobody had asked for one by 20 Dec. Fixes
# from $100M Leads / Atomic Habits (make it easy): one short page to say out loud in videos
# (/free-fix/), an email that opens already filled in, a copy-the-address fallback for in-app
# browsers, the card on every guide, and each button press counted by source in KV
# (date|tool-free-fix|use|<src>) so the Monday check can see intent, not just requests.
FIX_PATH = "/free-fix/"
FIX_MAIL = "hello@understandaiwithme.com"
FIX_BODY = (
    "Hi, here is the text I send after a quote. Please rewrite it and add two follow-ups.\n\n"
    "My trade: \n"
    "Text or email: \n\n"
    "My message (no customer names, addresses or phone numbers):\n\n\n\n"
    "What usually happens after I send it: \n"
)


def fix_mailto():
    return f"mailto:{FIX_MAIL}?subject=FIX&body={quote(FIX_BODY)}"


def fix_buttons(where):
    return (f'<a class="btn" href="{e(fix_mailto())}" data-fix="{where}">Email us your text</a> '
            f'<button type="button" class="btn ghost" data-copy="{FIX_MAIL}" data-where="{where}" hidden>Copy our email address</button>')


def fix_card(where, eyebrow="Free, by email"):
    return f'''<div class="card signup fix-card" id="free-fix"><p class="eyebrow">{eyebrow}</p><h3>Quote gone quiet? Send us the text you sent.</h3><p>We&rsquo;ll rewrite it free, plus two polite follow-ups, and email them back within one working day. Leave out customer names, addresses and phone numbers.</p>{fix_buttons(where)}<p class="small">No mailing list. We draft with AI and check it against what you sent before it goes back; one line at the end mentions our paid setup, nothing after. <a href="{FIX_PATH}">How the free fix works</a>.</p></div>'''


FIX_JS = '<script src="/free-fix.js?v=' + VERSION + '" defer></script>'


def build_free_fix():
    body = f"""<article class="wrap narrow guide" style="padding-top:44px">
<p class="eyebrow">Free for UK tradespeople</p>
<h1>Send us your after-quote text. We&rsquo;ll make it the one they answer.</h1>
<p class="lead">You priced the job, sent the quote, and heard nothing. Send us the message you sent with it. We rewrite it and add two polite follow-ups, free, by email within one working day.</p>
<p>{fix_buttons("page")}</p>
<p class="small">Email <b>{FIX_MAIL}</b> with <b>FIX</b> in the subject. The button opens your email with the questions already filled in.</p>
<h2>How it works</h2>
<ol>
<li><b>Paste your message.</b> The text or email you send with a quote, as it is. Two minutes.</li>
<li><b>We rewrite it.</b> Clearer, friendlier, and easy to say yes (or no) to, plus a day-3 and a day-7 follow-up.</li>
<li><b>Copy, paste, send.</b> Save them on your phone for the next quote.</li>
</ol>
<h2>What we need from you</h2>
<ul>
<li>Your trade (plumber, sparky, builder, decorator...).</li>
<li>Whether you send it by text or email.</li>
<li>The message itself, with no customer names, addresses or phone numbers.</li>
<li>What usually happens after you send it (silence, &ldquo;we&rsquo;ll let you know&rdquo;, haggling).</li>
</ul>
<h2>Why free?</h2>
<p>Because it&rsquo;s the fastest way to show you what we do. If you like it, we also write the whole set of customer messages for your trade (quote chasers, payment reminders, review replies, Google profile text) as the <a href="{SETUP_PATH}">Trade Admin Setup</a>. You&rsquo;ll hear about it once, at the end of your reply, and never again unless you ask.</p>
<h2>Questions</h2>
<h3>Is it written by AI?</h3>
<p>Drafted with AI, then checked against what you sent before it goes back. It arrives as a normal email reply from {FIX_MAIL}, written for your message, not a template.</p>
<h3>What happens to my message?</h3>
<p>We use it only to write your reply. We don&rsquo;t add you to a mailing list or share it. See <a href="/privacy/">Privacy</a>.</p>
<h3>Want it right now instead?</h3>
<p>The <a href="/tools/quote-follow-up/">free quote follow-up writer</a> gives you three ready-to-send messages in a minute, in your browser.</p>
</article>"""
    return [page(FIX_PATH, "Free fix: we rewrite your after-quote text | UnderstandAIwithMe",
                 "UK tradespeople: send us the text you send after a quote and we rewrite it free, plus two polite follow-ups, within one working day.",
                 body, [crumbs(("Free fix", FIX_PATH))], extra=FIX_JS)]


def build_setup():
    """Trade Admin Setup page (15 Dec 2026, Owner approved via card; plan ceo-notes/10k-plan.md).
    The free fix (email FIX to hello@) is live, so the page is always built. The paid button only
    appears once site.json setup.checkout_url is set; until then the page offers the free fix and
    a 'reply SETUP for first look' line."""
    st = CFG.get("setup", {})
    price = e(st.get("price", "£97"))
    later = e(st.get("later_price", "£197"))
    buy = st.get("checkout_url", "")
    mail = "hello@understandaiwithme.com"
    if buy:
        cta = f'<p><a class="btn" href="{e(buy)}" rel="nofollow">Get your setup for {price}</a></p><p class="small">{price} for the first 5 tradespeople (in return for honest feedback), then {later}. One-off. 14-day money back: email {mail} and you get a full refund.</p>'
    else:
        cta = f'<p class="small">Opening in January: {price} for the first 5 tradespeople (in return for honest feedback), then {later}, one-off, 14-day money back. Want first look? Email <a href="mailto:{mail}?subject=SETUP">{mail}</a> with SETUP in the subject.</p>'
    # Copy rebuilt 19 Dec 2026 for the ten-books rules (toolkit 17): one-liner first (B4), the
    # customer as hero with a 3-step plan and two calls to action (B3, StoryBrand), every item next
    # to the problem it removes, with time and effort stated (B1/B2, $100M Offers), honest FAQ.
    monthly = ""
    if monthly_on():
        monthly = f"""<h3>Is there a monthly fee?</h3>
<p>No. The setup is one payment and it&rsquo;s yours to keep. If you&rsquo;d like us to write the odd replies too, there&rsquo;s an optional plan, <a href="{MONTHLY_PATH}">Write It For Me</a>, at {e(CFG["monthly"]["price"])} a month. It never starts unless you sign up for it.</p>
"""
    body = f"""<article class="wrap narrow guide" style="padding-top:44px">
<p class="eyebrow">For UK sole-trader tradespeople</p>
<h1>Skip the writing: every customer message, done for you</h1>
<p class="lead">Writing customer texts in the van at 9pm? We write the whole set for your trade once, so you copy, paste and get your evenings back.</p>
{cta}
<h2>How it works</h2>
<ol>
<li><b>Answer 12 questions, once.</b> Your trade, your area, how you quote today, what you hate writing. Straight after checkout.</li>
<li><b>We write your set.</b> Every message below, for your trade and in your tone, checked against your answers twice. By email within 5 working days.</li>
<li><b>Copy, paste, send.</b> Save them on your phone. Next time a quote goes quiet, the chase is already written.</li>
</ol>
<h2>Sound familiar?</h2>
<p>The work is the easy part. It&rsquo;s everything around it: the text after a quote, the nudge when it goes quiet, the awkward &ldquo;your invoice is overdue&rdquo;, the reply to a review that stings. You know what you want to say. Finding the words after a ten-hour day is the hard bit, so it waits, and some of it never gets sent. It shouldn&rsquo;t take your evenings to get paid for work you&rsquo;ve already done.</p>
<h2>What you get, and the problem each part fixes</h2>
<ul>
<li><b>The quote goes out and nothing comes back.</b> Your quote message, plus two follow-ups that make &ldquo;no&rdquo; easy to say, so you find out either way.</li>
<li><b>You miss calls on the job.</b> A missed-call text back and three enquiry replies, including &ldquo;can you send a photo?&rdquo;.</li>
<li><b>Chasing money feels awkward.</b> Three payment reminders: friendly, firm, final. You pick, you send.</li>
<li><b>Reviews: you never ask, or don&rsquo;t know how to answer.</b> A review request and five replies for good, mixed and bad reviews.</li>
<li><b>Your Google profile is half empty.</b> Your description, services list and ten questions and answers, ready to paste into your Google Business Profile.</li>
<li><b>A blank AI chat box.</b> 20 copy-paste prompts for your trade, for free ChatGPT, Gemini or Copilot, each with the one thing to check.</li>
<li><b>January.</b> Our &pound;7 Self Assessment Kit (2025-26 return) is included.</li>
<li><b>Keeping it going.</b> A one-page routine to keep your admin to about 30 minutes a week.</li>
</ul>
<h2>If nothing changes, and after</h2>
<p>Carry on as now and the same texts get written from scratch, late, or not at all. With the set, the next quiet quote, late payer or new review takes a minute: open your notes, copy, send.</p>
{cta}
{fix_card('setup', 'Not sure yet? Start free')}
<h2>Questions people ask</h2>
<h3>Will it sound like me?</h3>
<p>You tell us your tone in the questions (formal or friendly) and paste in a message you already send. We write to match it. Change any word you like: it&rsquo;s yours.</p>
<h3>I&rsquo;m not good with tech.</h3>
<p>You don&rsquo;t need to be. It arrives as plain text in an email. If you can copy a text message, you can use it.</p>
<h3>What about my customers&rsquo; details?</h3>
<p>We never ask for them and never log in to anything of yours. The messages have gaps like [name] and [price] that you fill in.</p>
<h3>Is it written by AI?</h3>
<p>Drafted with AI, then checked against your answers twice before it goes out. That&rsquo;s how we keep the price low.</p>
<h3>Why {price}?</h3>
<p>It&rsquo;s the price for the first 5 tradespeople, in return for honest feedback. After that it&rsquo;s {later}. That&rsquo;s the only limit, and it&rsquo;s real.</p>
<h3>What if it&rsquo;s not for me?</h3>
<p>Email {mail} within 14 days and you get a full refund. No questions, no forms.</p>
{monthly}<h2>Honest small print</h2>
<p>You get written messages and text to paste in yourself. We never log in to your accounts or hold your customers&rsquo; details, and we can&rsquo;t promise more jobs or a higher Google ranking: nobody honestly can. Nothing here is tax, legal or financial advice. Prefer to do it yourself? The <a href="/tools/quote-follow-up/">free quote follow-up writer</a> does the quote chasers in a minute, and our <a href="/guides/quote-follow-up-system-for-tradespeople/">quote follow-up guide</a> and the <a href="/packs/">&pound;1 prompt packs</a> cover part of it.</p>
</article>"""
    return [page(SETUP_PATH, "Trade Admin Setup: every customer message, done for you | UnderstandAIwithMe",
                 "For UK sole-trader tradespeople: free rewrite of your after-quote text, or the full set of quote, chaser, payment, review and Google profile messages written for your trade.", body,
                 [crumbs(("Trade Admin Setup", SETUP_PATH))], extra=FIX_JS)]


MONTHLY_PATH = "/setup/write-it-for-me/"


def monthly_on():
    return bool(CFG.get("monthly", {}).get("checkout_url"))


def build_monthly():
    """Write It For Me, the optional monthly plan for Trade Admin Setup buyers (23 Dec 2026, Owner
    approved; spec products/trade-admin-setup/write-it-for-me.md in the project folder). Holds the
    offer, the terms and how to cancel. Built only when site.json monthly.checkout_url is set."""
    if not monthly_on():
        return []
    m = CFG["monthly"]
    price = e(m["price"])
    mail = "hello@understandaiwithme.com"
    cta = f'<p><a class="btn" href="{e(m["checkout_url"])}" rel="nofollow">Start for {price} a month</a></p><p class="small">{price} every month by PayPal until you cancel. No minimum term. Full refund if you change your mind in the first 14 days.</p>'
    body = f"""<article class="wrap narrow guide" style="padding-top:44px">
<p class="eyebrow">For Trade Admin Setup customers</p>
<h1>Got a message you don&rsquo;t want to write? Send it to us.</h1>
<p class="lead">Your setup covers the messages you send every week. Write It For Me covers the odd ones: the haggler, the complaint, the job that&rsquo;s running late. You send us the message, we send back the reply, ready to copy and paste.</p>
{cta}
<h2>How it works</h2>
<ol>
<li><b>Copy the message into an email to us.</b> Add a line on what you want to say. &ldquo;Tell him no, but nicely&rdquo; is plenty.</li>
<li><b>We write the reply.</b> In your tone, using the answers you gave us for your setup. Send it by 3pm, Monday to Friday, and it&rsquo;s back by 6pm the same day. After 3pm, it&rsquo;s back by 11am the next working day.</li>
<li><b>Read it, copy it, send it.</b> Want it firmer, softer or shorter? Reply and tell us.</li>
</ol>
<h2>What you can send</h2>
<ul>
<li>Awkward replies: hagglers, moaners, &ldquo;can you just do this while you&rsquo;re here?&rdquo;</li>
<li>The words that go with a quote, and the chase when it goes quiet.</li>
<li>Payment reminders, up to a firm final one.</li>
<li>Bad news: running late, moving a date, a price going up, turning a job down.</li>
<li>Replies to reviews.</li>
</ul>
<p>Up to 20 messages a month, and up to 3 in one day. One rewrite of each is included and doesn&rsquo;t count. If you send more than 3 in a day, the rest come back the next working day. Unused messages don&rsquo;t roll over.</p>
<h2>What it doesn&rsquo;t cover</h2>
<p>Legal letters, disputes that have gone to a solicitor, insurer or court, tax, contracts, working out your prices, and safety advice. We don&rsquo;t send messages for you, ring your customers, or log in to anything. If something you send needs a professional, we&rsquo;ll say so, and it won&rsquo;t count towards your 20.</p>
<h2>If you don&rsquo;t need it</h2>
<p>If you only get stuck once or twice a month, the messages and prompts in your setup will probably do. They&rsquo;re yours to keep either way, and this never starts unless you sign up for it.</p>
{cta}
<h2 id="cancel">How to cancel</h2>
<p><b>Online, any time:</b> in PayPal, open Settings, then Payments, then Automatic payments (it may say Subscriptions and saved businesses). Choose the payment to us and cancel it. <b>Or email</b> <a href="mailto:{mail}?subject=CANCEL">{mail}</a> with CANCEL in the subject. We&rsquo;ll stop the payment for you and confirm by email.</p>
<p>No more payments are taken, and you can keep sending messages until the end of the month you&rsquo;ve paid for. If a payment slips through after you&rsquo;ve cancelled, we refund it.</p>
<h2>The terms, in plain English</h2>
<ul>
<li><b>Price:</b> {price} a month, taken by PayPal on the day you start and the same day each month until you cancel. No minimum term and no other fees.</li>
<li><b>First 14 days:</b> change your mind for any reason and we refund the full {price}, even if you&rsquo;ve used it.</li>
<li><b>If we&rsquo;re late:</b> tell us and we refund that month.</li>
<li><b>Working days</b> are Monday to Friday, not counting bank holidays in England.</li>
<li><b>Changes:</b> we email you at least 30 days before any price change, so you can cancel first. If we ever close the service, you get 30 days&rsquo; notice and money back for any days you&rsquo;ve paid for and can&rsquo;t use.</li>
<li><b>Reminder:</b> we email you every six months to say you&rsquo;re still subscribed, what it costs and how to stop.</li>
<li><b>Your customers&rsquo; details:</b> please take out names, addresses and phone numbers before you send. If any slip through, we use them only to write that reply. We delete your messages within 60 days of you leaving, or sooner if you ask.</li>
<li><b>It&rsquo;s your message:</b> we draft with AI and check it against what you sent, but you know the job. Read it before you send it. We can&rsquo;t promise how your customer will answer.</li>
<li><b>Who it&rsquo;s for:</b> UK tradespeople, for messages about their own trade work.</li>
<li><b>Who we are:</b> name and postal address are on our <a href="/privacy/">Privacy</a> page and the order page.</li>
</ul>
<p class="small">Don&rsquo;t have a setup yet? <a href="{SETUP_PATH}">Start with the Trade Admin Setup</a>. It&rsquo;s how we learn your trade, your area and your tone.</p>
</article>"""
    return [page(MONTHLY_PATH, "Write It For Me: customer replies written for you | UnderstandAIwithMe",
                 f"For Trade Admin Setup customers: send us any customer message you don't want to answer and get the reply back, ready to send. {m['price']} a month, cancel any time.",
                 body, [crumbs(("Trade Admin Setup", SETUP_PATH), ("Write It For Me", MONTHLY_PATH))])]


CHECKLIST_PATH = "/free/ai-visibility-checklist/"


COUNTDOWN_PATH = "/self-assessment-countdown/"


def build_countdown():
    """31 January Self Assessment countdown (added 6 Dec 2026). Content lives in
    countdown/self-assessment-countdown.md so the Daily website article task can update the
    "This week" list every Monday without touching code: change week_of, updated and the first
    ## section only. "- [ ] " list items become tick boxes. The weeks-left line is worked out at
    build time and again live in the visitor's browser, so it is never stale."""
    f = ROOT / "countdown" / "self-assessment-countdown.md"
    if not f.exists():
        return []
    m = re.match(r"^---\n(.*?)\n---\n(.*)$", f.read_text(encoding="utf-8"), re.S)
    meta = dict(line.split(": ", 1) for line in m.group(1).splitlines() if ": " in line)
    md = m.group(2)
    deadline = date.fromisoformat(meta["deadline"])
    days = (deadline - date.today()).days
    if days > 0:
        w, d = divmod(days, 7)
        left = (f"{w} week{'s' if w != 1 else ''}" if w else "") + (" and " if w and d else "") + (f"{d} day{'s' if d != 1 else ''}" if d else "")
        line = f"{left} left"
    else:
        line = "The deadline has passed"
    md = re.sub(r"(?m)^- \[ \] ", "- TICKBOX ", md)  # before inline links run, so "[ ]" isn't read as a link
    html_body = md_to_html(md)
    html_body = re.sub(r"<ul>\n?((?:<li>TICKBOX .*?</li>\n?)+)</ul>",
                       lambda mm: '<ul class="cl-boxes">' + re.sub(r"<li>TICKBOX (.*?)</li>", r'<li><label><input type="checkbox"> <span>\1</span></label></li>', mm.group(1)) + "</ul>",
                       html_body, flags=re.S)
    # First ## section = "This week", shown as a card under the countdown.
    parts = html_body.split("<h2>", 2)
    if len(parts) == 3:
        html_body = parts[0] + '<div class="cl-step cd-week"><h2>' + parts[1] + "</div><h2>" + parts[2]
    pretty = f"{deadline.day} {deadline.strftime('%B %Y')}"
    body = f"""<article class="wrap narrow guide checklist" style="padding-top:44px">
<p class="eyebrow">Self Assessment countdown &middot; UK sole traders</p>
<h1>{e(meta['title'])}</h1>
<div class="card cd-box" id="cd" data-deadline="{deadline.isoformat()}T23:59:59Z"><p class="cd-left" id="cd-left">{line}</p><p class="cd-sub">until the online Self Assessment deadline: midnight, {pretty}. File your 2025 to 2026 return and pay what you owe by then (<a href="https://www.gov.uk/self-assessment-tax-returns/deadlines" rel="noopener">GOV.UK</a>).</p></div>
<script>(function(){{var b=document.getElementById("cd");var t=Date.parse(b.getAttribute("data-deadline"))-Date.now();var el=document.getElementById("cd-left");if(t<=0){{el.textContent="The deadline has passed";return;}}var d=Math.ceil(t/864e5),w=Math.floor(d/7),r=d%7;var s=(w?w+" week"+(w>1?"s":""):"")+(w&&r?" and ":"")+(r?r+" day"+(r>1?"s":""):"");el.textContent=s+" left";}})();</script>
<p class="meta">Updated {e(meta.get('updated', TODAY))} &middot; facts checked on GOV.UK {e(meta.get('checked', ''))}</p>
<p><em>We are not financial advisers. This page explains the UK rules and a plan; it is not tax advice. Check GOV.UK for your own situation.</em></p>
<p><em>Disclosure: this page contains an affiliate link. If you sign up through it, we may earn a commission at no extra cost to you. See our <a href="/disclosure/">disclosure</a>.</em></p>
{html_body}
{(kit_card() + chr(10)) if kit_live() else ''}{fix_card('countdown')}
{signup_card()}
<p class="small">How many hours does your admin take now? The free <a href="/tools/admin-time-calculator/">admin time calculator</a> shows it in two minutes.</p>
</article>"""
    schema = [
        {
            "@context": "https://schema.org",
            "@type": "Article",
            "headline": meta["title"],
            "description": meta.get("description", ""),
            "datePublished": "2026-12-06",
            "dateModified": meta.get("updated", TODAY),
            "image": URL + "/og.png",
            "mainEntityOfPage": URL + COUNTDOWN_PATH,
            "publisher": {"@type": "Organization", "name": CFG["site_name"], "logo": {"@type": "ImageObject", "url": URL + "/apple-touch-icon.png"}},
        },
        crumbs(("Self Assessment countdown", COUNTDOWN_PATH)),
    ]
    return [page(COUNTDOWN_PATH, meta["title"] + " | UnderstandAIwithMe", meta.get("description", ""), body, schema, og_type="article", extra=FIX_JS)]


def build_checklist():
    """Free AI visibility checklist (added 29 Nov 2026). Delivered by the Systeme.io opt-in's
    thank-you page, so it is noindex and left out of the sitemap. Print-friendly: one A4/Letter page.
    Rules: no statistics, no claims about how AI tools choose, one partner link (Systeme.io) with disclosure."""
    def box(text):
        return f'<li><label><input type="checkbox"> <span>{text}</span></label></li>'
    def boxes(items):
        return '<ul class="cl-boxes">' + "".join(box(x) for x in items) + "</ul>"
    body = f"""<section class="wrap narrow checklist">
<div class="cl-head"><p class="eyebrow">Free checklist &middot; about 20 minutes</p>
<h1>Does AI recommend your business? The 20-minute check</h1>
<p class="cl-intro">Picture a customer typing <b>&ldquo;Who&rsquo;s a good plumber near me?&rdquo;</b> into ChatGPT instead of Google. This checklist shows you what these tools say about your business today, and fixes the parts you control. Nobody outside these companies knows exactly how their AI picks names, so there are no promises here: just making your details clear, correct and the same everywhere.</p>
<p class="cl-actions no-print"><button class="btn" type="button" onclick="window.print()">Print or save as PDF</button> <a class="btn ghost" href="/ai-visibility-checklist.pdf" download>Download the PDF</a></p></div>

<div class="cl-step"><h2><span>1</span> The free test <small>5 min</small></h2>
<p>Open <b>ChatGPT</b>, <b>Gemini</b> and <b>Google</b> (use AI Mode or the AI answer at the top of the results, if you see one). Ask each the same three questions, with your own trade and town:</p>
<ol class="cl-qs"><li>&ldquo;Who is a good [your trade] in [your town]?&rdquo;</li><li>&ldquo;Emergency [your trade] near [your area or postcode]&rdquo;</li><li>&ldquo;What do people say about [your business name] in [your town]?&rdquo;</li></ol>
{boxes(["Write down for each tool: did you appear? Yes / No", "Anything wrong? Old phone number, wrong area, says you&rsquo;re closed, wrong services", "Which businesses appeared instead? (Look at what their pages and listings say.)"])}
</div>

<div class="cl-step"><h2><span>2</span> One clear page about you <small>5 min</small></h2>
<p>Your website&rsquo;s home page should say, in plain words near the top:</p>
{boxes(["Your trade (&ldquo;Plumber and heating engineer&rdquo;, not just a logo)", "The towns and areas you cover, by name", "Your main services, as a short list", "Your phone number written as text, not only inside an image", "Your opening hours, and emergency hours if you offer them", "Your business name, spelled exactly as on your listings"])}
<p class="cl-tip"><b>Copy-paste prompt:</b> &ldquo;Rewrite this text for my website&rsquo;s home page so a stranger knows in 10 seconds what I do, which towns I cover, my main services, my phone number and my hours. Plain English, under 120 words. Here is my current text: [paste it]&rdquo;</p>
<p class="cl-tip"><b>No website?</b> One simple page is enough. Systeme.io&rsquo;s free plan includes pages and one custom domain (checked 25 Nov 2026): <a href="{URL}{go_path("systeme", "checklist")}" rel="sponsored nofollow noopener">try Systeme.io free</a> <span class="cl-disc">(affiliate link: we may earn a commission at no extra cost to you)</span>.</p>
</div>

<div class="cl-step"><h2><span>3</span> The same details everywhere <small>5 min</small></h2>
<p>Name, phone, address or service area and website, written <b>exactly</b> the same on every one you use. If three sites show three different phone numbers, a customer can&rsquo;t tell which is right, and neither can a tool reading them.</p>
{boxes(["Google Business Profile (free)", "Bing Places for Business (free)", "Apple Business Connect (free)", "Your Facebook Page", "Trade directories you&rsquo;re listed on. UK: Checkatrade, Yell, TrustATrader, MyBuilder &middot; US: Yelp, Angi, BBB, Nextdoor &middot; Canada: HomeStars, Yelp, Yellow Pages &middot; Australia: hipages, Yellow Pages, Oneflare", "Old listings with an old number or address: fix them or ask the site to remove them"])}
</div>

<div class="cl-step"><h2><span>4</span> Reviews and mentions <small>5 min</small></h2>
{boxes(["Send a review request to your last 10 customers. All of them, not just the ones you think were happy: Google&rsquo;s rules say not to pick only happy customers.", "Reply to every review, good or bad, in a line or two. Mention the job and the town naturally (&ldquo;Glad the boiler in Headingley is sorted&rdquo;).", "Never buy, swap or write fake reviews. It breaks Google&rsquo;s rules and consumer law in the UK and US."])}
<p class="cl-tip"><b>Copy-paste message:</b> &ldquo;Hi [name], thanks again for choosing us for [the job]. If you have a minute, an honest review on Google really helps a small business like ours: [your review link]. Thank you, [your name]&rdquo;. Your review link is in your Google Business Profile, under the option to ask for reviews.</p>
</div>

<div class="cl-step cl-last"><h2><span>&#10003;</span> In a month</h2>
<p>Run step 1 again with the same three questions and compare your notes. Changes are not instant, and nobody can promise you&rsquo;ll appear. What you can do is make sure everything these tools can read about you is clear, correct and the same everywhere.</p></div>

<p class="small cl-foot">Free from UnderstandAIwithMe &middot; understandaiwithme.com &middot; Plain-English guides for small businesses. One link above is an affiliate link: we may earn a commission at no extra cost to you, and it never changes your price.</p>
<div class="no-print">{signup_card()}</div>
</section>"""
    page(CHECKLIST_PATH, "Free AI visibility checklist: does AI recommend your business? | UnderstandAIwithMe",
         "A free 20-minute checklist for tradespeople and local businesses: test what ChatGPT, Gemini and Google's AI answers say about you, then fix the details you control.", body)
    f = OUT / CHECKLIST_PATH.strip("/") / "index.html"
    f.write_text(f.read_text(encoding="utf-8").replace('<meta name="description"', '<meta name="robots" content="noindex">\n<meta name="description"', 1), encoding="utf-8")


PACKS = CFG.get("packs", {})


def live_packs():
    return [p for p in PACKS.get("items", []) if p.get("checkout_url")]


def pack_card(guide_slug):
    """£1 prompt pack card (15 Dec 2026) on the guides listed in site.json packs.items[].guides,
    only for packs whose checkout_url is set."""
    for p in live_packs():
        if guide_slug in p.get("guides", []):
            return (f'<div class="card signup"><p class="eyebrow">For {e(p["trade"].lower())} &middot; {e(PACKS.get("price", ""))}</p>'
                    f'<h3>10 AI prompts for {e(p["trade"].lower())}</h3><p>Ten copy-paste prompts for the texts, quotes and replies that eat your evenings, '
                    f'each with the one thing to check before you send. One printable page for the van.</p>'
                    f'<a class="btn" href="/packs/{p["slug"]}/">See all ten</a><p class="small">{e(PACKS.get("price", ""))} one-off. Instant download. 14-day money back.</p></div>\n')
    return ""


def build_packs():
    """Sales pages for the £1 trade prompt packs (15 Dec 2026). Each page is built only when its
    checkout_url is set, so merging this changes nothing until the Systeme order forms exist."""
    live = live_packs()
    if not live:
        return []
    price = e(PACKS.get("price", ""))
    paths = []
    for p in live:
        path = f"/packs/{p['slug']}/"
        buy = e(p["checkout_url"])
        items = "".join(f"<li>{e(x)}</li>" for x in p["prompts"])
        trade = e(p["trade"].lower())
        body = f"""<article class="wrap narrow guide" style="padding-top:44px">
<p class="eyebrow"><a href="/packs/">Prompt packs</a> &middot; for UK {trade}</p>
<h1>10 AI prompts for {trade}</h1>
<p class="lead">The texts, quotes and replies you write at the kitchen table after a long day. Ten prompts you copy into free ChatGPT, Gemini or Copilot, fill in the brackets, and get a first draft in seconds. You still read and send it yourself.</p>
<p><a class="btn" href="{buy}" rel="nofollow">Get the pack for {price}</a></p>
<p class="small">One-off payment. Instant PDF download. 14-day money back: email hello@understandaiwithme.com and you get a full refund.</p>
<h2>How it works</h2>
<ol>
<li><b>Download the page</b> straight after checkout. Print it for the van or keep it on your phone.</li>
<li><b>Copy a prompt</b> into free ChatGPT, Gemini or Copilot and fill in the square brackets.</li>
<li><b>Check the one thing</b> the prompt tells you to check, then send it yourself.</li>
</ol>
<h2>The ten prompts</h2>
<ol>{items}</ol>
<h2>What every prompt comes with</h2>
<ul>
<li><b>Square brackets</b> for your own details, so the answer fits your job, not a generic one.</li>
<li><b>A &ldquo;Your check&rdquo; line</b>: the one thing to look at before you send, because AI can be wrong.</li>
<li><b>A privacy rule</b>: what to keep out of the chat (customers&rsquo; addresses, phone numbers and bank details).</li>
</ul>
<p>It all fits on one printable A4 page you can keep in the van.</p>
<h2>Honest small print</h2>
<p>These are templates to adapt, not professional, legal or tax advice. Nothing here needs a paid AI account. Want to try the idea free first? Our <a href="/guides/">guides</a> each include a working prompt.</p>
<p><a class="btn" href="{buy}" rel="nofollow">Get the pack for {price}</a></p>
</article>"""
        schema = [
            {
                "@context": "https://schema.org",
                "@type": "Product",
                "name": f"10 AI Prompts for {p['trade']}",
                "description": f"One-page PDF: ten copy-paste AI prompts for UK {p['trade'].lower()}, each with a check before you send.",
                "brand": {"@type": "Organization", "name": CFG["site_name"]},
                "offers": {"@type": "Offer", "price": PACKS.get("price", "").lstrip("£"), "priceCurrency": "GBP", "availability": "https://schema.org/InStock", "url": URL + path},
            },
            crumbs(("Prompt packs", "/packs/"), (f"10 AI prompts for {p['trade'].lower()}", path)),
        ]
        paths.append(page(path, f"10 AI Prompts for {p['trade']} (UK, {PACKS.get('price', '')}) | UnderstandAIwithMe",
                          f"Ten copy-paste AI prompts for UK {p['trade'].lower()}: quotes, missed calls, reminders, reviews and more, each with the one thing to check. One printable page, {PACKS.get('price', '')}.", body, schema))
    cards = "".join(
        f'<li><a class="g" href="/packs/{p["slug"]}/"><b>10 AI prompts for {e(p["trade"].lower())}</b><span>{e(", ".join(p["prompts"][:3]))} and seven more.</span></a></li>'
        for p in live)
    body = f"""<article class="wrap narrow guide" style="padding-top:44px">
<h1>AI prompt packs for tradespeople</h1>
<p class="lead">One printable page per trade: ten copy-paste prompts for the admin that eats your evenings, each with the one thing to check before you send. {price} each.</p>
<ul class="guides">{cards}</ul>
<p class="small">Your trade not here yet? Tell us at hello@understandaiwithme.com.</p>
</article>"""
    paths.append(page("/packs/", "AI prompt packs for tradespeople | UnderstandAIwithMe",
                      f"Printable packs of ten copy-paste AI prompts for UK tradespeople, one per trade, {PACKS.get('price', '')} each.", body, crumbs(("Prompt packs", "/packs/"))))
    return paths


def main():
    if OUT.exists():
        shutil.rmtree(OUT)
    OUT.mkdir()
    for f in (ROOT / "assets").iterdir():
        if f.is_file():
            shutil.copy(f, OUT / f.name)
    load_guides()
    paths = [build_home()] + build_tools() + build_tile_pages() + build_guides() + build_recommended() + build_about() + build_legal() + build_countdown() + build_kit() + build_setup() + build_monthly() + build_free_fix()
    build_checklist()  # noindex, not in the sitemap (opt-in delivery page)
    paths += build_packs()  # £1 prompt packs, only once a checkout_url is set
    page("/fix/build-ai-automation/thanks/", "Enquiry received | UnderstandAIwithMe", "Your enquiry has been received.", '<section class="wrap narrow hero"><h1>Thanks, your enquiry is in</h1><p class="lead">We will review it and send an anonymous summary to our AI automation partner. Expect a reply by email within two working days with whether it fits and a rough estimate.</p><p><a class="btn ghost" href="/guides/">Read the guides meanwhile</a></p></section>')
    page("/fix/build-ai-automation/error/", "Something went wrong | UnderstandAIwithMe", "The enquiry could not be sent.", '<section class="wrap narrow hero"><h1>Sorry, that did not go through</h1><p class="lead">Please go back and try again in a minute. If it keeps failing, <a href="'+CFG["email_signup_url"]+'">join the list</a> and reply to the first email with your task.</p></section>')
    page("/404.html", "Page not found | UnderstandAIwithMe", "Page not found.", '<section class="wrap narrow hero"><h1>Page not found</h1><p class="lead">That page has moved or never existed.</p><p><a class="btn" href="/">Back to the start</a></p></section>')
    for extra in ("/fix/build-ai-automation/thanks/", "/fix/build-ai-automation/error/"):
        f = OUT / extra.strip("/") / "index.html"
        f.write_text(f.read_text(encoding="utf-8").replace('<meta name="description"', '<meta name="robots" content="noindex">\n<meta name="description"', 1), encoding="utf-8")
    lastmod = {f"/guides/{s}/": m.get("updated", d) for d, s, m, _ in GUIDES}
    lastmod[COUNTDOWN_PATH] = TODAY
    urls = "".join(f"<url><loc>{URL}{p}</loc><lastmod>{lastmod.get(p) or TODAY}</lastmod></url>" for p in paths)
    (OUT / "sitemap.xml").write_text(f'<?xml version="1.0" encoding="UTF-8"?><urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">{urls}</urlset>', encoding="utf-8")
    # Redirect table for the /go/<slug> click counter (functions/go/[offer].js imports it).
    links = json.dumps(CFG.get("go_links", {}), indent=2, ensure_ascii=False)
    (ROOT / "lib").mkdir(exist_ok=True)
    (ROOT / "lib" / "go-links.js").write_text(f"// Generated by build.py from site.json go_links. Do not edit by hand.\nexport default {links};\n", encoding="utf-8")
    (OUT / "robots.txt").write_text(f"User-agent: *\nAllow: /\nDisallow: /api/\nDisallow: /go/\nSitemap: {URL}/sitemap.xml\n", encoding="utf-8")
    print(f"Built {len(paths)} pages into {OUT}")


if __name__ == "__main__":
    main()
