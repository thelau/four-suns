"""Assemble patched grids: panel swaps, single-panel inserts, inpaint retouches.
spec: list of {"out": path, "base": path, "rows","cols", "ops":[...]}
ops:
  {"op":"insert","src":path,"idx":i}                       # whole single image cover-cropped into cell i
  {"op":"swap","src":path,"idx":i,"src_rows","src_cols","src_idx","src_trim_bottom":0.0,"keep_caption":false}
  {"op":"inpaint","box":[x0,y0,x1,y1]}
"""
import sys, json
import numpy as np, cv2
from PIL import Image

def bands(a, axis, n, thr=235):
    g = a.mean(axis=2); prof = g.mean(axis=axis); L = len(prof); cuts = []
    for k in range(1, n):
        c = int(L * k / n); w = int(L * 0.04)
        seg = prof[c - w:c + w]; peak = c - w + int(seg.argmax())
        lo = peak
        while lo > 0 and prof[lo - 1] > thr: lo -= 1
        hi = peak
        while hi < L - 1 and prof[hi + 1] > thr: hi += 1
        cuts.append((lo, hi))
    e = [0] + [x for lo, hi in cuts for x in (lo, hi + 1)] + [L]
    return [(e[2 * i], e[2 * i + 1]) for i in range(n)]

def cell(img, rows, cols, idx):
    a = np.asarray(img).astype(float)
    xs, ys = bands(a, 0, cols), bands(a, 1, rows)
    r, c = divmod(idx, cols)
    return [xs[c][0], ys[r][0], xs[c][1], ys[r][1]]

def caption_strip_top(img, box):
    # for grids with baked white caption strips under each picture: find where the picture ends
    a = np.asarray(img.crop(box).convert("L")).astype(float)
    rows = a.mean(axis=1)
    y = len(rows) - 1
    while y > 0 and rows[y] > 225: y -= 1   # skip white strip (text pixels are few, mean stays high)
    return box[1] + y + 1

def cover(src, tw, th):
    sw, sh = src.size
    if sw / sh > tw / th:
        nw = round(sh * tw / th); x0 = (sw - nw) // 2; src = src.crop((x0, 0, x0 + nw, sh))
    else:
        nh = round(sw * th / tw); y0 = (sh - nh) // 2; src = src.crop((0, y0, sw, y0 + nh))
    return src.resize((tw, th), Image.LANCZOS)

def run(job):
    D = Image.open(job["base"]).convert("RGB")
    for op in job["ops"]:
        if op["op"] in ("insert", "swap"):
            bd = cell(D, job["rows"], job["cols"], op["idx"])
            if op.get("keep_caption"): bd[3] = caption_strip_top(D, bd)
            S = Image.open(op["src"]).convert("RGB")
            if op["op"] == "swap":
                sb = cell(S, op["src_rows"], op["src_cols"], op["src_idx"])
                t = op.get("src_trim_bottom", 0)
                if t: sb[3] = int(sb[3] - (sb[3] - sb[1]) * t)
                S = S.crop(sb)
            D.paste(cover(S, bd[2] - bd[0], bd[3] - bd[1]), (bd[0], bd[1]))
            print(job["out"], op["op"], op["idx"], "->", bd)
        elif op["op"] == "inpaint":
            a = cv2.cvtColor(np.asarray(D), cv2.COLOR_RGB2BGR)
            m = np.zeros(a.shape[:2], np.uint8); x0, y0, x1, y1 = op["box"]
            m[max(0,y0-3):y1+3, max(0,x0-3):x1+3] = 255
            a = cv2.inpaint(a, m, 9, cv2.INPAINT_TELEA)
            D = Image.fromarray(cv2.cvtColor(a, cv2.COLOR_BGR2RGB))
            print(job["out"], "inpaint", op["box"])
    D.save(job["out"])

if __name__ == "__main__":
    for j in json.load(open(sys.argv[1])): run(j)
