"""figures_common: shared engine for the 'Historical figures' timeline plates (figures_<world>.py).

One horizontal, piecewise-scaled time axis from the earliest figure to 2035, as on the divergence plates. People of our
history (attested, or real people whose lives after the turning point belong to this world) sit in the UPPER lane, one
row each, earliest at the top; people invented for this world sit in the LOWER lane, earliest next to the axis. On its
row each person has
  - a mark at the year that defines them (exact year), or a bracket over a span the canon gives (a decade, an active
    span), or a DASHED bracket and a hollow diamond when the canon gives no exact year (legend, tradition);
  - a thin bar for the life or reign years when the canon gives both ends;
  - a label: name (bold), life or reign years (bold, accent), a role of a few words.
A thin drop line ties every mark to the axis (drawn behind the labels). The turning point is a vertical line across both
lanes with a flag above them. No portraits anywhere: names, dates and roles only.
Canvas, fonts and K supersampling come from factboard_common (3840x2160, Arial). Text is allowed: code-drawn plate.
"""
import os
import sys

from PIL import Image, ImageDraw

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from factboard_common import Canvas, W, H, K, mix  # noqa: E402,F401

ROOT = os.path.abspath(os.path.join(HERE, '..', '..'))

# ------------------------------------------------------------------ geometry (final pixels at 3840x2160)
LANE_L, LANE_R = 40, W - 40
TAB_W = 104                     # lane label tab at the left
AX_L, AX_R = LANE_L + TAB_W + 40, LANE_R - 40
FLAG_Y0, FLAG_Y1 = 212, 264     # turning-point flag above the lanes
UT = 286                        # top of the upper lane
LANE_BOTTOM_MAX = 2034          # the lower lane ends at or above this
AXIS_H = 58
PAD = 22
NAME_S, WHEN_S, ROLE_S = 38, 34, 34


class Fig:
    """One person (or a pair the canon lists as one entry).

    status: 'A' attested in our history; 'AD' real person whose life after the turning point belongs to this world
    (or, for the Haudenosaunee, a real person kept from our history after it); 'I' invented for this world.
    year = exact mark; rng = (a, b) bracket; fuzzy = the canon gives no exact year; span = (a, b) life or reign bar."""

    def __init__(self, name, when, role, status, year=None, rng=None, fuzzy=False, span=None, **kw):
        assert status in ('A', 'AD', 'I'), status
        assert (year is None) != (rng is None), name
        self.name, self.when, self.role, self.status = name, when, role, status
        self.year, self.rng, self.fuzzy, self.span, self.kw = year, rng, fuzzy, span, kw
        for t in (name, when, role):
            assert '—' not in t, 'no em dashes: ' + t

    @property
    def lane(self):
        return self.kw.get('lane', 'down' if self.status == 'I' else 'up')

    @property
    def pos(self):
        return self.year if self.year is not None else (self.rng[0] + self.rng[1]) / 2


class Axis:
    """Piecewise-linear year -> x from a list of (year, x) breaks."""

    def __init__(self, breaks):
        self.b = breaks

    def __call__(self, yr):
        b = self.b
        if yr <= b[0][0]:
            return b[0][1]
        for (y0, x0), (y1, x1) in zip(b[:-1], b[1:]):
            if yr <= y1:
                return x0 + (x1 - x0) * (yr - y0) / (y1 - y0)
        return b[-1][1]


# ------------------------------------------------------------------ small helpers
def vtext(c, cx, cy, t, size, bold, fill, bg):
    f = c.f(size, bold)
    b = c.d.textbbox((0, 0), t, font=f)
    im = Image.new('RGBA', (b[2] - b[0] + 8, b[3] - b[1] + 8), bg + (0,))
    ImageDraw.Draw(im).text((4 - b[0], 4 - b[1]), t, font=f, fill=fill + (255,))
    im = im.rotate(90, expand=True)
    c.im.paste(im, (int(cx * K - im.width / 2), int(cy * K - im.height / 2)), im)


def diamond(c, x, y, r, fill, outline, w=4):
    c.poly([(x, y - r), (x + r, y), (x, y + r), (x - r, y)], fill=fill, outline=outline, w=w)


def legend_row(c, x, y, entries, size=32, gap=44, fill=(30, 28, 26)):
    """entries: [(draw(c, cx, cy), label)] in one row from x, centred on y. Returns the right edge."""
    for draw, lab in entries:
        draw(c, x + 18, y)
        c.text(x + 46, y, lab, size, False, fill, anchor='lm')
        x += 46 + c.tw(lab, size) + gap
    return x - gap


def range_bar(c, x0, x1, y, col, status, dashed=False, panel=(250, 248, 243)):
    """A span the canon gives without an exact year: a bar with end caps (dashed when uncertain)."""
    if dashed:
        c.dashed((x0, y), (x1, y), col, 7, 14, 9)
    else:
        c.rect(x0, y - 9, x1, y + 9, fill=panel if status == 'I' else col, outline=col, w=4, r=9)
        if status == 'AD':
            c.rect(x0, y - 9, (x0 + x1) / 2, y + 9, fill=col, r=9)
            c.rect(x0, y - 9, x1, y + 9, fill=None, outline=col, w=4, r=9)
    for x in (x0, x1):
        c.line([(x, y - 16), (x, y + 16)], col, 4, curve=False)


# ------------------------------------------------------------------ the plate
def label_parts(c, T, f):
    pre = T['prefix_w'](c, f) if 'prefix_w' in T else 0
    wn = c.tw(f.name, NAME_S, True)
    ww = c.tw(f.when, WHEN_S, True)
    wr = c.tw(f.role, ROLE_S)
    gap = 22
    return pre, wn, ww, wr, gap, pre + wn + gap + ww + gap + wr


def draw_label(c, T, f, x, y, bg):
    pre, wn, ww, wr, gap, tot = label_parts(c, T, f)
    c.rect(x - 8, y - 26, x + tot + 8, y + 26, fill=bg, r=8)
    if pre:
        T['prefix'](c, x, y, f)
    xx = x + pre
    c.text(xx, y, f.name, NAME_S, True, T['ink'], anchor='lm')
    xx += wn + gap
    c.text(xx, y + 1, f.when, WHEN_S, True, T['when_col'](f), anchor='lm')
    xx += ww + gap
    c.text(xx, y + 1, f.role, ROLE_S, False, T['ink'], anchor='lm')


def build_plate(c, T, figs, cfg):
    """cfg: axis (Axis), ticks [years], tp (year), tp_flag (text), tabs ((up, up_sub), (down, down_sub)),
    axis_from (year where the dated axis starts), undated (optional dict: x1, title, rows [(name, role)]), pitch."""
    X = cfg['axis']
    key = lambda f: (f.rng[0] if f.rng else f.year, f.pos)     # rows in date order (a span by its start)
    up = sorted([f for f in figs if f.lane == 'up'], key=key)
    dn = sorted([f for f in figs if f.lane == 'down'], key=key)
    und = cfg.get('undated')
    n_up = len(up) + (len(und['rows']) + 1 if und else 0)
    n_dn = len(dn)
    axis_h = cfg.get('axis_h', AXIS_H)
    avail = LANE_BOTTOM_MAX - UT - axis_h - 12 - 4 * PAD
    pitch = cfg.get('pitch') or min(76, avail / (n_up + n_dn))
    ay0 = UT + PAD + n_up * pitch + PAD + 6
    ay1 = ay0 + axis_h
    lb = ay1 + 6 + PAD + n_dn * pitch + PAD
    assert lb <= LANE_BOTTOM_MAX + 0.5, lb
    lane_up, lane_dn = T['lane_up'], T['lane_down']
    # lanes and tabs
    c.rect(LANE_L, UT, LANE_R, ay0 - 6, fill=lane_up, outline=T['ink'], w=3, r=14)
    c.rect(LANE_L, ay1 + 6, LANE_R, lb, fill=lane_dn, outline=T['ink'], w=3, r=14)
    c.rect(LANE_L, UT, LANE_L + TAB_W, ay0 - 6, fill=T['tab_up'], r=14)
    c.rect(LANE_L + TAB_W - 16, UT, LANE_L + TAB_W, ay0 - 6, fill=T['tab_up'])
    c.rect(LANE_L, ay1 + 6, LANE_L + TAB_W, lb, fill=T['tab_down'], r=14)
    c.rect(LANE_L + TAB_W - 16, ay1 + 6, LANE_L + TAB_W, lb, fill=T['tab_down'])
    (u1, u2), (d1, d2) = cfg['tabs']
    vtext(c, LANE_L + 38, (UT + ay0) / 2, u1, 44, True, T['tab_txt'], T['tab_up'])
    vtext(c, LANE_L + 80, (UT + ay0) / 2, u2, 32, False, T['tab_txt'], T['tab_up'])
    vtext(c, LANE_L + 38, (ay1 + lb) / 2, d1, 44, True, T['tab_txt'], T['tab_down'])
    vtext(c, LANE_L + 80, (ay1 + lb) / 2, d2, 32, False, T['tab_txt'], T['tab_down'])
    # year gridlines
    for t in cfg['ticks']:
        x = X(t)
        c.line([(x, UT + 8), (x, ay0 - 12)], mix(T['grid'], lane_up, 0.45), 2, curve=False)
        c.line([(x, ay1 + 12), (x, lb - 8)], mix(T['grid'], lane_dn, 0.45), 2, curve=False)
    # turning point line (behind everything else)
    xt = X(cfg['tp'])
    c.line([(xt, FLAG_Y1), (xt, lb - 4)], T['accent'], 7, curve=False)
    # rows: y of each figure
    rows = []
    y = UT + PAD + pitch / 2
    y_und0 = UT + PAD
    if und:
        y += pitch * (len(und['rows']) + 1)
    for f in up:
        rows.append((f, y, ay0))
        y += pitch
    y = ay1 + 6 + PAD + pitch / 2
    for f in dn:
        rows.append((f, y, ay1))
        y += pitch
    # drop lines (pendants) behind the labels
    for f, yy, edge in rows:
        T['leader'](c, X(f.pos), edge, yy, f)
    # axis
    T.get('axis_fn', default_axis)(c, T, cfg, ay0, ay1)
    # bars, marks and labels
    for f, yy, edge in rows:
        bg = lane_up if f.lane == 'up' else lane_dn
        col = T['mark_col'](f)
        xs = [X(f.pos)]
        if f.span:
            xa, xb = X(f.span[0]), X(f.span[1])
            c.rect(xa, yy - 5, xb, yy + 5, fill=mix(col, bg, 0.55), r=5)
            xs += [xa, xb]
        if f.rng:
            xs += [X(f.rng[0]), X(f.rng[1])]
        lo, hi = min(xs) - 26, max(xs) + 26
        tot = label_parts(c, T, f)[-1]
        side = f.kw.get('label')
        if side is None:             # upper lane: labels right of the mark; lower lane: left (no drop line crosses)
            side = cfg.get('label_side', {'up': 'r', 'down': 'l'})[f.lane]
            fits = {'r': hi + tot <= AX_R + 20, 'l': lo - tot >= AX_L - 40}
            if not fits[side]:
                side = 'l' if side == 'r' else 'r'
        lx = hi if side == 'r' else lo - tot
        assert AX_L - 40 <= lx and lx + tot <= LANE_R - 12, (f.name, lx, tot)
        f._label_box = (lx - 8, yy - 26, lx + tot + 8, yy + 26)
        draw_label(c, T, f, lx, yy, bg)
        if f.rng:
            xa, xb = X(f.rng[0]), X(f.rng[1])
            range_bar(c, xa, xb, yy, col, f.status, dashed=f.fuzzy, panel=T['panel'])
            if f.fuzzy:
                diamond(c, (xa + xb) / 2, yy, 15, T['panel'], col, 4)
        else:
            T['marker'](c, X(f.pos), yy, f)
    # labels must not overlap one another (one row each, so this is only a check)
    for i, (a, _, _) in enumerate(rows):
        for b, _, _ in rows[i + 1:]:
            A, B = a._label_box, b._label_box
            assert A[3] <= B[1] or B[3] <= A[1] or A[2] <= B[0] or B[2] <= A[0], (a.name, b.name)
    # undated block (founders known by tradition)
    if und:
        x0, x1 = AX_L - 10, und['x1']
        yb0, yb1 = y_und0 + 4, y_und0 + pitch * (len(und['rows']) + 1) - 4
        c.rect(x0, yb0, x1, yb1, fill=T['panel'], outline=T['mark_col_up'], w=3, r=12)
        c.text(x0 + 24, yb0 + pitch * 0.45, und['title'], 32, True, T['grey'], anchor='lm')
        for i, (nm, role) in enumerate(und['rows']):
            yy = yb0 + pitch * (i + 1.3)
            diamond(c, x0 + 36, yy, 13, T['panel'], T['mark_col_up'], 4)
            c.text(x0 + 64, yy, nm, NAME_S, True, T['ink'], anchor='lm')
            c.text(x0 + 64 + c.tw(nm, NAME_S, True) + 22, yy + 1, role, ROLE_S, False, T['ink'], anchor='lm')
            assert x0 + 64 + c.tw(nm, NAME_S, True) + 22 + c.tw(role, ROLE_S) <= x1 - 16, nm
    # turning point: marker on the axis and the flag above the lanes
    T['tp_marker'](c, xt, (ay0 + ay1) / 2)
    flag = cfg['tp_flag']
    fw = c.tw(flag, 36, True) + 44
    if xt + fw <= W - 40:
        c.rect(xt - 4, FLAG_Y0, xt + fw, FLAG_Y1, fill=T['accent'], r=10)
        c.poly([(xt - 4, FLAG_Y1 - 10), (xt + 26, FLAG_Y1 - 10), (xt - 4, FLAG_Y1 + 22)], fill=T['accent'])
        c.text(xt + 20, (FLAG_Y0 + FLAG_Y1) / 2, flag, 36, True, T['flag_txt'], anchor='lm')
    else:
        c.rect(xt - fw, FLAG_Y0, xt + 4, FLAG_Y1, fill=T['accent'], r=10)
        c.poly([(xt + 4, FLAG_Y1 - 10), (xt - 26, FLAG_Y1 - 10), (xt + 4, FLAG_Y1 + 22)], fill=T['accent'])
        c.text(xt - 20, (FLAG_Y0 + FLAG_Y1) / 2, flag, 36, True, T['flag_txt'], anchor='rm')
    print(f'pitch {pitch:.1f}  lane bottom {lb:.0f}  rows up {n_up} down {n_dn}')
    return dict(ay0=ay0, ay1=ay1, lb=lb, pitch=pitch, rows=rows)


def default_axis(c, T, cfg, ay0, ay1):
    X = cfg['axis']
    x0 = X(cfg.get('axis_from', cfg['ticks'][0])) - 24
    c.rect(x0, ay0, AX_R + 20, ay1, fill=T['axis'], r=10)
    for t in cfg['ticks']:
        x = X(t)
        c.line([(x, ay0), (x, ay0 + 10)], T['axis_txt'], 3, curve=False)
        c.line([(x, ay1 - 10), (x, ay1)], T['axis_txt'], 3, curve=False)
        c.text(x, (ay0 + ay1) / 2, str(t), 30, True, T['axis_txt'], anchor='mm')


def thin_leader(col):
    def f(c, x, edge, yy, fig):
        c.line([(x, edge), (x, yy)], col, 2, curve=False)
    return f


def save_jpg(c, path):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    out = c.im.resize((W, H), Image.LANCZOS).convert('RGB')
    out.save(path, quality=92)
    print('saved', path)
    return path
