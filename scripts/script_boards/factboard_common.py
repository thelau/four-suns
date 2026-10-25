"""factboard_common: canvas and chart helpers shared by the Four Suns city fact boards (code-drawn, 3840x2160).

Everything is drawn at K x supersampling and downsampled with LANCZOS. Coordinates are final pixels.
"""
import math
import os

from PIL import Image, ImageDraw, ImageFont

W, H, K = 3840, 2160, 2


def font_pair(kind):
    if kind == 'arial':
        return '/System/Library/Fonts/Supplemental/Arial.ttf', '/System/Library/Fonts/Supplemental/Arial Bold.ttf'
    import matplotlib
    d = os.path.join(matplotlib.get_data_path(), 'fonts', 'ttf')
    return os.path.join(d, 'DejaVuSans.ttf'), os.path.join(d, 'DejaVuSans-Bold.ttf')


def mix(a, b, t):
    return tuple(int(round(a[i] * (1 - t) + b[i] * t)) for i in range(3))


class Canvas:
    def __init__(self, bg, fonts='arial'):
        self.bg = bg
        self.im = Image.new('RGB', (W * K, H * K), bg)
        self.d = ImageDraw.Draw(self.im)
        self.reg, self.bold = font_pair(fonts)
        self._f, self._g = {}, {}

    # ---- basics
    def s(self, v):
        return int(round(v * K))

    def f(self, size, bold=False):
        k = (size, bold)
        if k not in self._f:
            self._f[k] = ImageFont.truetype(self.bold if bold else self.reg, self.s(size))
        return self._f[k]

    def rect(self, x0, y0, x1, y1, fill=None, outline=None, w=0, r=0):
        box = [self.s(x0), self.s(y0), self.s(x1), self.s(y1)]
        if r:
            self.d.rounded_rectangle(box, radius=self.s(r), fill=fill, outline=outline, width=self.s(w) if outline else 0)
        else:
            self.d.rectangle(box, fill=fill, outline=outline, width=self.s(w) if outline else 0)

    def poly(self, pts, fill=None, outline=None, w=0):
        P = [(self.s(x), self.s(y)) for x, y in pts]
        if fill is not None:
            self.d.polygon(P, fill=fill)
        if outline:
            self.d.line(P + [P[0], P[1]], fill=outline, width=self.s(w), joint='curve')

    def circle(self, cx, cy, r, fill=None, outline=None, w=0):
        self.d.ellipse([self.s(cx - r), self.s(cy - r), self.s(cx + r), self.s(cy + r)], fill=fill, outline=outline,
                       width=self.s(w) if outline else 0)

    def line(self, pts, fill, w, curve=True):
        P = [(self.s(x), self.s(y)) for x, y in pts]
        self.d.line(P, fill=fill, width=max(1, self.s(w)), joint='curve' if curve else None)
        r = self.s(w) / 2
        if curve and w >= 4:
            for x, y in (P[0], P[-1]):
                self.d.ellipse([x - r, y - r, x + r, y + r], fill=fill)

    def dashed(self, p0, p1, fill, w, dash=18, gap=12):
        L = math.dist(p0, p1)
        n = int(L // (dash + gap)) + 1
        for i in range(n):
            a = i * (dash + gap) / L
            b = min(1, (i * (dash + gap) + dash) / L)
            self.line([(p0[0] + (p1[0] - p0[0]) * a, p0[1] + (p1[1] - p0[1]) * a),
                       (p0[0] + (p1[0] - p0[0]) * b, p0[1] + (p1[1] - p0[1]) * b)], fill, w, curve=False)

    def text(self, x, y, t, size=28, bold=False, fill=(26, 24, 22), anchor='la'):
        self.d.text((self.s(x), self.s(y)), t, font=self.f(size, bold), fill=fill, anchor=anchor)

    def tw(self, t, size, bold=False):
        b = self.d.textbbox((0, 0), t, font=self.f(size, bold))
        return (b[2] - b[0]) / K

    def halo_text(self, x, y, t, size, bold, fill, halo, anchor='mm', hw=5):
        for dx in range(-hw, hw + 1, 2):
            for dy in range(-hw, hw + 1, 2):
                if dx * dx + dy * dy <= hw * hw + 1:
                    self.d.text((self.s(x + dx), self.s(y + dy)), t, font=self.f(size, bold), fill=halo, anchor=anchor)
        self.text(x, y, t, size, bold, fill, anchor)

    # ---- raster glyphs (transparent PNGs), trimmed and fitted into a box
    def png(self, path, box_w, box_h=None, trim=True):
        box_h = box_h or box_w
        key = (path, round(box_w), round(box_h), trim)
        if key not in self._g:
            im = Image.open(path).convert('RGBA')
            if trim:
                bb = im.getchannel('A').point(lambda a: 255 if a > 20 else 0).getbbox()
                if bb:
                    im = im.crop(bb)
            sc = min(self.s(box_w) / im.width, self.s(box_h) / im.height)
            im = im.resize((max(1, int(im.width * sc)), max(1, int(im.height * sc))), Image.LANCZOS)
            self._g[key] = im
        return self._g[key]

    def put(self, path, x, y, box_w, box_h=None, anchor='c', trim=True):
        """Paste a PNG fitted in a box whose top-left is (x, y); centred inside it."""
        box_h = box_h or box_w
        im = self.png(path, box_w, box_h, trim)
        px = self.s(x) + (self.s(box_w) - im.width) // 2
        py = self.s(y) + (self.s(box_h) - im.height) // 2
        if anchor == 'b':
            py = self.s(y) + self.s(box_h) - im.height
        self.im.paste(im, (px, py), im)
        return im.width / K, im.height / K

    def paste_img(self, im, x, y):
        self.im.paste(im, (self.s(x), self.s(y)), im if im.mode == 'RGBA' else None)

    def save(self, base):
        out = self.im.resize((W, H), Image.LANCZOS)
        out.save(base + '.png', optimize=True)
        out.convert('RGB').save(base + '.jpg', quality=92)
        return out


# ---------------------------------------------------------------- panels
def panel(c, x, y, w, h, title, pal, sub=None, num=None):
    """Panel with a heading at 56 px."""
    c.rect(x, y, x + w, y + h, fill=pal['panel'], outline=pal['ink'], w=3, r=14)
    c.rect(x, y, x + w, y + 84, fill=pal['head'], r=14)
    c.rect(x, y + 50, x + w, y + 84, fill=pal['head'])
    c.text(x + 28, y + 42, title, 56, True, pal['headtxt'], anchor='lm')
    if sub:
        tw = c.tw(title, 56, True)
        c.text(x + 28 + tw + 24, y + 48, sub, 28, False, pal['headsub'], anchor='lm')
    return y + 84


# ---------------------------------------------------------------- charts
def pyramid(c, x, y, w, h, bands, men, women, col_m, col_w, ink, grey, total, label_total=None):
    """Age pyramid. bands listed youngest first; drawn oldest at the top. Returns nothing."""
    n = len(bands)
    rh = h / n
    mid = x + w / 2
    gap = 76                                   # half width of the label column
    half = w / 2 - gap - 70
    mx = max(max(men), max(women))
    sc = half / mx
    for i in range(n):
        b = n - 1 - i
        yy = y + i * rh
        bh = rh * 0.74
        by = yy + (rh - bh) / 2
        mw, ww = men[b] * sc, women[b] * sc
        c.rect(mid - gap - mw, by, mid - gap, by + bh, fill=col_m, outline=ink, w=2)
        c.rect(mid + gap, by, mid + gap + ww, by + bh, fill=col_w, outline=ink, w=2)
        c.text(mid, yy + rh / 2, bands[b], 30, True, ink, anchor='mm')
        c.text(mid - gap - mw - 10, yy + rh / 2, str(men[b]), 28, False, ink, anchor='rm')
        c.text(mid + gap + ww + 10, yy + rh / 2, str(women[b]), 28, False, ink, anchor='lm')


def stackbar(c, x, y, w, h, segs, ink, cells=None, gutter=3):
    """Horizontal stacked bar; segs = [(value, colour)], total = sum. Returns [(x0, x1)]."""
    tot = sum(v for v, _ in segs)
    xx = x
    spans = []
    for v, col in segs:
        sw = w * v / tot
        c.rect(xx, y, xx + sw, y + h, fill=col)
        spans.append((xx, xx + sw))
        xx += sw
    if cells:
        for i in range(1, cells):
            px = x + w * i / cells
            c.line([(px, y), (px, y + h)], (255, 255, 255), 1, curve=False)
    for (a, b) in spans:
        c.line([(b, y - 2), (b, y + h + 2)], ink, 3, curve=False)
    c.rect(x, y, x + w, y + h, outline=ink, w=3)
    return spans


def donut(c, cx, cy, ro, ri, segs, ink, hole, start=-90):
    """segs = [(value, colour)] -> returns mid-angle (rad) per segment."""
    tot = sum(v for v, _ in segs)
    a0 = start
    mids = []
    box = [c.s(cx - ro), c.s(cy - ro), c.s(cx + ro), c.s(cy + ro)]
    for v, col in segs:
        a1 = a0 + 360 * v / tot
        c.d.pieslice(box, a0, a1, fill=col, outline=ink, width=c.s(3))
        mids.append(math.radians((a0 + a1) / 2))
        a0 = a1
    c.circle(cx, cy, ri, fill=hole, outline=ink, w=3)
    return mids


def climate(c, x, y, w, h, labels, high, low, rain, tmax, rmax, tticks, rticks, col_hi, col_lo, col_rain,
            ink, grey, grid, shade=None, shade_col=None):
    """Monthly (or veintena) chart: rain bars (right axis), high and low temperature lines (left axis)."""
    ax0, ax1 = x + 90, x + w - 100
    ay0, ay1 = y, y + h
    n = len(labels)
    cw = (ax1 - ax0) / n
    if shade:
        for a, b in (shade if isinstance(shade[0], tuple) else [shade]):
            c.rect(ax0 + a * cw, ay0, ax0 + (b + 1) * cw, ay1, fill=shade_col)
    for t in tticks:
        yy = ay1 - (ay1 - ay0) * t / tmax
        c.line([(ax0, yy), (ax1, yy)], grid, 2, curve=False)
        c.text(ax0 - 12, yy, str(t), 28, False, ink, anchor='rm')
    for r in rticks:
        yy = ay1 - (ay1 - ay0) * r / rmax
        c.text(ax1 + 12, yy, str(r), 28, False, col_rain, anchor='lm')
    for i in range(n):
        bh = (ay1 - ay0) * rain[i] / rmax
        c.rect(ax0 + i * cw + cw * 0.14, ay1 - bh, ax0 + (i + 1) * cw - cw * 0.14, ay1, fill=col_rain)
    c.line([(ax0, ay1), (ax1, ay1)], ink, 3, curve=False)
    for series, col, shape in ((high, col_hi, 'c'), (low, col_lo, 'd')):
        pts = [(ax0 + (i + .5) * cw, ay1 - (ay1 - ay0) * series[i] / tmax) for i in range(n)]
        c.line(pts, col, 7)
        for (px, py) in pts:
            if shape == 'c':
                c.circle(px, py, 9, fill=col, outline=ink, w=2)
            else:
                c.poly([(px, py - 11), (px + 11, py), (px, py + 11), (px - 11, py)], fill=col, outline=ink, w=2)
    for i, lab in enumerate(labels):
        c.text(ax0 + (i + .5) * cw, ay1 + 10, lab, 28, True, ink, anchor='ma')
    return ax0, ax1, cw
