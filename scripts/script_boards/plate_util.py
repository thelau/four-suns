"""plate_util: palette and text helpers for the Mexica encyclopedia plates (divergence, calendar, fedboard).

Shares the palette and type scale of factboard_mexica.py so the plates sit next to the city fact board.
"""
import os
import sys

from PIL import Image

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from factboard_common import Canvas, W, H, K, mix  # noqa: E402,F401

ROOT = os.path.abspath(os.path.join(HERE, '..', '..'))
GL = os.path.join(ROOT, 'canon', 'mexica', 'glyphs')
DST = os.path.join(ROOT, 'renders', 'current', 'mexica')

RED, TURQ, CREAM, INK = (139, 46, 34), (38, 160, 150), (239, 229, 207), (27, 26, 24)
OCHRE, JADE, BROWN, STONE, PURPLE = (205, 150, 52), (70, 125, 80), (122, 78, 44), (178, 152, 120), (112, 48, 92)
GREY = (92, 86, 80)
PANEL = (248, 242, 227)
GRID = (214, 202, 176)
BLUE = (52, 84, 140)
PAL = dict(panel=PANEL, ink=INK, head=INK, headtxt=CREAM, headsub=(200, 190, 165))


def g(name):
    return os.path.join(GL, name + '.png')


def wrap(c, text, size, bold, maxw):
    """Greedy word wrap; returns list of lines."""
    out = []
    for para in text.split('\n'):
        words = para.split(' ')
        line = ''
        for w_ in words:
            t = (line + ' ' + w_).strip()
            if c.tw(t, size, bold) <= maxw or not line:
                line = t
            else:
                out.append(line)
                line = w_
        out.append(line)
    return out


def para(c, x, y, text, size, maxw, fill=INK, bold=False, lh=None):
    """Draw wrapped text from top-left; returns y after the block."""
    lh = lh or round(size * 1.22)
    for ln in wrap(c, text, size, bold, maxw):
        c.text(x, y, ln, size, bold, fill)
        y += lh
    return y


def fret_strip(c, y, h, band):
    src = Image.open(os.path.join(ROOT, 'canon', 'mexica', 'ornament_ref.png')).convert('RGB')
    sw, sh = src.size
    box = {'fret': (0, int(40 / 1080 * sh), sw, int(270 / 1080 * sh)),
           'eye': (0, int(716 / 1080 * sh), sw, int(790 / 1080 * sh))}[band]
    strip = src.crop(box)
    hh = c.s(h)
    ww = int(strip.width * hh / strip.height)
    strip = strip.resize((ww, hh), Image.LANCZOS)
    x = 0
    while x < W * K:
        c.im.paste(strip, (x, c.s(y)))
        x += ww


def save(c, kind):
    os.makedirs(DST, exist_ok=True)
    out = c.im.resize((W, H), Image.LANCZOS).convert('RGB')
    p = os.path.join(DST, kind + '.jpg')
    out.save(p, quality=92)
    print('saved', p)
    return p
