"""Shared look for the Haudenosaunee encyclopedia plates (council, transit, divergence, calendar).

Same palette, bead-row border, sign cells and panel heads as the city fact board (factboard_haud.py); Arial type.
Output: renders/current/haudenosaunee/<kind>.jpg, 3840x2160, JPEG q92. Text is allowed: these are code-drawn plates.
"""
import os
import sys

from PIL import Image

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from factboard_common import Canvas, W, H, K, panel, mix  # noqa: E402,F401
from factboard_haud import (sign, bead_row, bead_num, bead_w, PURPLE, WHITE, TAN, FOREST, OXBLOOD, NAVY,  # noqa: E402,F401
                            BLUE, RED, YELLOW, GREEN, PINK, OLIVE, INK, GREY, BG, PANEL, GRID, FROST, PAL)

ROOT = os.path.abspath(os.path.join(HERE, '..', '..'))
OUTDIR = os.path.join(ROOT, 'renders', 'current', 'haudenosaunee')

# nation colours, as on the fact board's language panel
NATION = {'Onondaga': PURPLE, 'Mohawk': BLUE, 'Seneca': GREEN, 'Oneida': RED, 'Cayuga': YELLOW}
BODY = 36          # body text (min 34 at 3840 wide)
SMALL = 34


def new_canvas():
    return Canvas(BG, 'arial')


def header(c, key, title, sub):
    bead_row(c, 0, 22)
    sign(c, key, 56, 48, 136)
    c.text(224, 108, title, 92, True, PURPLE, anchor='lm')
    c.text(228, 172, sub, 38, False, GREY, anchor='lm')


def footer(c, text):
    c.text(60, H - 66, text, SMALL, False, GREY, anchor='lm')
    bead_row(c, H - 22, 22)


def wrap(c, text, size, maxw, bold=False):
    out = []
    for para_ in text.split('\n'):
        words, line = para_.split(' '), ''
        for w_ in words:
            t = (line + ' ' + w_).strip()
            if c.tw(t, size, bold) <= maxw or not line:
                line = t
            else:
                out.append(line)
                line = w_
        out.append(line)
    return out


def para(c, x, y, text, size=BODY, maxw=800, bold=False, fill=INK, lh=1.3, anchor='la'):
    """Wrapped paragraph; returns the y under the last line."""
    for ln in wrap(c, text, size, maxw, bold):
        c.text(x, y, ln, size, bold, fill, anchor=anchor)
        y += size * lh
    return y


def bullet(c, x, y, text, size=BODY, maxw=800, fill=INK, dot=PURPLE, bold_lead=None):
    """A square-bullet paragraph; bold_lead is drawn bold before the text on the first line."""
    c.rect(x, y + size * 0.36, x + size * 0.36, y + size * 0.72, fill=dot)
    tx = x + size * 0.8
    if bold_lead:
        lw = c.tw(bold_lead + ' ', size, True)
        c.text(tx, y, bold_lead, size, True, fill)
        lines = wrap(c, text, size, maxw - size * 0.8 - lw)
        first = lines[0]
        c.text(tx + lw, y, first, size, False, fill)
        rest = ' '.join(lines[1:])
        y += size * 1.3
        if rest:
            y = para(c, tx, y, rest, size, maxw - size * 0.8, fill=fill)
        return y
    return para(c, tx, y, text, size, maxw - size * 0.8, fill=fill)


def save(c, kind):
    os.makedirs(OUTDIR, exist_ok=True)
    out = c.im.resize((W, H), Image.LANCZOS).convert('RGB')
    p = os.path.join(OUTDIR, kind + '.jpg')
    out.save(p, quality=92)
    print('saved', p)
    return p
