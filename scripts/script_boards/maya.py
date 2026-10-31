#!/usr/bin/env python3
"""Maya League (2035) script and signage board, built in code.

Outputs
  canon/maya/script_board.png   3840x2160 reference board
  canon/maya/script_spec.json   sign inventory and usage rules
  canon/maya/glyphs/*.png       transparent single signs (512 px) for code-added signage

Every sign is a 2035 League type design built from geometric primitives on the structure of
real Classic/Postclassic signs (block grammar, cartouches, diagnostic elements). None is a
tracing of an inscription and none is a pseudo-glyph: every shape has one id and one reading.
Self-contained (Pillow only). Run:  <venv>/bin/python scripts/script_boards/maya.py
"""
import json
import math
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parents[2]
OUT = ROOT / 'canon' / 'maya'
GLY = OUT / 'glyphs'
SS = 4  # supersampling

PAL = {
    'turq': (79, 169, 188), 'red': (178, 70, 46), 'indigo': (43, 58, 103), 'cream': (237, 227, 207),
    'maize': (222, 174, 60), 'jade': (62, 142, 104), 'ink': (31, 31, 31), 'grey': (214, 214, 212),
    'stone': (201, 190, 170), 'mid': (110, 110, 105), 'white': (250, 247, 240),
}
HEX = {k: '#%02X%02X%02X' % v for k, v in PAL.items()}


# ----------------------------------------------------------------------------------- fonts
def _font_dir():
    try:
        import matplotlib
        return Path(matplotlib.get_data_path()) / 'fonts' / 'ttf'
    except Exception:
        return None


_FD = _font_dir()


def font(size, bold=False, italic=False):
    names = []
    if _FD:
        n = 'DejaVuSans' + {(False, False): '', (True, False): '-Bold', (False, True): '-Oblique',
                            (True, True): '-BoldOblique'}[(bold, italic)]
        names.append(str(_FD / (n + '.ttf')))
    names += ['/System/Library/Fonts/Supplemental/Arial Bold.ttf' if bold else
              '/System/Library/Fonts/Supplemental/Arial.ttf', '/System/Library/Fonts/Helvetica.ttc']
    for p in names:
        try:
            return ImageFont.truetype(p, size)
        except OSError:
            continue
    return ImageFont.load_default()


# ------------------------------------------------------------------ normalized mask drawing
class M:
    """Draw into a sub-box (x, y, w, h, pixels) of a supersampled L mask with 0..1 coords."""

    def __init__(self, d, x, y, w, h):
        self.d, self.x, self.y, self.w, self.h = d, x, y, w, h
        self.s = min(w, h)

    def sub(self, u0, v0, u1, v1):
        return M(self.d, self.x + u0 * self.w, self.y + v0 * self.h, (u1 - u0) * self.w, (v1 - v0) * self.h)

    def P(self, u, v):
        return (self.x + u * self.w, self.y + v * self.h)

    def sw(self, t):
        return max(1, int(round(t * self.s)))

    def rect(self, u0, v0, u1, v1, f=255, r=0.0):
        a, b = self.P(u0, v0), self.P(u1, v1)
        if r:
            self.d.rounded_rectangle([a, b], radius=r * self.s, fill=f)
        else:
            self.d.rectangle([a, b], fill=f)

    def frame(self, u0, v0, u1, v1, t=0.07, r=0.12, f=255):
        a, b = self.P(u0, v0), self.P(u1, v1)
        self.d.rounded_rectangle([a, b], radius=r * self.s, outline=f, width=self.sw(t))

    def dot(self, u, v, r, f=255):
        cx, cy = self.P(u, v)
        rr = r * self.s
        self.d.ellipse([cx - rr, cy - rr, cx + rr, cy + rr], fill=f)

    def ring(self, u, v, r, t=0.07, f=255):
        cx, cy = self.P(u, v)
        rr = r * self.s
        self.d.ellipse([cx - rr, cy - rr, cx + rr, cy + rr], outline=f, width=self.sw(t))

    def ell(self, u0, v0, u1, v1, f=255, t=None):
        a, b = self.P(u0, v0), self.P(u1, v1)
        if t:
            self.d.ellipse([a, b], outline=f, width=self.sw(t))
        else:
            self.d.ellipse([a, b], fill=f)

    def pie(self, u0, v0, u1, v1, a0, a1, f=255):
        self.d.pieslice([self.P(u0, v0), self.P(u1, v1)], a0, a1, fill=f)

    def poly(self, pts, f=255):
        self.d.polygon([self.P(*p) for p in pts], fill=f)

    def line(self, pts, t=0.07, f=255, caps=True):
        P = [self.P(*p) for p in pts]
        w = self.sw(t)
        self.d.line(P, fill=f, width=w, joint='curve')
        if caps:
            for (cx, cy) in (P[0], P[-1]):
                self.d.ellipse([cx - w / 2, cy - w / 2, cx + w / 2, cy + w / 2], fill=f)

    def arc(self, u, v, r, a0, a1, t=0.07, f=255, n=48):
        """circular arc (radius in min-scale units), angles in degrees, 0 = east, clockwise."""
        cx, cy = self.P(u, v)
        rr = r * self.s
        pts = [(cx + rr * math.cos(math.radians(a0 + (a1 - a0) * i / n)),
                cy + rr * math.sin(math.radians(a0 + (a1 - a0) * i / n))) for i in range(n + 1)]
        w = self.sw(t)
        self.d.line(pts, fill=f, width=w, joint='curve')
        for (px, py) in (pts[0], pts[-1]):
            self.d.ellipse([px - w / 2, py - w / 2, px + w / 2, py + w / 2], fill=f)

    def spiral(self, u, v, r, turns=2.0, t=0.07, f=255, a0=0):
        cx, cy = self.P(u, v)
        rr = r * self.s
        n = int(80 * turns)
        pts = []
        for i in range(n + 1):
            k = i / n
            a = math.radians(a0 + 360 * turns * k)
            pts.append((cx + rr * k * math.cos(a), cy + rr * k * math.sin(a)))
        w = self.sw(t)
        self.d.line(pts, fill=f, width=w, joint='curve')
        px, py = pts[-1]
        self.d.ellipse([px - w / 2, py - w / 2, px + w / 2, py + w / 2], fill=f)

    def wave(self, u0, u1, v, amp, periods=2, t=0.07, f=255):
        n = 60
        pts = [(u0 + (u1 - u0) * i / n, v + amp * math.sin(2 * math.pi * periods * i / n)) for i in range(n + 1)]
        self.line(pts, t, f)

    def petal(self, cx, cy, ang, length, width, f=255, t=None):
        pts = []
        for i in range(41):
            a = 2 * math.pi * i / 40
            x, y = length / 2 * math.cos(a) + length / 2, width / 2 * math.sin(a)
            ca, sa = math.cos(math.radians(ang)), math.sin(math.radians(ang))
            pts.append((cx + (x * ca - y * sa) * self.s / self.w, cy + (x * sa + y * ca) * self.s / self.h))
        if t:
            self.line(pts + [pts[0]], t, f, caps=False)
        else:
            self.poly(pts, f)


def stepped_tri(g, u0, v0, u1, v1, steps=3, f=255):
    """solid stepped triangle (the canon Puuc fret unit) in box."""
    w = (u1 - u0)
    h = (v1 - v0) / steps
    for i in range(steps):
        inset = w * i / (2 * steps)
        g.rect(u0 + inset, v1 - h * (i + 1), u1 - inset, v1 - h * i + 0.001, f)


# ======================================================================= the sign library
G = {}       # id -> draw(g)
INFO = {}    # id -> dict(kind, reading, meaning, construction)


def sign(sid, kind, reading, meaning, construction):
    def deco(fn):
        G[sid] = fn
        INFO[sid] = dict(kind=kind, reading=reading, meaning=meaning, construction=construction)
        return fn
    return deco


# ---------------------------------------------------------------- day-sign interiors (20)
DAYS = [('imix', "Imix", 'water lily, earth-water'), ('ik', "Ik'", 'wind, breath'),
        ('akbal', "Ak'bal", 'night, darkness'), ('kan', "K'an", 'ripe maize, yellow'),
        ('chikchan', 'Chikchan', 'serpent'), ('kimi', 'Kimi', 'death'), ('manik', "Manik'", 'deer, hand'),
        ('lamat', 'Lamat', 'Venus, star'), ('muluk', 'Muluk', 'jade, rain water'), ('ok', 'Ok', 'dog'),
        ('chuwen', 'Chuwen', 'monkey, craftsman'), ('eb', 'Eb', 'tooth, road'), ('ben', 'Ben', 'green maize stalk'),
        ('ix', 'Ix', 'jaguar'), ('men', 'Men', 'eagle, wise one'), ('kib', 'Kib', 'wax, shell'),
        ('kaban', 'Kaban', 'earth'), ('etznab', "Etz'nab", 'flint'), ('kawak', 'Kawak', 'storm, rain'),
        ('ajaw', 'Ajaw', 'lord, sun face')]


def d_imix(g):
    g.rect(0.12, 0.08, 0.88, 0.92, r=0.36)
    g.rect(0.12, 0.5, 0.88, 0.92)
    for v in (0.3, 0.5, 0.7):
        g.dot(0.3, v, 0.075, 0)
    g.rect(0.5, 0.42, 0.59, 0.93, 0)
    g.rect(0.68, 0.42, 0.77, 0.93, 0)


def d_ik(g):
    g.rect(0.12, 0.12, 0.88, 0.88, r=0.16)
    g.rect(0.26, 0.26, 0.74, 0.42, 0, r=0.03)
    g.rect(0.41, 0.4, 0.59, 0.8, 0, r=0.03)
    g.dot(0.27, 0.66, 0.06, 0)
    g.dot(0.73, 0.66, 0.06, 0)


def d_akbal(g):
    g.arc(0.3, 0.3, 0.15, 90, 400, 0.08)
    g.arc(0.7, 0.3, 0.15, 140, -170, 0.08)
    g.pie(0.12, 0.42, 0.88, 1.14, 180, 360)
    g.rect(0.12, 0.78, 0.88, 0.95)
    for u in (0.32, 0.5, 0.68):
        g.dot(u, 0.78, 0.065, 0)


def d_kan(g):
    a, b = 0.36, 0.64
    pts = [(a, 0.1), (b, 0.1), (b, a), (0.9, a), (0.9, b), (b, b), (b, 0.9), (a, 0.9), (a, b), (0.1, b), (0.1, a), (a, a), (a, 0.1)]
    g.line(pts, 0.075, caps=False)
    for (u, v) in ((0.25, 0.25), (0.75, 0.25), (0.25, 0.75), (0.75, 0.75)):
        g.dot(u, v, 0.055)
    g.dot(0.5, 0.5, 0.075)


def d_chikchan(g):
    g.poly([(0.5, 0.06), (0.94, 0.5), (0.5, 0.94), (0.06, 0.5)])
    for c in (-0.15, 0.15):          # u - v = c
        g.line([(c, 0.0), (1.0 + c, 1.0)], 0.05, 0, caps=False)
    for c in (0.85, 1.15):           # u + v = c
        g.line([(c, 0.0), (c - 1.0, 1.0)], 0.05, 0, caps=False)


def d_kimi(g):
    g.dot(0.3, 0.3, 0.12)
    g.dot(0.7, 0.7, 0.12)
    g.line([(0.76, 0.16), (0.24, 0.84)], 0.13)


def d_manik(g):
    g.rect(0.2, 0.46, 0.74, 0.9, r=0.12)
    for i, u in enumerate((0.22, 0.36, 0.5, 0.64)):
        g.rect(u, 0.12 + 0.04 * abs(i - 1.5), u + 0.1, 0.55, r=0.05)
    g.line([(0.7, 0.66), (0.86, 0.44)], 0.11)
    g.line([(0.28, 0.72), (0.62, 0.72)], 0.05, 0)


def d_lamat(g):
    g.line([(0.2, 0.2), (0.8, 0.8)], 0.1)
    g.line([(0.8, 0.2), (0.2, 0.8)], 0.1)
    for (u, v) in ((0.5, 0.16), (0.84, 0.5), (0.5, 0.84), (0.16, 0.5)):
        g.dot(u, v, 0.085)


def d_muluk(g):
    g.ring(0.5, 0.42, 0.29, 0.09)
    g.dot(0.5, 0.42, 0.1)
    g.dot(0.36, 0.86, 0.055)
    g.dot(0.64, 0.86, 0.055)


def d_ok(g):
    g.dot(0.4, 0.58, 0.28)
    g.rect(0.42, 0.5, 0.92, 0.82, r=0.1)
    g.poly([(0.16, 0.46), (0.24, 0.04), (0.5, 0.36)])
    g.dot(0.36, 0.54, 0.065, 0)
    g.line([(0.62, 0.72), (0.93, 0.72)], 0.045, 0, caps=False)
    g.dot(0.86, 0.58, 0.045, 0)


def d_chuwen(g):
    g.spiral(0.24, 0.22, 0.17, 1.6, 0.07, a0=180)
    g.ring(0.58, 0.6, 0.3, 0.075)
    g.dot(0.48, 0.52, 0.06)
    g.dot(0.7, 0.52, 0.06)
    g.pie(0.44, 0.58, 0.74, 0.88, 0, 180)


def d_eb(g):
    g.rect(0.14, 0.16, 0.86, 0.86, r=0.2)
    g.dot(0.38, 0.4, 0.09, 0)
    for u in (0.3, 0.44, 0.58, 0.72):
        g.rect(u, 0.66, u + 0.08, 0.76, 0)


def d_ben(g):
    g.rect(0.32, 0.36, 0.43, 0.9)
    g.rect(0.57, 0.36, 0.68, 0.9)
    g.rect(0.2, 0.3, 0.8, 0.42, r=0.03)
    g.poly([(0.38, 0.3), (0.5, 0.08), (0.62, 0.3)])


def d_ix(g):
    for (u, v) in ((0.5, 0.3), (0.29, 0.68), (0.71, 0.68)):
        g.ring(u, v, 0.16, 0.065)
        g.dot(u, v, 0.05)


def d_men(g):
    g.ell(0.12, 0.2, 0.72, 0.84)
    g.poly([(0.6, 0.3), (0.92, 0.48), (0.86, 0.74), (0.7, 0.62)])
    g.dot(0.42, 0.44, 0.075, 0)
    g.line([(0.2, 0.66), (0.56, 0.66)], 0.04, 0, caps=False)


def d_kib(g):
    g.spiral(0.5, 0.5, 0.38, 2.25, 0.075)


def d_kaban(g):
    g.arc(0.46, 0.44, 0.27, 60, 360, 0.11)
    g.dot(0.64, 0.82, 0.055)
    g.dot(0.78, 0.7, 0.055)
    g.dot(0.84, 0.86, 0.055)


def d_etznab(g):
    g.line([(0.5, 0.06), (0.9, 0.5), (0.5, 0.94), (0.1, 0.5), (0.5, 0.06)], 0.075, caps=False)
    g.line([(0.5, 0.18), (0.5, 0.82)], 0.06)
    g.line([(0.3, 0.38), (0.7, 0.62)], 0.06)
    g.line([(0.7, 0.38), (0.3, 0.62)], 0.06)


def d_kawak(g):
    for (u, v) in ((0.36, 0.28), (0.64, 0.28), (0.22, 0.48), (0.5, 0.48), (0.78, 0.48)):
        g.dot(u, v, 0.1)
    g.line([(0.2, 0.68), (0.2, 0.84), (0.8, 0.84), (0.8, 0.68)], 0.08)


def d_ajaw(g):
    g.dot(0.33, 0.36, 0.09)
    g.dot(0.67, 0.36, 0.09)
    g.ring(0.5, 0.7, 0.14, 0.08)


DAY_FN = dict(imix=d_imix, ik=d_ik, akbal=d_akbal, kan=d_kan, chikchan=d_chikchan, kimi=d_kimi, manik=d_manik,
              lamat=d_lamat, muluk=d_muluk, ok=d_ok, chuwen=d_chuwen, eb=d_eb, ben=d_ben, ix=d_ix, men=d_men,
              kib=d_kib, kaban=d_kaban, etznab=d_etznab, kawak=d_kawak, ajaw=d_ajaw)
DAY_CON = {
    'imix': 'round-topped block; three knocked-out dots down the left; two stems hanging from the base',
    'ik': "T-opening knocked out of a rounded block (the Classic Ik' T, kept negative and flanked by two breath dots so it never reads as a Latin T)",
    'akbal': 'two facing curls over a dark half-disc with three knocked-out dots',
    'kan': "outlined K'an cross with four seed dots in the corners and one at the centre (outline, never a solid first-aid cross)",
    'chikchan': 'solid diamond cut by a diagonal lattice (serpent scales)',
    'kimi': "two dots and a slash, the 'percent' death sign",
    'manik': 'raised hand: palm block, four fingers, thumb',
    'lamat': 'diagonal cross with four dots between the arms (Venus)',
    'muluk': 'jade ring with centre bead and two drops below',
    'ok': 'dog head: round skull, square snout, pointed ear; eye, nose and mouth knocked out',
    'chuwen': 'monkey: hair curl over a face ring with two eyes and a muzzle',
    'eb': 'jaw block with knocked-out eye and four teeth',
    'ben': 'two maize stems under a cross-band with a leaf tip',
    'ix': 'three jaguar rosettes (ring plus centre dot)',
    'men': 'eagle head with hooked beak, eye knocked out',
    'kib': 'two-and-a-quarter-turn spiral (shell, wax)',
    'kaban': 'open earth curl with three trailing dots',
    'etznab': 'flint lozenge with axis and cross-hatch',
    'kawak': 'grape cluster of five dots over a bracket (storm markings)',
    'ajaw': 'lord face: two eyes and a round mouth',
}
for i, (sid, nm, mean) in enumerate(DAYS):
    G['day_' + sid] = DAY_FN[sid]
    INFO['day_' + sid] = dict(kind='tzolkin_day', reading=nm, meaning=mean, number=i + 1,
                              construction=DAY_CON[sid] + '; inside the day cartouche (rounded frame on a three-lobe pedestal)')

# ---------------------------------------------------------------- core logograms
def kin(g):
    for (u, v) in ((0.5, 0.29), (0.71, 0.5), (0.5, 0.71), (0.29, 0.5)):
        g.dot(u, v, 0.2)
    g.dot(0.5, 0.5, 0.08, 0)


def sak(g, t=0.065):
    for k in range(5):
        a = -90 + 72 * k
        ca, sa = math.cos(math.radians(a)), math.sin(math.radians(a))
        g.petal(0.5 + 0.07 * ca * g.s / g.w, 0.5 + 0.07 * sa * g.s / g.h, a, 0.36, 0.2, t=t)
    g.dot(0.5, 0.5, 0.06)


def ha(g):
    g.line([(0.12, 0.92), (0.12, 0.42)], 0.07, caps=False)
    g.arc(0.5, 0.42, 0.38, 180, 360, 0.07)
    g.line([(0.88, 0.42), (0.88, 0.92)], 0.07, caps=False)
    for v in (0.42, 0.6, 0.78):
        g.wave(0.28, 0.76, v, 0.035, 1.5, 0.06)
    for v in (0.42, 0.6, 0.78):
        pass


def bih(g):
    g.line([(0.06, 0.18), (0.94, 0.18)], 0.06)
    g.line([(0.06, 0.82), (0.94, 0.82)], 0.06)
    for (u, v, s) in ((0.32, 0.6, 1), (0.66, 0.4, 1)):
        g.ell(u - 0.085, v - 0.12, u + 0.085, v + 0.12)
        for k, du in enumerate((-0.07, -0.025, 0.02, 0.06)):
            g.dot(u + du, v - 0.17 - 0.015 * (k == 1 or k == 2), 0.028)


def huun(g):
    g.rect(0.08, 0.18, 0.92, 0.84, r=0.08)
    for (u, v) in ((0.26, 0.34), (0.5, 0.31), (0.74, 0.35), (0.38, 0.52), (0.63, 0.53)):
        g.ring(u, v, 0.075, 0.035, 0)
        g.dot(u, v, 0.022, 0)
    g.rect(0.08, 0.66, 0.92, 0.69, 0)
    g.line([(0.14, 0.755), (0.86, 0.755)], 0.025, 0, caps=False)


def naah(g):
    g.rect(0.08, 0.16, 0.92, 0.29)
    g.rect(0.16, 0.29, 0.84, 0.88)
    pts = [(0.37, 0.89), (0.37, 0.62), (0.41, 0.62), (0.41, 0.53), (0.45, 0.53), (0.45, 0.44), (0.55, 0.44),
           (0.55, 0.53), (0.59, 0.53), (0.59, 0.62), (0.63, 0.62), (0.63, 0.89)]
    g.poly(pts, 0)


def ixim(g):
    g.ell(0.36, 0.08, 0.64, 0.74)
    for v in (0.2, 0.32, 0.44, 0.56):
        for u in (0.45, 0.55):
            g.dot(u, v, 0.03, 0)
    g.poly([(0.38, 0.62), (0.14, 0.38), (0.2, 0.62), (0.46, 0.92)])
    g.poly([(0.62, 0.62), (0.86, 0.38), (0.8, 0.62), (0.54, 0.92)])


def chen(g):
    g.rect(0.16, 0.18, 0.84, 0.88, r=0.24)
    g.rect(0.29, 0.1, 0.71, 0.76, 0, r=0.16)
    g.rect(0.29, 0.0, 0.71, 0.4, 0)
    g.rect(0.29, 0.62, 0.71, 0.77)
    for u in (0.38, 0.5, 0.62):
        g.line([(u - 0.03, 0.69), (u + 0.03, 0.69)], 0.025, 0, caps=False)


def tun(g):
    g.frame(0.06, 0.12, 0.94, 0.88, 0.065, 0.2)
    gi = g.sub(0.16, 0.16, 0.84, 0.86)
    d_kawak(gi)


def comb(g):
    """the ka 'fish fin' comb: quarter disc with teeth knocked out."""
    g.pie(0.08, 0.1, 1.5, 1.6, 180, 270)
    for a in (195, 215, 235, 255):
        cx, cy = 0.79, 0.85
        r0, r1 = 0.18, 0.9
        g.line([(cx + r0 * math.cos(math.radians(a)) * 0.98, cy + r0 * math.sin(math.radians(a))),
                (cx + r1 * math.cos(math.radians(a)), cy + r1 * math.sin(math.radians(a)))], 0.05, 0, caps=False)
    g.rect(0.0, 0.85, 1.0, 1.0, 0)


def katun(g):
    tun(g.sub(0.0, 0.3, 1.0, 1.0))
    comb(g.sub(0.12, 0.0, 0.46, 0.3))
    comb(g.sub(0.54, 0.0, 0.88, 0.3))


def ik_logo(g):
    d_ik(g)


logos = [
    ('KIN', kin, "K'IN", 'sun, day', "four-petal flower (solid quatrefoil) with knocked-out centre; Classic K'IN"),
    ('SAK', sak, 'SAK', 'white', 'five separate outlined plumeria petals round a dot; 2035 League form, ties SAK to the canon plumeria'),
    ('HA', ha, "HA'", 'water', 'arched water-lily frame with three wave lines; 2035 form of the Classic Imix/HA\' sign'),
    ('BIH', bih, 'BIH', 'road, sacbe', 'road band with two footprints; Postclassic codex road convention'),
    ('HUUN', huun, 'HUUN', 'book, paper', 'closed codex: jaguar-pelt cover (knocked-out rosettes) over a page-edge band'),
    ('NAAH', naah, 'NAAH', 'house, building', 'roof band over a wall with a knocked-out stepped corbel doorway'),
    ('IXIM', ixim, 'IXIM', 'maize', 'maize cob with knocked-out kernels and two husk leaves'),
    ('CHEN', chen, "CH'EN", 'well, cave, cenote', 'U-shaped stone well with LOW dark water (drought year)'),
    ('TUN', tun, 'TUN', 'stone; 360-day year', 'rounded stone frame enclosing the Kawak grape-cluster markings'),
    ('KATUN', katun, "K'ATUN", '20 tun (7,200 days)', 'TUN with a superfix of two ka combs'),
    ('IK', ik_logo, "IK'", 'wind, air, breath', 'the Ik\' day interior (negative T in a rounded block) without cartouche'),
]
for sid, fn, rd, mean, con in logos:
    sign(sid, 'logogram', rd, mean, con)(fn)


# ---------------------------------------------------------------- syllables (CV signs)
@sign('syl_a', 'syllable', 'a', 'vowel a; phonetic complement', 'rounded block with a knocked-out bar over three knocked-out dots')
def syl_a(g):
    g.rect(0.12, 0.14, 0.88, 0.86, r=0.2)
    g.rect(0.24, 0.32, 0.76, 0.42, 0, r=0.04)
    for u in (0.32, 0.5, 0.68):
        g.dot(u, 0.64, 0.065, 0)


@sign('syl_u', 'syllable', 'u', 'vowel u; "his, her, its"', 'bone bar with four knobbed ends and a knocked-out centre ring')
def syl_u(g):
    g.rect(0.18, 0.38, 0.82, 0.62, r=0.06)
    for (u, v) in ((0.16, 0.34), (0.16, 0.66), (0.84, 0.34), (0.84, 0.66)):
        g.dot(u, v, 0.12)
    g.ring(0.5, 0.5, 0.075, 0.035, 0)


@sign('syl_ka', 'syllable', 'ka', 'syllable ka', "comb / fish fin: quarter disc with knocked-out teeth (Classic ka)")
def syl_ka(g):
    comb(g)


@sign('syl_wa', 'syllable', 'wa', 'syllable wa', 'outlined dome with three strokes on a base bar')
def syl_wa(g):
    g.arc(0.5, 0.62, 0.38, 180, 360, 0.075)
    for u in (0.36, 0.5, 0.64):
        g.line([(u, 0.4), (u, 0.62)], 0.06)
    g.rect(0.08, 0.66, 0.92, 0.8, r=0.03)


@sign('syl_ha', 'syllable', 'ha', 'syllable ha', 'vertical bar block with three knocked-out rungs')
def syl_ha(g):
    g.rect(0.3, 0.08, 0.7, 0.92, r=0.1)
    for v in (0.3, 0.5, 0.7):
        g.rect(0.38, v - 0.03, 0.7, v + 0.03, 0)


@sign('syl_tsi', 'syllable', "ts'i", "syllable ts'i (from ts'i' 'dog')", 'the Ok dog head without cartouche')
def syl_tsi(g):
    d_ok(g)


@sign('syl_bi', 'syllable', "b'i", "syllable b'i", 'five-dot quincunx in a rounded frame')
def syl_bi(g):
    g.frame(0.1, 0.1, 0.9, 0.9, 0.07, 0.3)
    for (u, v) in ((0.32, 0.32), (0.68, 0.32), (0.5, 0.5), (0.32, 0.68), (0.68, 0.68)):
        g.dot(u, v, 0.075)


@sign('syl_ba', 'syllable', "b'a", "syllable b'a (from b'ah 'gopher')", 'gopher head mound with two incisors')
def syl_ba(g):
    g.pie(0.12, 0.12, 0.88, 1.2, 180, 360)
    g.rect(0.12, 0.62, 0.88, 0.66)
    g.dot(0.62, 0.36, 0.06, 0)
    g.rect(0.68, 0.66, 0.74, 0.86)
    g.rect(0.77, 0.66, 0.83, 0.86)


@sign('syl_mo', 'syllable', 'mo', 'syllable mo', 'five rings: a centre ring and four around it (Classic mo circles)')
def syl_mo(g):
    for (u, v) in ((0.5, 0.5), (0.5, 0.2), (0.8, 0.5), (0.5, 0.8), (0.2, 0.5)):
        g.ring(u, v, 0.13, 0.055)


# ---------------------------------------------------------------- emblem glyph parts
def drop(g, u, v, r, f=255):
    """water drop: disc of radius r (min-scale) with a point above."""
    ku, kv = g.s / g.w, g.s / g.h
    g.dot(u, v, r, f)
    g.poly([(u - r * ku * 0.92, v - r * kv * 0.4), (u, v - r * kv * 2.3), (u + r * ku * 0.92, v - r * kv * 0.4)], f)


@sign('KUH', 'affix', "K'UH", 'holy (prefix of emblem glyphs)', 'water-group prefix: a column of three drops')
def kuh(g):
    for v in (0.27, 0.6, 0.93):
        drop(g, 0.5, v - 0.06, 0.13 * g.w / g.s)


@sign('AJAW_sup', 'affix', 'AJAW', 'lord (superfix of emblem glyphs)', 'band with three rounded lobes (stylised ajaw superfix)')
def ajaw_sup(g):
    g.rect(0.04, 0.55, 0.96, 0.92, r=0.1)
    for u in (0.22, 0.5, 0.78):
        g.ell(u - 0.13, 0.08, u + 0.13, 0.75)


@sign('place_ichkaansiho', 'place', "Ichkaansiho'", "capital; older name T'ho' 'five hills'", 'five stepped hills, two behind three')
def place_ich(g):
    # five stepped hills: three in front, two behind
    for (u, v) in ((0.17, 0.08), (0.49, 0.08), (0.01, 0.52), (0.33, 0.52), (0.65, 0.52)):
        stepped_tri(g, u, v, u + 0.34, v + 0.42, 3)


@sign('place_kusamil', 'place', 'Kusamil', "'place of swallows'", 'swallow in flight with forked tail')
def place_kus(g):
    g.poly([(0.06, 0.4), (0.4, 0.46), (0.52, 0.28), (0.66, 0.44), (0.94, 0.3), (0.72, 0.56), (0.62, 0.62),
            (0.74, 0.92), (0.56, 0.7), (0.44, 0.92), (0.46, 0.62), (0.36, 0.56)])


@sign('place_chichen', 'place', "Chich'en", "'mouth of the well'", 'open well ring with low water segment')
def place_chi(g):
    g.ring(0.5, 0.5, 0.38, 0.1)
    g.pie(0.2, 0.2, 0.8, 0.8, 30, 150)


@sign('place_nojpeten', 'place', 'Nojpetén', "'great island'", 'island disc carrying a small stepped temple over two waves')
def place_noj(g):
    g.pie(0.14, 0.4, 0.86, 1.0, 180, 360)
    stepped_tri(g, 0.36, 0.14, 0.64, 0.44, 3)
    g.wave(0.08, 0.92, 0.8, 0.035, 2.5, 0.06)
    g.wave(0.08, 0.92, 0.93, 0.035, 2.5, 0.06)


@sign('place_qumarkaj', 'place', "Q'umarkaj", "'place of old reeds'", 'bundle of five reeds tied with a band')
def place_qum(g):
    for i, u in enumerate((0.26, 0.38, 0.5, 0.62, 0.74)):
        g.line([(u, 0.12 + 0.04 * abs(i - 2)), (u, 0.9)], 0.07)
    g.rect(0.18, 0.44, 0.82, 0.58, r=0.04)


# ---------------------------------------------------------------- haab' months (19)
MONTHS = [('pop', 'Pop', 'mat (authority)'), ('wo', 'Wo', 'black conjunction'), ('sip', 'Sip', 'red conjunction'),
          ('sotz', "Sotz'", 'bat'), ('sek', 'Sek', 'sky band'), ('xul', 'Xul', 'end, tail'),
          ('yaxkin', "Yaxk'in", 'new sun'), ('mol', 'Mol', 'gathering (of water)'), ('chen', "Ch'en", 'well, cave'),
          ('yax', 'Yax', 'green, new'), ('sak', 'Sak', 'white'), ('keh', 'Keh', 'deer, red'), ('mak', 'Mak', 'cover, enclosure'),
          ('kankin', "K'ank'in", 'yellow sun'), ('muwan', 'Muwan', 'owl, cloud'), ('pax', 'Pax', 'drum'),
          ('kayab', "K'ayab", 'turtle'), ('kumku', "Kumk'u", 'granary'), ('wayeb', "Wayeb'", 'the five closed days')]


def m_pop(g):
    for r in range(3):
        for c in range(3):
            u0, v0 = 0.08 + c * 0.29, 0.08 + r * 0.29
            if (r + c) % 2 == 0:
                for k in range(3):
                    g.rect(u0 + 0.02, v0 + 0.03 + k * 0.085, u0 + 0.25, v0 + 0.085 + k * 0.085)
            else:
                for k in range(3):
                    g.rect(u0 + 0.03 + k * 0.085, v0 + 0.02, u0 + 0.085 + k * 0.085, v0 + 0.25)


def m_wo(g):
    g.dot(0.38, 0.5, 0.25)
    g.dot(0.64, 0.5, 0.3, 0)
    g.dot(0.64, 0.5, 0.25)


def m_sip(g):
    g.ring(0.37, 0.5, 0.25, 0.08)
    g.ring(0.63, 0.5, 0.25, 0.08)


def m_sotz(g):
    g.poly([(0.04, 0.32), (0.3, 0.3), (0.44, 0.42), (0.5, 0.3), (0.56, 0.42), (0.7, 0.3), (0.96, 0.32), (0.84, 0.72),
            (0.66, 0.6), (0.5, 0.8), (0.34, 0.6), (0.16, 0.72)])
    g.poly([(0.42, 0.42), (0.44, 0.16), (0.5, 0.34)])
    g.poly([(0.58, 0.42), (0.56, 0.16), (0.5, 0.34)])


def m_sek(g):
    g.frame(0.04, 0.24, 0.96, 0.76, 0.06, 0.05)
    g.line([(0.35, 0.26), (0.35, 0.74)], 0.05, caps=False)
    g.line([(0.65, 0.26), (0.65, 0.74)], 0.05, caps=False)
    g.line([(0.12, 0.36), (0.27, 0.64)], 0.05)
    g.line([(0.27, 0.36), (0.12, 0.64)], 0.05)
    g.dot(0.5, 0.5, 0.08)
    g.rect(0.73, 0.44, 0.88, 0.56)


def m_xul(g):
    g.line([(0.14, 0.26), (0.62, 0.26)], 0.11)
    g.arc(0.62, 0.48, 0.22, -90, 160, 0.11)
    g.dot(0.24, 0.62, 0.09)


def m_yaxkin(g):
    g.rect(0.18, 0.06, 0.82, 0.24, r=0.04)
    for u in (0.32, 0.5, 0.68):
        g.dot(u, 0.15, 0.04, 0)
    kin(g.sub(0.16, 0.28, 0.84, 0.98))


def m_mol(g):
    g.rect(0.12, 0.14, 0.88, 0.26, r=0.04)
    for u in (0.27, 0.5, 0.73):
        g.dot(u, 0.66, 0.1)
        g.poly([(u - 0.09, 0.62), (u, 0.38), (u + 0.09, 0.62)])


def m_yax(g):
    g.line([(0.5, 0.06), (0.8, 0.5), (0.5, 0.94), (0.2, 0.5), (0.5, 0.06)], 0.07, caps=False)
    for v in (0.32, 0.5, 0.68):
        g.dot(0.5, v, 0.06)


def m_keh(g):
    g.line([(0.5, 0.92), (0.5, 0.5), (0.26, 0.14)], 0.09)
    g.line([(0.5, 0.5), (0.76, 0.16)], 0.09)
    g.line([(0.36, 0.3), (0.16, 0.34)], 0.08)
    g.line([(0.65, 0.3), (0.86, 0.34)], 0.08)


def m_mak(g):
    g.rect(0.12, 0.14, 0.88, 0.28, r=0.04)
    g.frame(0.22, 0.36, 0.78, 0.88, 0.075, 0.06)
    g.dot(0.5, 0.62, 0.08)


def m_kankin(g):
    for (a, b) in ((0.4, 0.02), (0.51, 0.02), (0.4, 0.13), (0.51, 0.13)):
        g.rect(a, b, a + 0.09, b + 0.09, r=0.02)
    kin(g.sub(0.16, 0.3, 0.84, 0.98))


def m_muwan(g):
    for u in (0.31, 0.69):
        g.ring(u, 0.42, 0.17, 0.07)
        g.dot(u, 0.42, 0.06)
    g.poly([(0.42, 0.6), (0.58, 0.6), (0.5, 0.84)])


def m_pax(g):
    g.frame(0.26, 0.1, 0.74, 0.9, 0.07, 0.08)
    g.line([(0.26, 0.34), (0.74, 0.34)], 0.06, caps=False)
    g.line([(0.26, 0.66), (0.74, 0.66)], 0.06, caps=False)
    g.line([(0.32, 0.38), (0.68, 0.62)], 0.05)
    g.line([(0.68, 0.38), (0.32, 0.62)], 0.05)


def m_kayab(g):
    g.pie(0.1, 0.24, 0.84, 1.04, 180, 360)
    g.line([(0.35, 0.3), (0.35, 0.64)], 0.045, 0, caps=False)
    g.line([(0.59, 0.3), (0.59, 0.64)], 0.045, 0, caps=False)
    g.rect(0.1, 0.62, 0.84, 0.68)
    g.rect(0.2, 0.68, 0.3, 0.84, r=0.03)
    g.rect(0.64, 0.68, 0.74, 0.84, r=0.03)
    g.dot(0.88, 0.58, 0.07)


def m_kumku(g):
    stepped_tri(g, 0.08, 0.14, 0.92, 0.9, 4)
    g.dot(0.5, 0.3, 0.05, 0)


def m_wayeb(g):
    g.frame(0.08, 0.08, 0.92, 0.92, 0.06, 0.08)
    for (u, v) in ((0.3, 0.3), (0.7, 0.3), (0.5, 0.5), (0.3, 0.7), (0.7, 0.7)):
        g.dot(u, v, 0.075)
    g.line([(0.14, 0.86), (0.86, 0.14)], 0.05)


MONTH_FN = dict(pop=m_pop, wo=m_wo, sip=m_sip, sotz=m_sotz, sek=m_sek, xul=m_xul, yaxkin=m_yaxkin, mol=m_mol,
                chen=chen, yax=m_yax, sak=sak, keh=m_keh, mak=m_mak, kankin=m_kankin, muwan=m_muwan, pax=m_pax,
                kayab=m_kayab, kumku=m_kumku, wayeb=m_wayeb)
MONTH_CON = {
    'pop': 'woven mat (pop) of nine alternating three-strand cells, same motif as the ornament sheet',
    'wo': 'two overlapping solid discs (black conjunction)', 'sip': 'two interlocked rings (red conjunction)',
    'sotz': 'bat with spread wings and two ears', 'sek': 'three-cell sky band: cross, dot, bar',
    'xul': 'hooked tail with a dot', 'yaxkin': "yax bar (three knocked-out dots) over the K'IN quatrefoil",
    'mol': 'bar over three falling drops', 'chen': "the CH'EN well logogram with low water",
    'yax': 'outlined lozenge with three axial dots', 'sak': 'the SAK plumeria logogram',
    'keh': 'deer antler', 'mak': 'lid bar over an outlined box with a dot',
    'kankin': "small four-block superfix (K'an seed) over the K'IN quatrefoil", 'muwan': 'owl eyes and beak',
    'pax': 'upright drum with cross-laced skin', 'kayab': 'turtle carapace with plates, legs and head',
    'kumku': 'four-step stepped granary with a knocked-out dot', 'wayeb': 'five dots in a closed box, struck through',
}
for i, (sid, nm, mean) in enumerate(MONTHS):
    G['month_' + sid] = MONTH_FN[sid]
    INFO['month_' + sid] = dict(kind='haab_month', reading=nm, meaning=mean, number=i + 1,
                                construction=MONTH_CON[sid] + '; inside the month frame (square, indigo, no pedestal)')


# ---------------------------------------------------------------- numerals
def numeral(g, n, orient='h'):
    """bar-and-dot numeral 0..19 in box; 'h' = horizontal bars (stacked/superfix), 'v' = vertical (prefix)."""
    if n == 0:
        shell(g)
        return
    bars, dots = n // 5, n % 5
    if orient == 'h':
        bh, gap, r = 0.15, 0.07, 0.08
        tot = bars * bh + max(0, bars - 1) * gap + (2 * r + gap if dots else 0)
        v = 0.5 - tot / 2
        if dots:
            for k in range(dots):
                u = 0.5 + (k - (dots - 1) / 2) * 0.21
                g.dot(u, v + r, r)
            v += 2 * r + gap
        for _ in range(bars):
            g.rect(0.08, v, 0.92, v + bh, r=0.05)
            v += bh + gap
    else:
        bw, gap, r = 0.15, 0.07, 0.08
        tot = bars * bw + max(0, bars - 1) * gap + (2 * r + gap if dots else 0)
        u = 0.5 - tot / 2
        if dots:
            for k in range(dots):
                v = 0.5 + (k - (dots - 1) / 2) * 0.21
                g.dot(u + r, v, r)
            u += 2 * r + gap
        for _ in range(bars):
            g.rect(u, 0.08, u + bw, 0.92, r=0.05)
            u += bw + gap


def shell(g):
    g.ell(0.1, 0.26, 0.9, 0.74, t=0.075)
    g.arc(0.34, 0.5, 0.18, -60, 60, 0.05)
    g.arc(0.5, 0.5, 0.18, -60, 60, 0.05)
    g.line([(0.14, 0.5), (0.3, 0.5)], 0.05)


for n in range(20):
    G['num_%02d' % n] = (lambda g, n=n: numeral(g, n, 'h'))
    INFO['num_%02d' % n] = dict(kind='numeral', reading=str(n), meaning='number %d' % n,
                                construction=('shell (lens with two ridges)' if n == 0 else
                                              '%d bar(s) of five, %d dot(s) of one; dots above bars' % (n // 5, n % 5)))


# ---------------------------------------------------------------- pictograms (wayfinding, not script)
def p_water(g):
    g.dot(0.5, 0.5, 0.2)
    g.poly([(0.32, 0.44), (0.5, 0.08), (0.68, 0.44)])
    g.wave(0.14, 0.86, 0.8, 0.035, 2, 0.06)


def p_metro(g):
    g.rect(0.14, 0.24, 0.86, 0.52, r=0.1)
    for u in (0.24, 0.42, 0.6):
        g.rect(u, 0.31, u + 0.13, 0.41, 0, r=0.02)
    g.rect(0.04, 0.58, 0.96, 0.66)
    g.rect(0.2, 0.66, 0.3, 0.92)
    g.rect(0.7, 0.66, 0.8, 0.92)


def p_foot(g):
    bih(g)


def p_exit(g):
    pts = [(0.08, 0.92), (0.08, 0.42), (0.16, 0.42), (0.16, 0.3), (0.24, 0.3), (0.24, 0.18), (0.36, 0.18), (0.36, 0.08),
           (0.64, 0.08)]
    g.line(pts, 0.065, caps=False)
    g.line([(0.08, 0.92), (0.5, 0.92)], 0.065, caps=False)
    arrow(g.sub(0.36, 0.34, 0.98, 0.84))


def arrow(g, f=255):
    """stepped-triangle arrow pointing right (the canon stepped motif turned 90 degrees)."""
    g.rect(0.0, 0.36, 0.48, 0.64, f)
    for i, hh in enumerate((1.0, 0.8, 0.6, 0.4, 0.2)):
        u0 = 0.44 + i * 0.112
        g.rect(u0, 0.5 - hh / 2, u0 + 0.114, 0.5 + hh / 2, f)


def p_library(g):
    pts = [(0.08, 0.3), (0.29, 0.2), (0.5, 0.3), (0.71, 0.2), (0.92, 0.3), (0.92, 0.78), (0.71, 0.68), (0.5, 0.78),
           (0.29, 0.68), (0.08, 0.78)]
    g.poly(pts)
    for u in (0.29, 0.5, 0.71):
        g.line([(u, 0.22 if u != 0.5 else 0.32), (u, 0.7 if u != 0.5 else 0.8)], 0.03, 0, caps=False)
    g.rect(0.14, 0.86, 0.86, 0.92)


def p_cenote(g):
    g.ring(0.5, 0.5, 0.42, 0.07)
    for i in range(4):
        g.rect(0.22 + i * 0.07, 0.3 + i * 0.09, 0.36 + i * 0.07, 0.36 + i * 0.09)
    g.pie(0.18, 0.18, 0.82, 0.82, 35, 145)


def p_heat(g):
    kin(g.sub(0.25, 0.0, 0.75, 0.5))
    g.rect(0.06, 0.6, 0.94, 0.68)
    stepped_tri(g, 0.18, 0.52, 0.82, 0.6, 2)
    g.rect(0.16, 0.68, 0.26, 0.94)
    g.rect(0.74, 0.68, 0.84, 0.94)


def p_market(g):
    g.ell(0.24, 0.1, 0.76, 0.9)
    for u in (0.38, 0.5, 0.62):
        g.line([(u, 0.18), (u, 0.82)], 0.035, 0, caps=False)
    g.rect(0.46, 0.02, 0.54, 0.12)


def p_info(g):
    g.spiral(0.46, 0.46, 0.34, 1.35, 0.1, a0=200)
    g.line([(0.16, 0.86), (0.36, 0.7)], 0.1)


def p_wc(g):
    for u, skirt in ((0.3, True), (0.7, False)):
        g.dot(u, 0.18, 0.09)
        if skirt:
            g.poly([(u - 0.13, 0.32), (u + 0.13, 0.32), (u + 0.16, 0.74), (u - 0.16, 0.74)])
            g.rect(u - 0.1, 0.32, u + 0.1, 0.4, 0)
            g.rect(u - 0.06, 0.32, u + 0.06, 0.37)
            g.rect(u - 0.1, 0.74, u - 0.03, 0.92)
            g.rect(u + 0.03, 0.74, u + 0.1, 0.92)
        else:
            g.rect(u - 0.12, 0.32, u + 0.12, 0.6, r=0.04)
            g.rect(u - 0.11, 0.6, u - 0.02, 0.92)
            g.rect(u + 0.02, 0.6, u + 0.11, 0.92)


PICTOS = [('pic_water', p_water, 'drinking water', 'Agua potable', 'drop over a wave'),
          ('pic_metro', p_metro, 'metro / sakbih rail', 'Metro', 'car on a viaduct deck'),
          ('pic_sakbe', p_foot, 'footpath, sacbe walkway', 'Paso peatonal', 'BIH road with footprints'),
          ('pic_exit', p_exit, 'exit', 'Salida', 'stepped corbel doorway with a stepped arrow'),
          ('pic_library', p_library, 'library, archive', 'Biblioteca', 'open screenfold codex'),
          ('pic_cenote', p_cenote, 'cenote, public well', 'Cenote', 'well ring, stairs down, low water'),
          ('pic_heat', p_heat, 'heat shelter, shade', 'Refugio de calor', "K'IN sun over a corbel roof"),
          ('pic_market', p_market, 'market, payment', 'Mercado', 'cacao pod'),
          ('pic_info', p_info, 'information', 'Información', 'speech scroll'),
          ('pic_wc', p_wc, 'toilets', 'Sanitarios', 'figures in ipil (square neck) and in shirt and trousers')]
for sid, fn, mean, es, con in PICTOS:
    G[sid] = fn
    INFO[sid] = dict(kind='pictogram', reading='-', meaning=mean, spanish=es, construction=con)
G['pic_arrow'] = arrow
INFO['pic_arrow'] = dict(kind='pictogram', reading='-', meaning='direction', construction='three stepped blocks + shaft (stepped-triangle arrow); rotate in 90-degree steps only')


# ---------------------------------------------------------------- currency
@sign('cur_kakaw', 'currency', 'kakaw', 'currency unit (cacao bean)', 'vertical bean with a knocked-out seam and a short top stroke')
def cur_kakaw(g):
    g.ell(0.24, 0.1, 0.76, 0.9)
    g.line([(0.5, 0.2), (0.5, 0.8)], 0.06, 0)
    g.line([(0.62, 0.0), (0.38, 0.22)], 0.07)


@sign('cur_pati', 'currency', 'pati', '400 kakaw (cotton mantle unit)', 'folded cloth square with three woven stripes and a fringe')
def cur_pati(g):
    g.rect(0.14, 0.1, 0.86, 0.78, r=0.04)
    for v in (0.28, 0.44, 0.6):
        g.rect(0.14, v, 0.86, v + 0.05, 0)
    for u in (0.2, 0.32, 0.44, 0.56, 0.68, 0.8):
        g.rect(u - 0.025, 0.8, u + 0.025, 0.94)


@sign('cur_pay', 'currency', '-', 'contactless payment mark', 'kakaw bean with three arcs')
def cur_pay(g):
    cur_kakaw(g.sub(0.0, 0.1, 0.55, 0.9))
    for r in (0.16, 0.28, 0.4):
        g.arc(0.42, 0.5, r, -50, 50, 0.06)


# ======================================================================= rendering helpers
def mask(fn, w, h=None, pad=0.0):
    h = h or w
    W, H = int(w * SS), int(h * SS)
    im = Image.new('L', (W, H), 0)
    d = ImageDraw.Draw(im)
    g = M(d, W * pad, H * pad, W * (1 - 2 * pad), H * (1 - 2 * pad))
    fn(g)
    return im.resize((int(w), int(h)), Image.LANCZOS)


def stamp(img, m, x, y, col):
    layer = Image.new('RGBA', m.size, col + (255,) if len(col) == 3 else col)
    img.paste(layer, (int(x), int(y)), m)


def draw_block(g, spec):
    """compose a glyph block: main sign + affixes. spec: dict(main, pre, sup, sub, post, dbl, inset)."""
    pre, sup, sub, post = spec.get('pre'), spec.get('sup'), spec.get('sub'), spec.get('post')
    u0 = 0.34 if pre else 0.0
    u1 = 0.66 if post else 1.0
    v0 = 0.34 if sup else 0.0
    v1 = 0.66 if sub else 1.0
    if spec.get('dbl'):
        g.dot(u0 + 0.05, v0 + 0.06, 0.045)
        g.dot(u0 + 0.05, v0 + 0.19, 0.045)
        u0m = u0 + 0.12
    else:
        u0m = u0
    ins = spec.get('inset', 0.03)

    def put(name, a, b, c, d, orient='h'):
        gg = g.sub(a + ins, b + ins, c - ins, d - ins)
        if isinstance(name, int):
            numeral(gg, name, orient)
        else:
            G[name](gg)
    put(spec['main'], u0m, v0, u1, v1)
    if pre is not None:
        put(pre, 0.0, v0, 0.3, v1, 'v')
    if sup is not None:
        put(sup, u0, 0.0, u1, 0.3, 'h')
    if sub is not None:
        put(sub, u0, 0.7, u1, 1.0, 'h')
    if post is not None:
        put(post, 0.7, v0, 1.0, v1, 'v')


def block_regions(spec):
    pre, sup, sub, post = spec.get('pre'), spec.get('sup'), spec.get('sub'), spec.get('post')
    u0 = 0.34 if pre is not None else 0.0
    u1 = 0.66 if post is not None else 1.0
    v0 = 0.34 if sup is not None else 0.0
    v1 = 0.66 if sub is not None else 1.0
    u0m = u0 + 0.12 if spec.get('dbl') else u0
    regs = [('main', spec['main'], (u0m, v0, u1, v1), 'h')]
    if pre is not None:
        regs.append(('pre', pre, (0.0, v0, 0.3, v1), 'v'))
    if sup is not None:
        regs.append(('sup', sup, (u0, 0.0, u1, 0.3), 'h'))
    if sub is not None:
        regs.append(('sub', sub, (u0, 0.7, u1, 1.0), 'h'))
    if post is not None:
        regs.append(('post', post, (0.7, v0, 1.0, v1), 'v'))
    return regs, (u0, v0)


def block_mask(spec, size):
    """compose a glyph block. Affix signs are drawn square and then COMPRESSED into their slot (half-way in
    aspect), the way scribes squeezed affixes; numerals are drawn directly in their slot."""
    from PIL import ImageChops
    W = int(size * SS)
    pad = 0.04 * W
    inner = W - 2 * pad
    out = Image.new('L', (W, W), 0)
    regs, (u0, v0) = block_regions(spec)
    ins = spec.get('inset', 0.03)
    for role, name, (a, b, c, e), orient in regs:
        rx, ry = pad + (a + ins) * inner, pad + (b + ins) * inner
        rw, rh = (c - a - 2 * ins) * inner, (e - b - 2 * ins) * inner
        if role != 'main' and max(rw, rh) > 2 * min(rw, rh):   # affixes never longer than 2:1, centred
            if rw > rh:
                rx += (rw - 2 * rh) / 2
                rw = 2 * rh
            else:
                ry += (rh - 2 * rw) / 2
                rh = 2 * rw
        if isinstance(name, int):
            m = Image.new('L', (int(rw), int(rh)), 0)
            numeral(M(ImageDraw.Draw(m), 0, 0, int(rw), int(rh)), name, orient)
        else:
            lo, hi = min(rw, rh), max(rw, rh)
            mid = math.sqrt(lo * hi)          # draw at the geometric-mean aspect, then squeeze
            dw, dh = (hi, mid) if rw >= rh else (mid, hi)
            m0 = Image.new('L', (int(dw), int(dh)), 0)
            G[name](M(ImageDraw.Draw(m0), 0, 0, int(dw), int(dh)))
            m = m0.resize((max(1, int(rw)), max(1, int(rh))), Image.LANCZOS)
        layer = Image.new('L', (W, W), 0)
        layer.paste(m, (int(rx), int(ry)))
        out = ImageChops.lighter(out, layer)
    if spec.get('dbl'):
        d = ImageDraw.Draw(out)
        g = M(d, pad, pad, inner, inner)
        g.dot(u0 + 0.05, v0 + 0.07, 0.045)
        g.dot(u0 + 0.05, v0 + 0.2, 0.045)
    return out.resize((int(size), int(size)), Image.LANCZOS)


def day_masks(sid, size):
    def frame(g):
        g.frame(0.07, 0.03, 0.93, 0.79, 0.055, 0.17)
        for a in (0.2, 0.41, 0.62):
            g.rect(a, 0.83, a + 0.18, 0.97, r=0.06)
        g.rect(0.22, 0.81, 0.78, 0.85)

    def inner(g):
        G['day_' + sid](g.sub(0.2, 0.13, 0.8, 0.71))
    return mask(frame, size), mask(inner, size)


def month_masks(sid, size):
    def frame(g):
        g.frame(0.07, 0.07, 0.93, 0.93, 0.05, 0.1)

    def inner(g):
        G['month_' + sid](g.sub(0.19, 0.19, 0.81, 0.81))
    return mask(frame, size), mask(inner, size)


def stamp_day(img, sid, x, y, size, fcol=PAL['red'], icol=PAL['ink']):
    fm, im_ = day_masks(sid, size)
    stamp(img, fm, x, y, fcol)
    stamp(img, im_, x, y, icol)


def stamp_month(img, sid, x, y, size, fcol=PAL['indigo'], icol=PAL['ink']):
    fm, im_ = month_masks(sid, size)
    stamp(img, fm, x, y, fcol)
    stamp(img, im_, x, y, icol)


def stamp_num(img, n, x, y, size, col=PAL['ink'], orient='h'):
    stamp(img, mask(lambda g: numeral(g, n, orient), size, size, 0.06), x, y, col)


def stamp_vig(img, n, x, y, size, col=PAL['ink'], gap=0.55, places=None):
    """vigesimal positional number, places stacked vertically (highest on top, units at the bottom).
    Each place is cropped to its ink height; places are separated by `gap` x size (at least half a numeral),
    far more than the gap between dots and bars inside one numeral, so 2-over-5 never reads as 7."""
    digs = []
    while True:
        digs.append(n % 20)
        n //= 20
        if n == 0:
            break
    if places:
        while len(digs) < places:
            digs.append(0)
    yy = y
    for dg in digs[::-1]:
        m = mask(lambda g, dg=dg: numeral(g, dg, 'h'), size, size, 0.04)
        bb = m.getbbox()
        m2 = m.crop((0, bb[1], size, bb[3]))
        stamp(img, m2, x, yy, col)
        yy += m2.height + gap * size
    return yy - gap * size - y


def stamp_sign(img, sid, x, y, size, col=PAL['ink'], pad=0.04):
    stamp(img, mask(G[sid], size, size, pad), x, y, col)


def stamp_block(img, spec, x, y, size, col=PAL['ink']):
    stamp(img, block_mask(spec, size), x, y, col)


# text helpers
def text(d, xy, s, size=24, col=PAL['ink'], bold=False, italic=False, anchor='la'):
    d.text(xy, s, font=font(size, bold, italic), fill=col, anchor=anchor)


def tw(s, size, bold=False, italic=False):
    f = font(size, bold, italic)
    b = f.getbbox(s)
    return b[2] - b[0]


def wrap(d, xy, s, width, size=22, col=PAL['ink'], bold=False, italic=False, lh=1.3):
    words = s.split()
    lines, cur = [], ''
    for w_ in words:
        t = (cur + ' ' + w_).strip()
        if tw(t, size, bold, italic) > width and cur:
            lines.append(cur)
            cur = w_
        else:
            cur = t
    if cur:
        lines.append(cur)
    x, y = xy
    for ln in lines:
        text(d, (x, y), ln, size, col, bold, italic)
        y += int(size * lh)
    return y


def card(img, d, x, y, w, h, title, sub=None):
    d.rounded_rectangle([x, y, x + w, y + h], radius=14, fill=PAL['cream'])
    d.rectangle([x, y + 62, x + w, y + 66], fill=PAL['turq'])
    text(d, (x + 24, y + 16), title, 30, PAL['ink'], bold=True)
    if sub:
        text(d, (x + 24 + tw(title, 30, True) + 18, y + 24), sub, 21, PAL['mid'], italic=True)
    return x + 24, y + 86


def note(d, xy, s, size=19, col=PAL['mid']):
    text(d, xy, s, size, col, italic=True)


# ======================================================================= the board
# 2035 spring equinox, the crossing (GMT 584283 correlation): 13.1.2.10.4  3 K'an 17 Kumk'u
LC_2035 = [13, 1, 2, 10, 4]
TZ_2035 = (3, 'kan')
HB_2035 = (17, 'kumku')
LC_830 = [10, 0, 0, 0, 0]

# sample words (block specs) reused everywhere
W_KAKAW = dict(main='syl_ka', dbl=True, sub='syl_wa')                         # ka-ka-wa
W_HA = dict(main='HA', post='syl_a')                                            # HA'-a
W_UTSIB = dict(main='syl_tsi', pre='syl_u', sub='syl_bi')                       # u-ts'i-b'i
W_EMBLEM = dict(main='place_ichkaansiho', pre='KUH', sup='AJAW_sup')           # K'UH Ichkaansiho' AJAW
W_SAK = dict(main='SAK')
W_BIH = dict(main='BIH')
W_HUUN = dict(main='HUUN')
W_NAAH = dict(main='NAAH')
W_KIN = dict(main='KIN')
W_CHEN = dict(main='CHEN')
W_KATUN = dict(main='KATUN')

EMBLEMS = {'ichkaansiho': 'place_ichkaansiho', 'kusamil': 'place_kusamil', 'chichen': 'place_chichen',
           'nojpeten': 'place_nojpeten', 'qumarkaj': 'place_qumarkaj'}


def emblem(city):
    return dict(main=EMBLEMS[city], pre='KUH', sup='AJAW_sup')


def header(img, d):
    text(d, (60, 34), "THE MAYA LEAGUE  ·  SCRIPT AND SIGNAGE SYSTEM, 2035", 56, PAL['ink'], bold=True)
    text(d, (60, 106), "ts'íib, the League's logosyllabic writing, in unbroken use since the Classic period. Code-built "
         "reference: the only place in the Bible where writing exists. Renders show blank sign panels; glyphs are "
         "composited later from canon/maya/glyphs/.", 23, PAL['mid'])
    # stepped-triangle band
    m = mask(lambda g: [stepped_tri(g, k / 64, 0.0, (k + 0.82) / 64, 1.0, 3) for k in range(64)], 3720, 26)
    d.rectangle([60, 150, 3780, 180], fill=PAL['cream'])
    stamp(img, m, 60, 152, PAL['turq'])
    d.rectangle([60, 178, 3780, 182], fill=PAL['ink'])


def panel_grammar(img, d, x, y, w, h):
    cx, cy = card(img, d, x, y, w, h, '1  Block grammar', 'one block = one word or phrase')
    S = 320
    bx, by = cx + 6, cy + 8
    zones = [('prefix', 0, 0.34, 0.3, 0.66, '1'), ('superfix', 0.34, 0, 0.66, 0.3, '2'), ('main sign', 0.34, 0.34, 0.66, 0.66, '3'),
             ('subfix', 0.34, 0.7, 0.66, 1.0, '4'), ('postfix', 0.7, 0.34, 1.0, 0.66, '5')]
    d.rectangle([bx, by, bx + S, by + S], outline=PAL['stone'], width=3)
    for nm, a, b, c, e, k in zones:
        col = PAL['turq'] if nm == 'main sign' else PAL['stone']
        d.rounded_rectangle([bx + a * S + 4, by + b * S + 4, bx + c * S - 4, by + e * S - 4], radius=10, fill=col)
        text(d, (bx + (a + c) / 2 * S, by + (b + e) / 2 * S - 12), k, 34, PAL['white'] if nm == 'main sign' else PAL['ink'], True, anchor='mm')
        text(d, (bx + (a + c) / 2 * S, by + (b + e) / 2 * S + 22), nm, 17, PAL['ink'], anchor='mm')
    yy = by + S + 14
    yy = wrap(d, (bx, yy), 'Inside a block: left before right, top before bottom (1 > 2 > 3 > 4 > 5). Affixes are '
              'compressed to ~30% of the block. Numerals sit as prefix (vertical bars) or superfix (horizontal bars).',
              S + 20, 18, PAL['ink'])
    ex = [(W_KAKAW, 'kakaw', 'cacao; money', 'ka-ka-wa: two small dots double the ka'),
          (W_HA, "ha'", 'water', "HA' logogram + a (phonetic complement)"),
          (W_UTSIB, "u ts'ib", 'the writing of', "u-ts'i-b'i, the Classic painter's signature"),
          (W_EMBLEM, "k'uhul Ichkaansiho' ajaw", 'holy lord of the capital', "emblem glyph: K'UH + AJAW + place sign")]
    ex_x = bx + S + 56
    yy = by
    B = 112
    for spec, tr, mean, how in ex:
        d.rounded_rectangle([ex_x, yy, ex_x + B, yy + B], radius=8, fill=PAL['white'])
        stamp_block(img, spec, ex_x + 4, yy + 4, B - 8)
        text(d, (ex_x + B + 18, yy + 10), tr, 25, PAL['ink'], bold=True, italic=True)
        text(d, (ex_x + B + 18, yy + 44), "'" + mean + "'", 20, PAL['ink'])
        note(d, (ex_x + B + 18, yy + 74), how, 18)
        yy += B + 14


def panel_syllabary(img, d, x, y, w, h):
    cx, cy = card(img, d, x, y, w, h, '2  Logograms + syllables', 'one sign, one reading')
    logos_show = [('KIN', "K'IN", 'sun, day'), ('HA', "HA'", 'water'), ('CHEN', "CH'EN", 'well, cenote'),
                  ('IXIM', 'IXIM', 'maize'), ('HUUN', 'HUUN', 'book'), ('NAAH', 'NAAH', 'house'),
                  ('BIH', 'BIH', 'road, sacbe'), ('SAK', 'SAK', 'white'), ('TUN', 'TUN', 'stone, year'),
                  ('KATUN', "K'ATUN", '7,200 days'), ('IK', "IK'", 'wind, air')]
    n = len(logos_show)
    cw = (w - 48) / n
    sz = 76
    for i, (sid, rd, mean) in enumerate(logos_show):
        xx = cx + i * cw + (cw - sz) / 2
        stamp_sign(img, sid, xx, cy, sz)
        text(d, (cx + i * cw + cw / 2, cy + sz + 16), rd, 17, PAL['ink'], True, anchor='mm')
        text(d, (cx + i * cw + cw / 2, cy + sz + 38), mean, 14, PAL['mid'], anchor='mm')
    text(d, (cx, cy + sz + 58), 'LOGOGRAMS (capitals): ~400 core words, place names and every calendar sign.', 19, PAL['ink'])
    gy = cy + sz + 112
    rows = ['', 'h', 'k', 'w', "b'", "ts'", 'm']
    cols = ['a', 'e', 'i', 'o', 'u']
    filled = {('', 'a'): 'syl_a', ('', 'u'): 'syl_u', ('h', 'a'): 'syl_ha', ('k', 'a'): 'syl_ka', ('w', 'a'): 'syl_wa',
              ("b'", 'a'): 'syl_ba', ("b'", 'i'): 'syl_bi', ("ts'", 'i'): 'syl_tsi', ('m', 'o'): 'syl_mo'}
    c0, c = 50, 46
    gx = cx + 4
    for j, v in enumerate(cols):
        text(d, (gx + c0 + j * (c + 8) + c / 2, gy - 6), v, 19, PAL['ink'], True, anchor='mb')
    for i, cn in enumerate(rows):
        yy = gy + i * (c + 6)
        text(d, (gx + c0 - 10, yy + c / 2), (cn or 'Ø') + '-', 18, PAL['ink'], True, anchor='rm')
        for j, v in enumerate(cols):
            xx = gx + c0 + j * (c + 8)
            sid = filled.get((cn, v))
            if sid:
                d.rounded_rectangle([xx, yy, xx + c, yy + c], radius=6, fill=PAL['white'])
                stamp_sign(img, sid, xx + 3, yy + 3, c - 6, pad=0.05)
            else:
                d.rounded_rectangle([xx, yy, xx + c, yy + c], radius=6, outline=PAL['stone'], width=2)
    tx = gx + c0 + 5 * (c + 8) + 30
    rules = ["SYLLABLES (lower case): consonant + vowel signs spell everything else, including foreign names.",
             "Synharmony: a word ending in a consonant takes a silent final vowel that echoes the last one "
             "(ts'i-b'i = ts'ib; ka-ka-wa = kakaw).",
             "Logogram + complement: a syllable confirms how a logogram ends (HA'-a = ha').",
             "Shown: 9 of ~90 League CV signs. Empty cells are not drawn yet: never fill them with invented shapes "
             "before the font brief adds them."]
    yy = gy - 14
    for r in rules:
        yy = wrap(d, (tx, yy), r, x + w - tx - 24, 19, PAL['ink']) + 12


def panel_reading(img, d, x, y, w, h):
    cx, cy = card(img, d, x, y, w, h, '3  Reading order')
    S, gap = 70, 10
    gx, gy = cx + 14, cy + 30
    letters = 'ABCD'
    order = {}
    k = 1
    for pair in (0, 2):
        for r in range(4):
            for c in (pair, pair + 1):
                order[(r, c)] = k
                k += 1
    specs = [W_EMBLEM, W_HA, W_KAKAW, W_UTSIB]
    off = lambda c: c * (S + gap) + (22 if c >= 2 else 0)
    for c in range(4):
        text(d, (gx + off(c) + S / 2, gy - 8), letters[c], 20, PAL['ink'], True, anchor='mb')
    pts = []
    for (r, c), kk in order.items():
        xx, yy = gx + off(c), gy + r * (S + gap)
        d.rounded_rectangle([xx, yy, xx + S, yy + S], radius=6, fill=PAL['white'])
        stamp_block(img, specs[(kk - 1) % 4], xx + 4, yy + 4, S - 8, PAL['stone'])
        pts.append((kk, xx + S / 2, yy + S / 2))
    pts.sort()
    for a, b in zip(pts, pts[1:]):
        if a[0] != 8:
            d.line([a[1:], b[1:]], fill=PAL['red'], width=4)
    for kk, px, py in pts:
        d.ellipse([px - 15, py - 15, px + 15, py + 15], fill=PAL['red'])
        text(d, (px, py), str(kk), 16, PAL['white'], True, anchor='mm')
    yy = gy + 4 * (S + gap) + 6
    yy = wrap(d, (cx, yy), "Books, stelae, ledgers: paired columns, read A1 B1, A2 B2 ... then C1 D1. "
              "Never one tall column.", w - 48, 18, PAL['ink'])
    yy += 10
    S2 = 58
    for i, sp in enumerate([W_SAK, W_BIH, W_HA, W_KAKAW]):
        d.rounded_rectangle([cx + i * (S2 + 8), yy, cx + i * (S2 + 8) + S2, yy + S2], radius=6, fill=PAL['white'])
        stamp_block(img, sp, cx + i * (S2 + 8) + 3, yy + 3, S2 - 6)
    stamp(img, mask(arrow, 74, 40), cx + 4 * (S2 + 8) + 8, yy + 9, PAL['red'])
    yy += S2 + 8
    wrap(d, (cx, yy), "Screens, signs, captions: one line, left to right (line mode).", w - 48, 18, PAL['ink'])


def panel_numerals(img, d, x, y, w, h):
    cx, cy = card(img, d, x, y, w, h, '4  Numerals', 'dot = 1, bar = 5, shell = 0')
    S = 66
    cw = (w - 48) / 10
    for n in range(20):
        r, c = divmod(n, 10)
        xx = cx + c * cw + (cw - S) / 2
        yy = cy + r * (S + 34)
        d.rounded_rectangle([xx, yy, xx + S, yy + S], radius=6, fill=PAL['white'])
        stamp_num(img, n, xx, yy, S)
        text(d, (xx + S / 2, yy + S + 15), str(n), 17, PAL['mid'], anchor='mm')
    yy = cy + 2 * (S + 34) + 8
    exs = [(20, '20', '1×20 + 0'), (61, '61', '3×20 + 1'), (143, '143', '7×20 + 3'), (400, '400', '1×400 + 0×20 + 0')]
    ex_w = (w - 48) / 4
    top = yy
    for i, (n, big, lab) in enumerate(exs):
        xx = cx + i * ex_w
        d.rounded_rectangle([xx, top, xx + ex_w - 16, top + 186], radius=8, fill=PAL['white'])
        hgt = stamp_vig(img, n, xx + 12, top + 12, 60)
        text(d, (xx + 88, top + 30), big, 30, PAL['ink'], True)
        text(d, (xx + 88, top + 72), lab, 16, PAL['mid'])
    yy = top + 200
    for r in ["Base 20, places stacked bottom-up (units at the bottom), clearly spaced: dashboards, ledgers, prices, "
              "floors, fleet numbers.",
              "Orientation follows position: numeral left of a sign = vertical bars; above or alone = horizontal bars, "
              "dots above bars."]:
        yy = wrap(d, (cx, yy), r, w - 48, 18, PAL['ink']) + 6


def panel_tzolkin(img, d, x, y, w, h):
    cx, cy = card(img, d, x, y, w, h, "5  Tzolk'in: the 20 day signs", '260 days = 13 numbers × 20 signs; red cartouche on a pedestal')
    S = 112
    cw = (w - 48) / 10
    for i, (sid, nm, mean) in enumerate(DAYS):
        r, c = divmod(i, 10)
        xx = cx + c * cw + (cw - S) / 2
        yy = cy + r * (S + 66)
        stamp_day(img, sid, xx, yy, S)
        text(d, (xx + S / 2, yy + S + 14), '%d  %s' % (i + 1, nm), 19, PAL['ink'], True, anchor='mm')
        text(d, (xx + S / 2, yy + S + 37), mean, 15, PAL['mid'], anchor='mm')


def panel_haab(img, d, x, y, w, h):
    cx, cy = card(img, d, x, y, w, h, "6  Haab': 18 months of 20 days + Wayeb'", 'indigo frame, no pedestal')
    S = 90
    cw = (w - 48) / 10
    for i, (sid, nm, mean) in enumerate(MONTHS):
        r, c = divmod(i, 10)
        xx = cx + c * cw + (cw - S) / 2
        yy = cy + 4 + r * (S + 86)
        stamp_month(img, sid, xx, yy, S, fcol=PAL['red'] if sid == 'wayeb' else PAL['indigo'])
        text(d, (xx + S / 2, yy + S + 14), nm, 18, PAL['ink'], True, anchor='mm')
        l1, l2 = '', ''
        for wd in mean.split():
            if tw((l1 + ' ' + wd).strip(), 14) <= cw - 6 and not l2:
                l1 = (l1 + ' ' + wd).strip()
            else:
                l2 = (l2 + ' ' + wd).strip()
        text(d, (xx + S / 2, yy + S + 35), l1, 14, PAL['mid'], anchor='mm')
        if l2:
            text(d, (xx + S / 2, yy + S + 52), l2, 14, PAL['mid'], anchor='mm')
    bx = cx + 9 * cw + 8
    by = cy + 4 + S + 86 + 8
    for i, s in enumerate(("Wayeb': five", 'closed days,', 'shops shut;', 'red frame.')):
        text(d, (bx, by + i * 22), s, 16, PAL['ink'])


def panel_date(img, d, x, y, w, h):
    cx, cy = card(img, d, x, y, w, h, '7  Writing a date')
    text(d, (cx, cy - 6), '20 March 2035, spring equinox (the crossing)', 19, PAL['ink'], True)
    yy = cy + 30
    S = 50
    labels = ["bak'tun", "k'atun", 'tun', 'winal', "k'in"]
    d.rounded_rectangle([cx - 6, yy - 6, cx + 196, yy + 5 * (S - 2) + 6], radius=8, fill=PAL['white'])
    for i, (n, lab) in enumerate(zip(LC_2035, labels)):
        stamp_num(img, n, cx, yy + i * (S - 2), S)
        text(d, (cx + S + 12, yy + i * (S - 2) + S / 2), '%d %s' % (n, lab), 17, PAL['ink'], anchor='lm')
    tx = cx + 236
    S2 = 84
    pw = int(S2 * 0.42) + 6
    for k, (num, sid, lab, kind) in enumerate(((TZ_2035[0], TZ_2035[1], "3 K'an", 'day'),
                                              (HB_2035[0], HB_2035[1], "17 Kumk'u", 'month'))):
        by = yy + k * (S2 + 44)
        d.rounded_rectangle([tx - 6, by - 6, tx + pw + S2 + 6, by + S2 + 6], radius=8, fill=PAL['white'])
        stamp(img, mask(lambda g, num=num: numeral(g, num, 'v'), pw, S2, 0.06), tx, by, PAL['ink'])
        if kind == 'day':
            stamp_day(img, sid, tx + pw, by, S2)
        else:
            stamp_month(img, sid, tx + pw, by, S2)
        text(d, (tx + pw + S2 + 18, by + S2 / 2), lab, 19, PAL['ink'], True, anchor='lm')
    yb = yy + 2 * (S2 + 44) + 4
    wrap(d, (cx, yb), "Long Count 13.1.2.10.4 (GMT correlation 584283), then Tzolk'in, then Haab'. "
         "Coefficients left of a sign use vertical bars.", w - 48, 17, PAL['ink'])


def sign_panel(img, d, x, y, w, h, bg, fg, pic, glyph_specs, es, num=None, picfg=None, arr=False):
    d.rounded_rectangle([x, y, x + w, y + h], radius=12, fill=bg)
    Z = h - 44                       # glyph zone height
    ps = Z - 12
    stamp_sign(img, pic, x + 14, y + 8, ps, picfg or fg, 0.04)
    d.line([x + 14 + ps + 10, y + 12, x + 14 + ps + 10, y + Z - 4], fill=fg, width=2)
    gx = x + 14 + ps + 22
    gs = Z - 8
    for sp in glyph_specs:
        stamp_block(img, sp, gx, y + 6, gs, fg)
        gx += gs + 4
    if num is not None:
        stamp_vig(img, num, gx + 8, y + 12, int(Z * 0.62), fg, gap=0.25)
    if arr:
        stamp(img, mask(arrow, int(Z * 1.3), int(Z * 0.8)), x + w - int(Z * 1.3) - 16, y + 6 + int(Z * 0.1), fg)
    text(d, (x + 16, y + h - 21), es, 21, fg, anchor='lm')


def panel_wayfinding(img, d, x, y, w, h):
    cx, cy = card(img, d, x, y, w, h, '8  Wayfinding', 'pictogram + glyph line + Spanish line')
    cw = (w - 48) / 5
    S = 62
    for i, (sid, fn, mean, es, con) in enumerate(PICTOS):
        r, c = divmod(i, 5)
        xx = cx + c * cw + (cw - S) / 2
        yy = cy + r * (S + 36)
        bg = PAL['maize'] if sid == 'pic_heat' else PAL['turq']
        d.rounded_rectangle([xx, yy, xx + S, yy + S], radius=10, fill=bg)
        stamp_sign(img, sid, xx + 6, yy + 6, S - 12, PAL['ink'] if sid == 'pic_heat' else PAL['white'], 0.04)
        text(d, (xx + S / 2, yy + S + 14), mean.split(',')[0].split(' /')[0], 15, PAL['ink'], anchor='mm')
    yy = cy + 2 * (S + 36) + 2
    sw_, sh = w - 48, 118
    sign_panel(img, d, cx, yy, sw_, sh, PAL['indigo'], PAL['cream'], 'pic_water', [W_HA], 'Agua potable')
    yy += sh + 10
    sign_panel(img, d, cx, yy, sw_, sh, PAL['turq'], PAL['white'], 'pic_metro', [W_SAK, W_BIH], 'Metro', arr=True)
    yy += sh + 10
    sign_panel(img, d, cx, yy, sw_, sh, PAL['maize'], PAL['ink'], 'pic_heat', [W_KIN], 'Calor extremo: 41 °C', num=41)
    yy += sh + 10
    wrap(d, (cx, yy), "Spanish line: below, at most 55% of glyph height, plain sans, never alone, never above. "
         "Arrows are stepped triangles, 90° turns only.", sw_, 17, PAL['ink'])


def jar_pic(d, x, y, w, h, level, fill, ink=PAL['ink']):
    """Water-ration jar picture (never a number): outline jar, filled to `level` (0-1) in jade, maize or red."""
    nx0, nx1 = x + w * 0.34, x + w * 0.66
    body = [x - w * 0.12, y + h * 0.2, x + w * 1.12, y + h]
    top = body[1] + (body[3] - body[1]) * (1 - level)
    d.rounded_rectangle([body[0] + 4, max(top, body[1] + 4), body[2] - 4, body[3] - 4], radius=int(w * 0.42), fill=fill)
    d.rounded_rectangle(body, radius=int(w * 0.45), outline=ink, width=4)
    d.rectangle([nx0, y + h * 0.08, nx1, y + h * 0.22], outline=ink, width=4)
    d.rectangle([nx0 - 8, y, nx1 + 8, y + h * 0.09], fill=ink)


def pocket_leaf(img, d, x, y, w, h):
    """The pocket leaf (k'ab leaf): a palm-size three-leaf screenfold of matte cream e-paper in a jade-green cover."""
    d.rounded_rectangle([x, y + 10, x + w, y + h], radius=16, fill=PAL['jade'])          # open cover behind the leaves
    lw, gap = (w - 24 - 2 * 10) / 3, 10
    for k in range(3):
        lx = x + 12 + k * (lw + gap)
        ly0, ly1 = y + 30, y + h - 14
        d.rectangle([lx, ly0, lx + lw, ly1], fill=PAL['cream'])
        d.rectangle([lx - 2, ly0 - 20, lx + lw + 2, ly0], fill=PAL['stone'])            # small cloth hood on the top edge
        for t in range(int(lx), int(lx + lw), 9):
            d.line([t, ly0 - 18, t + 5, ly0 - 2], fill=PAL['white'], width=2)            # woven hood texture
        if k < 2:
            d.rectangle([lx + lw + 2, ly0, lx + lw + gap - 2, ly1], fill=(48, 112, 82))   # jade hinge
        cxl = lx + lw / 2
        if k == 0:   # today: day sign + the five-day market colour (no clock face)
            stamp(img, mask(lambda g: numeral(g, 3, 'v'), 22, 52, 0.04), cxl - 64, ly0 + 26, PAL['ink'])
            stamp_day(img, 'kan', cxl - 36, ly0 + 18, 74)
            cols = [PAL['red'], PAL['white'], PAL['ink'], PAL['maize'], PAL['turq']]
            sx = cxl - (5 * 26 + 4 * 6) / 2
            for i, col in enumerate(cols):
                bx = sx + i * 32
                d.rectangle([bx, ly0 + 130, bx + 26, ly0 + 156], fill=col, outline=PAL['mid'], width=1)
            d.rectangle([sx - 5, ly0 + 125, sx + 31, ly0 + 161], outline=PAL['indigo'], width=4)  # today's market colour
            stamp_block(img, W_KIN, cxl - 30, ly0 + 186, 60, PAL['indigo'])
        elif k == 1:  # water: HA' word + the ration as a jar picture (maize = conserve, March 2035)
            stamp_block(img, W_HA, cxl - 34, ly0 + 14, 68, PAL['indigo'])
            jar_pic(d, cxl - 42, ly0 + 104, 84, 124, 0.55, PAL['maize'])
        else:         # apps: one logogram each
            apps = [('HA', PAL['turq']), ('HUUN', PAL['red']), ('BIH', PAL['indigo']), ('cur_kakaw', PAL['jade']),
                    ('KATUN', PAL['red']), ('NAAH', PAL['jade'])]
            A = int(min((lw - 30) / 2, 70))
            for i, (sid, col) in enumerate(apps):
                r, c = divmod(i, 2)
                ax, ay = lx + (lw - 2 * A - 10) / 2 + c * (A + 10), ly0 + 16 + r * (A + 12)
                d.rounded_rectangle([ax, ay, ax + A, ay + A], radius=12, fill=col)
                stamp_sign(img, sid, ax + 8, ay + 8, A - 16, PAL['white'], 0.06)


def wristband(img, d, x, y, w, h):
    """Woven direction-colour wristband with a small round stone bead reader; no watch face."""
    d.rounded_rectangle([x, y, x + w, y + h], radius=h // 2, fill=PAL['red'])
    m = mask(lambda g: [stepped_tri(g, k / 7, 0.0, (k + 0.85) / 7, 1.0, 3) for k in range(7)], int(w - 40), int(h * 0.5))
    stamp(img, m, x + 20, y + int(h * 0.25), PAL['white'])
    R = int(h * 0.62)
    bx, by = x + w / 2 - R / 2, y + h / 2 - R / 2
    d.ellipse([bx, by, bx + R, by + R], fill=PAL['stone'], outline=PAL['mid'], width=3)
    d.ellipse([bx + R * 0.22, by + R * 0.22, bx + R * 0.78, by + R * 0.78], fill=PAL['cream'])


def panel_device(img, d, x, y, w, h):
    cx, cy = card(img, d, x, y, w, h, '9  Device UI', 'the pocket leaf')
    W_ = w - 48
    pocket_leaf(img, d, cx, cy, W_, 300)
    yy = cy + 322
    items = ["Pocket leaf: a palm-size three-leaf screenfold of matte cream e-paper in a jade-green cover, a cloth hood "
             "on each leaf; never a slab phone.",
             "Left leaf: today's day sign (3 K'an) and the five-day market colour; no clock face, the day is bands of sun.",
             "Middle leaf: the water ration as a jar picture, jade = normal, maize = conserve, red = cut; never a number.",
             "Right leaf: one logogram per app. Spanish is an optional setting, always smaller."]
    tw_ = W_ - 190
    for s in items:
        yy = wrap(d, (cx, yy), s, tw_, 16, PAL['ink'], lh=1.25) + 8
    bw, bh = 160, 58
    bx, by = cx + W_ - bw, cy + 360
    wristband(img, d, bx, by, bw, bh)
    wrap(d, (bx, by + bh + 14), 'Wristband: woven in the birth-direction colour, round stone bead reader; no watch face.',
         bw, 15, PAL['ink'], lh=1.25)
    assert yy < y + h - 8, yy


def panel_ledger(img, d, x, y, w, h):
    cx, cy = card(img, d, x, y, w, h, '10  Water-ledger dashboard', 'the memory machine')
    sx, sy, sw_, sh = cx, cy, w - 48, 470
    d.rounded_rectangle([sx, sy, sx + sw_, sy + sh], radius=12, fill=PAL['indigo'])
    # title row: HA' CH'EN + date
    stamp_block(img, W_HA, sx + 16, sy + 12, 58, PAL['cream'])
    stamp_block(img, W_CHEN, sx + 78, sy + 12, 58, PAL['cream'])
    text(d, (sx + 146, sy + 44), 'Nivel del acuífero', 16, PAL['cream'], anchor='lm')
    stamp_num(img, 3, sx + sw_ - 128, sy + 14, 40, PAL['cream'], 'v')
    stamp_day(img, 'kan', sx + sw_ - 92, sy + 10, 52, PAL['maize'], PAL['cream'])
    # chart
    chx0, chy0, chx1, chy1 = sx + 78, sy + 90, sx + sw_ * 0.62, sy + 300
    for k, n in enumerate((0, 5, 10, 15)):
        yv = chy0 + (chy1 - chy0) * k / 3
        d.line([chx0, yv, chx1, yv], fill=(70, 86, 130), width=2)
        stamp_num(img, n, sx + 18, yv - 20, 40, PAL['cream'])
    # declining stepped series (metres below rim), with seasonal wiggle
    vals = [4.2, 4.0, 4.6, 5.1, 5.8, 5.3, 5.9, 6.6, 7.4, 7.0, 7.9, 8.8, 9.7, 9.3, 10.4, 11.3, 12.1]
    n = len(vals)
    pts = []
    for i, v in enumerate(vals):
        xv = chx0 + (chx1 - chx0) * i / (n - 1)
        yv = chy0 + (chy1 - chy0) * v / 15
        if pts:
            pts.append((xv, pts[-1][1]))
        pts.append((xv, yv))
    d.line(pts, fill=PAL['turq'], width=6)
    d.line([chx0, chy0 + (chy1 - chy0) * 10 / 15, chx1, chy0 + (chy1 - chy0) * 10 / 15], fill=PAL['red'], width=3)
    # days without rain: 143
    rx = sx + sw_ * 0.66
    d.rounded_rectangle([rx, sy + 90, sx + sw_ - 16, sy + 300], radius=10, fill=(56, 72, 118))
    stamp_sign(img, 'month_mol', rx + 12, sy + 100, 70, PAL['cream'])
    stamp_vig(img, 143, rx + 100, sy + 100, 70, PAL['maize'])
    text(d, (rx + 14, sy + 284), 'Días sin lluvia', 15, PAL['cream'], anchor='lm')
    # allocation per city (emblems + bars + vigesimal litres)
    ay = sy + 318
    cities = [('ichkaansiho', 61, PAL['maize']), ('kusamil', 74, PAL['turq']), ('chichen', 58, PAL['maize']),
              ('nojpeten', 92, PAL['jade']), ('qumarkaj', 88, PAL['jade'])]
    cw = (sw_ - 32) / 5
    for i, (city, litres, col) in enumerate(cities):
        xx = sx + 16 + i * cw
        stamp_block(img, emblem(city), xx, ay, 62, PAL['cream'])
        bh = 80 * litres / 100
        d.rectangle([xx + 70, ay + 96 - bh, xx + 88, ay + 96], fill=col)
        stamp_vig(img, litres, xx + 94, ay + 2, 40, PAL['cream'])
    text(d, (sx + 16, sy + sh - 22), 'Reparto por ciudad (litros por persona y día)', 15, PAL['cream'], anchor='lm')
    # memory strip
    my = sy + sh + 14
    d.rounded_rectangle([sx, my, sx + sw_, my + 128], radius=12, fill=PAL['white'])
    stamp_block(img, W_KATUN, sx + 12, my + 14, 70)
    xx = sx + 96
    for lc in (LC_830, LC_2035[:2] + [0, 0, 0]):
        for k, nn in enumerate(lc[:2]):
            stamp_num(img, nn, xx + k * 52, my + 18, 52)
        xx += 128
    text(d, (sx + 96, my + 96), '10.0 (AD 830)', 16, PAL['ink'])
    text(d, (sx + 224, my + 96), '13.1 (now)', 16, PAL['ink'])
    wrap(d, (sx + 360, my + 12), "Every chart pairs today's k'atun with the matching k'atun of the 9th-century drought "
         "from the codices. Red line: the collapse-era low.", sw_ - 370, 16, PAL['ink'])


def panel_currency(img, d, x, y, w, h):
    cx, cy = card(img, d, x, y, w, h, '11  Currency')
    S = 92
    marks = [('cur_kakaw', 'kakaw', 'unit'), ('cur_pati', 'pati', '= 400 kakaw'), ('cur_pay', 'pay', 'contactless')]
    cw = (w - 48) / 3
    for i, (sid, nm, sub) in enumerate(marks):
        xx = cx + i * cw + (cw - S) / 2
        stamp_sign(img, sid, xx, cy, S, PAL['ink'])
        text(d, (xx + S / 2, cy + S + 16), nm, 18, PAL['ink'], True, anchor='mm')
        text(d, (xx + S / 2, cy + S + 38), sub, 15, PAL['mid'], anchor='mm')
    yy = cy + S + 64
    # the stone reader: a small round stone with a blank glowing face (no coins, no card terminal)
    R = 66
    ccx = cx + R + 4
    d.ellipse([ccx - R, yy, ccx + R, yy + 2 * R], fill=PAL['stone'], outline=PAL['mid'], width=3)
    d.ellipse([ccx - R + 18, yy + 18, ccx + R - 18, yy + 2 * R - 18], fill=PAL['white'], outline=(236, 222, 190), width=6)
    text(d, (ccx, yy + 2 * R + 18), 'stone reader', 15, PAL['mid'], anchor='mm')
    # bean change: real cacao beans, legal under 20 kakaw
    bx0 = cx + 2 * R + 30
    for i, (u, v) in enumerate([(0, 0), (34, 6), (68, -2), (14, 40), (50, 44), (86, 36)]):
        d.ellipse([bx0 + u, yy + 34 + v, bx0 + u + 30, yy + 34 + v + 18], fill=(92, 52, 38), outline=PAL['ink'], width=2)
    text(d, (bx0 + 58, yy + 2 * R + 18), 'bean change', 15, PAL['mid'], anchor='mm')
    # one pati: a folded plain white cotton tile with a woven hem (a price marker, never a note)
    tx0 = bx0 + 140
    tw0, th0 = x + w - 24 - tx0, 104
    d.rectangle([tx0, yy + 14, tx0 + tw0, yy + 14 + th0], fill=PAL['white'], outline=PAL['stone'], width=3)
    d.line([tx0, yy + 14 + th0 / 2, tx0 + tw0, yy + 14 + th0 / 2], fill=PAL['stone'], width=2)
    m = mask(lambda g: [stepped_tri(g, k / 8, 0.0, (k + 0.8) / 8, 1.0, 2) for k in range(8)], int(tw0 - 12), 14)
    stamp(img, m, tx0 + 6, yy + th0 - 6, PAL['turq'])
    text(d, (tx0 + tw0 / 2, yy + 2 * R + 18), 'one pati, cloth tile', 15, PAL['mid'], anchor='mm')
    yy += 2 * R + 48
    # receipt on the pocket leaf (amounts are bar-and-dot only on leaves and ledgers)
    d.rounded_rectangle([cx, yy, cx + 200, yy + 112], radius=10, fill=PAL['cream'], outline=PAL['indigo'], width=3)
    stamp_sign(img, 'cur_kakaw', cx + 10, yy + 18, 76)
    stamp_vig(img, 45, cx + 96, yy + 6, 54)
    wrap(d, (cx + 220, yy + 4), 'Receipt on the pocket leaf: 45 kakaw = 2 over 5. Market prices are bean dishes and '
         'cloth tiles, never numerals.', x + w - cx - 244, 16, PAL['ink'])
    yy += 126
    wrap(d, (cx, yy), "Amounts are vigesimal stacks after the bean mark; no notes, no coins, no Spanish on money.",
         w - 48, 16, PAL['ink'])


def roundel(img, d, x, y, S, bg, spec, fg=PAL['white'], ring=None):
    d.ellipse([x, y, x + S, y + S], fill=bg)
    if ring:
        d.ellipse([x + 5, y + 5, x + S - 5, y + S - 5], outline=ring, width=4)
    stamp_block(img, spec, x + S * 0.17, y + S * 0.17, S * 0.66, fg)


def panel_vehicles(img, d, x, y, w, h):
    cx, cy = card(img, d, x, y, w, h, '12  Vehicle emblems')
    S = 104
    items = [('League (multepal)', PAL['jade'], dict(main='month_pop'), PAL['cream']),
             ('Sakbih rail', PAL['turq'], dict(main='BIH'), PAL['white']),
             ('Water authority', PAL['indigo'], W_HA, PAL['cream']),
             ('League Air', PAL['red'], dict(main='IK'), PAL['white']),
             ("Ichkaansiho' city", PAL['cream'], W_EMBLEM, PAL['indigo']),
             ('Coast guard', PAL['ink'], dict(main='month_kayab'), PAL['turq'])]
    cw = (w - 48) / 3
    for i, (nm, bg, spec, fg) in enumerate(items):
        r, c = divmod(i, 3)
        xx = cx + c * cw + (cw - S) / 2
        yy = cy + r * (S + 42)
        roundel(img, d, xx, yy, S, bg, spec, fg, ring=PAL['indigo'] if bg == PAL['cream'] else None)
        text(d, (xx + S / 2, yy + S + 15), nm, 15, PAL['ink'], anchor='mm')
    yy = cy + 2 * (S + 42) + 4
    lw, lh = w - 48, 132
    d.rounded_rectangle([cx, yy, cx + lw, yy + lh], radius=30, fill=PAL['white'])
    d.rectangle([cx + 20, yy + lh - 40, cx + lw - 20, yy + lh - 14], fill=PAL['turq'])
    m = mask(lambda g: [stepped_tri(g, k / 12, 0.0, (k + 0.8) / 12, 1.0, 3) for k in range(12)], lw - 40, 22)
    stamp(img, m, cx + 20, yy + lh - 62, PAL['red'])
    for k in range(3):
        d.rounded_rectangle([cx + 34 + k * 62, yy + 16, cx + 84 + k * 62, yy + 44], radius=6, fill=PAL['indigo'])
    roundel(img, d, cx + lw - 92, yy + 6, 62, PAL['turq'], dict(main='BIH'))
    stamp_vig(img, 27, cx + lw - 140, yy + 12, 38, PAL['ink'])
    yy += lh + 10
    wrap(d, (cx, yy), "Emblem roundel at the nose and doors; fleet number in bar-and-dot (27 = 1 over 7). "
         "Liveries: turquoise and red stepped triangles, varied by operator.", w - 48, 16, PAL['ink'])


def panel_library(img, d, x, y, w, h):
    cx, cy = card(img, d, x, y, w, h, '13  Library signage')
    lw = w - 48
    d.rounded_rectangle([cx, cy, cx + lw, cy + 430], radius=12, fill=PAL['jade'])
    stamp_block(img, W_HUUN, cx + 16, cy + 12, 80, PAL['cream'])
    stamp_block(img, W_NAAH, cx + 100, cy + 12, 80, PAL['cream'])
    text(d, (cx + 18, cy + 108), 'Biblioteca', 20, PAL['cream'], anchor='lm')
    rows = [(3, W_HUUN, 'Códices'), (2, W_KATUN, "Crónicas por k'atun"), (1, W_KIN, 'Calendario público'),
            (0, W_CHEN, 'Archivo del agua')]
    yy = cy + 132
    for fl, sp, es in rows:
        d.line([cx + 14, yy - 6, cx + lw - 14, yy - 6], fill=PAL['cream'], width=2)
        stamp(img, mask(lambda g, fl=fl: numeral(g, fl, 'v'), 34, 62, 0.04), cx + 16, yy + 2, PAL['cream'])
        stamp_block(img, sp, cx + 58, yy + 2, 62, PAL['cream'])
        text(d, (cx + 132, yy + 33), es, 17, PAL['cream'], anchor='lm')
        yy += 74
    yy = cy + 444
    d.rounded_rectangle([cx, yy, cx + lw, yy + 172], radius=8, fill=PAL['white'])
    stamp_block(img, W_HUUN, cx + 12, yy + 10, 60)
    for k, nn in enumerate(LC_830[:2]):
        stamp_num(img, nn, cx + 88 + k * 58, yy + 12, 56)
    text(d, (cx + 14, yy + 88), 'Crónicas del colapso', 17, PAL['ink'], anchor='lm')
    text(d, (cx + 14, yy + 112), "k'atun 10.0 (830 d. C.)", 15, PAL['mid'], anchor='lm')
    note(d, (cx + 14, yy + 138), "Shelf mark = Long Count k'atun", 14, PAL['ink'])
    note(d, (cx + 14, yy + 156), 'of the period the book covers.', 14, PAL['ink'])


def footer(img, d, y):
    x = 60
    chips = [('turq', 'Maya blue #4FA9BC'), ('red', 'achiote #B2462E'), ('indigo', 'indigo #2B3A67'),
             ('cream', 'lime cream #EDE3CF'), ('maize', 'maize #DEAE3C'), ('jade', 'jade #3E8E68'), ('ink', 'ink #1F1F1F')]
    for k, lab in chips:
        d.rounded_rectangle([x, y, x + 34, y + 34], radius=6, fill=PAL[k], outline=PAL['mid'], width=1)
        text(d, (x + 44, y + 17), lab, 18, PAL['ink'], anchor='lm')
        x += 54 + tw(lab, 18) + 20
    text(d, (x + 20, y + 17), "Never cobalt, never Greek key, never pseudo-glyph strings. Romanisation (CAPS = logogram, "
         "lower case = syllable) is for production only, never on in-world signs.", 18, PAL['ink'], anchor='lm')


def build_board():
    img = Image.new('RGB', (3840, 2160), PAL['grey'])
    d = ImageDraw.Draw(img)
    header(img, d)
    L, G_ = 60, 30
    y1, h1 = 206, 640
    ws = [1010, 1150, 520, 980]
    gap1 = (3720 - sum(ws)) / 3
    xx = L
    for fn, wv in zip([panel_grammar, panel_syllabary, panel_reading, panel_numerals], ws):
        fn(img, d, int(xx), y1, wv, h1)
        xx += wv + gap1
    y2, h2 = y1 + h1 + G_, 446
    ws2 = [1680, 1360, 620]
    gap2 = (3720 - sum(ws2)) / 2
    xx = L
    for fn, wv in zip([panel_tzolkin, panel_haab, panel_date], ws2):
        fn(img, d, int(xx), y2, wv, h2)
        xx += wv + gap2
    y3 = y2 + h2 + G_
    h3 = 2160 - 84 - y3
    ws3 = [690, 650, 850, 500, 520, 430]
    gap3 = (3720 - sum(ws3)) / 5
    xx = L
    for fn, wv in zip([panel_wayfinding, panel_device, panel_ledger, panel_currency, panel_vehicles, panel_library], ws3):
        fn(img, d, int(xx), y3, wv, h3)
        xx += wv + gap3
    footer(img, d, 2160 - 60)
    return img, dict(y1=y1, y2=y2, y3=y3, h3=h3)


# ======================================================================= exports
def export_glyphs():
    GLY.mkdir(parents=True, exist_ok=True)
    files = {}
    S = 512

    def save(name, layers):
        im = Image.new('RGBA', (S, S), (0, 0, 0, 0))
        for m, col in layers:
            stamp(im, m, 0, 0, col)
        p = GLY / (name + '.png')
        im.save(p)
        files[name] = str(p.relative_to(ROOT))

    for i, (sid, nm, mean) in enumerate(DAYS):
        fm, im_ = day_masks(sid, S)
        save('day_%02d_%s' % (i + 1, sid), [(fm, PAL['red']), (im_, PAL['ink'])])
    for i, (sid, nm, mean) in enumerate(MONTHS):
        fm, im_ = month_masks(sid, S)
        save('month_%02d_%s' % (i + 1, sid), [(fm, PAL['red'] if sid == 'wayeb' else PAL['indigo']), (im_, PAL['ink'])])
    for n in range(20):
        save('num_%02d' % n, [(mask(lambda g, n=n: numeral(g, n, 'h'), S, S, 0.06), PAL['ink'])])
        save('num_%02d_v' % n, [(mask(lambda g, n=n: numeral(g, n, 'v'), S, S, 0.06), PAL['ink'])])
    for sid in [k for k, v in INFO.items() if v['kind'] in ('logogram', 'syllable', 'affix', 'place', 'currency')]:
        save(sid.lower(), [(mask(G[sid], S, S, 0.06), PAL['ink'])])
    for sid, fn, mean, es, con in PICTOS:
        save(sid, [(mask(fn, S, S, 0.08), PAL['ink'])])
    save('pic_arrow', [(mask(arrow, S, S, 0.08), PAL['ink'])])
    words = {'word_kakaw': W_KAKAW, 'word_ha': W_HA, 'word_utsib': W_UTSIB, 'word_sak': W_SAK, 'word_bih': W_BIH,
             'word_huun': W_HUUN, 'word_naah': W_NAAH, 'word_kin': W_KIN, 'word_chen': W_CHEN, 'word_katun': W_KATUN}
    for c in EMBLEMS:
        words['emblem_' + c] = emblem(c)
    for k, sp in words.items():
        save(k, [(block_mask(sp, S), PAL['ink'])])
    return files, words


def write_spec(files, words):
    def f_for(sid):
        for k, v in files.items():
            if k == sid.lower() or k.endswith('_' + sid.replace('day_', '').replace('month_', '')) and \
                    (sid.startswith('day_') and k.startswith('day_') or sid.startswith('month_') and k.startswith('month_')):
                return v
        return files.get(sid.lower())

    inv = []
    for sid, info in INFO.items():
        e = dict(id=sid, **info)
        e['file'] = f_for(sid)
        if info['kind'] == 'numeral':
            e['file_vertical'] = files.get(sid + '_v')
        inv.append(e)
    blocks = []
    readings = {'word_kakaw': ('ka-ka-wa', 'kakaw', 'cacao; currency'), 'word_ha': ("HA'-a", "ha'", 'water'),
                'word_utsib': ("u-ts'i-b'i", "u ts'ib", 'the writing/painting of (signature)'),
                'word_sak': ('SAK', 'sak', 'white'), 'word_bih': ('BIH', 'bih', 'road'),
                'word_huun': ('HUUN', 'huun', 'book'), 'word_naah': ('NAAH', 'naah', 'house'),
                'word_kin': ("K'IN", "k'in", 'sun, day, heat'), 'word_chen': ("CH'EN", "ch'en", 'well, cenote'),
                'word_katun': ("K'ATUN", "k'atun", '7,200-day period')}
    for k, sp in words.items():
        r = readings.get(k)
        if k.startswith('emblem_'):
            city = k[7:]
            r = ("K'UH-" + city.upper() + '-AJAW', "k'uhul %s ajaw" % INFO[EMBLEMS[city]]['reading'],
                 'emblem glyph of %s (city badge, operator emblem)' % INFO[EMBLEMS[city]]['reading'])
        blocks.append(dict(id=k, block=sp, transliteration=r[0], transcription=r[1], meaning=r[2], file=files[k]))
    spec = {
        'world': 'maya', 'name': "ts'íib, Maya League logosyllabic script (2035 standard)", 'date': '2026-10-25',
        'board': 'canon/maya/script_board.png', 'builder': 'scripts/script_boards/maya.py',
        'decisions': [
            "The League never stopped writing: ts'íib is the Classic/Postclassic logosyllabic system in continuous use, "
            "standardised as a printed and screen typeface. It stays logosyllabic (~400 logograms + ~90 CV syllables), "
            "like kanji with kana: logograms for core words, place names and the calendar; syllables for everything else "
            "and for foreign names.",
            'Block grammar: square block, main sign + compressed affixes (prefix, superfix, subfix, postfix); read left '
            'before right, top before bottom. Doubling dots, phonetic complements and synharmonic spelling are kept.',
            'Reading order: paired columns (A1 B1, A2 B2 ...) for books, stelae and ledgers; a single left-to-right line '
            '("line mode") for screens, signs and captions.',
            'Numerals: bar-and-dot, shell zero, base 20 stacked bottom-up for any value of 20 or more; numeral left of a '
            'sign uses vertical bars, above or alone horizontal bars.',
            "Calendar: Tzolk'in day signs in a red cartouche on a three-lobe pedestal; Haab' months in an indigo frame "
            "without pedestal; Wayeb' in a red frame (closed days). Dates: Long Count, then Tzolk'in, then Haab' "
            "(GMT 584283). 20 March 2035 = 13.1.2.10.4, 3 K'an 17 Kumk'u.",
            'Emblem glyphs (K\'UH prefix + AJAW superfix + place sign) are the city badges and operator emblems; '
            "the League seal is the pop (woven mat) sign of the multepal.",
            'Currency: kakaw (cacao bean mark), pati = 400 kakaw (cotton mantle mark); amounts as vigesimal stacks.',
            'Second language: Spanish only, as a smaller line below the glyph line, never alone, never above, plain sans.',
            'Honesty rule: every shape here is a 2035 type design that keeps the diagnostic element of a real sign '
            '(K\'IN quatrefoil, Ik\' T, Kimi percent, Ajaw face, ka comb, Pop mat, Kawak grapes, emblem structure); none '
            'is a tracing of a monument and none is a pseudo-glyph. Signs not in this inventory do not exist yet.',
        ],
        'palette': {k: HEX[k] for k in ('turq', 'red', 'indigo', 'cream', 'maize', 'jade', 'ink')},
        'colour_rules': {
            'glyph_ink': 'ink #1F1F1F or indigo #2B3A67 on lime cream #EDE3CF; reversed: cream/white on turquoise, indigo or jade',
            'day_cartouche': 'achiote red #B2462E frame and pedestal, ink interior',
            'month_frame': "indigo #2B3A67 frame, ink interior; Wayeb' red",
            'signage_grounds': 'turquoise = transit/water/general, indigo = utilities and water authority, '
                               'maize = warnings (heat, drought), jade = League/council/library, red = air and alarms',
            'banned': 'cobalt/royal/Delft blue, Greek-key meanders, gold metallic glyphs, pseudo-glyph strings',
        },
        'signage_rules': [
            'Order on every sign: pictogram (optional, left) > glyph line (largest) > Spanish line (below).',
            'Spanish line cap height at most 55% of the glyph block height; plain sans (DejaVu Sans), sentence case, correct accents.',
            'Spanish never appears alone and never above or larger than the glyph line; money and emblems carry no Spanish.',
            'Arrows are stepped-triangle arrows (pic_arrow), rotated in 90-degree steps only.',
            'Numbers on signs, devices, fleets and prices are bar-and-dot; vigesimal stacks for 20+.',
            'One glyph line per sign, max four blocks; longer text goes to paired columns on boards and screens.',
        ],
        'caption_rules': [
            'Bible grid captions stay English production labels drawn by scripts/caption.py; they are not in-world text.',
            'In-world signage in renders: the render shows a blank plain panel; the glyph line and Spanish line are composited '
            'in code from canon/maya/glyphs/ (recolour by alpha), following signage_rules.',
            'Romanisation (CAPS = logogram, lower case = syllable, italics = transcription) is for production docs only, never on in-world signs.',
            'When this board is attached to a render as a reference, the prompt must still say: no letters, glyphs or numbers drawn; signs are blank panels.',
        ],
        'render_reference_sentence': 'Reference image 3 is the script board: use it only for sign-panel shapes, colours and placement; '
                                     'draw every sign blank, no glyphs, letters or numbers.',
        'inventory': inv,
        'words': blocks,
        'open': ['Draw the remaining ~81 CV syllables and more logograms with an epigrapher before any longer text is used.',
                 'Real Maya-speaking advisers to review readings and Yucatec usage (planned project-wide).'],
    }
    (OUT / 'script_spec.json').write_text(json.dumps(spec, indent=1, ensure_ascii=False))


if __name__ == '__main__':
    img, lay = build_board()
    OUT.mkdir(parents=True, exist_ok=True)
    img.save(OUT / 'script_board.png')
    files, words = export_glyphs()
    write_spec(files, words)
    print('board', OUT / 'script_board.png', lay)
    print('glyphs', len(files))
