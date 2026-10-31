"""plates_maya_common: shared look for the Maya encyclopedia plates (aquifer, divergence, calendar).

Reuses the city fact board's palette, numerals and glyph tinting (factboard_maya.py) on the shared Canvas
(factboard_common.py, Arial, K supersampling). Text is allowed on these plates: they are code-drawn, not renders.
"""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from factboard_common import Canvas, W, H, K, mix  # noqa: E402,F401
from factboard_maya import (TURQ, RED, INDIGO, CREAM, MAIZE, JADE, INK, GREY, PANEL, GRID, PAL,  # noqa: E402,F401
                            maya_num, num_h, digits20, sign, stepped_row)

ROOT = os.path.abspath(os.path.join(HERE, '..', '..'))
OUTDIR = os.path.join(ROOT, 'renders', 'current', 'maya')
BODY = 36          # minimum body size on these plates (px at 3840 wide)
SMALL = 34


def wrap(c, text, size, width, bold=False):
    """Greedy word wrap measured with the real font."""
    out, line = [], ''
    for word in text.split(' '):
        t = (line + ' ' + word).strip()
        if c.tw(t, size, bold) <= width or not line:
            line = t
        else:
            out.append(line)
            line = word
    if line:
        out.append(line)
    return out


def para(c, x, y, text, size, width, bold=False, fill=INK, lh=1.28):
    """Draw wrapped text with its top at y; returns the y below the last line."""
    for ln in wrap(c, text, size, width, bold):
        c.text(x, y, ln, size, bold, fill)
        y += size * lh
    return y


def title_band(c, glyph, title, sub):
    stepped_row(c, 0, 22, [TURQ, RED])
    sign(c, glyph, 52, 50, 140, 140, INDIGO)
    c.text(236, 108, title, 92, True, INDIGO, anchor='lm')
    c.text(240, 172, sub, 36, False, GREY, anchor='lm')


def panel(c, x, y, w, h, title, sub=None):
    """Panel with a 56 px heading, as on the fact board (sub-heading 34 px)."""
    c.rect(x, y, x + w, y + h, fill=PANEL, outline=INK, w=3, r=14)
    c.rect(x, y, x + w, y + 84, fill=INDIGO, r=14)
    c.rect(x, y + 50, x + w, y + 84, fill=INDIGO)
    c.text(x + 28, y + 42, title, 56, True, CREAM, anchor='lm')
    if sub:
        tw = c.tw(title, 56, True)
        c.text(x + 28 + tw + 26, y + 46, sub, SMALL, False, (196, 206, 228), anchor='lm')
    return y + 84


def footer(c, text):
    c.text(60, H - 70, text, SMALL, False, GREY, anchor='lm')
    stepped_row(c, H - 22, 22, [RED, TURQ])


def save(c, kind):
    os.makedirs(OUTDIR, exist_ok=True)
    from PIL import Image
    out = c.im.resize((W, H), resample=Image.LANCZOS)
    path = os.path.join(OUTDIR, kind + '.jpg')
    out.convert('RGB').save(path, quality=92)
    print('saved', path)
    return path


def arrow(c, p0, p1, col, w=5, head=22):
    import math
    c.line([p0, p1], col, w)
    a = math.atan2(p1[1] - p0[1], p1[0] - p0[0])
    l, r = a + math.radians(150), a - math.radians(150)
    c.poly([p1, (p1[0] + head * math.cos(l), p1[1] + head * math.sin(l)),
            (p1[0] + head * math.cos(r), p1[1] + head * math.sin(r))], fill=col)

