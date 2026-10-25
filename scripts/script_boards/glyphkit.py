"""glyphkit: tiny vector-style drawing kit for the Four Suns script boards (Pillow only).

Glyphs are drawn in a 0..100 unit box (y down) with codex conventions: flat fills, one ink
contour weight. Every glyph can be drawn in full colour or in a one-colour "mono" pictogram
mode: pigment fills and standalone strokes -> fg; ink contours, interior detail lines, solid-ink fills
and "paper" fills -> knock-outs (bg or transparent). Pictogram figures use a near-black FIG colour so
they stay figure in mono.
Supersampled 4x and downsampled with LANCZOS for clean edges.
"""
import math
from PIL import Image, ImageDraw, ImageFont

TRANSPARENT = (0, 0, 0, 0)


def rgba(c, a=255):
    return tuple(c[:3]) + (a,)


def bz(p0, p1, p2, p3, n=24):
    """Cubic bezier points (inclusive)."""
    out = []
    for i in range(n + 1):
        t = i / n
        u = 1 - t
        out.append((u**3 * p0[0] + 3 * u * u * t * p1[0] + 3 * u * t * t * p2[0] + t**3 * p3[0],
                    u**3 * p0[1] + 3 * u * u * t * p1[1] + 3 * u * t * t * p2[1] + t**3 * p3[1]))
    return out


def qz(p0, p1, p2, n=20):
    out = []
    for i in range(n + 1):
        t = i / n
        u = 1 - t
        out.append((u * u * p0[0] + 2 * u * t * p1[0] + t * t * p2[0], u * u * p0[1] + 2 * u * t * p1[1] + t * t * p2[1]))
    return out


def arcpts(cx, cy, rx, ry, a0, a1, n=40):
    """Points on an ellipse arc, angles in degrees (0 = +x, 90 = +y/down)."""
    return [(cx + rx * math.cos(math.radians(a0 + (a1 - a0) * i / n)),
             cy + ry * math.sin(math.radians(a0 + (a1 - a0) * i / n))) for i in range(n + 1)]


def spiral(cx, cy, r0, r1, a0, turns, n=60):
    """Archimedean spiral from radius r0 (outer) to r1 (inner), start angle a0 (deg); turns may be negative."""
    pts = []
    for i in range(n + 1):
        t = i / n
        a = math.radians(a0 + 360 * turns * t)
        r = r0 + (r1 - r0) * t
        pts.append((cx + r * math.cos(a), cy + r * math.sin(a)))
    return pts


def tube(center, w0, w1=None, caps=False):
    """Polygon around a centre-line with width tapering from w0 to w1."""
    if w1 is None:
        w1 = w0
    L, R = [], []
    n = len(center)
    for i, (x, y) in enumerate(center):
        if i == 0:
            dx, dy = center[1][0] - x, center[1][1] - y
        elif i == n - 1:
            dx, dy = x - center[i - 1][0], y - center[i - 1][1]
        else:
            dx, dy = center[i + 1][0] - center[i - 1][0], center[i + 1][1] - center[i - 1][1]
        m = math.hypot(dx, dy) or 1
        nx, ny = -dy / m, dx / m
        w = (w0 + (w1 - w0) * i / max(1, n - 1)) / 2
        L.append((x + nx * w, y + ny * w))
        R.append((x - nx * w, y - ny * w))
    return L + R[::-1]


def rot(pts, cx, cy, deg):
    a = math.radians(deg)
    c, s = math.cos(a), math.sin(a)
    return [(cx + (x - cx) * c - (y - cy) * s, cy + (x - cx) * s + (y - cy) * c) for x, y in pts]


def tr(pts, dx=0, dy=0, sx=1, sy=None, ox=0, oy=0):
    sy = sx if sy is None else sy
    return [(ox + (x - ox) * sx + dx, oy + (y - oy) * sy + dy) for x, y in pts]


class Pen:
    """Draws on a supersampled RGBA canvas in 0..100 units."""

    def __init__(self, size=512, ss=4, mono=None, bg=TRANSPARENT, lw=2.6, ink=(27, 26, 24), light=()):
        self.size, self.ss = size, ss
        self.S = size * ss
        self.k = self.S / 100.0
        self.mono = mono            # None = colour, else fg RGB(A) for pictogram mode
        self.bg = bg if mono is None else (bg if len(bg) == 4 else rgba(bg))
        self.knock = TRANSPARENT if mono is not None and bg == TRANSPARENT else self.bg
        self.im = Image.new('RGBA', (self.S, self.S), TRANSPARENT if mono is not None else bg)
        if mono is not None and bg != TRANSPARENT:
            self.im = Image.new('RGBA', (self.S, self.S), rgba(bg))
        self.d = ImageDraw.Draw(self.im)
        self.lw = lw
        self.ink = ink
        self.light = set(tuple(c[:3]) for c in light)   # colours treated as "paper" in mono mode

    # ---- colour mapping
    def F(self, c):
        if c is None:
            return None
        if self.mono is None:
            return rgba(c)
        if tuple(c[:3]) in self.light or tuple(c[:3]) == tuple(self.ink[:3]):
            return self.knock   # paper and solid ink become knock-outs
        return rgba(self.mono)

    def OL(self):
        return rgba(self.ink) if self.mono is None else self.knock

    def P(self, pts):
        return [(x * self.k, y * self.k) for x, y in pts]

    def W(self, w):
        return max(1, int(round(w * self.k)))

    # ---- primitives
    def poly(self, pts, fill, ol=True, w=None):
        w = self.lw if w is None else w
        self.d.polygon(self.P(pts), fill=self.F(fill))
        if ol:
            self.stroke(list(pts) + [pts[0]], w, role='detail')

    def ell(self, cx, cy, rx, ry, fill, ol=True, w=None):
        w = self.lw if w is None else w
        box = [(cx - rx) * self.k, (cy - ry) * self.k, (cx + rx) * self.k, (cy + ry) * self.k]
        if fill is not None:
            self.d.ellipse(box, fill=self.F(fill))
        if ol:
            self.d.ellipse(box, outline=self.OL(), width=self.W(w))

    def circ(self, cx, cy, r, fill, ol=True, w=None):
        self.ell(cx, cy, r, r, fill, ol, w)

    def rect(self, x0, y0, x1, y1, fill, ol=True, r=0, w=None):
        w = self.lw if w is None else w
        box = [x0 * self.k, y0 * self.k, x1 * self.k, y1 * self.k]
        if r:
            self.d.rounded_rectangle(box, radius=r * self.k, fill=self.F(fill),
                                     outline=self.OL() if ol else None, width=self.W(w) if ol else 0)
        else:
            self.d.rectangle(box, fill=self.F(fill), outline=self.OL() if ol else None, width=self.W(w) if ol else 0)

    def stroke(self, pts, w, col=None, role='stroke', caps=True):
        """role 'detail' = interior line (knock-out in mono); 'stroke' = standalone line (fg in mono)."""
        if self.mono is None:
            c = rgba(col if col is not None else self.ink)
        else:
            if role == 'detail' or (col is not None and tuple(col[:3]) in self.light):
                c = self.knock  # standalone strokes of any colour stay figure
            else:
                c = rgba(self.mono)
        P = self.P(pts)
        W = self.W(w)
        if len(P) > 1:
            self.d.line(P, fill=c, width=W, joint='curve')
        if caps:
            r = W / 2.0
            for (x, y) in (P[0], P[-1]):
                self.d.ellipse([x - r, y - r, x + r, y + r], fill=c)

    def ring(self, cx, cy, r, w, col=None):
        """Standalone ring (figure in mono)."""
        self.stroke(arcpts(cx, cy, r, r, 0, 360, 72), w, col, role='stroke')

    def frame(self, pts, w, col=None):
        """Standalone closed outline (figure in mono)."""
        self.stroke(list(pts) + [pts[0], pts[1]], w, col, role='stroke')

    def dot(self, cx, cy, r, col):
        self.ell(cx, cy, r, r, col, ol=False)

    def image(self, size=None):
        size = size or self.size
        return self.im.resize((size, size), Image.LANCZOS)


def font(path, size, index=0):
    try:
        return ImageFont.truetype(path, size, index=index)
    except OSError:
        return ImageFont.load_default()


def text_w(d, t, f):
    bb = d.textbbox((0, 0), t, font=f)
    return bb[2] - bb[0], bb[3] - bb[1], bb


def wrap(d, text, f, width):
    words, lines, cur = text.split(), [], ''
    for wd in words:
        t = (cur + ' ' + wd).strip()
        if text_w(d, t, f)[0] <= width:
            cur = t
        else:
            if cur:
                lines.append(cur)
            cur = wd
    if cur:
        lines.append(cur)
    return lines
