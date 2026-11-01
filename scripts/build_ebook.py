#!/usr/bin/env python3
"""Build the Four Suns ebooks from content/ (schema four-suns-content/1).

Outputs (ebook/ is gitignored):
  ebook/four-suns.epub            the whole book: introduction, how to read, the four worlds in site.json order
                                  (each with its chapters, then its long-form texts as appendices), glossary,
                                  list of figures, credits
  ebook/four-suns-<wid>.epub      one book per world (same structure, one world, its glossary terms)
  ebook/four-suns.pdf             print edition (A4) of the whole book, from one print HTML through headless Chromium
  ebook/.build/                   unzipped EPUB trees, print HTML, image derivatives (inspectable)
  ebook/.cache/                   image derivative cache and fonts (downloaded once, SIL OFL)

Run with a Python that has Pillow, fontTools, PyYAML, Markdown (and Playwright + pypdf for the PDF):
  <venv>/bin/python scripts/build_ebook.py                 # everything
  <venv>/bin/python scripts/build_ebook.py --no-pdf        # EPUBs only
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
import urllib.request
import uuid
import zipfile
from concurrent.futures import ProcessPoolExecutor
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

INK, PAPER, CREAM, RED = "#1B1714", "#F2ECE2", "#EFE6D4", "#9C2F22"

# Book-specific reading notes, used only when content/site.json has no how_to_read_book: how_to_read items 1 and 2
# describe the website (contents menu, tap a tile); the book replaces those two and keeps items 3 onwards verbatim.
BOOK_HOW_TO_READ = [
    "The book follows the website. After this introduction come the four worlds, one part each. A part opens with the "
    "world's turning point and key facts, then runs from history and land to people, the state, the economy, the built "
    "world, culture and stories, and closes with its long-form appendices: factbook, geopolitics, story engine and timeline.",
    "Images come first. Most figures are plates of nine (or six) panels; the numbered list under each plate names its "
    "panels, left to right and top to bottom, and says in a sentence or two what each one shows. A list of all figures, a glossary and the credits close the book.",
]

FONT_SRC = {  # google/fonts (SIL Open Font License 1.1)
    "Alegreya-VF.ttf": "ofl/alegreya/Alegreya%5Bwght%5D.ttf",
    "Alegreya-Italic-VF.ttf": "ofl/alegreya/Alegreya-Italic%5Bwght%5D.ttf",
    "AlegreyaSans-Regular.ttf": "ofl/alegreyasans/AlegreyaSans-Regular.ttf",
    "AlegreyaSans-Italic.ttf": "ofl/alegreyasans/AlegreyaSans-Italic.ttf",
    "AlegreyaSans-Bold.ttf": "ofl/alegreyasans/AlegreyaSans-Bold.ttf",
    "IBMPlexMono-Regular.ttf": "ofl/ibmplexmono/IBMPlexMono-Regular.ttf",
    "OFL.txt": "ofl/alegreya/OFL.txt",
}
# (css family, weight, style, file)
FACES = [
    ("Alegreya", 400, "normal", "Alegreya-Regular.ttf"),
    ("Alegreya", 700, "normal", "Alegreya-Bold.ttf"),
    ("Alegreya", 400, "italic", "Alegreya-Italic.ttf"),
    ("Alegreya Sans", 400, "normal", "AlegreyaSans-Regular.ttf"),
    ("Alegreya Sans", 400, "italic", "AlegreyaSans-Italic.ttf"),
    ("Alegreya Sans", 700, "normal", "AlegreyaSans-Bold.ttf"),
    ("IBM Plex Mono", 400, "normal", "IBMPlexMono-Regular.ttf"),
]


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
    def __init__(self):
        self.site = json.loads((CONTENT / "site.json").read_text())
        self.glossary = json.loads((CONTENT / "glossary.json").read_text())
        self.figs = {}
        for p in sorted((CONTENT / "figures").glob("*/*.json")):
            d = json.loads(p.read_text())
            self.figs[d["id"]] = d
        self.worlds = []
        for wid in self.site["worlds"]:
            wd = CONTENT / "worlds" / wid
            w = json.loads((wd / "world.json").read_text())
            w["secs"] = {}
            for sid in w["sections"]:
                fm, body = split_front(wd / "sections" / f"{sid}.md")
                fm["body"] = body
                w["secs"][sid] = fm
            w["lf"] = {}
            for lid in w["longform"]:
                fm, body = split_front(wd / "longform" / f"{lid}.md")
                fm["body"] = body
                w["lf"][lid] = fm
            self.worlds.append(w)
        self.chapters = self.site["chapters"]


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


def md(text: str, shift_h1=False) -> str:
    _MD.reset()
    out = _MD.convert(fix_tables(text))
    if shift_h1:  # the canon file's own H1 becomes a source line under the appendix title
        out = re.sub(r"<h1>(.*?)</h1>", r'<p class="lf-h1">\1</p>', out, flags=re.S)
    out = out.replace("<table>", '<div class="tw"><table>').replace("</table>", "</table></div>")
    return out


def md_inline(text: str) -> str:
    out = md(text)
    return re.sub(r"^<p>(.*)</p>$", r"\1", out.strip(), flags=re.S)


# ================================================================ fonts
def ensure_fonts(chars: str) -> Path | None:
    """Download (once), instance the variable Alegreya, subset every face to the book's characters."""
    src = CACHE / "fonts" / "src"
    src.mkdir(parents=True, exist_ok=True)
    try:
        for name, rel in FONT_SRC.items():
            p = src / name
            if not p.exists():
                with urllib.request.urlopen("https://raw.githubusercontent.com/google/fonts/main/" + rel, timeout=60) as r:
                    p.write_bytes(r.read())
    except Exception as e:  # offline: the CSS falls back to Georgia / system sans
        print(f"  fonts: download failed ({e}); building without embedded fonts")
        return None
    from fontTools.ttLib import TTFont
    from fontTools.varLib import instancer
    from fontTools import subset
    import logging
    logging.getLogger("fontTools").setLevel(logging.ERROR)

    static = CACHE / "fonts" / "static"
    static.mkdir(exist_ok=True)
    for vf, out, wght in [("Alegreya-VF.ttf", "Alegreya-Regular.ttf", 400), ("Alegreya-VF.ttf", "Alegreya-Bold.ttf", 700),
                          ("Alegreya-Italic-VF.ttf", "Alegreya-Italic.ttf", 400)]:
        if not (static / out).exists():
            f = instancer.instantiateVariableFont(TTFont(src / vf), {"wght": wght})
            f.save(static / out)
    for name in FONT_SRC:
        if name.endswith(".ttf") and "VF" not in name and not (static / name).exists():
            shutil.copy(src / name, static / name)
    sub = CACHE / "fonts" / ("subset-" + hashlib.sha1(chars.encode()).hexdigest()[:10])
    if not sub.exists():
        tmp = sub.with_suffix(".tmp")
        tmp.mkdir(exist_ok=True)
        uni = sorted({ord(c) for c in chars} | set(range(0x20, 0x7F)) | {0xA0, 0x2013, 0x2014, 0x2018, 0x2019, 0x201C,
                                                                           0x201D, 0x2026, 0x00B7, 0x2192, 0x2190, 0x2713, 0x25CB})
        for _, _, _, fn in FACES:
            opts = subset.Options()
            opts.layout_features = ["*"]
            opts.name_IDs = ["*"]
            opts.notdef_outline = True
            f = TTFont(static / fn)
            s = subset.Subsetter(opts)
            s.populate(unicodes=uni)
            s.subset(f)
            f.save(tmp / fn)
        shutil.copy(src / "OFL.txt", tmp / "OFL.txt")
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


def derive_figures(content: Content) -> dict:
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
    keep = {p.name for p in out.values()}
    for p in cdir.glob("*.jpg"):
        if p.name not in keep:
            p.unlink()
    sizes = {}
    for fid, p in out.items():
        with Image.open(p) as im:
            sizes[fid] = (p, im.size)
    return sizes


# ================================================================ covers (drawn in code)
class Fonts:
    def __init__(self, d: Path | None):
        self.d = d

    def get(self, fn, size):
        if self.d and (self.d / fn).exists():
            return ImageFont.truetype(str(self.d / fn), size)
        for alt in ("/System/Library/Fonts/Supplemental/Georgia.ttf", "/Library/Fonts/Georgia.ttf"):
            if os.path.exists(alt):
                return ImageFont.truetype(alt, size)
        return ImageFont.load_default(size)


def pattern_band(img: Image.Image, box, kind: str, accent: str, seed=0):
    """Fill box (x0, y0, x1, y1) with the world's pattern, drawn in code (never a Greek-key meander)."""
    x0, y0, x1, y1 = box
    h = y1 - y0
    band = Image.new("RGB", (x1 - x0, h), rgb(INK))
    d = ImageDraw.Draw(band)
    A, C, K, R = rgb(accent), rgb(CREAM), rgb(INK), rgb(RED)
    dark = rgb(mix(accent, INK, 0.45))
    W = x1 - x0
    if kind == "steps":  # rows of stepped platforms (talud-tablero profile), alternating up and down
        u = max(6, h // 6)
        w = u * 8
        d.rectangle([0, 0, W, h], fill=dark)
        for i, x in enumerate(range(-w, W + w, w)):
            up = i % 2 == 0
            pts = []
            for k in range(4):
                yy = h - k * (h // 4) if up else k * (h // 4)
                pts.append((x + k * u, yy))
                yy2 = h - (k + 1) * (h // 4) if up else (k + 1) * (h // 4)
                pts.append((x + k * u, yy2))
            pts += [(x + w - 3 * u, pts[-1][1])]
            for k in range(3, -1, -1):
                yy = h - (k + 1) * (h // 4) if up else (k + 1) * (h // 4)
                yy2 = h - k * (h // 4) if up else k * (h // 4)
                pts.append((x + w - k * u, yy))
                pts.append((x + w - k * u, yy2))
            d.polygon(pts, fill=A if up else C)
        d.line([0, 0, W, 0], fill=C, width=max(2, h // 40))
        d.line([0, h - 1, W, h - 1], fill=C, width=max(2, h // 40))
    elif kind == "tocapu":  # squares, each holding one of a closed set of geometric marks
        s = h // 2 if h >= 80 else h
        import random
        rnd = random.Random(seed + 7)
        pal = [A, K, C, R]
        for cy in range(0, h, s):
            for cx in range(0, W + s, s):
                bg, fg = rnd.sample(pal, 2)
                d.rectangle([cx, cy, cx + s, cy + s], fill=bg)
                m = rnd.randrange(6)
                q = s // 4
                if m == 0:
                    d.rectangle([cx + q, cy + q, cx + s - q, cy + s - q], fill=fg)
                elif m == 1:
                    d.polygon([(cx, cy), (cx + s, cy), (cx, cy + s)], fill=fg)
                elif m == 2:
                    for a in range(2):
                        for b in range(2):
                            if (a + b) % 2 == 0:
                                d.rectangle([cx + a * s // 2, cy + b * s // 2, cx + (a + 1) * s // 2, cy + (b + 1) * s // 2], fill=fg)
                elif m == 3:
                    d.rectangle([cx + s // 2 - q // 2, cy + q // 2, cx + s // 2 + q // 2, cy + s - q // 2], fill=fg)
                    d.rectangle([cx + q // 2, cy + s // 2 - q // 2, cx + s - q // 2, cy + s // 2 + q // 2], fill=fg)
                elif m == 4:
                    c2 = (cx + s // 2, cy + s // 2)
                    d.polygon([(c2[0], cy + q // 2), (cx + s - q // 2, c2[1]), (c2[0], cy + s - q // 2), (cx + q // 2, c2[1])], fill=fg)
                else:
                    for k in range(3):
                        d.rectangle([cx + q // 2, cy + q // 2 + k * q, cx + s - q // 2, cy + q // 2 + k * q + q // 2], fill=fg)
                d.rectangle([cx, cy, cx + s, cy + s], outline=C, width=max(2, s // 28))
    elif kind == "glyph":  # glyph blocks: rounded cartouches with day-sign dots, offset rows
        d.rectangle([0, 0, W, h], fill=dark)
        s = h // 2 if h >= 80 else h
        g = max(4, s // 10)
        for r, cy in enumerate(range(0, h, s)):
            off = (s // 2) if r % 2 else 0
            for cx in range(-s + off, W + s, s):
                bx = [cx + g, cy + g, cx + s - g, cy + s - g]
                d.rounded_rectangle(bx, radius=s // 4, fill=A, outline=C, width=max(2, s // 30))
                c2 = ((bx[0] + bx[2]) // 2, (bx[1] + bx[3]) // 2)
                rr = s // 5
                d.ellipse([c2[0] - rr, c2[1] - rr - s // 12, c2[0] + rr, c2[1] + rr - s // 12], outline=C, width=max(2, s // 26))
                for k in (-1, 0, 1):
                    dr = max(2, s // 26)
                    px, py = c2[0] + k * s // 7, bx[3] - s // 7
                    d.ellipse([px - dr, py - dr, px + dr, py + dr], fill=C)
    elif kind == "wampum":  # shell beads in rows, purple ground with white diamonds joined by a line (belt layout)
        bw = max(6, h // 11)
        bh = max(4, int(bw * 0.62))
        rows = h // bh
        cols = W // bw + 2
        period = 22
        for r in range(rows):
            for c in range(cols):
                k = c % period
                dist = abs(k - period // 2) + abs(r - rows // 2)
                white = dist == rows // 2 - 1 or (r == rows // 2 and (k < 3 or k > period - 4))
                col = C if white else A
                x, y = c * bw, r * bh
                d.rounded_rectangle([x + 1, y + 1, x + bw - 1, y + bh - 1], radius=bh // 2, fill=col)
    img.paste(band, (x0, y0))


def cover_crop(im: Image.Image, w, h, cy=0.5):
    sw, sh = im.size
    s = max(w / sw, h / sh)
    im = im.resize((round(sw * s), round(sh * s)), Image.LANCZOS)
    x = (im.width - w) // 2
    y = int((im.height - h) * cy)
    return im.crop((x, y, x + w, y + h))


def fit_font(fonts, fn, text, max_w, start):
    size = start
    while size > 20:
        f = fonts.get(fn, size)
        if f.getlength(text) <= max_w:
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


def draw_cover(W, H, content: Content, fonts: Fonts, world=None, hero_src=None) -> Image.Image:
    img = Image.new("RGB", (W, H), rgb(INK))
    d = ImageDraw.Draw(img)
    mx = int(W * 0.08)
    cream_muted = rgb(mix(CREAM, INK, 0.35))
    if world is None:
        n = len(content.worlds)
        bh = int(H * 0.035)
        for i, w in enumerate(content.worlds):
            pattern_band(img, (i * W // n, 0, (i + 1) * W // n, bh), w["pattern"], w["accent"], seed=i)
            pattern_band(img, (i * W // n, H - bh, (i + 1) * W // n, H), w["pattern"], w["accent"], seed=i + 9)
        y = int(H * 0.075)
        f_eb = fonts.get("IBMPlexMono-Regular.ttf", int(W * 0.0215))
        tracked(d, (mx, y), content.site["eyebrow"].upper(), f_eb, cream_muted, W * 0.0035)
        f_t = fit_font(fonts, "Alegreya-Bold.ttf", content.site["title"], W - 2 * mx, int(W * 0.2))
        y += int(H * 0.025)
        d.text((mx - W * 0.006, y), content.site["title"], font=f_t, fill=rgb(PAPER))
        y = int(y + f_t.size * 1.12)
        f_s = fonts.get("Alegreya-Italic.ttf", int(W * 0.04))
        d.text((mx, y), "Four parallel worlds, each seen in 2035", font=f_s, fill=rgb(CREAM))
        top, bot = int(H * 0.33), int(H * 0.925)
        gap = int(H * 0.012)
        sh = (bot - top - gap * (n - 1)) // n
        f_n = fonts.get("Alegreya-Bold.ttf", int(W * 0.05))
        f_u = fonts.get("AlegreyaSans-Regular.ttf", int(W * 0.026))
        for i, w in enumerate(content.worlds):
            yy = top + i * (sh + gap)
            hero = Image.open(hero_src[w["id"]]).convert("RGB")
            img.paste(cover_crop(hero, W - mx, sh, 0.45), (mx, yy))
            d.rectangle([mx - int(W * 0.022), yy, mx - int(W * 0.008), yy + sh], fill=rgb(w["accent"]))
            # scrim and label
            sc = Image.new("L", (W - mx, sh), 0)
            sd = ImageDraw.Draw(sc)
            for k in range(int(sh * 0.7)):
                sd.line([0, sh - k, W, sh - k], fill=int(225 * (1 - k / (sh * 0.7)) ** 1.3))
            img.paste(Image.new("RGB", sc.size, rgb(INK)), (mx, yy), sc)
            tx = mx + int(W * 0.03)
            ty = yy + sh - int(W * 0.03) - f_u.size - int(f_n.size * 1.05)
            d.text((tx, ty), w["name"], font=f_n, fill=rgb(PAPER))
            d.text((tx, ty + int(f_n.size * 1.08)), w["universe"], font=f_u, fill=rgb(mix(w["accent"], "#FFFFFF", 0.6)))
        return img
    # one world
    i = next(k for k, w in enumerate(content.worlds) if w["id"] == world["id"])
    acc = world["accent"]
    acc_l = mix(acc, "#FFFFFF", 0.42)
    pattern_band(img, (0, 0, W, int(H * 0.085)), world["pattern"], acc, seed=i)
    pattern_band(img, (0, H - int(H * 0.03), W, H), world["pattern"], acc, seed=i + 5)
    y = int(H * 0.125)
    f_eb = fonts.get("IBMPlexMono-Regular.ttf", int(W * 0.0215))
    tracked(d, (mx, y), f"{content.site['title'].upper()}  ·  WORLD {i + 1} OF {len(content.worlds)}", f_eb, cream_muted, W * 0.0035)
    y += int(H * 0.03)
    f_t = fit_font(fonts, "Alegreya-Bold.ttf", world["name"], W - 2 * mx, int(W * 0.2))
    d.text((mx - W * 0.006, y), world["name"], font=f_t, fill=rgb(PAPER))
    y = int(y + f_t.size * 1.1)
    f_u = fonts.get("Alegreya-Italic.ttf", int(W * 0.05))
    d.text((mx, y), f"{world['universe']}, in 2035", font=f_u, fill=rgb(acc_l))
    hy = int(H * 0.40)
    hh = int(W * 9 / 16)
    hero = Image.open(hero_src).convert("RGB")
    img.paste(cover_crop(hero, W, hh), (0, hy))
    d.rectangle([0, hy + hh, W, hy + hh + int(H * 0.006)], fill=rgb(acc))
    y = hy + hh + int(H * 0.04)
    tp = world["turning_point"]
    f_y = fonts.get("Alegreya-Bold.ttf", int(W * 0.075))
    f_tp = fonts.get("Alegreya-Regular.ttf", int(W * 0.034))
    x = mx
    if tp.get("year"):
        d.text((mx, y - W * 0.012), str(tp["year"]), font=f_y, fill=rgb(acc_l))
        x = mx + d.textlength(str(tp["year"]), font=f_y) + W * 0.035
    for k, line in enumerate(wrap(d, tp["text"], f_tp, W - x - mx)[:4]):
        d.text((x, y + k * f_tp.size * 1.3), line, font=f_tp, fill=rgb(CREAM))
    f_ft = fonts.get("AlegreyaSans-Regular.ttf", int(W * 0.024))
    t = content.site["eyebrow"]
    d.text(((W - d.textlength(t, font=f_ft)) / 2, H - int(H * 0.075)), t, font=f_ft, fill=cream_muted)
    return img


# ================================================================ book model
class Doc:
    """One reading unit: one XHTML file in the EPUB, one page-run in the print edition."""

    def __init__(self, name, title, body, kind, etype=None, world=None, head=None, cls=""):
        self.name, self.title, self.body, self.kind = name, title, body, kind
        self.etype, self.world, self.cls = etype, world, cls
        self.head = head or ("", "")  # running heads (verso, recto) for print


class Book:
    def __init__(self, content: Content, bid: str, worlds: list, figsizes: dict):
        self.c, self.id, self.worlds, self.fs = content, bid, worlds, figsizes
        self.whole = len(worlds) == len(content.worlds)
        self.docs: list[Doc] = []
        self.toc = []  # [(title, target, [children])]
        self.used_figs: list[str] = []
        self.fig_where = {}  # fid -> (world, chapter title, section title)
        site = content.site
        if self.whole:
            self.title, self.subtitle = site["title"], site["eyebrow"]
        else:
            w = worlds[0]
            self.title, self.subtitle = f"{site['title']}: {w['name']}", f"Civilisation design: {w['universe']}, in 2035"
        self.ident = "urn:uuid:" + str(uuid.uuid5(uuid.NAMESPACE_URL, f"https://four-suns/ebook/{bid}"))

    # ---------------------------------------------------------------- pieces
    def figure(self, w, fid, where):
        f = self.c.figs[fid]
        self.used_figs.append(fid)
        self.fig_where[fid] = where
        _, (iw, ih) = self.fs[fid]
        cells = ""
        if f.get("cells"):
            cols = f.get("cols") or 3
            txt = any(c.get("text") for c in f["cells"])   # reader captions from content/panels/<wid>.json
            cells = (f'<ol class="cells c{cols}{" tx" if txt else ""}">' + "".join(
                f'<li><span class="n">{c["n"]}</span> <span class="cl">{esc(c["label"])}</span>'
                + (f'<span class="sep">: </span><span class="ct">{esc(c["text"])}</span>' if c.get("text") else "") + "</li>"
                for c in f["cells"]) + "</ol>")
        made = f.get("credits", {}).get("made_with", "")
        src = '<span class="fm">Drawn in code.</span>' if made == "drawn in code" else ""
        cap = f.get("caption") or ""
        return (f'<figure class="fig f-{f["form"]}" id="{fid}"><div class="im"><img src="images/{fid}.jpg" alt="{esc(f["alt"])}" '
                f'width="{iw}" height="{ih}"/></div><figcaption><span class="ft">{esc(f["title"])}</span>'
                + (f'<span class="fc">{esc(cap)}</span>' if cap and cap != f["title"] else "") + src + cells
                + "</figcaption></figure>")

    def lf_ref(self, w, lid):
        x = w["lf"][lid]
        tid = f"{w['id']}-lf-{lid}"
        return (f'<aside class="lfref" epub:type="tip"><span class="eb">Long-form entry</span> <a href="@@{tid}">{esc(x["title"])}</a>'
                f'@@PN:{tid}@@ <span class="lfl">{esc(x.get("lead", ""))}</span></aside>')

    def grades_block(self, w):
        n = w["canon_notes"]
        o = ['<div class="canon">']
        o.append('<h3>Canon notes</h3><dl class="kinds">')
        names = {"attested": "Attested (real)", "invented": "Invented (this world)"}
        for k, v in n.items():
            o.append(f"<dt>{esc(names.get(k, k.capitalize()))}</dt><dd>{esc(v)}</dd>")
        o.append("</dl>")
        gs = w.get("grades_summary") or {}
        if gs.get("items"):
            o.append('<h3>Expert panel grades</h3><div class="tw"><table class="grades"><thead><tr><th>Item</th><th>Grade</th>'
                     '<th>Note</th></tr></thead><tbody>')
            o += [f'<tr><td>{esc(g["item"])}</td><td class="g">{esc(g["grade"])}</td><td>{esc(g["note"])}</td></tr>' for g in gs["items"]]
            o.append("</tbody></table></div>")
            if gs.get("fixes"):
                o.append('<p class="sm"><b>Fixes in hand.</b></p><ol class="fixes">' + "".join(f"<li>{esc(x)}</li>" for x in gs["fixes"]) + "</ol>")
        if w.get("review"):
            o.append('<h3>Review notes</h3><ul class="rev">' + "".join(
                f'<li><b>{"Works" if r["verdict"] == "good" else "To fix" if r["verdict"] == "fix" else "Drifted"}.</b> {esc(r["text"])}</li>'
                for r in w["review"]) + "</ul>")
        if w.get("missing"):
            o.append('<h3>Still to make, by priority</h3><ul class="miss">' + "".join(
                f'<li><b>{esc(m["priority"].capitalize())}:</b> {esc(m["item"])}' + (f'. <span class="sm">{esc(m["why"])}</span>' if m.get("why") else "") + "</li>"
                for m in w["missing"]) + "</ul>")
        if w.get("kit"):
            o.append('<h3>Kit status</h3><ul class="kit">' + "".join(
                f'<li>{"&#10003;" if k["done"] else "&#9675;"} {esc(k["item"])}{"" if k["done"] else " (to do)"}</li>' for k in w["kit"]) + "</ul>")
        return "".join(o) + "</div>"

    def section(self, w, sid, chapter_title, solo):
        s = w["secs"][sid]
        wid = w["id"]
        figs = [f for g in s.get("groups") or [] for f in g["figures"]]
        has = figs or s.get("body") or s.get("longform") or sid in ("history", "grades") or (sid == "dress" and w.get("people_note"))
        if not has:
            return None
        o = [f'<section class="sec" id="sec-{wid}-{sid}">']
        if not solo:
            o.append(f"<h2>{esc(s['title'])}</h2>")
        if s.get("body"):
            o.append(f'<div class="slead">{md(s["body"])}</div>')
        if sid == "history":
            tp = w["turning_point"]
            yr = f'<span class="yr">{tp["year"]}</span>' if tp.get("year") else ""
            o.append(f'<div class="turn">{yr}<p><span class="eb">Turning point</span> {esc(tp["text"])}</p></div>')
        if sid == "dress" and w.get("people_note"):
            o.append(f'<aside class="box dress"><p class="eb">The 2035 dress code</p><p>{esc(w["people_note"])}</p></aside>')
        if sid == "grades":
            o.append(self.grades_block(w))
        groups = s.get("groups") or []
        for g in groups:
            show = g["name"] and (len(groups) > 1 or g.get("lead"))
            o.append('<div class="grp">' + (f"<h3>{esc(g['name'])}</h3>" if show else "")
                     + (f'<p class="glead">{esc(g["lead"])}</p>' if g.get("lead") else "")
                     + "".join(self.figure(w, f, (w, chapter_title, s["title"])) for f in g["figures"]) + "</div>")
        for lid in s.get("longform") or []:
            o.append(self.lf_ref(w, lid))
        if s.get("to_make") and not s.get("textual"):
            o.append(f'<p class="tomake"><span class="eb">Still to make</span> {esc(" · ".join(s["to_make"]))}</p>')
        return "".join(o) + "</section>"

    # ---------------------------------------------------------------- docs
    def add(self, *a, **k):
        d = Doc(*a, **k)
        self.docs.append(d)
        return d

    def build(self):
        c, site = self.c, self.c.site
        # title page
        worlds_line = "".join(f'<li style="border-color:{w["accent"]}"><b>{esc(w["name"])}</b> <span>{esc(w["universe"])}</span></li>'
                              for w in self.worlds)
        if self.whole:
            tp = (f'<section epub:type="titlepage" class="titlepage"><p class="eb">{esc(site["eyebrow"])}</p><h1>{esc(site["title"])}</h1>'
                  f'<p class="sub">Four parallel worlds, seen in 2035</p><ul class="tworlds">{worlds_line}</ul>'
                  f'<p class="by">{esc(site["credits"][0]["text"])}</p></section>')
        else:
            w = self.worlds[0]
            tp = (f'<section epub:type="titlepage" class="titlepage w-{w["id"]}"><p class="eb">{esc(site["title"])} · {esc(site["eyebrow"])}</p>'
                  f'<h1>{esc(w["name"])}</h1><p class="sub">{esc(w["universe"])}, in 2035</p><ul class="tworlds">{worlds_line}</ul>'
                  f'<p class="by">{esc(site["credits"][0]["text"])}</p></section>')
        self.add("title.xhtml", "Title page", tp, "front", cls="front")
        # introduction
        cg = site["canon_general"]
        rows = "".join(f'<tr><td><b>{esc(w["name"])}</b><br/><span class="sm">{esc(w["universe"])}</span></td>'
                       f'<td>{esc(w["turning_point"].get("year") or "")}</td><td>{esc(w["turning_point"]["text"])}</td>'
                       f'<td>{esc(dict(w["infobox"]).get("Capital", ""))}</td></tr>' for w in self.worlds)
        intro = (f'<section epub:type="introduction" id="introduction"><h1>Introduction</h1><p class="big">{esc(site["intro"])}</p>'
                 f'<h2>The {"four worlds" if self.whole else "world in this book"}</h2><div class="tw"><table class="worlds"><thead><tr><th>World</th>'
                 f'<th>Year</th><th>Turning point</th><th>Capital</th></tr></thead><tbody>{rows}</tbody></table></div>'
                 f'<h2>Three kinds of statement</h2><p>{esc(cg["intro"])}</p><dl class="kinds">'
                 + "".join(f"<dt>{esc(k['name'])}</dt><dd>{esc(k['text'])}</dd>" for k in cg["kinds"])
                 + f'</dl><p class="note">{esc(cg["note"])}</p></section>')
        self.add("introduction.xhtml", "Introduction", intro, "front-matter", etype="introduction", head=(site["title"], "Introduction"))
        self.toc.append(("Introduction", "introduction", []))
        how = site.get("how_to_read_book") or (BOOK_HOW_TO_READ + site["how_to_read"][2:])  # content/ book variant first
        self.add("how-to-read.xhtml", "How to read this book",
                 '<section epub:type="preamble" id="how-to-read"><h1>How to read this book</h1><ol class="how">'
                 + "".join(f"<li>{esc(x)}</li>" for x in how) + "</ol></section>", "front-matter", head=(site["title"], "How to read this book"))
        self.toc.append(("How to read this book", "how-to-read", []))
        for w in self.worlds:
            self.build_world(w)
        self.build_glossary()
        self.build_figure_list()
        self.build_credits()

    def build_world(self, w):
        c, site = self.c, self.c.site
        wid = w["id"]
        i = next(k for k, x in enumerate(c.worlds) if x["id"] == wid)
        node = (f"{w['name']}: {w['universe']}", wid, [])
        self.toc.append(node)
        tp = w["turning_point"]
        yr = f'<span class="yr">{tp["year"]}</span>' if tp.get("year") else ""
        ib = list(w["infobox"]) + [["Central question", w["tension"]]]
        opener = (f'<section epub:type="part" class="part" id="{wid}"><div class="ptitle"><p class="eb">World {i + 1} of {len(c.worlds)}</p>'
                  f'<h1>{esc(w["name"])}</h1><p class="sub">{esc(w["universe"])}, in 2035</p>'
                  f'<div class="turn">{yr}<p><span class="eb">Turning point</span> {esc(tp["text"])}</p></div>'
                  f'<p class="wlead">{esc(w["lead"])}</p><p class="core">{esc(w["core"])}</p></div>'
                  f'<div class="glance" id="{wid}-glance"><h2>At a glance</h2><table class="infobox"><tbody>'
                  + "".join(f'<tr><th scope="row">{esc(k)}</th><td>{esc(v)}</td></tr>' for k, v in ib) + "</tbody></table>")
        if w.get("gaps"):
            opener += f'<p class="tomake"><span class="eb">Still to make</span> {esc(" · ".join(w["gaps"]))}</p>'
        ov = self.section(w, "overview", "Overview", solo=True) if "overview" in w["sections"] else ""
        fb = w["infobox_figures"].get("factboard")
        in_secs = {f for s in w["secs"].values() for g in s.get("groups") or [] for f in g["figures"]}
        extra = ""
        for key in ("factboard", "map"):
            fid = w["infobox_figures"].get(key)
            if fid and fid not in in_secs and fid in c.figs:
                extra += self.figure(w, fid, (w, "At a glance", "At a glance"))
        opener += "</div>" + (ov or "") + extra + "</section>"
        self.add(f"{wid}-00.xhtml", w["name"], opener, "part", world=w, head=(site["title"], w["name"]), cls="part")
        node[2].append(("At a glance", f"{wid}-glance", []))
        for ch in c.chapters:
            if ch["id"] == "overview":
                continue
            sids = [s for s in w["sections"] if w["secs"][s].get("chapter") == ch["id"]]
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
            head = (f'<header class="chead"><p class="eb">{esc(w["name"])} · {esc(w["universe"])}</p><h1>{esc(ch["title"])}</h1>'
                    + (f'<p class="clead">{esc(ch["lead"])}</p>' if ch.get("lead") else "") + "</header>")
            self.add(f"{wid}-{ch['id']}.xhtml", ch["title"], f'<section epub:type="chapter" class="chapter" id="{cid}">{head}{"".join(parts)}</section>',
                     "chapter", world=w, head=(f"{site['title']} · {w['name']}", ch["title"]))
            node[2].append((ch["title"], cid, subs))
        for n, lid in enumerate(w["longform"]):
            x = w["lf"][lid]
            tid = f"{wid}-lf-{lid}"
            letter = chr(ord("A") + n)
            body = (f'<section epub:type="appendix" class="appendix" id="{tid}"><header class="chead"><p class="eb">{esc(w["name"])} · Appendix {letter}</p>'
                    f'<h1>{esc(x["title"])}</h1>' + (f'<p class="clead">{esc(x["lead"])}</p>' if x.get("lead") else "")
                    + f'</header><div class="lf">{md(x["body"], shift_h1=True)}</div></section>')
            self.add(f"{wid}-appendix-{lid}.xhtml", x["title"], body, "appendix", world=w,
                     head=(f"{site['title']} · {w['name']}", f"Appendix {letter}: {x['title']}"), cls="appendix")
            node[2].append((f"Appendix {letter}: {x['title']}", tid, []))

    def build_glossary(self):
        site = self.c.site
        wids = [w["id"] for w in self.worlds]
        terms = [t for t in self.c.glossary if t["world"] in wids or t["world"] is None]
        byid = {t["id"]: t for t in self.c.glossary}
        o = ['<section epub:type="glossary" id="glossary"><h1>Glossary</h1>']
        groups = [(None, "General")] + [(w["id"], f"{w['name']} ({w['universe']})") for w in self.worlds]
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
        o = ['<section epub:type="loi" id="figures"><h1>List of figures</h1>']
        for w in self.worlds:
            fids = [f for f in self.used_figs if self.c.figs[f]["world"] == w["id"]]
            o.append(f'<h2>{esc(w["name"])}</h2><ol class="loi">')
            for fid in fids:
                f = self.c.figs[fid]
                _, ch, sec = self.fig_where[fid]
                where = sec if sec == ch else f"{ch}: {sec}"
                cap = f.get("caption") or ""
                o.append(f'<li><a href="@@{fid}">{esc(f["title"])}</a>@@PN:{fid}@@<span class="sm">{esc(cap)}'
                         f'{" · " if cap else ""}{esc(where)}</span></li>')
            o.append("</ol>")
        o.append("</section>")
        self.add("figures.xhtml", "List of figures", "".join(o), "back", head=(site["title"], "List of figures"), cls="figlist")
        self.toc.append(("List of figures", "figures", []))

    def build_credits(self):
        site = self.c.site
        n = len(self.used_figs)
        o = ['<section epub:type="colophon" id="credits"><h1>Credits</h1><dl class="credits">']
        o += [f"<dt>{esc(x['name'])}</dt><dd>{esc(x['text'])}</dd>" for x in site["credits"]]
        o.append("</dl><h2>This edition</h2>")
        o.append(f'<p>{n} figures. Images in this book are copies of the 4K masters at {FIG_EDGE} pixels on the long edge.</p>')
        o.append(f'<p>Built by <code>scripts/build_ebook.py</code> from the Four Suns content ({esc(site["schema"])}, generated '
                 f'{esc(site["generated"]["date"])}). Text set in Alegreya, Alegreya Sans and IBM Plex Mono, used under the SIL Open Font License 1.1.</p>')
        o.append("</section>")
        self.add("credits.xhtml", "Credits", "".join(o), "back", etype="colophon", head=(site["title"], "Credits"), cls="credits")
        self.toc.append(("Credits", "credits", []))


# ================================================================ CSS
def world_css(worlds, print_mode=False):
    o = []
    for w in worlds:
        a = w["accent"]
        ink = mix(a, "#000000", 0.25)
        tint = mix(a, "#FFFFFF", 0.9)
        p = f".w-{w['id']}"
        o.append(f"{p} .eb,{p} .chead .eb,{p} .ptitle .eb{{color:{ink}}}"
                 f"{p} .turn .yr{{color:{a}}}{p} .turn{{border-left-color:{a};background:{tint}}}"
                 f"{p} .sec>h2{{border-top-color:{a}}}{p} .chead{{border-bottom-color:{a}}}"
                 f"{p} .box,{p} .lfref{{border-left-color:{a}}}{p} .infobox th{{color:{ink}}}"
                 f"{p} .ptitle{{border-top-color:{a}}}{p} .cells .n{{background:{a}}}{p} .glance h2{{color:{ink}}}")
    return "\n".join(o)


BASE_CSS = """
html{font-size:100%}
body{font-family:"Alegreya",Georgia,serif;line-height:1.45;margin:0;color:#221D18}
h1,h2,h3,h4{font-family:"Alegreya",Georgia,serif;font-weight:700;line-height:1.15;page-break-after:avoid;break-after:avoid}
h1{font-size:2.1em;margin:0 0 .4em}
h2{font-size:1.45em;margin:1.6em 0 .5em}
h3{font-size:1.15em;margin:1.3em 0 .4em}
h4{font-size:1em;margin:1em 0 .3em}
p{margin:0 0 .65em}
a{color:inherit;text-decoration:underline;text-decoration-thickness:1px}
.eb{font-family:"IBM Plex Mono",Menlo,monospace;font-size:.68em;letter-spacing:.09em;text-transform:uppercase;color:#6C6257;font-weight:400}
.sm{font-size:.86em;color:#6C6257}
.sub{font-style:italic;font-size:1.25em;margin:0 0 1em;color:#4A4038}
code{font-family:"IBM Plex Mono",Menlo,monospace;font-size:.82em}
.titlepage{text-align:left;padding-top:3em}
.titlepage h1{font-size:3.4em;margin:.15em 0 .1em}
.titlepage .by{margin-top:2em;font-style:italic;color:#4A4038}
.tworlds{list-style:none;padding:0;margin:2em 0 0}
.tworlds li{border-left:6px solid #999;padding:.25em 0 .25em .7em;margin:0 0 .5em;font-family:"Alegreya Sans",sans-serif}
.tworlds li span{color:#6C6257}
.big{font-size:1.12em}
.kinds dt{font-weight:700;margin-top:.6em}
.kinds dd{margin:0 0 .2em 0}
.note{font-style:italic;color:#4A4038}
.how li{margin-bottom:.6em}
.chead{border-bottom:3px solid #999;margin:0 0 1.2em;padding-bottom:.6em}
.chead h1{margin:.2em 0 .2em}
.clead{font-style:italic;color:#4A4038;margin:0}
.ptitle{border-top:10px solid #999;padding-top:1.2em}
.ptitle h1{font-size:3em;margin:.1em 0 .05em}
.wlead{font-size:1.12em}
.core{font-style:italic}
.turn{border-left:6px solid #999;background:#F4EFE7;padding:.6em .9em;margin:1em 0 1.2em}
.turn .yr{font-weight:700;font-size:2em;line-height:1;display:block;margin-bottom:.15em}
.turn p{margin:0}
.turn .eb{display:block}
table{border-collapse:collapse;width:100%;font-family:"Alegreya Sans",sans-serif;font-size:.86em;line-height:1.35}
th,td{text-align:left;vertical-align:top;padding:.3em .5em .3em 0;border-bottom:1px solid #DCD0BE}
thead th{border-bottom:1.5px solid #6C6257;font-weight:700}
.tw{margin:.8em 0 1.2em}
.infobox th{font-family:"IBM Plex Mono",Menlo,monospace;font-weight:400;font-size:.78em;letter-spacing:.06em;text-transform:uppercase;width:28%;padding-top:.45em}
.glance table{margin-bottom:1.4em}
.grades td.g{font-weight:700;white-space:nowrap}
.sec>h2{border-top:2px solid #999;padding-top:.4em}
.chead+.sec>h2{border-top:none;padding-top:0}
.slead{font-size:1.04em}
.glead{font-style:italic;color:#4A4038}
.box,.lfref{border-left:4px solid #999;padding:.5em .9em;margin:1em 0;background:#F7F3EC;font-family:"Alegreya Sans",sans-serif;font-size:.92em}
.box .eb{margin:0 0 .3em}
.lfref .eb{display:block}
.lfref a{font-family:"Alegreya",Georgia,serif;font-weight:700;font-size:1.08em}
.lfref .lfl{display:block;color:#4A4038;margin-top:.2em}
.tomake{font-family:"Alegreya Sans",sans-serif;font-size:.86em;color:#6C6257;font-style:italic}
figure.fig{margin:1.2em 0 1.6em;page-break-inside:avoid;break-inside:avoid}
figure.fig .im{margin:0;line-height:0}
figure.fig img{width:100%;height:auto;display:block}
figcaption{font-family:"Alegreya Sans",sans-serif;font-size:.84em;line-height:1.3;margin-top:.45em;color:#3A322B}
figcaption .ft{font-weight:700;color:#221D18}
figcaption .fc{margin-left:.35em}
figcaption .fc::before{content:"· ";color:#9A8F82}
figcaption .fm{margin-left:.35em;color:#6C6257;font-style:italic}
ol.cells{list-style:none;padding:0;margin:.35em 0 0;font-size:.92em;color:#4A4038}
ol.cells li{display:inline-block;vertical-align:top;margin:0 .2em .15em 0;width:32%}
ol.cells.c2 li{width:48%}
ol.cells.tx li{display:block;width:auto;margin:0 0 .35em}
ol.cells .cl{font-weight:700;color:#221D18}
ol.cells.tx .sep{display:none}
ol.cells .ct{display:block;margin-left:1.6em;color:#4A4038}
ol.cells .n{display:inline-block;min-width:1.25em;text-align:center;font-size:.8em;font-weight:700;color:#fff;background:#6C6257;border-radius:.6em;margin-right:.25em;line-height:1.35}
.lf .lf-h1{font-family:"Alegreya Sans",sans-serif;font-size:.86em;color:#6C6257;font-style:italic}
.lf h2{font-size:1.3em}
.lf h3{font-size:1.08em}
.lf ul,.lf ol{padding-left:1.3em}
.lf li{margin-bottom:.3em}
.gloss dt{font-weight:700;margin-top:.7em}
.gloss dd{margin:0 0 .2em 0}
.see{font-style:italic;color:#6C6257}
ol.loi{padding-left:1.4em}
ol.loi li{margin-bottom:.35em}
ol.loi .sm{display:block}
.credits dt{font-weight:700;margin-top:.7em}
.credits dd{margin:0}
.rev li,.miss li,.fixes li{margin-bottom:.35em}
.kit{list-style:none;padding:0}
nav#toc ol{list-style:none;padding-left:0}
nav#toc ol ol{padding-left:1.2em;font-size:.95em}
nav#toc li{margin:.25em 0}
nav#toc>ol>li{margin-top:.6em}
nav#toc a{text-decoration:none}
nav[epub|type~="landmarks"]{display:none}
"""

EPUB_EXTRA = """
@namespace epub "http://www.idpf.org/2007/ops";
body{padding:0 2%}
.cover{margin:0;padding:0;text-align:center}
.cover svg{height:100%;width:100%}
"""

PRINT_CSS = """
@page{size:A4;margin:21mm 17mm 22mm 17mm;
  @bottom-center{content:counter(page);font-family:"Alegreya Sans",sans-serif;font-size:8.5pt;color:#6C6257}}
@page :left{margin-left:17mm;margin-right:21mm}
@page :right{margin-left:21mm;margin-right:17mm}
@page :blank{@bottom-center{content:none}}
@page cover{margin:0;@bottom-center{content:none}}
@page front{@bottom-center{content:none}}
html{font-size:10.4pt}
body{background:#fff;-webkit-print-color-adjust:exact;print-color-adjust:exact;hyphens:auto;-webkit-hyphens:auto}
.doc{break-before:page}
.blankpage{height:1px}
.coverdoc{position:relative}
.coverdoc .marks{position:absolute;top:0;left:0;width:1px;height:1px;overflow:hidden}
.doc.coverdoc{page:cover;break-before:auto}
.doc.coverdoc img{display:block;width:210mm;height:297mm;object-fit:cover}
.doc.front{page:front}
p,li,dd{orphans:2;widows:2}
.slead p,.lf p,.how li,.big,.wlead,.core,.kinds dd{text-align:justify}
.slead,.lf>p,.lf>ul,.lf>ol,.lf>h2,.lf>h3,.lf>h4,.glead,.clead,.kinds,.how,.note,.big,p.lead{max-width:136mm}
.chead{margin-top:18mm}
.chead h1{font-size:27pt}
.part .ptitle{margin-top:34mm;min-height:200mm}
.part .ptitle h1{font-size:46pt}
.part .ptitle .wlead,.part .ptitle .core{max-width:136mm}
.part .glance{break-before:page}
.part .glance h2{margin-top:0;font-size:15pt}
.part .glance table{margin-bottom:6mm}
.chead+.sec>h2{margin-top:4mm}
h2{font-size:15.5pt}
.sec>h2{margin-top:9mm}
figure.fig{margin:4mm 0 6mm}
figcaption{font-size:8.6pt}
ol.cells{display:grid;grid-template-columns:repeat(3,1fr);column-gap:3mm;row-gap:.4mm}
ol.cells.c2{grid-template-columns:repeat(2,1fr)}
ol.cells li{width:auto;margin:0}
ol.cells.tx{font-size:7.8pt;row-gap:1.2mm;line-height:1.28}
ol.cells.tx li{margin:0;break-inside:avoid}
ol.cells.tx .ct{margin-left:0}
.titlepage{padding-top:52mm}
.titlepage .eb{font-size:9pt}
.titlepage h1{font-size:68pt;margin-top:3mm}
.titlepage .sub{font-size:17pt}
.titlepage .tworlds{margin-top:16mm}
.titlepage .tworlds li{font-size:13pt;border-left-width:8px;padding:1.2mm 0 1.2mm 4mm;margin-bottom:3mm}
.titlepage .by{font-size:11pt;max-width:120mm;margin-top:22mm}
.ver{font-family:"Alegreya Sans",sans-serif;font-size:8.5pt;color:#6C6257;position:absolute;bottom:0}
.tw{break-inside:auto}
tr{break-inside:avoid}
.lf table{font-size:8.2pt}
.grades{font-size:8pt}
.glossary dl.gloss,.figlist ol.loi{columns:2;column-gap:8mm}
.gloss dt{break-after:avoid}
.gloss dd{break-inside:avoid}
ol.loi li{break-inside:avoid;font-size:9pt}
.pn{display:inline-block;min-width:2.4em;text-align:right;font-family:"Alegreya Sans",sans-serif;font-variant-numeric:tabular-nums;margin-left:.4em;color:#4A4038}
.lfref .pn::before{content:"p. ";color:#6C6257}
.lfref .pn{min-width:0;text-align:left}
nav.ptoc ol{list-style:none;padding:0;margin:0}
nav.ptoc>ol>li{margin:4.5mm 0 1mm;break-inside:avoid}
ol.loi a,.lfref a,.see a{text-decoration:none}
nav.ptoc li a{display:flex;align-items:baseline;text-decoration:none}
nav.ptoc li a .t{flex:none;max-width:85%}
nav.ptoc li a .dots{flex:1;border-bottom:1px dotted #B8AC9C;margin:0 2mm;transform:translateY(-1mm)}
nav.ptoc>ol>li>a{font-weight:700;font-size:11.5pt}
nav.ptoc ol ol{padding-left:6mm;font-size:9.8pt}
nav.ptoc ol ol li{margin:.6mm 0}
nav.ptoc .sw{display:inline-block;width:3mm;height:3mm;border-radius:50%;margin-right:2mm}
.ptoc-wrap{columns:1}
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
    for d in docs:
        def href(m):
            tid = m.group(1)
            if tid not in where:
                raise SystemExit(f"unresolved link @@{tid} in {d.name}")
            if mode == "print":
                return f'href="#{tid}"'
            return f'href="{where[tid] if where[tid] != d.name else ""}#{tid}"'
        b = re.sub(r'href="@@([^"]+)"', href, d.body)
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
        for fam, wt, st, fn in FACES:
            shutil.copy(fontdir / fn, oebps / "fonts" / fn)
            manifest.append((f"font-{slug(fn)}", f"fonts/{fn}", "font/ttf", None))
            ff += f'@font-face{{font-family:"{fam}";font-weight:{wt};font-style:{st};src:url("../fonts/{fn}")}}\n'
    (oebps / "css" / "book.css").write_text(ff + EPUB_EXTRA + BASE_CSS + world_css(book.worlds))
    manifest.append(("css", "css/book.css", "text/css", None))
    # images
    for fid in dict.fromkeys(book.used_figs):
        shutil.copy(book.fs[fid][0], oebps / "images" / f"{fid}.jpg")
        manifest.append((f"img-{fid}", f"images/{fid}.jpg", "image/jpeg", None))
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
    date = site["generated"]["date"]
    meta = [f'<dc:identifier id="bookid">{book.ident}</dc:identifier>',
            f'<dc:title id="t1">{esc(book.title)}</dc:title><meta refines="#t1" property="title-type">main</meta>',
            f'<dc:title id="t2">{esc(book.subtitle)}</dc:title><meta refines="#t2" property="title-type">subtitle</meta>',
            f"<dc:language>{LANG}</dc:language>",
            f"<dc:date>{date}</dc:date>",
            f'<meta property="dcterms:modified">{date}T00:00:00Z</meta>',
            f"<dc:description>{esc(site['intro'])}</dc:description>",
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

    pdir = BUILD / "print"
    if pdir.exists():
        shutil.rmtree(pdir)
    (pdir / "images").mkdir(parents=True)
    for fid in dict.fromkeys(book.used_figs):
        dst = pdir / "images" / f"{fid}.jpg"
        try:
            os.link(book.fs[fid][0], dst)
        except OSError:
            shutil.copy(book.fs[fid][0], dst)
    cover_img.save(pdir / "images" / "cover.jpg", "JPEG", quality=90)
    ff = ""
    if fontdir:
        for fam, wt, st, fn in FACES:
            ff += f'@font-face{{font-family:"{fam}";font-weight:{wt};font-style:{st};src:url("{(fontdir / fn).as_uri()}")}}\n'
    bodies, where = resolve_links(book.docs, "print")
    # printed contents: parts and chapters (2 levels) with page numbers
    def ptoc(items, lvl=1):
        o = "<ol>"
        for t, tid, kids in items:
            sw = ""
            w = next((w for w in book.worlds if w["id"] == tid), None)
            if w:
                sw = f'<span class="sw" style="background:{w["accent"]}"></span>'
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
            hs = 'font-family:"Alegreya Sans",sans-serif;font-size:8pt;color:#6C6257;letter-spacing:.02em'
            page_css.append(f"@page {pg}:left{{@top-left{{content:{q(v)};{hs}}}}}@page {pg}:right{{@top-right{{content:{q(r)};{hs}}}}}")
        recto = d.kind in ("part", "front") or d.etype == "introduction" or d.cls in ("glossary",)
        cls = " ".join(x for x in ["doc", d.cls, f"w-{d.world['id']}" if d.world else ""] if x)
        parts.append((f'<div class="{cls}" style="page:{pg}">{bodies[d.name]}</div>', recto))
        if d.name == "title.xhtml":
            parts.append(('<div class="doc front" style="page:front"><nav class="ptoc" id="contents"><h1>Contents</h1>'
                          + ptoc(book.toc) + "</nav></div>", True))
    page_css.append("@page front:left{@top-left{content:none}}@page front:right{@top-right{content:none}}")
    page_css.append("@page blank{@top-left{content:none}@top-right{content:none}@bottom-center{content:none}}")
    head = (f'<!DOCTYPE html><html lang="{LANG}"><head><meta charset="utf-8"/><title>{esc(book.title)}</title><style>\n{ff}{BASE_CSS}\n'
            f'{PRINT_CSS}\n{world_css(book.worlds, True)}\n' + "\n".join(page_css) + "\n</style></head><body>\n")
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
    ap.add_argument("--java", default=os.environ.get("FOUR_SUNS_JAVA", "java"))
    ap.add_argument("--epubcheck", default=os.environ.get("EPUBCHECK_JAR"))
    a = ap.parse_args()

    OUT.mkdir(exist_ok=True)
    BUILD.mkdir(exist_ok=True)
    content = Content()
    print(f"content: {len(content.worlds)} worlds, {len(content.figs)} figures, {len(content.glossary)} glossary terms")
    figsizes = derive_figures(content)

    books = [Book(content, "four-suns", content.worlds, figsizes)]
    if not a.no_worlds:
        books += [Book(content, f"four-suns-{w['id']}", [w], figsizes) for w in content.worlds]
    for b in books:
        b.build()
    chars = "".join(re.sub(r"<[^>]+>", "", d.body) for d in books[0].docs) + "".join(
        x["name"] + x["universe"] for x in content.worlds) + content.site["eyebrow"].upper()
    fontdir = ensure_fonts(html.unescape(chars))
    fonts = Fonts((CACHE / "fonts" / "static") if fontdir else None)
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
        print(f"  {out.name}: {out.stat().st_size / 1e6:.1f} MB, {len(set(b.used_figs))} figures, {len(b.docs) + 2} XHTML files, "
              f"structural errors: {len(errs)}" + (f", epubcheck exit {ec[0]}" if ec else ""))
        for e in errs[:20]:
            print("    !", e)
        if ec and ec[1]:
            print("    " + ec[1].replace("\n", "\n    ")[:4000])
    if not a.no_pdf:
        b = books[0]
        cov = draw_cover(1654, 2339, content, fonts, None, heroes)
        pdf = OUT / "four-suns.pdf"
        print("  printing PDF (two passes) ...")
        npages, missing, moved = build_print(b, fontdir, cov, pdf)
        print(f"  {pdf.name}: {pdf.stat().st_size / 1e6:.1f} MB, {npages} pages, unresolved page refs: {len(missing)}, moved after fill: {len(moved)}")
        for m in missing[:10]:
            print("    ! no page for", m)
    bad = any(r[2] for r in results) or any(r[3] and r[3][0] != 0 for r in results)
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
