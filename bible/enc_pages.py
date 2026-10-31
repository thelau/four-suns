"""Render the split Four Suns encyclopedia: a hub, one page per world, and a reference page.

Input: the page data that build_enc.py dumps with --data-json (same data as the single-page template).
Output, in the publish folder (bible/pub):
  index.html          the hub (no doctype: the Artifact wraps the main page in its own skeleton)
  <wid>.html          one page per world, same structure for all (own doctype: extra pages are served as-is)
  reference.html      glossary, canon notes, image notes, credits
  assets/enc.css, assets/enc.js   shared, copied from bible/enc_assets/
Images: in-page <img> use the display copy view/<name>.jpg; a click opens the full file (full/<name>.jpg or maps/<name>.jpg).
Everything is data-driven: new cards, sections, chapters or worlds in the data appear without code changes.

Used by scripts/package_encyclopedia.py:  info = enc_pages.render(data, pub_dir)
"""
import html as _h, os, re, shutil, hashlib
from pathlib import Path

HERE = Path(__file__).resolve().parent
ASSET_SRC = HERE / "enc_assets"
HUB, REF, ATLAS = "index.html", "reference.html", "atlas.html"  # atlas.html is built separately
HUB_FACTS = ["Capital", "Population", "Script", "Climate"]      # infobox keys shown on the hub cards (missing keys are skipped)
PAT = {"steps": "pat-steps", "tocapu": "pat-tocapu", "glyph": "pat-glyph", "wampum": "pat-wampum"}
FONTS = ('<link rel="preconnect" href="https://fonts.googleapis.com">\n'
         '<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>\n'
         '<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Alegreya:ital,wght@0,500;0,700;1,500'
         '&family=Alegreya+Sans:wght@400;500;700&family=IBM+Plex+Mono:wght@400;500&display=swap">')
CREDITS = [
    ["Film", "Four Suns is an anthology film and mockumentary by Laurent. This encyclopedia is its visual bible: what each world looks like in 2035."],
    ["Images", "Rendered with GPT Image through Krea from the written canon of each world, then checked by expert panels and forensic image QA. "
               "No render contains writing: every caption, label, sign and script is drawn in code."],
    ["Maps", "Drawn in code from Natural Earth data (public domain) with shapely and matplotlib."],
    ["Fact boards and script boards", "Drawn in code from the canon figures of each world."],
    ["Sources", "Each world page separates what is attested (real history, geography and living practice) from what is invented for 2035, "
                "in its expert grades and canon notes. Names in Indigenous languages are the production team's best reading of the sources and are left to language consultants."],
    ["Type", "Alegreya and Alegreya Sans (Huerta Tipográfica), IBM Plex Mono (IBM), served by Google Fonts."],
]
IMAGES_NOTE = ("Images on these pages are display copies, 1400 pixels wide. Tap or click any image to open the full render "
               "(2880 pixels wide); the figure index under a plate names its panels. Four parallel universes, one film: "
               "no writing in any render, every sign and caption drawn in code.")


def esc(s):
    return _h.escape("" if s is None else str(s), quote=True)


def view_rel(rel):
    """Display copy of a published image: full/x.jpg or maps/x.jpg -> view/x.jpg"""
    return "view/" + os.path.basename(rel)


def strip_year(t):
    return re.sub(r"^\d{4}:\s*", "", t)


def page_of(w):
    return f"{w['id']}.html"


class Ctx:
    def __init__(self, data):
        self.d = data
        self.thumbs = data.get("thumbs", {})
        self.worlds = data["worlds"]
        self.full = set(); self.views = set()   # every image referenced by the pages being rendered
        self.page_views = {}                     # page -> set of view images shown on it

    def use(self, page, rel, shown=True):
        self.full.add(rel)
        if shown:
            self.views.add(rel); self.page_views.setdefault(page, set()).add(rel)


# ---------------------------------------------------------------- page shell
def doc(title, desc, body, ver, wrapped, accent=None):
    css = f'<link rel="stylesheet" href="assets/enc.css?v={ver}">'
    acc = f"\n<style>:root{{--a:{accent}}}</style>" if accent else ""
    js = f'<script src="assets/enc.js?v={ver}" defer></script>'
    sides = '<meta name="claude:viewport-fit-sides" content="cover">'
    dsc = f'<meta name="description" content="{esc(desc)}">'
    if wrapped:  # main page: the Artifact adds doctype, charset and viewport
        return f"<title>{esc(title)}</title>\n{sides}\n{dsc}\n{FONTS}\n{css}{acc}\n{js}\n{body}\n"
    return (f'<!doctype html>\n<html lang="en">\n<head>\n<meta charset="utf-8">\n'
            f'<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">\n'
            f"<title>{esc(title)}</title>\n{sides}\n{dsc}\n{FONTS}\n{css}{acc}\n{js}\n</head>\n<body>\n{body}\n</body>\n</html>\n")


def header(ctx, current):
    cur = lambda k: ' aria-current="page"' if current == k else ""
    chips = "".join(f'<a href="{page_of(w)}" data-world="{w["id"]}" style="--a:{w["accent"]}"{cur(w["id"])}>{esc(w["name"])}</a>'
                    for w in ctx.worlds)
    return (f'<a class="skip" href="#content">Skip to content</a>\n<header class="top"><div class="top-in">'
            f'<a class="brand" href="{HUB}"{cur("hub")}>Four Suns <span class="eyebrow">Encyclopedia</span></a>'
            f'<nav class="chips worlds" aria-label="Worlds">{chips}</nav>'
            f'<nav class="chips pages" aria-label="Encyclopedia pages"><a class="plain" href="{ATLAS}">Atlas</a>'
            f'<a class="plain" href="{REF}"{cur("ref")}>Reference</a></nav></div></header>')


def footer(ctx):
    links = "".join(f'<a href="{page_of(w)}">{esc(w["name"])}</a>' for w in ctx.worlds)
    return (f'<div class="wrap"><footer class="site"><nav aria-label="All pages"><a href="{HUB}">All four worlds</a>{links}'
            f'<a href="{ATLAS}">Atlas</a><a href="{REF}">Reference</a></nav><p class="fine">{esc(IMAGES_NOTE)}</p></footer></div>')


# ---------------------------------------------------------------- figures (port of template_enc.html)
def tile(ctx, page, w, f, cls="tile", eager=False):
    cap = f"{w['name']}: {f['title']}"
    th = ctx.thumbs.get(f["tk"])
    if th:
        ctx.use(page, f["url"])
        lazy = "" if eager else 'loading="lazy" '
        inner = f'<img {lazy}decoding="async" src="{esc(view_rel(f["url"]))}" alt="{esc(cap)}">'
    else:
        ctx.use(page, f["url"], shown=False)
        inner = f'<span class="pat {PAT.get(w["pattern"], "")}"></span><span class="lbl">{esc(f["title"])}</span>'
    return (f'<a class="{cls}" href="{esc(f["url"])}" target="_blank" rel="noopener" data-full="{esc(f["url"])}" data-cap="{esc(cap)}" '
            f'aria-label="Open full resolution: {esc(f["title"])}">{inner}<span class="open">Open full size &#8599;</span></a>')


def fig(ctx, page, w, f):
    labels = f.get("labels") or []
    idx = (f'<details class="idx"><summary>Figure index, {len(labels)} panels</summary><ol>'
           + "".join(f"<li>{esc(l)}</li>" for l in labels) + "</ol></details>") if labels else ""
    return (f'<figure class="fig" data-url="{esc(f["url"])}">{tile(ctx, page, w, f)}<figcaption><b>{esc(f["title"])}</b>'
            f'<span>{esc(f["caption"])}</span></figcaption>{idx}</figure>')


def lf_block(x):
    lead = f'<p class="lfl">{esc(x["lead"])}</p>' if x.get("lead") else ""
    return f'<details class="lfd" data-lf="{esc(x["id"])}"><summary>{esc(x["title"])}: read the full entry</summary>{lead}<div class="lfb">{x["html"]}</div></details>'


def grades_block(w):
    n = w["notes"]; o = ['<details class="canon"><summary>Open the expert grades, review notes and canon notes</summary><div class="in">',
                         f'<div class="nt"><div><b>Attested (real)</b>{esc(n.get("attested"))}</div><div><b>Invented (this world)</b>{esc(n.get("invented"))}</div></div>']
    if w["grades"]:
        o.append('<div><h4>Expert panel grades (accuracy / evolution)</h4><div class="grades">'
                 + "".join(f'<div class="grade"><b>{esc(k)}</b><span class="g">{esc(g)}</span><p>{esc(r)}</p></div>' for k, g, r in w["grades"]) + "</div>")
        if w["fixes"]: o.append('<ol class="fixes">' + "".join(f"<li>{esc(x)}</li>" for x in w["fixes"]) + "</ol>")
        o.append("</div>")
    if w["review"]:
        o.append('<div><h4>Review notes</h4><ul class="rev">' + "".join(
            f'<li class="{esc(r[0])}"><b>{"Works" if r[0] == "good" else "Drifted"}</b> {esc(r[1])}</li>' for r in w["review"]) + "</ul></div>")
    if w["missing"]:
        o.append('<div><h4>Still to make, by priority</h4><ul class="miss">' + "".join(
            f'<li><b>{esc(p)}</b> {esc(a)}{f"<small>{esc(why)}</small>" if why else ""}</li>' for p, a, why in w["missing"]) + "</ul></div>")
    if w["kit"]:
        o.append('<div><h4>Kit status</h4><div class="kit">' + "".join(
            f'<span class="{"y" if v else "n"}">{"&#10003;" if v else "&#9675;"} {esc(k)}</span>' for k, v in w["kit"]) + "</div></div>")
    return "".join(o) + "</div></details>"


def section(ctx, page, w, s, solo):
    H = "h2" if solo else "h3"; sid = s["id"]
    o = [f'<section class="sec" id="{sid}" data-sec="{sid}" data-ch="{s.get("ch") or sid}" aria-labelledby="h-{sid}"><{H} id="h-{sid}">{esc(s["title"])}</{H}>']
    if s.get("lead"): o.append(f'<p class="lead">{esc(s["lead"])}</p>')
    if sid == "history":
        if w.get("year"): o.append(f'<div class="div-box"><span class="yr">{esc(w["year"])}</span><p>{esc(strip_year(w["turn"]))}</p></div>')
        else: o.append(f'<div class="div-box"><span class="yr" aria-hidden="true">&#9728;</span><p>{esc(w["turn"])}</p></div>')
    if sid == "dress" and w.get("people"):
        o.append(f'<details class="dress"><summary>The 2035 dress code written into every render</summary><p>{esc(w["people"])}</p></details>')
    if sid == "grades": o.append(grades_block(w))
    for g in s["groups"]:
        show = g["name"] and (len(s["groups"]) > 1 or g.get("lead"))
        o.append('<div class="grp">' + (f"<h3>{esc(g['name'])}</h3>" if show else "")
                 + (f'<p class="glead">{esc(g["lead"])}</p>' if g.get("lead") else "")
                 + f'<div class="figs{" row" if g.get("row") else ""}">' + "".join(fig(ctx, page, w, f) for f in g["figs"]) + "</div></div>")
    for x in s.get("lf") or []: o.append(lf_block(x))
    if s.get("to_make") and not s.get("textual"): o.append(f'<p class="tomake">{esc(" · ".join(s["to_make"]))}</p>')
    return "".join(o) + "</section>"


def infobox(ctx, page, w):
    x = w["ibx"]; o = [f'<aside class="infobox" aria-label="{esc(w["name"])} at a glance"><h2>{esc(w["name"])}</h2><div class="ib-sub">{esc(w["universe"])}</div>']
    if x.get("map"): o.append(tile(ctx, page, w, x["map"], "ib-img") + '<div class="ib-cap">World map, 2035</div>')
    o.append("<dl>" + "".join(f"<div><dt>{esc(k)}</dt><dd>{esc(v)}</dd></div>" for k, v in w["infobox"]) + "</dl>")
    if x.get("factboard"): o.append(tile(ctx, page, w, x["factboard"], "ib-img") + '<div class="ib-cap">City fact board, drawn in code</div>')
    return "".join(o) + "</aside>"


def is_solo(w, c):
    secs = [s for s in w["sections"] if s["id"] in c["sids"]]
    return len(secs) == 1 and secs[0]["title"] == c["title"]


def chapter(ctx, page, w, c):
    secs = [next(s for s in w["sections"] if s["id"] == i) for i in c["sids"]]
    solo = is_solo(w, c)
    head = "" if solo else (f'<div class="chhead" id="ch-{c["id"]}" data-ch="{c["id"]}"><h2>{esc(c["title"])}</h2>'
                            + (f'<p class="chl">{esc(c["lead"])}</p>' if c.get("lead") else "")
                            + '<p class="chips2">' + "".join(f'<a href="#{s["id"]}">{esc(s["title"])}</a>' for s in secs) + "</p></div>")
    return head + "".join(section(ctx, page, w, s, solo) for s in secs)


def toc_items(w, nested=True):
    o = []
    for n, c in enumerate(w["chapters"]):
        on = ' class="on"' if n == 0 else ""
        secs = [next(s for s in w["sections"] if s["id"] == i) for i in c["sids"]]
        if is_solo(w, c) or c["id"] == "overview":
            o.append(f'<li data-ch="{c["id"]}" data-title="{esc(c["title"])}"{on}><a href="#{secs[0]["id"]}">{esc(c["title"])}</a></li>')
        else:
            sub = "<ol>" + "".join(f'<li><a href="#{s["id"]}" data-sec="{s["id"]}">{esc(s["title"])}</a></li>' for s in secs) + "</ol>"
            o.append(f'<li data-ch="{c["id"]}" data-title="{esc(c["title"])}"{on}><a href="#ch-{c["id"]}">{esc(c["title"])}</a>{sub}</li>')
    return "".join(o)


# ---------------------------------------------------------------- pages
def world_page(ctx, i, ver):
    W = ctx.worlds; w = W[i]; page = page_of(w); n = len(W)
    prev, nxt = W[(i - 1) % n], W[(i + 1) % n]
    side = (f'<a href="{HUB}">&larr; All four worlds</a><a href="{ATLAS}#{w["id"]}">{esc(w["name"])} in the Atlas</a>'
            f'<a href="{page_of(prev)}">Previous: {esc(prev["name"])}</a><a href="{page_of(nxt)}">Next: {esc(nxt["name"])}</a>'
            f'<a href="{REF}">Reference</a>')
    first = w["chapters"][0]
    toc = (f'<nav class="toc" aria-label="Contents of {esc(w["name"])}"><b>Contents</b><ol>{toc_items(w)}</ol><div class="side">{side}</div></nav>'
           f'<details class="tocm"><summary><span class="eyebrow">Contents</span><span class="cur">{esc(first["title"])}</span></summary>'
           f'<div class="menu"><ol>{toc_items(w)}</ol><div class="side">{side}</div></div></details>')
    ov = next((s for s in w["sections"] if s["id"] == "overview"), None)
    still = f'<p class="still">{esc(" · ".join(w["gaps"]))}</p>' if w.get("gaps") else ""
    title = (f'<div class="title"><span class="eyebrow">World {i + 1} of {n} · World article</span><h1>{esc(w["name"])}</h1>'
             f'<span class="sub">{esc(w["universe"])}, in 2035</span>'
             f'<p class="crumbs"><a href="{HUB}">All four worlds</a><a href="{ATLAS}#{w["id"]}">{esc(w["name"])} in the Atlas</a><a href="{REF}">Glossary and canon</a></p></div>')
    intro = (f'<div class="intro"><div class="lead-main"><p>{esc(w["lead"])}</p>{still}</div>{infobox(ctx, page, w)}'
             + (section(ctx, page, w, ov, True) if ov else "") + "</div>")
    chs = "".join(chapter(ctx, page, w, c) for c in w["chapters"] if c["id"] != "overview")
    pager = (f'<nav class="endnav" aria-label="More worlds"><div class="pager">'
             f'<a class="prev" href="{page_of(prev)}" style="--a:{prev["accent"]}"><span class="eyebrow">&larr; Previous world</span><b>{esc(prev["name"])}</b><span>{esc(prev["universe"])}</span></a>'
             f'<a class="next" href="{page_of(nxt)}" style="--a:{nxt["accent"]}"><span class="eyebrow">Next world &rarr;</span><b>{esc(nxt["name"])}</b><span>{esc(nxt["universe"])}</span></a></div>'
             f'<p class="pager-links"><a href="{HUB}">All four worlds</a><a href="{ATLAS}#{w["id"]}">{esc(w["name"])} in the Atlas</a><a href="{REF}">Glossary and canon notes</a></p></nav>')
    body = (header(ctx, w["id"]) + f'\n<main id="content" class="wrap" data-page="world" data-world="{w["id"]}" tabindex="-1"><div class="article">{toc}'
            f'<div class="main">{title}{intro}{chs}{pager}</div></div></main>\n' + footer(ctx))
    desc = f'{w["name"]} ({w["universe"]}) in 2035: {w["turn"]}'
    return page, doc(f'{w["name"]} | Four Suns', desc, body, ver, wrapped=False, accent=w["accent"])


def hub_page(ctx, ver):
    I = ctx.d["intro"]; cards = []
    for w in ctx.worlds:
        h = w["ibx"].get("hero"); ib = dict(w["infobox"])
        if h and ctx.thumbs.get(h["tk"]):
            ctx.use(HUB, h["url"])
            img = f'<img decoding="async" src="{esc(view_rel(h["url"]))}" alt="{esc(w["name"])}: {esc(h["title"])}">'
        else:
            img = f'<span class="pat {PAT.get(w["pattern"], "")}" style="position:absolute;inset:0"></span>'
        facts = []
        for k in HUB_FACTS:
            if k in ib:
                v = ib[k].split(";")[0] if k == "Climate" else ib[k]
                facts.append(f"<div><dt>{esc(k)}</dt><dd>{esc(v)}</dd></div>")
        turn = strip_year(w["turn"])
        yr = f'<span class="yr">{esc(w["year"])}</span>' if w.get("year") else '<span class="eyebrow">Turning point</span>'
        cards.append(f'<article class="wcard" style="--a:{w["accent"]}" aria-labelledby="wc-{w["id"]}">'
                     f'<a class="img" href="{page_of(w)}" tabindex="-1" aria-hidden="true">{img}</a><div class="txt">'
                     f'<div class="nm"><span class="eyebrow">{esc(w["universe"])}</span><h2 id="wc-{w["id"]}"><a href="{page_of(w)}" data-world="{w["id"]}">{esc(w["name"])}</a></h2></div>'
                     f'<p class="turn">{yr}<span>{esc(turn)}</span></p><dl class="facts">{"".join(facts)}</dl>'
                     f'<div class="acts"><a class="go" href="{page_of(w)}">Enter {esc(w["name"])} <span aria-hidden="true">&rarr;</span></a>'
                     f'<a class="sublink" href="{ATLAS}#{w["id"]}">Atlas</a></div></div></article>')
    how = "".join(f"<li>{esc(t)}</li>" for t in I["how"])
    body = (header(ctx, "hub") + f'\n<main id="content" class="wrap" data-page="hub" tabindex="-1">'
            f'<div class="hero"><span class="eyebrow">{esc(I["eyebrow"])}</span><h1>Four Suns</h1><p class="premise">{esc(I["premise"])}</p></div>'
            f'<section aria-label="The four worlds"><div class="worlds4">{"".join(cards)}</div></section>'
            f'<div class="hubfoot"><section class="how" aria-labelledby="how-h"><h2 id="how-h">How to read this</h2><ol>{how}</ol></section>'
            f'<nav class="more" aria-labelledby="more-h"><h2 id="more-h">Across the four worlds</h2>'
            f'<a class="pagecard" href="{ATLAS}"><b>Atlas</b><span>The four worlds side by side: maps, cities, seasons and people, compared.</span></a>'
            f'<a class="pagecard" href="{REF}"><b>Reference</b><span>Glossary of invented and borrowed terms, canon notes on what is attested and what is invented, image notes and credits.</span></a>'
            f'</nav></div></main>\n' + footer(ctx))
    return HUB, doc("Four Suns Encyclopedia", "A visual encyclopedia of four parallel worlds in 2035.", body, ver, wrapped=True)


def ref_page(ctx, ver):
    d = ctx.d; by_name = {w["name"]: w for w in ctx.worlds}; G = {}
    for t, wn, desc in d["glossary"]: G.setdefault(wn, []).append((t, desc))
    cols = []
    for wn, terms in G.items():
        w = by_name.get(wn); acc = w["accent"] if w else "var(--muted)"
        link = f'<a href="{page_of(w)}">{esc(wn)} page</a>' if w else ""
        gid = f' id="glossary-{w["id"]}"' if w else ""
        cols.append(f'<div class="gcol" style="--a:{acc}"><h3{gid}>{esc(wn)}{link}</h3>'
                    + "".join(f'<div class="term"><b>{esc(t)}</b>{esc(x)}</div>' for t, x in terms) + "</div>")
    cg = d["canon_general"]
    worlds_nt = "".join(f'<div style="border-top:4px solid {w["accent"]}"><b>{esc(w["name"])}: attested</b>{esc(w["notes"].get("attested"))}<br><br>'
                        f'<b>{esc(w["name"])}: invented</b>{esc(w["notes"].get("invented"))}</div>' for w in ctx.worlds)
    credits = d.get("credits") or CREDITS
    secnav = "".join(f'<a href="#{i}">{t}</a>' for i, t in [("glossary", "Glossary"), ("canon", "Canon notes"), ("images", "About the images"), ("credits", "Sources and credits")])
    body = (header(ctx, "ref") + f'\n<main id="content" class="wrap" data-page="reference" tabindex="-1"><div class="ref">'
            f'<div class="title"><span class="eyebrow">Reference</span><h1>Glossary and canon</h1>'
            f'<span class="sub">Terms, canon rules and credits shared by all four worlds</span><p class="chips2">{secnav}</p></div>'
            f'<section class="sec" id="glossary" aria-labelledby="h-glossary"><h2 id="h-glossary">Glossary of invented and borrowed terms</h2>'
            f'<div class="gloss">{"".join(cols)}</div></section>'
            f'<section class="sec" id="canon" aria-labelledby="h-canon"><h2 id="h-canon">Canon notes: what is attested and what is invented</h2>'
            f'<p class="lead">{esc(cg["intro"])}</p><div class="nt">' + "".join(f"<div><b>{esc(k)}</b>{esc(x)}</div>" for k, x in cg["kinds"]) + "</div>"
            f'<div class="nt">{worlds_nt}</div><p class="fine">{esc(cg["note"])}</p></section>'
            f'<section class="sec" id="images" aria-labelledby="h-images"><h2 id="h-images">About the images</h2><div class="prose"><p>{esc(IMAGES_NOTE)}</p>'
            f'<p>Each world page shows the same chapters in the same order, so a section such as <a href="{page_of(ctx.worlds[0])}#transport">Transport</a> '
            f'can be compared across worlds by changing only the page name.</p></div></section>'
            f'<section class="sec" id="credits" aria-labelledby="h-credits"><h2 id="h-credits">Sources and credits</h2><dl class="cred">'
            + "".join(f"<div><dt>{esc(k)}</dt><dd>{esc(x)}</dd></div>" for k, x in credits) + "</dl></section>"
            f'</div></main>\n' + footer(ctx))
    return REF, doc("Four Suns Reference", "Glossary, canon notes and credits for the Four Suns encyclopedia.", body, ver, wrapped=False)


def render(data, pub):
    """Write all pages + shared assets into pub. Returns dict(pages=[...], full=[...], views=[...], page_views={page: [...]})."""
    pub = Path(pub); (pub / "assets").mkdir(parents=True, exist_ok=True)
    h = hashlib.sha1()
    for name in ("enc.css", "enc.js"):
        src = ASSET_SRC / name; h.update(src.read_bytes())
        shutil.copy2(src, pub / "assets" / name)
    ver = h.hexdigest()[:8]
    ctx = Ctx(data); out = []
    for i in range(len(ctx.worlds)): out.append(world_page(ctx, i, ver))
    out.append(hub_page(ctx, ver)); out.append(ref_page(ctx, ver))
    for name, html in out: (pub / name).write_text(html)
    vr = [view_rel(r) for r in ctx.views]
    assert len(set(vr)) == len(vr), "two images share a file name; view/<name>.jpg would collide"
    return dict(pages=[n for n, _ in out], full=sorted(ctx.full), views=sorted(ctx.views),
                page_views={k: sorted(v) for k, v in ctx.page_views.items()}, assets=["assets/enc.css", "assets/enc.js"])
