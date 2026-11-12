#!/usr/bin/env python3
"""Build the Four Suns ebooks from content/ (schema four-suns-content/1).

Outputs (ebook/ is gitignored):
  ebook/four-suns.epub            the whole book: introduction, how to read, then one part per civilisation in
                                  site.json order (never compared), glossary, list of plates, credits
  ebook/four-suns-<wid>.epub      one book per civilisation (same structure, one civilisation, its glossary terms)
  ebook/four-suns.pdf             print edition (A4) of the whole book, from one print HTML through headless Chromium
  ebook/four-suns-<wid>.pdf       print edition of one civilisation (only with --world)
  ebook/.build/                   unzipped EPUB trees, print HTML (inspectable)
  ebook/.cache/                   image derivatives, panel crops and fonts (built from site/node_modules/@fontsource*)

A part follows the website (design Direction B, "The Index"): the civilisation's home (turning point, lead, the idea,
also known as, what is real, key facts), then each chapter's topics in site order (lead, first plate group, dress code,
key facts, other groups, a pointer to the long text), its documents from inside the world, its Essentials (the canon
card), and its long texts to read in depth. Plates carry the site's plate numbers; a photo grid is followed by each
panel's own caption. Type and colour are the site's: Newsreader, Inter Tight, IBM Plex Mono; paper #f2f1ec, ink #16150f.

Run with a Python that has Pillow, fontTools (+ brotli), PyYAML, Markdown (and Playwright + pypdf for the PDF):
  <venv>/bin/python scripts/build_ebook.py                 # everything: five EPUBs and the whole-book PDF
  <venv>/bin/python scripts/build_ebook.py --no-pdf        # EPUBs only
  <venv>/bin/python scripts/build_ebook.py --world inca    # one civilisation: its EPUB and its PDF, nothing else
  <venv>/bin/python scripts/build_ebook.py --epubcheck <epubcheck.jar> --java <java>   # also run EPUBCheck

content/ is read only. Figures: JPEG, 1600 px long edge, q82, from the 4K masters named in content/figures/<wid>/*.json.
Covers are drawn in code (the no-text-in-renders rule does not apply to code-drawn covers).
"""
from __future__ import annotations

import argparse
import hashlib
import html
import io
import json
import os
import re
import shutil
import subprocess
import sys
import time
import uuid
import zipfile
from concurrent.futures import ProcessPoolExecutor
from datetime import date
from pathlib import Path

import markdown
import yaml
from PIL import Image, ImageDraw, ImageFont

REPO = Path(__file__).resolve().parent.parent
CONTENT = REPO / "content"
OUT = REPO / "ebook"
BUILD = OUT / ".build"
CACHE = OUT / ".cache"
LANG = "en-GB"
FIG_EDGE, FIG_Q = 1600, 82

PANEL_EDGE, PANEL_Q = 900, 80          # panel crops for the Essentials (canon card)
SITE_CSS = REPO / "site" / "src" / "styles" / "global.css"
FONTSOURCE = REPO / "site" / "node_modules"

# the site's colour tokens (site/src/styles/global.css :root, light and dark)
LIGHT = dict(paper="#f2f1ec", surface="#ffffff", sunk="#e7e5dd", ink="#16150f", ink2="#3a382f", muted="#6b675d",
             rule="#d8d5cc", rule2="#bdb9ae", ok="#2a7353", todo="#94560f")
DARK = dict(paper="#121210", surface="#1b1a17", sunk="#24231f", ink="#eeece4", ink2="#cfccc2", muted="#9c988c",
            rule="#2e2c27", rule2="#45423a", ok="#6cc59b", todo="#e3a65a")
PAPER, INK, INK2, MUTED, RULE = LIGHT["paper"], LIGHT["ink"], LIGHT["ink2"], LIGHT["muted"], LIGHT["rule"]

# The type of the site (SIL Open Font License 1.1), embedded from the site's own @fontsource packages: each face is
# the latin + latin-ext files merged (variable Inter Tight instanced first), then subset to the book's characters.
# (css family, weight, style, output file, package, file stem, variable)
FACES = [
    ("Newsreader", 400, "normal", "Newsreader-Regular.ttf", "@fontsource/newsreader", "newsreader-{r}-400-normal", False),
    ("Newsreader", 400, "italic", "Newsreader-Italic.ttf", "@fontsource/newsreader", "newsreader-{r}-400-italic", False),
    ("Newsreader", 500, "normal", "Newsreader-Medium.ttf", "@fontsource/newsreader", "newsreader-{r}-500-normal", False),
    ("Newsreader", 600, "normal", "Newsreader-SemiBold.ttf", "@fontsource/newsreader", "newsreader-{r}-600-normal", False),
    ("Inter Tight", 400, "normal", "InterTight-Regular.ttf", "@fontsource-variable/inter-tight", "inter-tight-{r}-wght-normal", 400),
    ("Inter Tight", 600, "normal", "InterTight-SemiBold.ttf", "@fontsource-variable/inter-tight", "inter-tight-{r}-wght-normal", 600),
    ("IBM Plex Mono", 500, "normal", "IBMPlexMono-Medium.ttf", "@fontsource/ibm-plex-mono", "ibm-plex-mono-{r}-500-normal", False),
]
SERIF, SANS, MONO = '"Newsreader",Georgia,serif', '"Inter Tight","Helvetica Neue",Arial,sans-serif', '"IBM Plex Mono",Menlo,monospace'
TYPE_CREDIT = ("Set in Newsreader (Production Type) for reading, Inter Tight (Rasmus Andersson) for labels and IBM Plex "
               "Mono (IBM) for data, the type of the website, embedded under the SIL Open Font License 1.1.")


def site_accents() -> dict:
    """Per-civilisation accents as the site sets them (.w-<id> { --a; --a-ink: light-dark(light, dark) })."""
    out = {}
    if not SITE_CSS.exists():
        return out
    for m in re.finditer(r"\.w-([a-z0-9]+)\s*\{([^}]*)\}", SITE_CSS.read_text()):
        body = m.group(2)
        a = re.search(r"--a:\s*(#[0-9a-fA-F]{6})", body)
        ai = re.search(r"--a-ink:\s*(?:light-dark\(\s*)?(#[0-9a-fA-F]{6})(?:\s*,\s*(#[0-9a-fA-F]{6}))?", body)
        if a:
            out[m.group(1)] = (a.group(1), ai.group(1) if ai else None, ai.group(2) if ai and ai.group(2) else None)
    return out


def esc(s) -> str:
    return html.escape("" if s is None else str(s), quote=True)


def slug(s: str) -> str:
    return re.sub(r"[^a-z0-9]+", "-", s.lower()).strip("-")


def mix(hex1: str, hex2: str, t: float) -> str:
    a = [int(hex1[i:i + 2], 16) for i in (1, 3, 5)]
    b = [int(hex2[i:i + 2], 16) for i in (1, 3, 5)]
    return "#" + "".join(f"{round(x + (y - x) * t):02X}" for x, y in zip(a, b))


def rgb(h: str):
    return tuple(int(h[i:i + 2], 16) for i in (1, 3, 5))


# ================================================================ content
class Content:
    def __init__(self, only=None):
        """only: a list of world ids to load (the others are not read at all, so a world being edited cannot break
        the build of another one)."""
        self.site = json.loads((CONTENT / "site.json").read_text())
        self.glossary = json.loads((CONTENT / "glossary.json").read_text())
        self.all_wids = list(self.site["worlds"])
        wids = [w for w in self.all_wids if not only or w in only]
        self.figs = {}
        for wid in wids:
            for p in sorted((CONTENT / "figures" / wid).glob("*.json")):
                d = json.loads(p.read_text())
                self.figs[d["id"]] = d
        acc = site_accents()
        self.worlds = []
        for wid in wids:
            wd = CONTENT / "worlds" / wid
            w = json.loads((wd / "world.json").read_text())
            a = acc.get(wid, (None, None, None))
            w["acc"] = a[0] or w["accent"]
            w["acc_ink"] = a[1] or mix(w["acc"], "#000000", 0.25)
            w["acc_ink_dark"] = a[2] or mix(w["acc"], "#FFFFFF", 0.45)
            w["secs"] = {}
            for p in sorted((wd / "sections").glob("*.md")):  # every section file, as the site reads them
                fm, body = split_front(p)
                fm["body"] = body
                fm.setdefault("id", p.stem)
                w["secs"][fm["id"]] = fm
            w["lf"] = {}
            for lid in w["longform"]:
                fm, body = split_front(wd / "longform" / f"{lid}.md")
                fm["body"] = body
                w["lf"][lid] = fm
            cc = wd / "canon_card.json"
            w["card"] = json.loads(cc.read_text()) if cc.exists() else None
            w["docs"] = []
            for p in sorted((wd / "documents").glob("*.md")) if (wd / "documents").exists() else []:
                fm, body = split_front(p)
                fm["body"] = body
                fm["id"] = str(fm.get("id") or p.stem)
                w["docs"].append(fm)
            w["order_sids"] = reading_order(self.site, w)
            w["plate_no"] = plate_numbers(w, self.figs)
            self.worlds.append(w)
        self.chapters = self.site["chapters"]


def reading_order(site, w):
    """Topics in the site's reading order: chapters in site order, each chapter's sections in its own order
    (site/src/lib/content.ts worldChapters)."""
    return [sid for ch in site["chapters"] for sid in ch["sections"] if sid in w["secs"]]


def plate_numbers(w, figs):
    """Plate 1 ... n as on the site (present.ts plateNo): figures in reading order, then infobox-only figures."""
    seen = []
    for sid in w["order_sids"]:
        for g in w["secs"][sid].get("groups") or []:
            for f in g.get("figures") or []:
                if f in figs and f not in seen:
                    seen.append(f)
    for fid, f in figs.items():
        if f["world"] == w["id"] and fid not in seen:
            seen.append(fid)
    return {fid: i + 1 for i, fid in enumerate(seen)}


def popular(w) -> str:
    return ((w.get("known_as") or {}).get("names") or [""])[0]


def queue_note(f) -> str:
    """The site's reader-facing regeneration note (site/src/lib/present.ts queueNote); "" when nothing waits."""
    cells = f.get("cells") or []
    panels = [c["n"] for c in cells if c.get("pending_rerender")]
    whole = len(panels) == len(cells) if cells else bool(f.get("queued"))
    if not (whole or panels):
        return ""
    if not cells:
        return "Queued for regeneration"
    if whole:
        return f"All {len(cells)} panels queued for regeneration"
    if len(panels) > 3:
        return f"{len(panels)} of {len(cells)} panels queued for regeneration"
    lst = str(panels[0]) if len(panels) == 1 else ", ".join(map(str, panels[:-1])) + f" and {panels[-1]}"
    return f"{'Panel' if len(panels) == 1 else 'Panels'} {lst} queued for regeneration"


def split_front(path: Path):
    t = path.read_text()
    if not t.startswith("---\n"):
        return {}, t
    _, fm, body = t.split("---\n", 2)
    return yaml.safe_load(fm) or {}, body.strip()


_MD = markdown.Markdown(extensions=["tables", "sane_lists"], output_format="xhtml")


def fix_tables(text: str) -> str:
    """GitHub-style tables may follow a paragraph line directly; Python-Markdown needs a blank line before them."""
    lines, out = (text or "").split("\n"), []
    for i, ln in enumerate(lines):
        nxt = lines[i + 1] if i + 1 < len(lines) else ""
        if (ln.lstrip().startswith("|") and re.match(r"^\s*\|?\s*:?-{3,}", nxt) and out and out[-1].strip()
                and not out[-1].lstrip().startswith("|")):
            out.append("")
        if out and out[-1].lstrip().startswith("|") and ln.strip() and not ln.lstrip().startswith("|"):
            out.append("")  # and a table ends at the first line that is not a row
        out.append(ln)
    return "\n".join(out)


def md(text: str, shift_h1=False, ids=None) -> str:
    """Markdown to XHTML. shift_h1: the canon file's own H1 becomes a source line under the appendix title.
    ids: a prefix; headings then get the site's anchors (prefix-slug, numbered when repeated), so links from the
    site's texts (/<wid>/<sid>/#lf-<lid>-<slug>) land on the same heading in the book."""
    _MD.reset()
    out = _MD.convert(fix_tables(text))
    if shift_h1:
        out = re.sub(r"<h1>(.*?)</h1>", r'<p class="lf-h1">\1</p>', out, flags=re.S)
    if ids:
        used = set()

        def hid(m):
            base = f"{ids}-{site_slug(html.unescape(re.sub(r'<[^>]+>', '', m.group(2))))}"
            i, h = 2, base
            while h in used:
                h, i = f"{base}-{i}", i + 1
            used.add(h)
            return f'<h{m.group(1)} id="{h}">{m.group(2)}</h{m.group(1)}>'
        out = re.sub(r"<h([2-6])>(.*?)</h\1>", hid, out, flags=re.S)
    out = out.replace("<table>", '<div class="tw"><table>').replace("</table>", "</table></div>")
    return out


def site_slug(s: str) -> str:
    """site/src/lib/markdown.ts slug"""
    import unicodedata
    s = re.sub(r"[\u0300-\u036f]", "", unicodedata.normalize("NFKD", s)).lower()
    return re.sub(r"[^a-z0-9]+", "-", s).strip("-")[:60] or "s"


def md_inline(text: str) -> str:
    out = md(text)
    return re.sub(r"^<p>(.*)</p>$", r"\1", out.strip(), flags=re.S)


# attested / adapted / invented badges, as the site draws them (site/src/lib/markdown.ts tagBadges)
TAG_KINDS = {"A": ("t-a", "Attested", "real history, geography or living practice"),
             "AD": ("t-ad", "Adapted", "real, but changed by the turning point"),
             "I": ("t-i", "Invented", "made for this world")}
TAG_ALIAS = {"A": "A", "ATTESTED": "A", "AD": "AD", "ADAPTED": "AD", "I": "I", "INVENTED": "I"}
_CODE = r"(?:ATTESTED|ADAPTED|INVENTED|AD|A|I)(?: on A)?"


def _badge(code: str) -> str:
    out = []
    for c in re.split(r"\s*,\s*", code):
        on = re.match(r"^(I|AD) on A$", c)
        if on:
            cls, name, _ = TAG_KINDS[on.group(1)]
            out.append(f'<abbr class="tag-b {cls}" title="{name}, on an attested base">{on.group(1)} on A</abbr>')
        elif c in TAG_ALIAS:
            k = TAG_ALIAS[c]
            cls, name, text = TAG_KINDS[k]
            out.append(f'<abbr class="tag-b {cls}" title="{name}: {text}">{k}</abbr>')
        else:
            out.append(c)
    return " ".join(out)


def tag_badges(h: str) -> str:
    brackets = re.compile(rf"\[({_CODE}(?:,\s*{_CODE})*)\]|\(({_CODE}(?:,\s*{_CODE})*)\)")
    inner_re = re.compile(r"(^|,\s|;\s)(AD|A|I)(?=$|[,;]|\s(?:site|size|place|form|forms|root|base|data|name|names|date|dates|figure|figures|on A)\b)")

    def paren(m):
        t = inner_re.sub(lambda x: x.group(1) + _badge(x.group(2)), m.group(1))
        return m.group(0) if t == m.group(1) else f"({t})"
    segs = re.split(r"(<[^>]+>)", h)
    for i, s in enumerate(segs):
        if s and not s.startswith("<"):
            s = brackets.sub(lambda m: _badge(m.group(1) or m.group(2)), s)
            segs[i] = re.sub(r"\(([^()]*)\)", paren, s)
    out = "".join(segs)
    out = re.sub(rf"<td>\s*({_CODE}(?:,\s*{_CODE})*)\s*</td>", lambda m: f'<td class="tagcell">{_badge(m.group(1))}</td>', out)

    def key(m):
        body = re.sub(r"<strong>(AD|A|I)</strong>(\s*=)", lambda x: _badge(x.group(1)) + x.group(2), m.group(2))
        body = re.sub(r"(^|[\s;:])(AD|A|I)(\s*=)", lambda x: x.group(1) + _badge(x.group(2)) + x.group(3), body)
        return f'<p class="lf-key"><b>{m.group(1)}</b>{body}</p>'
    return re.sub(r"<p>(Key(?: to the Tag column)?:)([\s\S]*?)</p>", key, out, count=1)


# ================================================================ fonts
def ensure_fonts(chars: str) -> Path | None:
    """Build the site's faces from site/node_modules/@fontsource*: merge the latin and latin-ext files of each face
    (instancing the variable Inter Tight first) into one static TTF, then subset every face to the book's characters.
    Returns the subset folder, or None when the packages are missing (the CSS then falls back to system fonts)."""
    from fontTools.ttLib import TTFont
    from fontTools.merge import Merger, Options as MergeOptions
    from fontTools.varLib import instancer
    from fontTools import subset
    import logging
    logging.getLogger("fontTools").setLevel(logging.ERROR)

    static = CACHE / "fonts" / "static-site"
    static.mkdir(parents=True, exist_ok=True)
    try:
        for fam, wt, st, out, pkg, stem, var in FACES:
            if (static / out).exists():
                continue
            parts = []
            for r in ("latin", "latin-ext"):
                f = TTFont(FONTSOURCE / pkg / "files" / (stem.format(r=r) + ".woff2"))
                if var:
                    f = instancer.instantiateVariableFont(f, {"wght": var})
                f.flavor = None
                bio = io.BytesIO()
                f.save(bio)
                bio.seek(0)
                parts.append(bio)
            merged = Merger(MergeOptions()).merge(parts)
            merged.save(static / out)
        lic = FONTSOURCE / "@fontsource" / "newsreader" / "LICENSE"
        if lic.exists():
            shutil.copy(lic, static / "OFL.txt")
    except Exception as e:  # no site/node_modules (or no brotli): the CSS falls back to Georgia / system sans
        print(f"  fonts: could not build the site faces from {FONTSOURCE} ({e}); building without embedded fonts")
        return None

    sub = CACHE / "fonts" / ("site-subset-" + hashlib.sha1(chars.encode()).hexdigest()[:10])
    if not sub.exists():
        tmp = sub.with_suffix(".tmp")
        tmp.mkdir(exist_ok=True)
        uni = sorted({ord(c) for c in chars} | set(range(0x20, 0x7F)) | {0xA0, 0x2013, 0x2018, 0x2019, 0x201C,
                                                                           0x201D, 0x2026, 0x00B7, 0x2192, 0x2190, 0x00D7, 0x2713})
        for *_, fn, _pkg, _stem, _var in FACES:
            opts = subset.Options()
            opts.layout_features = ["*"]
            opts.name_IDs = ["*"]
            opts.notdef_outline = True
            opts.hinting = False
            f = TTFont(static / fn)
            s = subset.Subsetter(opts)
            s.populate(unicodes=uni)
            s.subset(f)
            f.save(tmp / fn)
        if (static / "OFL.txt").exists():
            shutil.copy(static / "OFL.txt", tmp / "OFL.txt")
        tmp.rename(sub)
    return sub


# ================================================================ images
def _derive(job):
    src, dst, edge, q, sub0 = job
    im = Image.open(src)
    im.draft("RGB", (edge, edge))
    if im.mode != "RGB":
        im = im.convert("RGB")
    im.thumbnail((edge, edge), Image.LANCZOS)
    im.save(dst, "JPEG", quality=q, optimize=True, progressive=False, subsampling=0 if sub0 else 2)
    return dst, im.size


def derive_figures(content: Content, prune=True) -> dict:
    """1600 px JPEG derivatives in the cache, keyed by master path + size + mtime. Returns fid -> (path, (w, h))."""
    cdir = CACHE / "img"
    cdir.mkdir(parents=True, exist_ok=True)
    jobs, out = [], {}
    for fid, f in content.figs.items():
        m = REPO / f["master"]["path"]
        st = m.stat()
        key = hashlib.sha1(f"{m}|{st.st_size}|{st.st_mtime_ns}|{FIG_EDGE}|{FIG_Q}".encode()).hexdigest()[:12]
        dst = cdir / f"{fid}.{key}.jpg"
        out[fid] = dst
        if not dst.exists():
            jobs.append((str(m), str(dst), FIG_EDGE, FIG_Q, f["form"] in ("plate", "map")))
    if jobs:
        print(f"  deriving {len(jobs)} figure images at {FIG_EDGE} px ...")
        with ProcessPoolExecutor(max_workers=min(8, os.cpu_count() or 4)) as ex:
            list(ex.map(_derive, jobs, chunksize=2))
    if prune:  # only a full build knows every figure; a one-world build leaves the other worlds' derivatives alone
        keep = {p.name for p in out.values()}
        for p in cdir.glob("*.jpg"):
            if re.sub(r"\.p\d+\.jpg$", ".jpg", p.name) not in keep:  # a panel crop lives as long as its figure
                p.unlink()
    sizes = {}
    for fid, p in out.items():
        with Image.open(p) as im:
            sizes[fid] = (p, im.size)
    return sizes


def panel_crop(content: Content, figsizes: dict, fid: str, n) -> tuple[Path, tuple]:
    """One panel of a photo grid (uniform grid, as the site's cellBoxes), cut from the 1600 px derivative; a figure
    that is not a photo grid is used whole. Cached next to the derivatives."""
    f = content.figs[fid]
    src, (iw, ih) = figsizes[fid]
    grid = f["form"] == "photo-grid" and (f.get("rows") or 1) * (f.get("cols") or 1) > 1
    if not grid:
        return src, (iw, ih)
    rows, cols = f["rows"], f["cols"]
    n = n if isinstance(n, int) and 1 <= n <= rows * cols else 1
    dst = src.with_name(src.stem + f".p{n}.jpg")  # (delete the cache folder after changing the crop)
    if not dst.exists():
        r, c = divmod(n - 1, cols)
        with Image.open(src) as im:
            g = max(2, round(iw * 0.004))  # inside the white gutters
            box = (round(c * iw / cols) + g, round(r * ih / rows) + g, round((c + 1) * iw / cols) - g, round((r + 1) * ih / rows) - g)
            p = im.crop(box)
            p.thumbnail((PANEL_EDGE, PANEL_EDGE), Image.LANCZOS)
            p.save(dst, "JPEG", quality=PANEL_Q, optimize=True)
    with Image.open(dst) as im:
        return dst, im.size


# ================================================================ covers (drawn in code)
class Fonts:
    def __init__(self, d: Path | None):
        self.d = d

    def get(self, fn, size):
        size = max(8, int(size))
        if self.d and (self.d / fn).exists():
            return ImageFont.truetype(str(self.d / fn), size)
        for alt in ("/System/Library/Fonts/Supplemental/Georgia.ttf", "/Library/Fonts/Georgia.ttf"):
            if os.path.exists(alt):
                return ImageFont.truetype(alt, size)
        return ImageFont.load_default(size)


def site_band(kind: str, colour: str, W: int, h: int, bg: str | None = None) -> Image.Image:
    """The site's pattern band (global.css .band masks: steps, tocapu, glyph, wampum), one tile = 10 units high,
    drawn in the accent on transparent (or on bg). Never a Greek-key meander."""
    ss = 4
    k = h * ss / 10
    clear = (0, 0, 0, 0) if bg is None else rgb(bg) + (255,)
    img = Image.new("RGBA", (W * ss, h * ss), clear)
    d = ImageDraw.Draw(img)
    col = rgb(colour) + (255,)
    tw = {"steps": 30, "tocapu": 20, "glyph": 16, "wampum": 14}.get(kind, 20)
    x = 0.0
    while x * k < W * ss:
        ox = x * k

        def B(x0, y0, x1, y1):
            return [ox + x0 * k, y0 * k, ox + x1 * k, y1 * k]
        if kind == "steps":
            d.polygon([(ox + px * k, py * k) for px, py in
                       [(0, 10), (0, 7), (3, 7), (3, 4), (6, 4), (6, 1), (15, 1), (15, 4), (18, 4), (18, 7), (21, 7), (21, 10)]], fill=col)
        elif kind == "glyph":
            d.rounded_rectangle(B(1, 1, 15, 9), radius=2.2 * k, fill=col)
            d.rectangle(B(4, 3.5, 11, 6.5), fill=clear)
            d.ellipse(B(9.5, 3.5, 12.5, 6.5), fill=clear)
        elif kind == "wampum":
            for bx in [(0.5, 0.5, 5.5, 4.1), (7.5, 5.9, 12.5, 9.5), (7.5, 0.5, 12.5, 4.1)]:
                d.rounded_rectangle(B(*bx), radius=1.6 * k, fill=col)
        else:  # tocapu
            d.rectangle(B(0, 0, 10, 10), fill=col)
            d.rectangle(B(3, 3, 7, 7), fill=clear)
            d.rectangle(B(10, 0, 20, 5), fill=col)
        x += tw
    return img.resize((W, h), Image.LANCZOS)


def sun_icon(size: int, colour: str) -> Image.Image:
    """The site's brand mark (components/Icon.astro "sun"): a ring and eight rays, line icon."""
    ss = 8
    S = size * ss
    im = Image.new("RGBA", (S, S), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    u, c, wd = S / 24, rgb(colour) + (255,), max(1, round(1.8 * S / 24))
    d.ellipse([(12 - 4.2) * u, (12 - 4.2) * u, (12 + 4.2) * u, (12 + 4.2) * u], outline=c, width=wd)
    for x0, y0, x1, y1 in [(12, 2.5, 12, 4.7), (12, 19.3, 12, 21.5), (2.5, 12, 4.7, 12), (19.3, 12, 21.5, 12),
                           (5.3, 5.3, 6.8, 6.8), (17.2, 17.2, 18.7, 18.7), (5.3, 18.7, 6.8, 17.2), (17.2, 6.8, 18.7, 5.3)]:
        d.line([x0 * u, y0 * u, x1 * u, y1 * u], fill=c, width=wd)
    return im.resize((size, size), Image.LANCZOS)


def cover_crop(im: Image.Image, w, h, cy=0.5):
    sw, sh = im.size
    s = max(w / sw, h / sh)
    im = im.resize((round(sw * s), round(sh * s)), Image.LANCZOS)
    x = (im.width - w) // 2
    y = int((im.height - h) * cy)
    return im.crop((x, y, x + w, y + h))


def fit_font(fonts, fn, text, max_w, start, track=0.0):
    size = start
    while size > 20:
        f = fonts.get(fn, size)
        if f.getlength(text) + track * size * (len(text) - 1) <= max_w:
            return f
        size -= 4
    return fonts.get(fn, size)


def wrap(draw, text, font, max_w):
    lines, cur = [], ""
    for word in text.split():
        t = (cur + " " + word).strip()
        if draw.textlength(t, font=font) <= max_w:
            cur = t
        else:
            lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def tracked(draw, xy, text, font, fill, track):
    x, y = xy
    for ch in text:
        draw.text((x, y), ch, font=font, fill=fill)
        x += draw.textlength(ch, font=font) + track
    return x


def tracked_len(draw, text, font, track):
    return sum(draw.textlength(ch, font=font) for ch in text) + track * (len(text) - 1)


def _cover_head(img, d, fonts, W, mx, y, right_text):
    """brand row (sun mark + Four Suns in Newsreader italic), a mono label on the right, a hairline under it"""
    s = int(W * 0.03)
    img.paste(sun := sun_icon(s, INK), (mx, y), sun)
    fb = fonts.get("Newsreader-Italic.ttf", W * 0.04)
    d.text((mx + s + int(W * 0.012), y + s / 2), "Four Suns", font=fb, fill=rgb(INK), anchor="lm")
    fm = fonts.get("IBMPlexMono-Medium.ttf", W * 0.0165)
    t = right_text.upper()
    tracked(d, (W - mx - tracked_len(d, t, fm, W * 0.002), y + s / 2 - fm.size * 0.62), t, fm, rgb(MUTED), W * 0.002)
    y2 = y + s + int(W * 0.03)
    d.line([mx, y2, W - mx, y2], fill=rgb(INK), width=max(2, W // 800))
    return y2


def _cover_foot(d, fonts, W, H, mx, y, left, right):
    d.line([mx, y, W - mx, y], fill=rgb(INK), width=max(2, W // 800))
    fm = fonts.get("IBMPlexMono-Medium.ttf", W * 0.0155)
    ty = y + int(W * 0.022)
    tracked(d, (mx, ty), left.upper(), fm, rgb(MUTED), W * 0.002)
    r = right.upper()
    tracked(d, (W - mx - tracked_len(d, r, fm, W * 0.002), ty), r, fm, rgb(MUTED), W * 0.002)


def draw_cover(W, H, content: Content, fonts: Fonts, world=None, hero_src=None) -> Image.Image:
    """A code-drawn cover in the site's design: paper and ink, hairline rules, Newsreader titles, Inter Tight and
    IBM Plex Mono labels, the civilisation's accent and pattern band."""
    img = Image.new("RGB", (W, H), rgb(PAPER))
    d = ImageDraw.Draw(img)
    mx = int(W * 0.075)
    site = content.site
    by = f"by {site.get('author') or 'thelau'}"
    if world is None:
        n = len(content.worlds)
        bh = int(H * 0.014)
        for i, w in enumerate(content.worlds):  # one band, a segment per civilisation in site order
            seg = site_band(w["pattern"], w["acc"], (i + 1) * W // n - i * W // n, bh)
            img.paste(seg, (i * W // n, 0), seg)
            img.paste(seg, (i * W // n, H - bh), seg)
        y = _cover_head(img, d, fonts, W, mx, int(H * 0.04), site["subtitle"])
        y += int(H * 0.045)
        fe = fonts.get("IBMPlexMono-Medium.ttf", W * 0.019)
        tracked(d, (mx, y), f"{site['subtitle']} · an alternate history".upper(), fe, rgb(MUTED), W * 0.003)
        y += int(fe.size * 2.2)
        names = [popular(w) or f"the {w['name']}" for w in content.worlds]
        q = "What if " + (", ".join(names[:-1]) + " or " + names[-1] if len(names) > 1 else names[0]) + " had never been conquered?"
        fq = fonts.get("Newsreader-Regular.ttf", W * 0.062)
        for k, line in enumerate(wrap(d, q, fq, W - 2 * mx)[:5]):
            tracked(d, (mx, y + k * fq.size * 1.08), line, fq, rgb(INK), -fq.size * 0.015)
        y += int(fq.size * 1.08 * len(wrap(d, q, fq, W - 2 * mx)[:5])) + int(H * 0.035)
        top, bot = y, int(H * 0.885)
        gap = int(H * 0.016)
        rh = (bot - top - gap * (n - 1)) // n
        tw = int(rh * 16 / 9)
        fu = fit_font(fonts, "Newsreader-Regular.ttf", max((w["universe"] for w in content.worlds), key=len), W - 2 * mx - tw - int(W * 0.06), int(W * 0.052))
        fs = fonts.get("IBMPlexMono-Medium.ttf", W * 0.0165)
        fc = fonts.get("InterTight-Regular.ttf", W * 0.021)
        for i, w in enumerate(content.worlds):
            yy = top + i * (rh + gap)
            if i:
                d.line([mx, yy - gap // 2, W - mx, yy - gap // 2], fill=rgb(RULE), width=2)
            d.rectangle([mx, yy, mx + int(W * 0.006), yy + rh], fill=rgb(w["acc"]))
            hero = Image.open(hero_src[w["id"]]).convert("RGB")
            ix = mx + int(W * 0.022)
            img.paste(cover_crop(hero, tw, rh, 0.45), (ix, yy))
            tx = ix + tw + int(W * 0.03)
            t = w["name"].upper() + (f" · known as {popular(w)}".upper() if popular(w) else "")
            mw = W - mx - tx
            ft = fs
            while tracked_len(d, t, ft, W * 0.0015) > mw and ft.size > 14:
                ft = fonts.get("IBMPlexMono-Medium.ttf", ft.size - 2)
            tracked(d, (tx, yy + int(rh * 0.08)), t, ft, rgb(w["acc_ink"]), W * 0.0015)
            d.text((tx, yy + int(rh * 0.2)), w["universe"], font=fu, fill=rgb(INK))
            cap = w.get("capital", "").split(",")[0]
            yr = w["turning_point"].get("year")
            line2 = (f"Turning point {yr} · capital {cap}" if yr else f"Capital {cap}")
            for k, ln in enumerate(wrap(d, line2, fc, mw)[:2]):
                d.text((tx, yy + int(rh * 0.2) + int(fu.size * 1.25) + k * fc.size * 1.3), ln, font=fc, fill=rgb(INK2))
        _cover_foot(d, fonts, W, H, mx, int(H * 0.915), site["eyebrow"], by)
        return img
    # one civilisation
    acc, acc_ink = world["acc"], world["acc_ink"]
    band = site_band(world["pattern"], acc, W, int(H * 0.016))
    img.paste(band, (0, 0), band)
    img.paste(band, (0, H - band.height), band)
    y = _cover_head(img, d, fonts, W, mx, int(H * 0.04), site["subtitle"])
    y += int(H * 0.05)
    fe = fonts.get("IBMPlexMono-Medium.ttf", W * 0.021)
    eb = world["name"].upper() + (f" · known as {popular(world)}".upper() if popular(world) else "")
    tracked(d, (mx, y), eb, fe, rgb(acc_ink), W * 0.003)
    y += int(fe.size * 1.6)
    tr = -0.025
    ft = fit_font(fonts, "Newsreader-Regular.ttf", world["universe"], W - 2 * mx - int(W * 0.02), int(W * 0.165), tr)
    tracked(d, (mx - ft.size * 0.04, y), world["universe"], ft, rgb(INK), ft.size * tr)
    y += int(ft.size * 1.12)
    fs = fonts.get("Newsreader-Italic.ttf", W * 0.04)
    d.text((mx, y), "An alternate history, seen in 2035", font=fs, fill=rgb(INK2))
    y += int(fs.size * 1.9)
    hw = W - 2 * mx
    hh = int(hw * 3 / 4)
    hero = Image.open(hero_src).convert("RGB")
    img.paste(cover_crop(hero, hw, hh), (mx, y))
    y += hh + int(H * 0.035)
    d.line([mx, y, W - mx, y], fill=rgb(INK), width=max(2, W // 800))
    y += int(H * 0.025)
    tp = world["turning_point"]
    fl = fonts.get("IBMPlexMono-Medium.ttf", W * 0.0165)
    tracked(d, (mx, y), "TURNING POINT", fl, rgb(MUTED), W * 0.002)
    y += int(fl.size * 1.9)
    x = mx
    if tp.get("year"):
        fy = fonts.get("IBMPlexMono-Medium.ttf", W * 0.085)
        yt = str(tp["year"])
        tracked(d, (mx - fy.size * 0.03, y - fy.size * 0.12), yt, fy, rgb(acc_ink), -fy.size * 0.05)
        x = mx + tracked_len(d, yt, fy, -fy.size * 0.05) + W * 0.04
    ftp = fonts.get("Newsreader-Regular.ttf", W * 0.033)
    for k, line in enumerate(wrap(d, tp["text"], ftp, W - x - mx)[:4]):
        d.text((x, y + k * ftp.size * 1.3), line, font=ftp, fill=rgb(INK))
    _cover_foot(d, fonts, W, H, mx, int(H * 0.915), site["eyebrow"], by)
    return img


# ================================================================ book model
class Doc:
    """One reading unit: one XHTML file in the EPUB, one page-run in the print edition."""

    def __init__(self, name, title, body, kind, etype=None, world=None, head=None, cls=""):
        self.name, self.title, self.body, self.kind = name, title, body, kind
        self.etype, self.world, self.cls = etype, world, cls
        self.head = head or ("", "")  # running heads (verso, recto) for print


def fmt_date(iso: str) -> str:
    try:
        y, m, d = map(int, iso.split("-"))
        return f"{d} {['January', 'February', 'March', 'April', 'May', 'June', 'July', 'August', 'September', 'October', 'November', 'December'][m - 1]} {y}"
    except Exception:
        return iso


def known_line(w) -> str:
    """"Inca, known as the Inca Empire" (the site's civilisation menu and home rows)"""
    return w["name"] + (f", known as {popular(w)}" if popular(w) else "")


def reality(w) -> str:
    """site/src/lib/present.ts realityOf"""
    y = w["turning_point"].get("year")
    return (f"Real: the land and the past{f' up to {y}' if y else ' before the turning point'}. "
            "Invented: everything after the turning point, including every 2035 number.")


class Book:
    def __init__(self, content: Content, bid: str, worlds: list, figsizes: dict):
        self.c, self.id, self.worlds, self.fs = content, bid, worlds, figsizes
        self.whole = len(worlds) > 1
        self.docs: list[Doc] = []
        self.toc = []  # [(title, target, [children])]
        self.used_figs: list[str] = []
        self.fig_where = {}  # fid -> (world, chapter title, section title)
        self.extra_imgs = {}  # name in images/ -> source path (bands, panel crops)
        self.edition = date.today().isoformat()
        site = content.site
        if self.whole:
            self.title, self.subtitle = site["title"], site["eyebrow"]
        else:
            w = worlds[0]
            self.title, self.subtitle = f"{site['title']}: {w['universe']}", f"Civilisation design: {known_line(w)}, seen in 2035"
        self.ident = "urn:uuid:" + str(uuid.uuid5(uuid.NAMESPACE_URL, f"https://four-suns/ebook/{bid}"))

    # ---------------------------------------------------------------- pieces
    def band(self, w) -> str:
        name = f"band-{w['id']}.png"
        if name not in self.extra_imgs:
            p = CACHE / "img" / f"band-{w['id']}-{w['pattern']}-{w['acc'][1:]}.png"
            if not p.exists():
                site_band(w["pattern"], w["acc"], 1200, 30).save(p, optimize=True)
            self.extra_imgs[name] = p
        return f'<p class="bandp"><img class="band" src="images/{name}" alt="" width="1200" height="30"/></p>'

    def figure(self, w, fid, where):
        f = self.c.figs[fid]
        self.used_figs.append(fid)
        self.fig_where[fid] = where
        _, (iw, ih) = self.fs[fid]
        idx = ""
        cells = f.get("cells") or []
        if cells:
            cols = min(f.get("cols") or 3, 3)
            txt = any(c.get("text") for c in cells)   # reader captions from content/panels/<wid>.json
            idx = (f'<ol class="idx c{cols}{" tx" if txt else ""}">' + "".join(
                f'<li><span class="n">{c["n"]}</span><span class="lb">{esc(c["label"])}</span>'
                + (f' <span class="tx">{esc(c["text"])}</span>' if c.get("text") else "") + "</li>"
                for c in cells) + "</ol>")
        made = f.get("credits", {}).get("made_with", "")
        fm = '<span class="fm"> · Drawn in code</span>' if made == "drawn in code" else ""
        cap = f.get("caption") or ""
        pn = w["plate_no"].get(fid)
        return (f'<figure class="fig f-{f["form"]}" id="{fid}"><div class="im"><img src="images/{fid}.jpg" alt="{esc(f["alt"])}" '
                f'width="{iw}" height="{ih}"/></div><figcaption><p class="fk"><span class="pl">Plate {pn}</span>{fm}</p>'
                f'<p class="ft">{esc(f["title"])}</p>'
                + (f'<p class="fcap">{esc(cap)}</p>' if cap and cap != f["title"] else "") + idx
                + "</figcaption></figure>")

    def lf_ref(self, w, lid):
        x = w["lf"][lid]
        tid = f"{w['id']}-lf-{lid}"
        return (f'<aside class="lfref"><p class="eb">Read in depth</p><p class="lft"><a href="@@{tid}">{esc(x["title"])}</a>'
                f'@@PN:{tid}@@</p>' + (f'<p class="lfl">{esc(x["lead"])}</p>' if x.get("lead") else "") + "</aside>")

    def grades_block(self, w):
        """site/src/components/GradesBlock.astro: examples of real and invented, what is still to make, the images
        queued for regeneration (named only here, never on the reading pages)"""
        site = self.c.site
        o = ['<div class="canon">', f'<h3 id="{w["id"]}-canon">Examples</h3>',
             '<p class="muted">Every statement here is attested (real), adapted (real, changed by the turning point) or invented.</p>',
             '<div class="notes">']
        for k, v in w["canon_notes"].items():
            o.append(f'<div class="cnote"><p class="eb">{esc(k[:1].upper() + k[1:].replace("_", " "))}</p><p class="nt">{esc(v)}</p></div>')
        o.append(f'</div><p class="still">{esc(site["canon_general"]["note"])}</p>')
        if w.get("missing"):
            o.append('<h3>Still to make</h3><ul class="verdicts">' + "".join(
                f'<li><b>{esc(m["item"])}.</b> {esc(m.get("why") or "")}</li>' for m in w["missing"]) + "</ul>")
        order = sorted((fid for fid in w["plate_no"] if fid in self.c.figs), key=lambda f: w["plate_no"][f])
        queued = [fid for fid in order if queue_note(self.c.figs[fid])]
        if queued:
            npan = sum(len([c for c in self.c.figs[f]["cells"] if c.get("pending_rerender")]) if self.c.figs[f].get("cells") else 1
                       for f in queued)
            o.append(f'<h3>Images queued for regeneration</h3><p class="muted">{len(queued)} images ({npan} panels) are being '
                     'remade after review. Until then this book shows the current pictures, and their captions describe what is shown.</p>'
                     '<ul class="qlist">')
            for fid in queued:
                f = self.c.figs[fid]
                t = f'<a href="@@{fid}">{esc(f["title"])}</a>' if fid in self.in_book else esc(f["title"])
                o.append(f'<li><span class="pl">Plate {w["plate_no"][fid]}</span> {t}<span class="qn">{esc(queue_note(f))}</span></li>')
            o.append("</ul>")
        return "".join(o) + "</div>"

    def group(self, w, g, figs, chapter_title, stitle, first=False):
        return (f'<div class="grp{" grp-first" if first else ""}">' + (f"<h3>{esc(g['name'])}</h3>" if g.get("name") else "")
                + (f'<p class="glead">{esc(g["lead"])}</p>' if g.get("lead") else "")
                + "".join(self.figure(w, f, (w, chapter_title, stitle)) for f in figs) + "</div>")

    def section(self, w, sid, chapter_title, solo):
        """One topic, in the order of the site's topic page ([wid]/[sid].astro): lead, first plate group, dress
        code, real and invented, key facts, the other groups, then a pointer to its long text."""
        s = w["secs"][sid]
        wid = w["id"]
        groups = [(g, [f for f in g.get("figures") or [] if f in self.c.figs]) for g in s.get("groups") or []]
        groups = [(g, fs) for g, fs in groups if fs]
        specs = [r for r in s.get("specs") or [] if isinstance(r, list) and len(r) == 2]
        dress = sid == "dress" and w.get("people_note")
        if not (groups or s.get("body") or s.get("longform") or specs or dress or sid == "grades"):
            return None
        o = [f'<section class="sec" id="sec-{wid}-{sid}">']
        if not solo:
            o.append(f'<header class="shead"><p class="eb">{esc(chapter_title)}</p><h2>{esc(s["title"])}</h2></header>')
        if s.get("body"):
            o.append(f'<div class="slead">{md(s["body"])}</div>')
        if groups:
            o.append(self.group(w, groups[0][0], groups[0][1], chapter_title, s["title"], first=True))
        if dress:
            n = w["people_note"]
            o.append(f'<aside class="block dress"><p class="eb">The 2035 dress code</p><p>{esc(n[:1].upper() + n[1:])}</p></aside>')
        if sid == "grades":
            o.append(self.grades_block(w))
        if specs:
            o.append('<div class="specs"><p class="eb">Key facts</p><table class="kf"><tbody>' + "".join(
                f'<tr><th scope="row">{esc(k)}</th><td>{esc(v)}</td></tr>' for k, v in specs) + "</tbody></table></div>")
        for g, fs in groups[1:]:
            o.append(self.group(w, g, fs, chapter_title, s["title"]))
        for lid in s.get("longform") or []:
            if lid in w["lf"]:
                o.append(self.lf_ref(w, lid))
        return "".join(o) + "</section>"

    # ---------------------------------------------------------------- docs
    def add(self, *a, **k):
        d = Doc(*a, **k)
        self.docs.append(d)
        return d

    def build(self):
        c, site = self.c, self.c.site
        by = esc(site["credits"][0]["text"])
        if self.whole:
            names = [popular(w) or f"the {w['name']}" for w in self.worlds]
            q = "What if " + ", ".join(names[:-1]) + " or " + names[-1] + " had never been conquered?"
            rows = "".join(f'<li style="border-left-color:{w["acc"]}"><b>{esc(w["universe"])}</b> '
                           f'<span>{esc(known_line(w))} · capital {esc(w["capital"].split(",")[0])}</span></li>' for w in self.worlds)
            tp = (f'<section epub:type="titlepage" class="titlepage"><p class="eb">{esc(site["subtitle"])} · an alternate history</p>'
                  f'<h1 class="brand">{esc(site["title"])}</h1><p class="sub">{esc(site["eyebrow"])}</p><p class="q">{esc(q)}</p>'
                  f'<ul class="tworlds">{rows}</ul><p class="by">{by}</p></section>')
        else:
            w = self.worlds[0]
            yr = w["turning_point"].get("year")
            line = (f"An alternate history: {popular(w) or 'the ' + w['name']} never conquered"
                    + (f", after one change in {yr}" if yr else "") + ", seen in 2035.")
            tp = (f'<section epub:type="titlepage" class="titlepage">{self.band(w)}<p class="eb">{esc(site["title"])} · {esc(site["subtitle"])}</p>'
                  f'<h1>{esc(w["universe"])}</h1><p class="sub">{esc(known_line(w))}</p><p class="q">{esc(line)}</p>'
                  f'<p class="by">{by}</p></section>')
        self.add("title.xhtml", "Title page", tp, "front", cls="front")
        # introduction
        cg = site["canon_general"]
        parts = ""
        if self.whole:
            parts = ('<h2>In this book</h2><p>One part for each civilisation, in this order. Each part stands alone and can be read on its own.</p><ol class="parts">'
                     + "".join(f'<li style="border-left-color:{w["acc"]}"><a href="@@{w["id"]}">{esc(w["universe"])}</a>@@PN:{w["id"]}@@'
                               f' <span class="sm">{esc(known_line(w))}</span></li>' for w in self.worlds) + "</ol>")
        intro = (f'<section epub:type="introduction" id="introduction"><h1>Introduction</h1><p class="big">{esc(site["intro"])}</p>'
                 f'{parts}<h2>Three kinds of statement</h2><p>{esc(cg["intro"])}</p><dl class="kinds">'
                 + "".join(f"<dt>{esc(k['name'])}</dt><dd>{esc(k['text'])}</dd>" for k in cg["kinds"])
                 + f'</dl><p class="note">{esc(cg["note"])}</p></section>')
        self.add("introduction.xhtml", "Introduction", intro, "front-matter", etype="introduction", head=(site["title"], "Introduction"))
        self.toc.append(("Introduction", "introduction", []))
        self.add("how-to-read.xhtml", "How to read this book",
                 '<section epub:type="preamble" id="how-to-read"><h1>How to read this book</h1><ol class="how">'
                 + "".join(f"<li>{esc(x)}</li>" for x in self.how_to_read()) + "</ol></section>", "front-matter",
                 head=(site["title"], "How to read this book"))
        self.toc.append(("How to read this book", "how-to-read", []))
        for w in self.worlds:
            self.build_world(w)
        self.build_glossary()
        self.build_figure_list()
        self.build_credits()

    def how_to_read(self):
        """The book's own reading notes, per edition (content/site.json how_to_read_book describes the earlier book)."""
        site = self.c.site
        if self.whole:
            first = ("This book follows the website, one civilisation at a time. Each of its four parts is about one "
                     "civilisation alone and can be read on its own; the parts never refer to one another.")
        else:
            w = self.worlds[0]
            first = f"This book follows the website and is about one civilisation alone: {w['universe']}, the world of the {w['name']}."
        notes = [
            first + (" Each part" if self.whole else " The book") + " opens with the turning point, the idea at the heart of the civilisation and its key facts. "
            "Its topics follow chapter by chapter, from history and land to people, the state, the economy, the built world, "
            "culture and stories. Then come documents written inside the world, its essentials, and its long texts to read in depth.",
            "Pictures come first. Most plates are grids of nine (or six) panels, numbered left to right and top to bottom, "
            "and every panel has its own caption under the plate. Plates carry the same numbers as on the website.",
        ]
        src = site.get("how_to_read_book") or site.get("how_to_read") or []
        notes += [x for x in src if x.startswith("No image contains writing")]
        notes.append("Each topic says what is real and what is invented; the long texts mark each statement with a small "
                     "badge: A for attested, AD for adapted, I for invented.")
        notes.append("The glossary, a list of every plate and the credits close the book.")
        return notes

    def build_world(self, w):
        c, site = self.c, self.c.site
        wid = w["id"]
        uni = w["universe"]
        node = (uni, wid, [])
        self.toc.append(node)
        tp = w["turning_point"]
        extras = [w["infobox_figures"].get(k) for k in ("factboard", "map")]
        in_secs = {f for s in w["secs"].values() for g in s.get("groups") or [] for f in g.get("figures") or []}
        extras = [f for f in extras if f and f not in in_secs and f in c.figs]
        self.in_book = {f for f in in_secs if f in c.figs} | set(extras)
        yr = f'<span class="yr">{tp["year"]}</span>' if tp.get("year") else ""
        qa = f'<dt>The idea</dt><dd class="idea">{esc(w["core"])}</dd>'
        if w.get("known_as"):
            qa += f'<dt>Also known as</dt><dd>{esc(w["known_as"]["note"])}</dd>'
        real = "".join(f'<li>{_badge(code)} <b>{name}:</b> {esc(w["canon_notes"][key])}</li>'
                       for code, name, key in (("A", "Attested", "attested"), ("I", "Invented", "invented")) if w["canon_notes"].get(key))
        ib = [r for r in w["infobox"] if r[0] not in ("Universe", "Divergence")]
        opener = (f'<section epub:type="part" class="part" id="{wid}"><div class="ptitle">{self.band(w)}'
                  f'<p class="eb wk">{esc(known_line(w))}</p><h1>{esc(uni)}</h1>'
                  f'<div class="wlead"><p>{md_inline(w["lead"])}</p></div>'
                  f'<div class="turn">{yr}<p><span class="eb">Turning point</span> {esc(tp["text"])}</p></div>'
                  f'<dl class="qa">{qa}</dl>'
                  + (f'<aside class="realnote"><p class="eb">What is real, what is invented</p><ul>{real}</ul><p>{esc(reality(w))}</p></aside>' if real else "")
                  + f'</div><div class="glance" id="{wid}-glance"><h2>Key facts</h2><table class="kf"><tbody>'
                  + "".join(f'<tr><th scope="row">{esc(k)}</th><td>{esc(v)}</td></tr>' for k, v in ib) + "</tbody></table>")
        ov = self.section(w, "overview", "Overview", solo=True) if "overview" in w["secs"] else ""
        ex = "".join(self.figure(w, fid, (w, "Key facts", "Key facts")) for fid in extras)
        opener += "</div>" + (ov or "") + ex + "</section>"
        self.add(f"{wid}-00.xhtml", uni, opener, "part", world=w, head=(site["title"], uni), cls="part")
        node[2].append(("Key facts", f"{wid}-glance", []))
        chs = [ch for ch in c.chapters if any(s in w["secs"] for s in ch["sections"])]  # worldChapters
        for ci, ch in enumerate(chs):
            if ch["id"] == "overview":
                continue
            sids = [s for s in ch["sections"] if s in w["secs"]]
            solo = len(sids) == 1 and w["secs"][sids[0]]["title"] == ch["title"]
            parts, subs = [], []
            for sid in sids:
                h = self.section(w, sid, ch["title"], solo)
                if h:
                    parts.append(h)
                    if not solo:
                        subs.append((w["secs"][sid]["title"], f"sec-{wid}-{sid}", []))
            if not parts:
                continue
            cid = f"{wid}-ch-{ch['id']}"
            head = (f'<header class="chead"><p class="eb">{esc(uni)} · Chapter {ci + 1:02d}</p><h1>{esc(ch["title"])}</h1>'
                    + (f'<p class="clead">{esc(ch["lead"])}</p>' if ch.get("lead") else "") + "</header>")
            self.add(f"{wid}-{ch['id']}.xhtml", ch["title"], f'<section epub:type="chapter" class="chapter" id="{cid}">{head}{"".join(parts)}</section>',
                     "chapter", world=w, head=(uni, ch["title"]))
            node[2].append((ch["title"], cid, subs))
        if w.get("docs"):
            self.build_documents(w, node)
        if w.get("card"):
            self.build_essentials(w, node)
        for n, lid in enumerate(w["longform"]):
            x = w["lf"][lid]
            tid = f"{wid}-lf-{lid}"
            letter = chr(ord("A") + n)
            body = (f'<section epub:type="appendix" class="appendix" id="{tid}"><header class="chead"><p class="eb">{esc(uni)} · Read in depth · {letter}</p>'
                    f'<h1>{esc(x["title"])}</h1>' + (f'<p class="clead">{esc(x["lead"])}</p>' if x.get("lead") else "")
                    + f'</header><div class="lf">{tag_badges(md(x["body"], shift_h1=True, ids=f"{wid}-lf-{lid}"))}</div></section>')
            self.add(f"{wid}-appendix-{lid}.xhtml", x["title"], body, "appendix", world=w,
                     head=(uni, f"Read in depth · {x['title']}"), cls="appendix")
            node[2].append((f"Read in depth · {x['title']}", tid, []))

    def build_documents(self, w, node):
        """Documents from inside the world ([wid]/documents): texts its people wrote for each other in 2035."""
        wid, uni = w["id"], w["universe"]
        o = [f'<section class="docs" id="{wid}-documents"><header class="chead"><p class="eb">{esc(uni)}</p><h1>Documents</h1>'
             f'<p class="clead">Texts written in {esc(uni)} in 2035 by its people for each other, so they explain nothing to '
             'outsiders. The documents are invented; every fact in them follows the canon.</p></header>']
        for d in w["docs"]:
            body = re.sub(r"^#\s+.*\n+", "", d["body"])
            h = md(body)
            h = re.sub(r"<(/?)h[1-2]>", r"<\1h3>", h)
            meta = esc(d.get("kind") or "") + (f" · {esc(d['voice'])}" if d.get("voice") else "")
            where = esc(str(d.get("place") or "")) + (f" · {esc(str(d['date']))}" if d.get("date") else "")
            o.append(f'<article class="wdoc" id="{wid}-doc-{slug(d["id"])}"><header class="dmeta"><p class="eb">{meta}</p>'
                     f'<p class="eb">{where}</p></header><h2>{esc(d["title"])}</h2><div class="dbody">{h}</div></article>')
        o.append("</section>")
        self.add(f"{wid}-documents.xhtml", "Documents", "".join(o), "chapter", world=w, head=(uni, "Documents"), cls="documents")
        node[2].append(("Documents", f"{wid}-documents", [(d["title"], f"{wid}-doc-{slug(d['id'])}", []) for d in w["docs"]]))

    def card_img(self, fid, panel, alt=""):
        if not fid or fid not in self.c.figs:
            return ""
        p, (iw, ih) = panel_crop(self.c, self.fs, fid, panel)
        m = re.search(r"\.p(\d+)\.jpg$", p.name)
        name = f"{fid}-p{m.group(1)}.jpg" if m else f"{fid}.jpg"
        self.extra_imgs[name] = p
        return f'<p class="ci"><img src="images/{name}" alt="{esc(alt)}" width="{iw}" height="{ih}"/></p>'

    def build_essentials(self, w, node):
        """The canon card ([wid]/canon.astro, "Essentials")."""
        wid, uni, C = w["id"], w["universe"], w["card"]
        o = [f'<section class="card" id="{wid}-essentials"><header class="chead"><p class="eb">{esc(uni)}</p><h1>Essentials</h1>'
             f'<p class="clead">What makes {esc(uni)} recognisable, in one place, for anyone making new pictures, stories or games '
             'set in it. Change what you like around it; keep these.</p></header>']
        o.append('<h2>What never changes</h2><ol class="cc-const">' + "".join(
            f'<li><span class="n">{i + 1:02d}</span><b>{esc(x["name"])}</b> <span class="ct">{esc(x["text"])}</span></li>'
            for i, x in enumerate(C.get("constants") or [])) + "</ol>")
        iw_ = C.get("in_words") or {}
        if iw_:
            o.append('<h2>In words</h2><p class="muted">Use one of these whenever you describe a scene in this world: the wide one '
                     'for cities and landscapes, the close one for people.</p>')
            for k, v in (("Wide view", iw_.get("wide")), ("People, close or medium", iw_.get("close"))):
                if v:
                    o.append(f'<div class="cc-copy"><p class="eb">{k}</p><blockquote><p>{esc(v)}</p></blockquote></div>')
        if C.get("scales"):
            o.append('<h2>At four scales</h2><div class="cc-items">' + "".join(
                f'<div class="cc-item">{self.card_img(x.get("figure"), x.get("panel"))}<p class="cn">{esc(x["name"])}</p><p>{esc(x["text"])}</p></div>'
                for x in C["scales"]) + "</div>")
        if C.get("looks"):
            o.append('<h2>Looks</h2><div class="cc-items looks">' + "".join(
                f'<div class="cc-item look">{self.card_img(x.get("figure"), x.get("panel"))}<p class="cn">{esc(x["name"])}</p>'
                f'<p class="eb">{esc(x.get("who") or "")}</p><p>{esc(x["text"])}</p></div>' for x in C["looks"]) + "</div>")
        if C.get("mix"):
            o.append(f'<h2>Local, hybrid and borrowed</h2><p>{esc(C["mix"])}</p>')
        if C.get("never"):
            o.append('<h2>Never</h2><ul class="cc-never">' + "".join(f'<li><span class="mk">×</span>{esc(x)}</li>' for x in C["never"]) + "</ul>")
        if C.get("respect"):
            o.append('<h2>Handled with care</h2><ul class="cc-never care">' + "".join(f'<li><span class="mk">!</span>{esc(x)}</li>' for x in C["respect"]) + "</ul>")
        o.append("</section>")
        self.add(f"{wid}-essentials.xhtml", "Essentials", "".join(o), "chapter", world=w, head=(uni, "Essentials"), cls="essentials")
        node[2].append(("Essentials", f"{wid}-essentials", []))

    def build_glossary(self):
        site = self.c.site
        wids = [w["id"] for w in self.worlds]
        terms = [t for t in self.c.glossary if t["world"] in wids or t["world"] is None]
        byid = {t["id"]: t for t in self.c.glossary}
        o = ['<section epub:type="glossary" id="glossary"><h1>Glossary</h1>']
        groups = [(w["id"], f"{w['universe']}") for w in self.worlds]
        groups = ([(None, "General")] + groups) if self.whole else (groups + [(None, "General")])
        for gid, gname in groups:
            ts = sorted([t for t in terms if t["world"] == gid], key=lambda t: t["term"].lower())
            if not ts:
                continue
            o.append(f'<h2 id="glossary-{gid or "general"}">{esc(gname)}</h2><dl class="gloss">')
            for t in ts:
                see = [byid[s] for s in t.get("see_also") or [] if s in byid and (byid[s]["world"] in wids or byid[s]["world"] is None)]
                sa = (' <span class="see">See also: ' + ", ".join(f'<a href="@@{s["id"]}">{esc(s["term"])}</a>' for s in see) + ".</span>") if see else ""
                o.append(f'<dt epub:type="glossterm" id="{t["id"]}">{esc(t["term"])}</dt><dd epub:type="glossdef">{esc(t["definition"])}{sa}</dd>')
            o.append("</dl>")
        o.append("</section>")
        self.add("glossary.xhtml", "Glossary", "".join(o), "back", etype="glossary", head=(site["title"], "Glossary"), cls="glossary")
        self.toc.append(("Glossary", "glossary", []))

    def build_figure_list(self):
        site = self.c.site
        o = ['<section epub:type="loi" id="figures"><h1>List of plates</h1>']
        used = set(self.used_figs)
        for w in self.worlds:
            fids = sorted((f for f in used if self.c.figs[f]["world"] == w["id"]), key=lambda f: w["plate_no"].get(f, 0))
            if self.whole:
                o.append(f'<h2>{esc(w["universe"])}</h2>')
            o.append('<ul class="loi">')
            for fid in fids:
                f = self.c.figs[fid]
                _, ch, sec = self.fig_where[fid]
                where = sec if sec == ch else f"{ch}: {sec}"
                cap = f.get("caption") or ""
                o.append(f'<li><span class="pl">Plate {w["plate_no"].get(fid)}</span> <a href="@@{fid}">{esc(f["title"])}</a>@@PN:{fid}@@'
                         f'<span class="sm">{esc(cap) + " · " if cap and cap != f["title"] else ""}{esc(where)}</span></li>')
            o.append("</ul>")
        o.append("</section>")
        self.add("figures.xhtml", "List of plates", "".join(o), "back", head=(site["title"], "List of plates"), cls="figlist")
        self.toc.append(("List of plates", "figures", []))

    def build_credits(self):
        site = self.c.site
        n = len(set(self.used_figs))
        o = ['<section epub:type="colophon" id="credits"><h1>Credits</h1><dl class="credits">']
        for x in site["credits"]:
            text = TYPE_CREDIT if x["name"].lower() == "type" else x["text"]  # the site's line still names the earlier book type
            o.append(f"<dt>{esc(x['name'])}</dt><dd>{esc(text)}</dd>")
        if not any(x["name"].lower() == "type" for x in site["credits"]):
            o.append(f"<dt>Type</dt><dd>{esc(TYPE_CREDIT)}</dd>")
        o.append("</dl><h2>This edition</h2>")
        o.append(f'<p>{n} plates. The pictures in this book are copies of the 4K originals at {FIG_EDGE} pixels on the long edge.</p>')
        o.append(f'<p>Edition of {fmt_date(self.edition)}.</p>')
        L = site.get("licence")
        if L:
            subj = self.worlds[0]["universe"] if not self.whole else site["title"]
            o.append(f'<p class="cite"><b>Cite as</b> {esc(L["credit"])}, made with AI. "{esc(subj)}". Ebook, edition of {fmt_date(self.edition)}. '
                     f'{esc(L["content"]["name"])}.</p>')
        hm = site.get("how_made")
        if hm:
            o.append('<h2>How it is made</h2><p>' + esc(hm["intro"]) + '</p><dl class="credits">'
                     + "".join(f"<dt>{esc(r['name'])}</dt><dd>{esc(r['text'])}</dd>" for r in hm["roles"]) + "</dl>")
        if L:
            o.append('<h2>Licence and permissions</h2><p>© 2026 ' + esc(L["holder"]) + '. ' + esc(L["summary"]) + '</p>'
                     + f'<p>{esc(L["name_policy"])}</p><p>{esc(L["cultural"])}</p><p>{esc(L["ai"])}</p>'
                     + (f'<p>Contact: {esc(L["contact"])}</p>' if L.get("contact") else ""))
        o.append("</section>")
        self.add("credits.xhtml", "Credits", "".join(o), "back", etype="colophon", head=(site["title"], "Credits"), cls="credits")
        self.toc.append(("Credits", "credits", []))


# ================================================================ CSS
# The site's design (Direction B, "The Index"): paper and ink, hairline rules, Newsreader for reading and titles,
# Inter Tight for labels, tables and captions, IBM Plex Mono for eyebrows, numbers and plate marks; the
# civilisation's accent only on marks (eyebrows, plate numbers, panel numbers, the turning-point year, bars).
# Colours are written as literal values (EPUB readers do not all know custom properties): @TOKEN@ is replaced
# from LIGHT (and from DARK for the dark-mode copy of the EPUB stylesheet).
def tokens(css: str, t: dict) -> str:
    for k in sorted(t, key=len, reverse=True):
        css = css.replace(f"@{k.upper()}@", t[k])
    return css.replace("@SERIF@", SERIF).replace("@SANS@", SANS).replace("@MONO@", MONO)


def world_css(worlds, dark=False):
    o = []
    for w in worlds:
        a, ai = w["acc"], (w["acc_ink_dark"] if dark else w["acc_ink"])
        p = f".w-{w['id']}"
        o.append(f"{p} .eb.wk,{p} .chead .eb,{p} .shead .eb,{p} .block .eb,{p} .lfref .eb,{p} .turn .yr,{p} .pl,{p} ol.idx .n,"
                 f"{p} .cc-const .n,{p} .wdoc .dmeta .eb,{p} .tag-b.t-ad,{p} .lf li::marker{{color:{ai}}}"
                 f"{p} .wdoc .dmeta{{border-bottom-color:{a}}}{p} .qa dd.idea,{p} .lf blockquote,{p} .wdoc blockquote{{border-left-color:{a}}}")
    return "\n".join(o)


BASE_CSS = """
html{font-size:100%}
body{font-family:@SERIF@;font-weight:400;line-height:1.55;margin:0;color:@INK@;background-color:@PAPER@;
  font-kerning:normal;font-variant-numeric:oldstyle-nums proportional-nums;orphans:2;widows:2}
h1,h2,h3,h4{font-family:@SERIF@;font-weight:500;line-height:1.12;margin:0;color:@INK@;page-break-after:avoid;break-after:avoid;font-variant-numeric:lining-nums}
h1{font-size:2.3em;font-weight:400;letter-spacing:-.02em;line-height:1.02;margin:0 0 .5em}
h2{font-size:1.6em;font-weight:400;letter-spacing:-.01em;margin:1.7em 0 .55em}
h3{font-size:1.25em;margin:1.5em 0 .45em}
h4{font-size:1.06em;margin:1.2em 0 .35em}
p{margin:0 0 .7em}
a{color:inherit;text-decoration:underline;text-decoration-thickness:1px}
b,strong{font-weight:600}
abbr{text-decoration:none;border:0}
.eb{font-family:@MONO@;font-weight:500;font-size:.68em;line-height:1.45;letter-spacing:.08em;text-transform:uppercase;color:@MUTED@;font-style:normal;font-variant-numeric:lining-nums}
p.eb{margin:0 0 .45em}
.sm,.muted{color:@MUTED@}
.sm{font-family:@SANS@;font-size:.84em}
.note{color:@INK2@;font-style:italic}
code{font-family:@MONO@;font-size:.82em}
p.bandp{margin:0 0 1.4em;line-height:0}
img.band{display:block;width:100%;height:auto}
/* title page */
.titlepage{padding-top:1.5em}
.titlepage .eb{margin-bottom:1.2em}
.titlepage h1{font-size:3.1em;line-height:.95;letter-spacing:-.025em;margin:0 0 .25em}
.titlepage h1.brand{font-style:italic;font-weight:400}
.titlepage .sub{font-family:@SANS@;font-size:1em;color:@INK2@;margin:0 0 1.6em}
.titlepage .q{font-size:1.45em;line-height:1.25;margin:0 0 1.4em;letter-spacing:-.01em}
.tworlds{list-style:none;padding:0;margin:1.6em 0 0;border-top:1px solid @INK@}
.tworlds li{border-left:4px solid @MUTED@;border-bottom:1px solid @RULE@;padding:.55em 0 .55em .8em;margin:0}
.tworlds b{display:block;font-weight:500;font-size:1.15em}
.tworlds span{font-family:@SANS@;font-size:.84em;color:@MUTED@}
.titlepage .by{font-family:@SANS@;font-size:.88em;color:@INK2@;margin-top:2.4em;padding-top:.7em;border-top:1px solid @RULE@}
/* introduction, how to read */
.big{font-size:1.2em;line-height:1.45}
.kinds dt{font-family:@SANS@;font-weight:600;font-size:.92em;margin-top:.8em}
.kinds dd{margin:.1em 0 0}
ol.parts{list-style:none;padding:0;margin:.6em 0 1.2em;border-top:1px solid @INK@}
ol.parts li{border-left:4px solid @MUTED@;border-bottom:1px solid @RULE@;padding:.5em 0 .5em .8em}
ol.parts a{font-weight:500;font-size:1.1em;text-decoration:none}
ol.parts .sm{display:block}
ol.how{padding-left:1.4em}
ol.how li{margin-bottom:.7em}
/* part opener: the civilisation's home */
.ptitle h1{font-size:3.2em;line-height:.95;letter-spacing:-.025em;margin:.1em 0 .45em}
.wlead{font-size:1.18em;line-height:1.5;color:@INK2@}
.turn{border-top:1px solid @INK@;border-bottom:1px solid @RULE@;padding:.8em 0 .6em;margin:1.2em 0 1.3em}
.turn .yr{display:block;font-family:@MONO@;font-weight:500;font-size:2.7em;line-height:.95;letter-spacing:-.05em;margin:0 0 .15em;font-variant-numeric:lining-nums}
.turn p{font-size:1.14em;line-height:1.4;margin:0}
.turn .eb{display:block;margin-bottom:.3em}
dl.qa{margin:0 0 1.2em}
dl.qa dt{font-family:@MONO@;font-weight:500;font-size:.68em;letter-spacing:.08em;text-transform:uppercase;color:@MUTED@;margin:1em 0 .3em}
dl.qa dd{margin:0}
dl.qa dd.idea{font-style:italic;font-size:1.12em;line-height:1.4;padding-left:.8em;border-left:3px solid @INK@}
.realnote{font-family:@SANS@;font-size:.88em;line-height:1.5;color:@INK2@;background:@SURFACE@;border:1px solid @RULE@;padding:.8em 1em .3em;margin:1.2em 0}
.realnote ul{list-style:none;padding:0;margin:0 0 .6em}
.realnote li{margin:0 0 .5em}
.realnote b{color:@INK@}
.glance h2{margin-top:1.4em}
/* key facts: the site's dl rows as a table (ink rule on top, hairlines between) */
table.kf{border-collapse:collapse;width:100%;border-top:1px solid @INK@;font-family:@SANS@;font-size:.88em;line-height:1.45;margin:0 0 1.6em}
table.kf th{font-weight:400;color:@MUTED@;text-align:left;vertical-align:top;width:30%;padding:.5em 1em .5em 0;border-bottom:1px solid @RULE@}
table.kf td{text-align:left;vertical-align:top;padding:.5em 0;border-bottom:1px solid @RULE@;color:@INK@}
.specs{margin:.4em 0 1.6em}
.specs table.kf{margin-bottom:0}
/* chapters and topics */
.chead{border-top:1px solid @INK@;padding-top:.6em;margin:0 0 1.8em}
.chead h1{font-size:2.6em;margin:.2em 0 .3em}
.clead{font-size:1.12em;line-height:1.45;color:@INK2@;margin:0}
.sec{margin-top:2.8em}
.chead+.sec{margin-top:0}
.shead{border-top:1px solid @INK@;padding-top:.55em;margin:0 0 1em}
.shead h2{font-size:2.05em;line-height:1.02;letter-spacing:-.02em;margin:.15em 0 0}
.chead+.sec .shead{border-top:0;padding-top:0}
.chead+.sec .shead .eb{display:none}
.slead{margin:0 0 1.2em}
.slead>p:first-child{font-size:1.16em;line-height:1.45}
.slead ul,.slead ol{padding-left:1.3em}
.grp{margin-top:2em}
.grp-first{margin-top:1.2em}
.grp>h3{font-size:1.45em;font-weight:400;letter-spacing:-.01em;border-top:1px solid @INK@;padding-top:.45em;margin:0 0 .5em}
.glead{color:@INK2@}
.block{background:@SURFACE@;border:1px solid @RULE@;padding:.9em 1em .3em;margin:1.2em 0 1.6em}
.block p{font-size:.98em;line-height:1.6;color:@INK2@}
.lfref{border-top:1px solid @INK@;border-bottom:1px solid @RULE@;padding:.6em 0 .2em;margin:1.8em 0}
.lfref .lft{margin:0 0 .25em}
.lfref .lft a{font-weight:500;font-size:1.25em;text-decoration:none}
.lfref .lfl{font-family:@SANS@;font-size:.88em;color:@INK2@}
/* figures: the picture, then plate number, title, caption, and every panel's own caption */
figure.fig{margin:1.4em 0 2em}
figure.fig .im{margin:0;line-height:0;text-align:center;page-break-inside:avoid;break-inside:avoid;page-break-after:avoid;break-after:avoid}
figure.fig img{display:block;max-width:100%;height:auto;margin:0 auto}
figcaption{font-family:@SANS@;font-size:.88em;line-height:1.45;color:@INK2@;margin-top:.6em}
figcaption p{margin:0}
figcaption .fk{line-height:1.3}
.pl{font-family:@MONO@;font-weight:500;font-size:.78em;letter-spacing:.08em;text-transform:uppercase;font-variant-numeric:lining-nums}
figcaption .fm{font-family:@MONO@;font-size:.78em;letter-spacing:.06em;text-transform:uppercase;color:@MUTED@}
figcaption .ft{font-family:@SERIF@;font-weight:500;font-size:1.3em;line-height:1.25;color:@INK@;margin:.15em 0 .15em}
figcaption .fcap{margin:0 0 .25em}
ol.idx{list-style:none;padding:.55em 0 0;margin:.55em 0 0;border-top:1px solid @RULE@}
ol.idx li{display:inline-block;vertical-align:top;width:31%;margin:0 1% .3em 0}
ol.idx.c2 li{width:47%}
ol.idx.c1 li{display:block;width:auto}
ol.idx.tx li{display:block;width:auto;margin:0 0 .65em 1.9em;page-break-inside:avoid;break-inside:avoid}
ol.idx .n{display:inline-block;min-width:1.5em;font-family:@MONO@;font-weight:500;font-size:.86em;color:@MUTED@;font-variant-numeric:lining-nums}
ol.idx.tx .n{width:1.9em;min-width:0;margin-left:-1.9em}
ol.idx .lb{color:@INK@}
ol.idx.tx .lb{font-weight:600}
ol.idx .tx{display:block;color:@INK2@}
/* real and invented (the "What is real, what is invented" topic) */
.notes{margin:0 0 .8em}
.cnote{border-top:2px solid @RULE2@;padding-top:.5em;margin:0 0 .9em}
.cnote p.nt{font-size:.96em;color:@INK2@}
.still{font-family:@MONO@;font-size:.78em;line-height:1.6;color:@MUTED@}
ul.verdicts{list-style:none;padding:0;margin:0 0 1em}
ul.verdicts li{margin:0 0 .6em}
ul.qlist{list-style:none;padding:0;margin:0;border-top:1px solid @RULE@;font-family:@SANS@;font-size:.88em}
ul.qlist li{padding:.4em 0;border-bottom:1px solid @RULE@}
ul.qlist .pl{color:@MUTED@;margin-right:.4em}
ul.qlist .qn{display:block;color:@TODO@;font-size:.92em}
/* attested / adapted / invented badges */
.tag-b{display:inline-block;font-family:@MONO@;font-weight:500;font-size:.66em;line-height:1;letter-spacing:.04em;padding:.2em .35em;border:1px solid;border-radius:3px;vertical-align:.12em;white-space:nowrap;font-style:normal}
.tag-b.t-a{color:@OK@}
.tag-b.t-i{color:@MUTED@;border-style:dashed}
td.tagcell{white-space:nowrap}
.lf-key{font-family:@SANS@;font-size:.86em;line-height:1.6;color:@INK2@;background:@SURFACE@;border:1px solid @RULE@;padding:.5em .8em}
.lf-key>b{font-family:@MONO@;font-weight:500;font-size:.78em;letter-spacing:.1em;text-transform:uppercase;color:@MUTED@;margin-right:.6em}
/* tables in long texts and documents */
table{border-collapse:collapse;width:100%;font-family:@SANS@;font-size:.84em;line-height:1.4;font-variant-numeric:lining-nums tabular-nums}
th,td{text-align:left;vertical-align:top;padding:.4em .6em .4em 0;border-bottom:1px solid @RULE@}
thead th{font-family:@MONO@;font-weight:500;font-size:.8em;letter-spacing:.06em;text-transform:uppercase;color:@MUTED@;border-bottom:1px solid @RULE2@}
.tw{margin:.9em 0 1.3em;border-top:1px solid @INK@}
/* long texts (Read in depth) */
.lf .lf-h1{font-family:@MONO@;font-size:.78em;color:@MUTED@}
.lf h2{font-size:1.5em;border-top:1px solid @RULE@;padding-top:.5em}
.lf h3{font-size:1.18em}
.lf ul,.lf ol{padding-left:1.3em}
.lf li{margin-bottom:.35em}
.lf blockquote,.wdoc blockquote{margin:0 0 .9em;padding-left:.9em;border-left:3px solid @INK@;color:@INK2@}
.lf hr{border:0;border-top:1px solid @RULE@}
/* documents from inside the world */
.wdoc{background:@SURFACE@;border:1px solid @RULE2@;padding:1.3em 1.2em .6em;margin:1.6em 0 2em}
.wdoc .dmeta{border-bottom:2px solid @INK@;padding-bottom:.45em;margin:0 0 1em}
.wdoc .dmeta .eb{margin:0 0 .2em}
.wdoc h2{font-size:1.6em;font-weight:500;letter-spacing:-.01em;margin:0 0 .7em}
.wdoc .dbody{font-size:1.02em;line-height:1.65}
.wdoc h3{font-size:1.1em}
/* essentials (the canon card) */
.card h2{border-top:1px solid @INK@;padding-top:.45em}
ol.cc-const{list-style:none;padding:0;margin:0}
ol.cc-const li{padding:.6em 0 .6em 2.4em;border-bottom:1px solid @RULE@}
ol.cc-const .n{display:inline-block;width:2.4em;margin-left:-2.4em;font-family:@MONO@;font-weight:500;font-size:.82em}
ol.cc-const b{font-weight:500;font-size:1.08em}
ol.cc-const .ct{display:block;font-family:@SANS@;font-size:.88em;line-height:1.5;color:@INK2@;margin-top:.15em}
.cc-copy{background:@SURFACE@;border:1px solid @RULE2@;padding:.7em 1em .2em;margin:0 0 1em}
.cc-copy blockquote{margin:0}
.cc-item{margin:0 0 1.5em;page-break-inside:avoid;break-inside:avoid}
.cc-item p{font-family:@SANS@;font-size:.88em;line-height:1.5;color:@INK2@;margin:0 0 .2em}
.cc-item p.ci{line-height:0;margin:0 0 .5em}
.cc-item p.ci img{display:block;width:100%;max-width:26em;height:auto}
.cc-item p.cn{font-family:@SERIF@;font-weight:500;font-size:1.15em;line-height:1.25;color:@INK@}
.cc-item p.eb{font-family:@MONO@;font-size:.66em;color:@MUTED@;margin:0 0 .3em}
ul.cc-never{list-style:none;padding:0;margin:0 0 1em}
ul.cc-never li{padding-left:1.4em;margin:0 0 .45em;font-size:.97em;line-height:1.5;color:@INK2@}
ul.cc-never .mk{display:inline-block;width:1.4em;margin-left:-1.4em;font-family:@MONO@;font-weight:500;color:@TODO@}
/* glossary, list of plates, credits */
.glossary h2{border-top:1px solid @INK@;padding-top:.45em}
.gloss dt{font-weight:500;font-size:1.1em;margin-top:.9em}
.gloss dd{margin:.1em 0 0;color:@INK2@}
.see{font-family:@SANS@;font-size:.86em;color:@MUTED@}
ul.loi{list-style:none;padding:0;margin:0;border-top:1px solid @INK@}
ul.loi li{padding:.45em 0;border-bottom:1px solid @RULE@}
ul.loi .pl{color:@MUTED@;margin-right:.3em}
ul.loi a{font-weight:500;text-decoration:none}
ul.loi .sm{display:block}
.credits dt{font-family:@SANS@;font-weight:600;font-size:.92em;margin-top:.8em}
.credits dd{margin:.1em 0 0}
.cite{font-family:@SANS@;font-size:.88em;color:@INK2@;background:@SURFACE@;border:1px solid @RULE@;padding:.6em .8em}
.cite b{font-family:@MONO@;font-weight:500;font-size:.8em;letter-spacing:.08em;text-transform:uppercase;color:@MUTED@;margin-right:.4em}
/* contents */
nav#toc h1{margin-bottom:.6em}
nav#toc ol{list-style:none;padding-left:0;margin:0}
nav#toc>ol>li{border-top:1px solid @INK@;padding:.5em 0 .3em;margin:0}
nav#toc>ol>li>a{font-size:1.15em;font-weight:500}
nav#toc ol ol{padding-left:1em;font-family:@SANS@;font-size:.9em;margin:.3em 0 .2em}
nav#toc ol ol li{margin:.25em 0}
nav#toc ol ol ol{font-size:.95em;color:@INK2@}
nav#toc a{text-decoration:none}
"""

EPUB_HEAD = """
@namespace epub "http://www.idpf.org/2007/ops";
nav[epub|type~="landmarks"]{display:none}
"""

EPUB_EXTRA = """
body{padding:0 3%}
.cover{margin:0;padding:0;text-align:center}
.cover svg{height:100%;width:100%}
figure.fig img{max-height:94vh}
"""

PRINT_CSS = """
@page{size:A4;margin:20mm 17mm 21mm 17mm;background:#fff;
  @bottom-center{content:counter(page);font-family:"IBM Plex Mono",monospace;font-weight:500;font-size:7.5pt;letter-spacing:.06em;color:#6b675d}}
@page :left{margin-left:17mm;margin-right:21mm}
@page :right{margin-left:21mm;margin-right:17mm}
@page :blank{@bottom-center{content:none}}
@page cover{margin:0;@bottom-center{content:none}}
@page front{@bottom-center{content:none}}
/* white pages for paper (ruled 12 Nov 2026): the paper tone stays in the EPUBs and on the cover only */
html{font-size:10.3pt;background:#fff}
body{background-color:#fff;-webkit-print-color-adjust:exact;print-color-adjust:exact;hyphens:auto;-webkit-hyphens:auto}
.doc{break-before:page}
.blankpage{height:1px}
.coverdoc{position:relative}
.coverdoc .marks{position:absolute;top:0;left:0;width:1px;height:1px;overflow:hidden}
.doc.coverdoc{page:cover;break-before:auto}
.doc.coverdoc img{display:block;width:210mm;height:297mm;object-fit:cover}
.doc.front{page:front}
p,li,dd{orphans:2;widows:2}
.slead p,.lf p,.how li,.big,.wlead,.kinds dd,.wdoc .dbody p{text-align:justify}
.slead>p:first-child,.wlead p{text-align:left;hyphens:manual;-webkit-hyphens:manual}
.slead,.lf>p,.lf>ul,.lf>ol,.lf>h2,.lf>h3,.lf>h4,.lf>blockquote,.glead,.clead,.kinds,.how,.note,.big,.wlead,.turn p,dl.qa,.realnote,.block,.lfref,.notes,.still,ul.verdicts,.card>p,.card ul.cc-never,.cc-copy{max-width:132mm}
.chead{margin-top:16mm}
.chead h1{font-size:30pt}
.shead h2{font-size:22pt}
.sec{break-before:page;margin-top:0}
.chead+.sec{break-before:auto}
.part .ptitle{margin-top:6mm}
.part .ptitle h1{font-size:48pt}
.part .glance{break-before:page}
.part .glance h2{margin-top:0;font-size:16pt}
.part .sec{break-before:page}
h2{font-size:16pt}
figure.fig{margin:4mm 0 7mm}
figure.fig img{max-height:205mm;width:auto;max-width:100%}
figcaption{font-size:8.6pt}
ol.idx{display:grid;grid-template-columns:repeat(3,1fr);column-gap:5mm;row-gap:.6mm}
ol.idx.c2{grid-template-columns:repeat(2,1fr)}
ol.idx.c1{grid-template-columns:1fr}
ol.idx li,ol.idx.tx li{width:auto;margin:0}
ol.idx.tx{font-size:8pt;row-gap:2.2mm;line-height:1.32}
ol.idx.tx li{break-inside:avoid;padding-left:5.2mm}
ol.idx.tx .n{width:5.2mm;margin-left:-5.2mm}
.cc-items{display:grid;grid-template-columns:repeat(2,1fr);column-gap:7mm}
.cc-items.looks{grid-template-columns:repeat(3,1fr);column-gap:5mm}
.titlepage{padding-top:30mm}
.titlepage h1{font-size:64pt}
.titlepage .q{font-size:21pt;max-width:150mm}
.titlepage .tworlds{margin-top:14mm}
.titlepage .by{max-width:130mm;margin-top:20mm}
.tw{break-inside:auto}
tr{break-inside:avoid}
.lf table{font-size:8pt}
.glossary dl.gloss{columns:2;column-gap:9mm}
.gloss dt{break-after:avoid}
.gloss dd{break-inside:avoid}
ul.loi li{break-inside:avoid;font-size:9pt}
.wdoc{break-inside:auto}
.pn{display:inline-block;min-width:2.4em;text-align:right;font-family:"IBM Plex Mono",monospace;font-weight:500;font-size:.85em;font-variant-numeric:tabular-nums;margin-left:.4em;color:#6b675d}
.lfref .pn::before,ol.parts .pn::before{content:"p. "}
.lfref .pn,ol.parts .pn{min-width:0;text-align:left}
nav.ptoc h1{margin-bottom:6mm}
nav.ptoc ol{list-style:none;padding:0;margin:0}
nav.ptoc>ol>li{margin:0;padding:2.6mm 0 1.4mm;border-top:1px solid #16150f;break-inside:avoid}
ol.loi a,.lfref a,.see a,ol.parts a{text-decoration:none}
nav.ptoc li a{display:flex;align-items:baseline;text-decoration:none}
nav.ptoc li a .t{flex:none;max-width:85%}
nav.ptoc li a .dots{flex:1;border-bottom:1px dotted #bdb9ae;margin:0 2mm;transform:translateY(-1mm)}
nav.ptoc>ol>li>a{font-weight:500;font-size:12pt}
nav.ptoc ol ol{padding-left:6mm;font-family:"Inter Tight",sans-serif;font-size:9pt;margin-top:1mm}
nav.ptoc ol ol li{margin:.8mm 0}
nav.ptoc .sw{display:inline-block;width:3mm;height:3mm;margin-right:2mm}
"""


# ================================================================ EPUB writer
XHTML_HEAD = ('<?xml version="1.0" encoding="utf-8"?>\n<!DOCTYPE html>\n<html xmlns="http://www.w3.org/1999/xhtml" '
              f'xmlns:epub="http://www.idpf.org/2007/ops" xml:lang="{LANG}" lang="{LANG}">\n')


def xhtml(title, body, body_cls=""):
    return (XHTML_HEAD + f'<head><meta charset="utf-8"/><title>{esc(title)}</title>'
            '<link rel="stylesheet" type="text/css" href="css/book.css"/></head>\n'
            f'<body{f" class={chr(34)}{body_cls}{chr(34)}" if body_cls else ""}>\n{body}\n</body>\n</html>\n')


def resolve_links(docs, mode):
    """Replace @@id hrefs and @@PN:id@@ page refs. mode 'epub' -> file.xhtml#id, 'print' -> #id and page-number spans."""
    where = {}
    for d in docs:
        for m in re.finditer(r'\sid="([^"]+)"', d.body):
            where.setdefault(m.group(1), d.name)
    out = {}

    def site_target(path, frag):
        """the book id for a site address (/<wid>/, /<wid>/<sid>/#lf-..., /<wid>/glossary/#term, ...), or None"""
        parts = [x for x in path.strip("/").split("/") if x]
        if not parts:
            return None
        if parts[0] == "glossary":
            return frag
        wid, rest = parts[0], parts[1:]
        if not rest:
            return wid
        if rest[0] == "glossary":
            return frag or f"glossary-{wid}"
        if rest[0] == "figures":
            return rest[1] if len(rest) > 1 else None
        if rest[0] == "canon":
            return f"{wid}-essentials"
        if rest[0] == "documents":
            return f"{wid}-doc-{slug(rest[1])}" if len(rest) > 1 else f"{wid}-documents"
        if frag and frag.startswith("lf-"):
            lid = frag[3:].split("-")[0]
            return f"{wid}-{frag}" if f"{wid}-{frag}" in where else f"{wid}-lf-{lid}"
        return f"sec-{wid}-{rest[0]}"

    def site_link(m):
        """links written for the website: kept when the book holds the target, else plain text"""
        h, text = m.group(1), m.group(2)
        if h.startswith(("@@", "#", "http:", "https:", "mailto:")):
            return m.group(0)
        if h.startswith("/"):
            path, _, frag = h.partition("#")
            tid = site_target(path, frag)
            if tid and tid in where:
                return f'<a href="@@{tid}">{text}</a>'
        return f'<span class="ref-link">{text}</span>'

    for d in docs:
        def href(m):
            tid = m.group(1)
            if tid not in where:
                raise SystemExit(f"unresolved link @@{tid} in {d.name}")
            if mode == "print":
                return f'href="#{tid}"'
            return f'href="{where[tid] if where[tid] != d.name else ""}#{tid}"'
        b = re.sub(r'<a href="([^"]*)">(.*?)</a>', site_link, d.body, flags=re.S)
        b = re.sub(r'href="@@([^"]+)"', href, b)
        if mode == "print":
            b = re.sub(r"@@PN:([^@]+)@@", r'<span class="pn" data-ref="\1">000</span>', b)
        else:
            b = re.sub(r"@@PN:[^@]+@@", "", b)
        out[d.name] = b
    return out, where


def nav_lists(toc, where, depth, mode="epub"):
    def li(t, tid, kids, lvl):
        h = f"{where[tid]}#{tid}" if mode == "epub" else f"#{tid}"
        sub = ("<ol>" + "".join(li(*k, lvl + 1) for k in kids) + "</ol>") if kids and lvl < depth else ""
        return f'<li><a href="{h}">{esc(t)}</a>{sub}</li>'
    return "<ol>" + "".join(li(t, tid, k, 1) for t, tid, k in toc) + "</ol>"


def write_epub(book: Book, fontdir: Path | None, cover_img: Image.Image, out_path: Path):
    c = book.c
    root = BUILD / "epub" / book.id
    if root.exists():
        shutil.rmtree(root)
    oebps = root / "OEBPS"
    for sub in ("css", "images", "fonts"):
        (oebps / sub).mkdir(parents=True, exist_ok=True)
    (root / "META-INF").mkdir(parents=True)
    (root / "mimetype").write_text("application/epub+zip")
    (root / "META-INF" / "container.xml").write_text(
        '<?xml version="1.0" encoding="UTF-8"?>\n<container version="1.0" xmlns="urn:oasis:names:tc:opendocument:xmlns:container">\n'
        '  <rootfiles><rootfile full-path="OEBPS/content.opf" media-type="application/oebps-package+xml"/></rootfiles>\n</container>\n')
    # css + fonts
    ff = ""
    manifest = []
    if fontdir:
        for fam, wt, st, fn, *_ in FACES:
            shutil.copy(fontdir / fn, oebps / "fonts" / fn)
            manifest.append((f"font-{slug(fn)}", f"fonts/{fn}", "font/ttf", None))
            ff += f'@font-face{{font-family:"{fam}";font-weight:{wt};font-style:{st};src:url("../fonts/{fn}")}}\n'
    css = (ff + EPUB_HEAD + tokens(EPUB_EXTRA + BASE_CSS, LIGHT) + world_css(book.worlds)
           + "\n@media (prefers-color-scheme: dark){\n" + tokens(BASE_CSS, DARK) + world_css(book.worlds, dark=True) + "\n}\n")
    (oebps / "css" / "book.css").write_text(css)
    manifest.append(("css", "css/book.css", "text/css", None))
    # images: the plates, then the code-drawn bands and the panel crops of the Essentials
    imgs = {f"{fid}.jpg": book.fs[fid][0] for fid in dict.fromkeys(book.used_figs)}
    for name, src in book.extra_imgs.items():
        imgs.setdefault(name, src)
    for name, src in imgs.items():
        shutil.copy(src, oebps / "images" / name)
        mt = "image/png" if name.endswith(".png") else "image/jpeg"
        manifest.append((f"img-{slug(name.rsplit('.', 1)[0])}", f"images/{name}", mt, None))
    cover_img.save(oebps / "images" / "cover.jpg", "JPEG", quality=88, optimize=True)
    manifest.append(("cover-image", "images/cover.jpg", "image/jpeg", "cover-image"))
    cw, ch = cover_img.size
    cover_body = (f'<section epub:type="cover" class="cover"><svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" '
                  f'version="1.1" width="100%" height="100%" viewBox="0 0 {cw} {ch}" preserveAspectRatio="xMidYMid meet">'
                  f'<image width="{cw}" height="{ch}" xlink:href="images/cover.jpg"><title>{esc(book.title)}: cover</title></image></svg></section>')
    (oebps / "cover.xhtml").write_text(xhtml("Cover", cover_body, "cover"))
    manifest.append(("cover", "cover.xhtml", "application/xhtml+xml", "svg"))
    # documents
    bodies, where = resolve_links(book.docs, "epub")
    spine = ["cover"]
    for k, d in enumerate(book.docs):
        cls = " ".join(x for x in ([f"w-{d.world['id']}"] if d.world else []) + [d.cls] if x)
        (oebps / d.name).write_text(xhtml(d.title, bodies[d.name], cls))
        iid = f"d{k:02d}-{slug(d.name[:-6])}"
        manifest.append((iid, d.name, "application/xhtml+xml", None))
        spine.append(iid)
        if d.name == "title.xhtml":
            spine.append("nav")
    # nav.xhtml
    first_body = next(d for d in book.docs if d.kind == "front-matter")
    first_world = next(d for d in book.docs if d.kind == "part")
    gl = next(d for d in book.docs if d.etype == "glossary")
    nav = (f'<nav epub:type="toc" id="toc" role="doc-toc"><h1>Contents</h1>{nav_lists(book.toc, where, 3)}</nav>\n'
           f'<nav epub:type="landmarks" id="landmarks" hidden="hidden"><h2>Landmarks</h2><ol>'
           f'<li><a epub:type="cover" href="cover.xhtml">Cover</a></li>'
           f'<li><a epub:type="toc" href="nav.xhtml#toc">Contents</a></li>'
           f'<li><a epub:type="bodymatter" href="{first_body.name}">Start of content</a></li>'
           f'<li><a epub:type="glossary" href="{gl.name}">Glossary</a></li></ol></nav>')
    (oebps / "nav.xhtml").write_text(xhtml("Contents", nav))
    manifest.append(("nav", "nav.xhtml", "application/xhtml+xml", "nav"))
    # toc.ncx (EPUB 2 readers)
    po = [0]

    def ncx_points(items, lvl=1):
        o = ""
        for t, tid, kids in items:
            po[0] += 1
            o += (f'<navPoint id="np{po[0]}" playOrder="{po[0]}"><navLabel><text>{esc(t)}</text></navLabel>'
                  f'<content src="{where[tid]}#{tid}"/>' + (ncx_points(kids, lvl + 1) if kids and lvl < 3 else "") + "</navPoint>\n")
        return o
    points = ncx_points(book.toc)
    (oebps / "toc.ncx").write_text(
        '<?xml version="1.0" encoding="UTF-8"?>\n<ncx xmlns="http://www.daisy.org/z3986/2005/ncx/" version="2005-1" xml:lang="en-GB">\n'
        f'<head><meta name="dtb:uid" content="{book.ident}"/><meta name="dtb:depth" content="3"/>'
        '<meta name="dtb:totalPageCount" content="0"/><meta name="dtb:maxPageNumber" content="0"/></head>\n'
        f'<docTitle><text>{esc(book.title)}</text></docTitle>\n<navMap>\n{points}</navMap>\n</ncx>\n')
    manifest.append(("ncx", "toc.ncx", "application/x-dtbncx+xml", None))
    # OPF
    site = c.site
    creator = re.search(r"\bby ([A-Z][\w'-]+(?: [A-Z][\w'-]+)*)", site["credits"][0]["text"])
    if site.get("author"):  # content/site.json author field (falls back to the "by <Name>" in the first credit)
        creator = re.match(r"(.+)", site["author"])
    date = book.edition  # the day this edition was built (content/site.json generated.date is the export date)
    meta = [f'<dc:identifier id="bookid">{book.ident}</dc:identifier>',
            f'<dc:title id="t1">{esc(book.title)}</dc:title><meta refines="#t1" property="title-type">main</meta>',
            f'<dc:title id="t2">{esc(book.subtitle)}</dc:title><meta refines="#t2" property="title-type">subtitle</meta>',
            f"<dc:language>{LANG}</dc:language>",
            f"<dc:date>{date}</dc:date>",
            f'<meta property="dcterms:modified">{date}T00:00:00Z</meta>',
            f"<dc:description>{esc(site['intro'] if book.whole else book.worlds[0]['lead'])}</dc:description>",
            "<dc:subject>Alternate history</dc:subject><dc:subject>World-building</dc:subject><dc:subject>Civilisation design</dc:subject>",
            '<meta name="cover" content="cover-image"/>',
            '<meta property="schema:accessMode">textual</meta><meta property="schema:accessMode">visual</meta>',
            '<meta property="schema:accessModeSufficient">textual,visual</meta>',
            '<meta property="schema:accessibilityFeature">alternativeText</meta>',
            '<meta property="schema:accessibilityFeature">structuralNavigation</meta>',
            '<meta property="schema:accessibilityFeature">tableOfContents</meta>',
            '<meta property="schema:accessibilityFeature">readingOrder</meta>',
            '<meta property="schema:accessibilityHazard">none</meta>',
            '<meta property="schema:accessibilitySummary">Every figure has alternative text naming its panels; plates list their panel '
            'labels, each with a short description, in the caption; chapters use structured headings.</meta>']
    if creator:
        meta.insert(3, f'<dc:creator id="c1">{esc(creator.group(1))}</dc:creator><meta refines="#c1" property="role" scheme="marc:relators">aut</meta>')
    for x in site["credits"][1:]:
        pass  # the credits page carries every credit verbatim; only the author is a person-level OPF creator
    man = "\n".join(f'<item id="{i}" href="{h}" media-type="{mt}"' + (f' properties="{p}"' if p else "") + "/>" for i, h, mt, p in manifest)
    sp = "\n".join(f'<itemref idref="{i}"' + (' linear="yes"' if True else "") + "/>" for i in spine)
    opf = ('<?xml version="1.0" encoding="UTF-8"?>\n<package xmlns="http://www.idpf.org/2007/opf" version="3.0" unique-identifier="bookid" '
           f'xml:lang="{LANG}" prefix="schema: http://schema.org/">\n<metadata xmlns:dc="http://purl.org/dc/elements/1.1/">\n'
           + "\n".join(meta) + f"\n</metadata>\n<manifest>\n{man}\n</manifest>\n<spine toc=\"ncx\">\n{sp}\n</spine>\n</package>\n")
    (oebps / "content.opf").write_text(opf)
    # zip: mimetype first and stored
    if out_path.exists():
        out_path.unlink()
    with zipfile.ZipFile(out_path, "w") as z:
        def add(p: Path, compress):
            zi = zipfile.ZipInfo(str(p.relative_to(root)), date_time=(2026, 1, 1, 0, 0, 0))
            zi.compress_type = compress
            zi.external_attr = 0o644 << 16
            z.writestr(zi, p.read_bytes())
        add(root / "mimetype", zipfile.ZIP_STORED)
        for p in sorted(root.rglob("*")):
            if p.is_file() and p.name != "mimetype":
                add(p, zipfile.ZIP_STORED if p.suffix in (".jpg", ".png") else zipfile.ZIP_DEFLATED)
    return root


# ================================================================ validation
def structural_check(epub: Path) -> list[str]:
    import xml.etree.ElementTree as ET
    errs = []
    z = zipfile.ZipFile(epub)
    infos = z.infolist()
    if infos[0].filename != "mimetype" or infos[0].compress_type != zipfile.ZIP_STORED or z.read("mimetype") != b"application/epub+zip":
        errs.append("mimetype is not the first, stored entry")
    if infos[0].extra:
        errs.append("mimetype has an extra field")
    names = set(z.namelist())
    cont = ET.fromstring(z.read("META-INF/container.xml"))
    ns = {"c": "urn:oasis:names:tc:opendocument:xmlns:container", "o": "http://www.idpf.org/2007/opf"}
    opf_path = cont.find(".//c:rootfile", ns).get("full-path")
    base = opf_path.rsplit("/", 1)[0] + "/"
    opf = ET.fromstring(z.read(opf_path))
    items = {i.get("id"): base + i.get("href") for i in opf.findall(".//o:manifest/o:item", ns)}
    for iid, p in items.items():
        if p not in names:
            errs.append(f"manifest item missing from zip: {p}")
    listed = set(items.values()) | {"mimetype", "META-INF/container.xml", opf_path}
    for n in names:
        if n not in listed:
            errs.append(f"file not in manifest: {n}")
    for ir in opf.findall(".//o:spine/o:itemref", ns):
        if ir.get("idref") not in items:
            errs.append(f"spine idref missing: {ir.get('idref')}")
    ids = {}
    for n in names:
        if n.endswith((".xhtml", ".ncx", ".opf")):
            try:
                t = ET.fromstring(z.read(n))
            except ET.ParseError as e:
                errs.append(f"XML parse error {n}: {e}")
                continue
            allids = [el.get("id") for el in t.iter() if el.get("id")]
            ids[n] = set(allids)
            if len(allids) != len(ids[n]):
                errs.append(f"duplicate id in {n}")
    for n in names:
        if not n.endswith((".xhtml", ".ncx", ".css")):
            continue
        txt = z.read(n).decode()
        d = n.rsplit("/", 1)[0] + "/"
        for ref in re.findall(r'(?:href|src|xlink:href)="([^"]+)"', txt) + re.findall(r'url\("([^"]+)"\)', txt):
            if re.match(r"^[a-z]+:", ref):
                continue
            path, _, frag = ref.partition("#")
            tgt = os.path.normpath(d + path).replace("\\", "/") if path else n
            if tgt not in names:
                errs.append(f"{n}: broken reference {ref}")
            elif frag and tgt in ids and frag not in ids[tgt]:
                errs.append(f"{n}: missing fragment {ref}")
    return errs


def run_epubcheck(java, jar, epub: Path):
    r = subprocess.run([java, "-jar", jar, "--quiet", str(epub)], capture_output=True, text=True)
    out = (r.stdout + r.stderr).strip()
    return r.returncode, out


# ================================================================ print edition
def build_print(book: Book, fontdir: Path | None, cover_img: Image.Image, out_pdf: Path):
    from playwright.sync_api import sync_playwright
    import pypdf

    pdir = BUILD / f"print-{book.id}"
    if pdir.exists():
        shutil.rmtree(pdir)
    (pdir / "images").mkdir(parents=True)
    imgs = {f"{fid}.jpg": book.fs[fid][0] for fid in dict.fromkeys(book.used_figs)}
    for name, src in book.extra_imgs.items():
        imgs.setdefault(name, src)
    for name, src in imgs.items():
        dst = pdir / "images" / name
        try:
            os.link(src, dst)
        except OSError:
            shutil.copy(src, dst)
    cover_img.save(pdir / "images" / "cover.jpg", "JPEG", quality=90)
    ff = ""
    if fontdir:
        for fam, wt, st, fn, *_ in FACES:
            ff += f'@font-face{{font-family:"{fam}";font-weight:{wt};font-style:{st};src:url("{(fontdir / fn).as_uri()}")}}\n'
    bodies, where = resolve_links(book.docs, "print")
    # printed contents: parts and chapters (2 levels) with page numbers
    def ptoc(items, lvl=1):
        o = "<ol>"
        for t, tid, kids in items:
            sw = ""
            w = next((w for w in book.worlds if w["id"] == tid), None)
            if w:
                sw = f'<span class="sw" style="background:{w["acc"]}"></span>'
            o += (f'<li><a href="#{tid}"><span class="t">{sw}{esc(t)}</span><span class="dots"></span>'
                  f'<span class="pn" data-ref="{tid}">000</span></a>' + (ptoc(kids, lvl + 1) if kids and lvl < 2 else "") + "</li>")
        return o + "</ol>"
    page_css, parts = [], []  # parts: (html, recto)
    for k, d in enumerate(book.docs):
        pg = f"p{k}"
        v, r = d.head
        if d.kind == "front":
            pg = "front"
        elif d.kind == "part":
            pass  # part openers and their "at a glance" pages: page numbers, no running heads
        else:
            q = lambda s: '"' + s.replace("\\", "\\\\").replace('"', '\\"') + '"'
            hs = 'font-family:"IBM Plex Mono",monospace;font-weight:500;font-size:7pt;color:#6b675d;letter-spacing:.08em;text-transform:uppercase'
            page_css.append(f"@page {pg}:left{{@top-left{{content:{q(v)};{hs}}}}}@page {pg}:right{{@top-right{{content:{q(r)};{hs}}}}}")
        recto = d.kind in ("part", "front") or d.etype == "introduction" or d.cls in ("glossary",)
        cls = " ".join(x for x in ["doc", d.cls, f"w-{d.world['id']}" if d.world else ""] if x)
        parts.append((f'<div class="{cls}" style="page:{pg}">{bodies[d.name]}</div>', recto))
        if d.name == "title.xhtml":
            parts.append(('<div class="doc front" style="page:front"><nav class="ptoc" id="contents"><h1>Contents</h1>'
                          + ptoc(book.toc) + "</nav></div>", True))
    page_css.append("@page front:left{@top-left{content:none}}@page front:right{@top-right{content:none}}")
    page_css.append("@page blank{@top-left{content:none}@top-right{content:none}@bottom-center{content:none}}")
    head = (f'<!DOCTYPE html><html lang="{LANG}"><head><meta charset="utf-8"/><title>{esc(book.title)}</title><style>\n{ff}{tokens(BASE_CSS, LIGHT)}\n'
            f'{PRINT_CSS}\n{world_css(book.worlds)}\n' + "\n".join(page_css) + "\n</style></head><body>\n")
    # every page-run gets an id and an (empty) link from the cover, so Chromium writes a named destination for it
    marks = "".join(f'<a href="#doc-{k}"></a>' for k in range(len(parts)))
    cover = f'<div class="doc coverdoc"><img src="images/cover.jpg" alt=""/><div class="marks">{marks}</div></div>'
    BLANK = '<div class="doc blankpage" style="page:blank"></div>'

    def assemble(blanks):
        o = [cover]
        for k, (h, _) in enumerate(parts):
            if k in blanks:
                o.append(BLANK)
            o.append(h.replace('<div class="doc', f'<div id="doc-{k}" class="doc', 1))
        return head + "\n".join(o) + "\n</body></html>"
    hp = pdir / "four-suns-print.html"

    def render(doc, path):
        hp.write_text(doc)
        with sync_playwright() as p:
            b = p.chromium.launch()
            pgx = b.new_page()
            pgx.goto(hp.as_uri(), wait_until="load")
            pgx.evaluate("document.fonts.ready")
            pgx.pdf(path=str(path), prefer_css_page_size=True, print_background=True, outline=True, tagged=True)
            b.close()

    def pages_of(path):
        r = pypdf.PdfReader(str(path))
        idx = {pg.indirect_reference.idnum: i for i, pg in enumerate(r.pages)}
        nd = {}
        for k, v in r.named_destinations.items():
            try:
                nd[k.lstrip("/")] = idx[v.page.idnum] + 1
            except Exception:
                pass
        return nd, len(r.pages)

    # pass 1: measure. Chromium treats break-before:right as a plain page break, so blank versos are inserted here:
    # every run starts on a new page, so a blank page before run k shifts run k and everything after it by one page.
    tmp = pdir / "pass1.pdf"
    html1 = assemble(set())
    render(html1, tmp)
    nd, _ = pages_of(tmp)
    starts = [nd[f"doc-{k}"] for k in range(len(parts))]
    blanks, shift, shift_of = set(), 0, []
    for k, (_, recto) in enumerate(parts):
        if recto and (starts[k] + shift) % 2 == 0:
            blanks.add(k)
            shift += 1
        shift_of.append(shift)

    def final_page(dest):
        p = nd[dest]
        k = max(i for i in range(len(parts)) if starts[i] <= p)
        return p + shift_of[k]
    refs = set(re.findall(r'data-ref="([^"]+)">000<', html1))
    missing = sorted(r for r in refs if r not in nd)
    expect = {k: final_page(k) for k in nd}
    html2 = re.sub(r'<span class="pn" data-ref="([^"]+)">000</span>',
                   lambda m: f'<span class="pn" data-ref="{m.group(1)}">{expect.get(m.group(1), "")}</span>', assemble(blanks))
    render(html2, out_pdf)
    nd2, npages = pages_of(out_pdf)
    moved = [k for k in expect if nd2.get(k) != expect[k]]
    tmp.unlink()
    return npages, missing, moved


# ================================================================ main
def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--no-pdf", action="store_true")
    ap.add_argument("--no-worlds", action="store_true", help="only the whole book")
    ap.add_argument("--world", metavar="WID", help="build one civilisation only (its EPUB and, unless --no-pdf, its PDF); "
                                                   "the other worlds' content is not read")
    ap.add_argument("--java", default=os.environ.get("FOUR_SUNS_JAVA", "java"))
    ap.add_argument("--epubcheck", default=os.environ.get("EPUBCHECK_JAR"))
    a = ap.parse_args()
    t0 = time.time()

    OUT.mkdir(exist_ok=True)
    BUILD.mkdir(exist_ok=True)
    (CACHE / "img").mkdir(parents=True, exist_ok=True)
    site_worlds = json.loads((CONTENT / "site.json").read_text())["worlds"]
    if a.world and a.world not in site_worlds:
        raise SystemExit(f"unknown world {a.world!r}; one of {', '.join(site_worlds)}")
    content = Content(only=[a.world] if a.world else None)
    print(f"content: {len(content.worlds)} world(s), {len(content.figs)} figures, {len(content.glossary)} glossary terms")
    figsizes = derive_figures(content, prune=not a.world)

    if a.world:
        books = [Book(content, f"four-suns-{a.world}", content.worlds, figsizes)]
    else:
        books = [Book(content, "four-suns", content.worlds, figsizes)]
        if not a.no_worlds:
            books += [Book(content, f"four-suns-{w['id']}", [w], figsizes) for w in content.worlds]
    for b in books:
        b.build()
    site = content.site
    chars = "".join(re.sub(r"<[^>]+>", "", d.body) for b in books for d in b.docs) + "".join(
        x["name"] + x["universe"] + known_line(x) + x["turning_point"]["text"] + x.get("capital", "") for x in content.worlds) + (
        site["eyebrow"] + site["subtitle"] + "Four Suns What if had never been conquered? An alternate history, seen in 2035 · "
        "TURNING POINT CAPITAL KNOWN AS BY " + str(site.get("author") or "")).upper() + site["eyebrow"] + "×→←✓"
    fontdir = ensure_fonts(html.unescape(chars))
    fonts = Fonts((CACHE / "fonts" / "static-site") if fontdir else None)
    heroes = {w["id"]: REPO / content.figs[w["infobox_figures"]["hero"]]["master"]["path"] for w in content.worlds}

    results = []
    for b in books:
        if b.whole:
            cov = draw_cover(1600, 2400, content, fonts, None, heroes)
        else:
            cov = draw_cover(1600, 2400, content, fonts, b.worlds[0], heroes[b.worlds[0]["id"]])
        out = OUT / f"{b.id}.epub"
        write_epub(b, fontdir, cov, out)
        errs = structural_check(out)
        ec = None
        if a.epubcheck and Path(a.epubcheck).exists():
            ec = run_epubcheck(a.java, a.epubcheck, out)
        results.append((b, out, errs, ec))
        print(f"  {out.name}: {out.stat().st_size / 1e6:.1f} MB, {len(set(b.used_figs))} plates, {len(b.docs) + 2} XHTML files, "
              f"structural errors: {len(errs)}" + (f", epubcheck exit {ec[0]}" if ec else ""))
        for e in errs[:20]:
            print("    !", e)
        if ec and ec[1]:
            print("    " + ec[1].replace("\n", "\n    ")[:4000])
    if not a.no_pdf:
        b = books[0]
        if b.whole:
            cov = draw_cover(1654, 2339, content, fonts, None, heroes)
        else:
            cov = draw_cover(1654, 2339, content, fonts, b.worlds[0], heroes[b.worlds[0]["id"]])
        pdf = OUT / f"{b.id}.pdf"
        print(f"  printing {pdf.name} (two passes) ...")
        npages, missing, moved = build_print(b, fontdir, cov, pdf)
        print(f"  {pdf.name}: {pdf.stat().st_size / 1e6:.1f} MB, {npages} pages, unresolved page refs: {len(missing)}, moved after fill: {len(moved)}")
        for m in missing[:10]:
            print("    ! no page for", m)
    print(f"done in {time.time() - t0:.0f} s")
    bad = any(r[2] for r in results) or any(r[3] and r[3][0] != 0 for r in results)
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
