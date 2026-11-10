#!/usr/bin/env python3
"""Export the Four Suns encyclopedia into content/ (schema v1, docs/17-web-encyclopedia.md). Phase 1 of the web encyclopedia.

  python3 scripts/export_content.py            # writes content/ (site.json, glossary.json, worlds/, figures/, geo/)
  python3 scripts/export_content.py --quiet
  python3 scripts/check_content_parity.py      # then: content/ against bible/pub/<wid>.html

Read-only on today's sources; writes only content/ and a signature cache in work/_export_cache/ (disposable).
  - page data: bible/build_enc.py is run exactly as scripts/package_encyclopedia.py runs it (--data-json into a temp dir,
    no page written), so every figure lands in the same section/group, with the same caption and labels, as the
    current encyclopedia. build.py (worlds=json.loads(...)) and enc_sections.json are read through it.
  - 4K masters: each figure's bible file is matched by content (96x54 grey signature) against renders/current/<folder>/,
    canon/<folder>/ and maps/out/; the largest, then non-bible, then newest file with the same content wins
    (fallback: the bible file itself).
  - grid layout and baked-in panel labels: the caption specs (work/**/*.json, bible/caption_spec_*.json: {src, dst, rows,
    cols, labels}) for the chosen *_captioned.jpg master, newest spec wins.
  - grades: reviews/grades_aplus_<wid>.json (per file), notes as published in build.py panel.grades.
  - long-form texts: the Markdown files listed in enc_sections.json worlds.<wid>.longform[*].files (verbatim).
  - geo: canon/<folder>/world_states.json and city_plan.json (copied).
Ids are stable slugs derived from world + kind + title (never from order); the run fails if two figures collide.
Uses PIL only (no numpy, no yaml): front matter is written as YAML with JSON-quoted scalars.

Edited files (content/ as the source of truth, content/EDITING.md):
  A file that carries `edited: true` (a top-level front-matter key in .md, a top-level key in a .json object, or on any
  entry of a list-shaped .json such as glossary.json) is NEVER overwritten or pruned. For each one the exporter keeps
    content/.upstream/<path>          the export the edit was based on (recorded the first time the file is seen edited)
    work/_export_cache/upstream/<path> today's export of the same file (the parity check reads this one)
  and prints a notice when today's export differs from the recorded base, so an editor can merge.
  python3 scripts/export_content.py --merge          3-way merge for edited files whose upstream changed: keys (and the
                                                     Markdown body) the editor did not touch take the new upstream value;
                                                     a key changed on both sides is a conflict and the file is left alone
  python3 scripts/export_content.py --rebase PATH... after merging by hand: record today's export as the new base
                                                     (PATH relative to content/, or "all")
  Grid cells merge per panel (by n), key by key, so a hand edit of one panel's text does not block upstream changes to
  the others.

Panel captions (hand-written source, read and never written here):
  content/panels/<wid>.json {schema "four-suns-panels/1", world, figures {fid: [{n, label, text, basis, source,
  pending_rerender}]}, mismatch [...]}. The exporter copies `text` (and `pending_rerender` when true) into each figure's
  cells[] (matched by n; the label must agree with the export or with the figure file on disk, else the text is
  skipped with a warning). Figure files marked edited take
  new or changed texts through the usual NOTICE and --merge (cell-level). content/panels/ is never pruned.
"""
import argparse, datetime, glob, json, os, pickle, re, subprocess, sys, tempfile
from pathlib import Path
from PIL import Image, ImageChops, ImageStat

ROOT = Path(__file__).resolve().parent.parent
B = ROOT / "bible"
FOLDER = {"mexica": "mexica", "inca": "inca", "maya": "maya", "haud": "haudenosaunee"}
SCHEMA = "four-suns-content/1"
SIG = (96, 54)                 # signature size (16:9)
SAME = 0.6                     # mean abs grey difference (0-255) under which two files show the same picture
CACHE = ROOT / "work" / "_export_cache" / "signatures.pkl"
PLATE_KINDS = {"factboard", "fedboard", "script", "calendar", "divergence", "aquifer", "council", "transit", "family", "figures"}
MAP_KINDS = {"worldmap", "regionmap", "map_trade", "map_politics", "map_city", "map_transit"}
TITLE_PREFIX = re.compile(r"^(Atlas|Variation|Display|Digital|Geopolitics|Scale):\s*")
NUM = {1: "one", 2: "two", 3: "three", 4: "four", 5: "five", 6: "six", 7: "seven", 8: "eight", 9: "nine", 10: "ten", 12: "twelve"}


def rel(p):
    return os.path.relpath(os.path.abspath(p), ROOT)


def slug(s, maxlen=72):
    s = re.sub(r"[^a-z0-9]+", "-", s.lower().replace("'", "")).strip("-")
    if len(s) > maxlen: s = s[:maxlen].rsplit("-", 1)[0]
    return s


# ---------------------------------------------------------------- YAML front matter (JSON-quoted scalars are valid YAML)
def yaml_dump(obj, ind=0):
    pad = "  " * ind; out = []
    if isinstance(obj, dict):
        for k, v in obj.items():
            if isinstance(v, (dict, list)) and v:
                out.append(f"{pad}{k}:"); out.append(yaml_dump(v, ind + 1))
            else:
                out.append(f"{pad}{k}: {scalar(v)}")
    else:
        for v in obj:
            if isinstance(v, dict) and v:
                first, *rest = yaml_dump(v, ind + 1).split("\n")
                out.append(f"{pad}- {first.lstrip()}"); out += rest
            elif isinstance(v, list) and v:
                out.append(f"{pad}-"); out.append(yaml_dump(v, ind + 1))
            else:
                out.append(f"{pad}- {scalar(v)}")
    return "\n".join(out)


def scalar(v):
    if v is None: return "null"
    if isinstance(v, bool): return "true" if v else "false"
    if isinstance(v, (int, float)): return json.dumps(v)
    if isinstance(v, (list, dict)): return "[]" if isinstance(v, list) else "{}"
    return json.dumps(str(v), ensure_ascii=False)


WRITTEN = set()
EDIT = dict(out=None, merge=False, rebase=set(), notices=[], merged=[], conflicts=[], recorded=[], rebased=[])
UPSTREAM = ROOT / "work" / "_export_cache" / "upstream"   # today's export of every edited file


def _write(path, data):
    path = Path(path)
    if path.exists() and path.read_bytes() == data: return
    path.parent.mkdir(parents=True, exist_ok=True); path.write_bytes(data)


def split_md(text):
    """(front-matter text, body) of a content/ Markdown file; (None, text) without front matter."""
    if not text.startswith("---\n") or "\n---\n" not in text[3:]: return None, text
    head, body = text[4:].split("\n---\n", 1)
    return head, body


def parse_front(head):
    """Read the YAML front matter this exporter writes (block style, JSON-quoted scalars; same reader as the parity check)."""
    lines = [l for l in head.split("\n") if l.strip()]; pos = 0
    def ind(l): return len(l) - len(l.lstrip(" "))
    def val(s):
        s = s.strip()
        if s in ("", "~"): return None
        try: return json.loads(s)
        except ValueError: return s
    def block(level):
        nonlocal pos
        if pos < len(lines) and (lines[pos].lstrip().startswith("- ") or lines[pos].strip() == "-"):
            out = []
            while pos < len(lines) and ind(lines[pos]) == level and lines[pos].lstrip().startswith("-"):
                item = lines[pos].lstrip()[1:].strip()
                if not item: pos += 1; out.append(block(level + 2)); continue
                if re.match(r'^[A-Za-z_][\w-]*:( |$)', item):
                    lines[pos] = " " * (level + 2) + item; out.append(block(level + 2))
                else:
                    out.append(val(item)); pos += 1
            return out
        out = {}
        while pos < len(lines) and ind(lines[pos]) == level and not lines[pos].lstrip().startswith("- "):
            k, _, v = lines[pos].strip().partition(":"); pos += 1
            out[k] = val(v) if v.strip() else (block(ind(lines[pos])) if pos < len(lines) and ind(lines[pos]) > level else None)
        return out
    return block(0)


def is_edited(path):
    """True when a content/ file carries the editor's marker (edited: true)."""
    path = Path(path)
    if not path.is_file(): return False
    try: t = path.read_text()
    except (OSError, UnicodeDecodeError): return False
    if path.suffix == ".md":
        head, _ = split_md(t)
        return head is not None and re.search(r"^edited:\s*true\s*$", head, re.M) is not None
    if path.suffix == ".json":
        try: o = json.loads(t)
        except ValueError: return False
        if isinstance(o, dict): return o.get("edited") is True
        if isinstance(o, list): return any(isinstance(x, dict) and x.get("edited") is True for x in o)
    return False


def _norm(path, data):
    """Comparable form of an export: JSON parsed, without the volatile 'generated' block (its date changes daily)."""
    if Path(path).suffix == ".json":
        try: o = json.loads(data)
        except ValueError: return data
        if isinstance(o, dict): o = {k: v for k, v in o.items() if k != "generated"}
        return o
    return data.decode() if isinstance(data, bytes) else data


MISSING = object()


def merge3(base, up, ed, path, conflicts):
    """Key-level 3-way merge: what the editor left as it was takes upstream; lists and scalars are atomic."""
    if isinstance(base, dict) and isinstance(up, dict) and isinstance(ed, dict):
        out = {}
        for k in list(ed) + [k for k in up if k not in ed]:
            b, u, e = base.get(k, MISSING), up.get(k, MISSING), ed.get(k, MISSING)
            if k in ("edited",): out[k] = e; continue
            r = merge3(b, u, e, f"{path}.{k}" if path else k, conflicts)
            if r is not MISSING: out[k] = r
        return out
    if all(_cells(x) for x in (base, up, ed)):      # grid cells: merge panel by panel (by n), key by key
        b, u, e = ({c["n"]: c for c in x} for x in (base, up, ed))
        out = []
        for n in list(e) + [n for n in u if n not in e]:
            r = merge3(b.get(n, MISSING), u.get(n, MISSING), e.get(n, MISSING), f"{path}[{n}]", conflicts)
            if r is not MISSING: out.append(r)
        return sorted(out, key=lambda c: c["n"])
    if ed == base: return up            # editor left it: take upstream (MISSING = removed upstream)
    if up == base or up == ed: return ed
    conflicts.append(path or "(file)"); return ed


def _cells(x):
    """True for a figure's cells list: dicts with unique integer n."""
    return (isinstance(x, list) and all(isinstance(c, dict) and isinstance(c.get("n"), int) for c in x)
            and len({c["n"] for c in x}) == len(x))


def _merge_file(path, rel_, base_b, up_b):
    """Try a 3-way merge of an edited file. Returns the merged bytes, or None on conflict."""
    ed_t = Path(path).read_text(); conf = []
    if path.suffix == ".json":
        b, u, e = json.loads(base_b), json.loads(up_b), json.loads(ed_t)
        m = merge3(b, u, e, "", conf)
        if conf: EDIT["conflicts"].append((rel_, conf)); return None
        return (json.dumps(m, ensure_ascii=False, indent=2) + "\n").encode()
    hb, bb = split_md(base_b.decode()); hu, bu = split_md(up_b.decode()); he, be = split_md(ed_t)
    if None in (hb, hu, he): EDIT["conflicts"].append((rel_, ["front matter unreadable"])); return None
    fm = merge3(parse_front(hb), parse_front(hu), parse_front(he), "", conf)
    if be.strip() == bb.strip(): body = bu            # body untouched by the editor: take upstream
    elif bu.strip() in (bb.strip(), be.strip()): body = be
    else: body = be; conf.append("body")
    if conf: EDIT["conflicts"].append((rel_, conf)); return None
    return ("---\n" + yaml_dump(fm) + "\n---\n" + (body.rstrip("\n") + "\n" if body.strip() else "")).encode()


def guard_edited(path, data):
    """An edited content/ file is never overwritten: record its base, keep today's export aside, notice changes."""
    rel_ = path.resolve().relative_to(EDIT["out"].resolve()).as_posix()
    _write(UPSTREAM / rel_, data)
    base = EDIT["out"] / ".upstream" / rel_
    if not base.exists() or rel_ in EDIT["rebase"] or "all" in EDIT["rebase"]:
        (EDIT["recorded"] if not base.exists() else EDIT["rebased"]).append(rel_); _write(base, data); return
    if _norm(path, base.read_bytes()) == _norm(path, data): return
    if EDIT["merge"]:
        merged = _merge_file(path, rel_, base.read_bytes(), data)
        if merged is not None:
            _write(path, merged); _write(base, data); EDIT["merged"].append(rel_); return
    EDIT["notices"].append(rel_)


def put(path, data):
    """Write only when the bytes change (the repo lives in a synced folder: delete-and-rewrite makes 'name 2.json' copies).
    Files marked edited: true are left alone (guard_edited)."""
    path = Path(path); WRITTEN.add(path.resolve())
    if isinstance(data, str): data = data.encode()
    if EDIT["out"] is not None and is_edited(path): return guard_edited(path, data)
    _write(path, data)


def write_md(path, front, body):
    put(path, "---\n" + yaml_dump(front) + "\n---\n" + (body.rstrip("\n") + "\n" if body else ""))


def write_json(path, obj):
    put(path, json.dumps(obj, ensure_ascii=False, indent=2) + "\n")


KEEP = {"README.md", "EDITING.md"}
SOURCES = {"panels", ".upstream", "calendars", "making_of", "open_questions", "prompts"}   # hand-written sources inside content/ (never pruned)


def prune(out):
    """Remove files this run did not write (cards that left the encyclopedia, sync-conflict copies). README.md, EDITING.md,
    content/.upstream/ (edit bases) and edited files stay; an edited file no longer exported is reported, not removed."""
    gone = 0; orphans = []
    for p in sorted(Path(out).rglob("*"), reverse=True):
        r = p.relative_to(out)
        if r.parts and r.parts[0] in SOURCES: continue
        if p.is_file() and p.resolve() not in WRITTEN and p.name not in KEEP:
            if is_edited(p): orphans.append(r.as_posix()); continue
            p.unlink(); gone += 1
        elif p.is_dir() and not any(p.iterdir()): p.rmdir()
    return gone, orphans


# ---------------------------------------------------------------- page data, exactly as the encyclopedia builds it
def enc_data():
    with tempfile.TemporaryDirectory() as td:
        out = os.path.join(td, "enc_data.json")
        subprocess.check_call([sys.executable, "-I", "build_enc.py", "--external-thumbs", os.path.join(td, "thumbs"),
                               "--data-json", out, "thumbs_all.json", "template_enc.html", "enc_sections.json", "-"],
                              cwd=B, stdout=subprocess.DEVNULL)
        return json.load(open(out))


# ---------------------------------------------------------------- masters
class Sigs:
    def __init__(self):
        self.c = {}
        if CACHE.exists():
            try: self.c = pickle.load(open(CACHE, "rb"))
            except Exception: self.c = {}
        self.dirty = False

    def get(self, p):
        st = os.stat(p); key = rel(p)
        hit = self.c.get(key)
        if hit and hit[0] == st.st_mtime and hit[1] == st.st_size: return hit[2], hit[3]
        im = Image.open(p); size = im.size
        if im.format == "JPEG": im.draft("RGB", (SIG[0] * 4, SIG[1] * 4))
        b = im.convert("L").resize(SIG, Image.BILINEAR).tobytes()
        self.c[key] = (st.st_mtime, st.st_size, size, b); self.dirty = True
        return size, b

    def save(self):
        if self.dirty:
            CACHE.parent.mkdir(parents=True, exist_ok=True); pickle.dump(self.c, open(CACHE, "wb"))


def diff(a, b):
    return ImageStat.Stat(ImageChops.difference(Image.frombytes("L", SIG, a), Image.frombytes("L", SIG, b))).mean[0]


def candidates(wid):
    fo = FOLDER[wid]
    c = (glob.glob(str(ROOT / f"renders/current/{fo}/*.jpg")) + glob.glob(str(ROOT / f"canon/{fo}/*.jpg"))
         + glob.glob(str(ROOT / f"canon/{fo}/*.png")) + glob.glob(str(ROOT / f"maps/out/{fo}_map*.png")))
    return sorted(p for p in c if not p.endswith("ornament_ref.png"))


def find_master(sigs, bible_file, cands):
    size, a = sigs.get(bible_file); ar = size[0] / size[1]
    hits = [(0.0, bible_file, size)]
    for c in cands:
        s2, b = sigs.get(c)
        if abs(s2[0] / s2[1] - ar) > 0.02: continue
        d = diff(a, b)
        if d <= SAME: hits.append((d, c, s2))
    # a single frame exists as <stem>.jpg and an identical <stem>_captioned.jpg: keep the plain file
    names = {h[1]: h for h in hits}
    hits = [h for h in hits if not (h[1].endswith("_captioned.jpg") and h[1].replace("_captioned.jpg", ".jpg") in names
                                    and abs(names[h[1].replace("_captioned.jpg", ".jpg")][0] - h[0]) < 0.03)]
    is_bible = lambda p: rel(p).startswith("bible/")
    # largest, then not the bible copy, then newest (to 10 minutes), then lossless, then closest
    hits.sort(key=lambda h: (-h[2][0] * h[2][1], is_bible(h[1]), -round(os.path.getmtime(h[1]) / 600),
                             not h[1].endswith(".png"), h[0]))
    d, p, s = hits[0]
    return dict(path=rel(p), width=s[0], height=s[1], match=round(d, 3))


def caption_specs():
    """dst (repo-relative) -> {rows, cols, labels, spec}; newest spec file wins."""
    idx = {}
    files = glob.glob(str(ROOT / "work/**/*.json"), recursive=True) + glob.glob(str(B / "caption_spec_*.json"))
    def visit(o, f, t):
        if isinstance(o, dict):
            if "dst" in o and "labels" in o and "rows" in o and "cols" in o and isinstance(o["dst"], str):
                k = rel(o["dst"] if os.path.isabs(o["dst"]) else ROOT / o["dst"])
                if k not in idx or idx[k]["_t"] <= t:
                    idx[k] = dict(rows=o["rows"], cols=o["cols"], labels=list(o["labels"] or []), spec=rel(f), _t=t)
            for v in o.values(): visit(v, f, t)
        elif isinstance(o, list):
            for v in o: visit(v, f, t)
    for f in files:
        if os.path.getsize(f) > 5e6: continue
        try: o = json.load(open(f))
        except Exception: continue
        visit(o, f, os.path.getmtime(f))
    return idx


# ---------------------------------------------------------------- text helpers
def panel_texts(out, wid):
    """<out>/panels/<wid>.json -> {fid: {n: row}} (reader captions for grid cells; empty when the file is missing)."""
    p = Path(out) / "panels" / f"{wid}.json"
    if not p.exists(): return {}
    P = json.load(open(p))
    return {fid: {r["n"]: r for r in rows if r.get("text")} for fid, rows in P.get("figures", {}).items()}


def ondisk_label(out, wid, fid, n):
    """The label of panel n in the figure file as it stands (an edited file may spell it differently from upstream)."""
    p = Path(out) / "figures" / wid / f"{fid}.json"
    try: return next((c.get("label") for c in json.load(open(p)).get("cells", []) if c.get("n") == n), None)
    except (OSError, ValueError): return None


def fig_id(wid, kind, title):
    k = slug(kind.replace("_", "-")); t = slug(TITLE_PREFIX.sub("", title))
    if t and not set(t.split("-")) <= set(k.split("-")): k = f"{k}-{t}"
    return f"{wid}-{k}"


def count_words(n):
    return NUM.get(n, str(n))


def alt_text(w, sec_title, f, form, rows, cols, labels):
    n = rows * cols
    if form == "map":
        opener = "A map drawn in code"
    elif form == "plate":
        opener = "An information plate drawn in code (diagrams, figures and captions)"
    elif n == 1:
        opener = "A photograph"
    else:
        opener = (f"A {rows}x{cols} grid of {count_words(n)} photographs" if rows == cols else
                  f"A grid of {count_words(n)} photographs, {count_words(cols)} across and {count_words(rows)} down,")
    head = f"{opener} from the {w['name']} world ({w['universe']})."
    t = TITLE_PREFIX.sub("", f["title"])
    s_, t_ = sec_title.lower(), t.lower()
    what = t if (s_ in t_ or t_ in s_ or not sec_title) else f"{t} ({sec_title})"
    cap = (f["caption"] or "").strip().rstrip(".")
    body = f" {what}: {cap}." if cap else f" {what}."
    if labels:
        body += " Panels, left to right and top to bottom: " + "; ".join(labels) + "."
    return head + body


def image_date(master, form):
    """When the picture was made, not when content/ was exported. Renders: the last change to the picture itself, i.e. the
    uncaptioned file next to a *_captioned.jpg master (captions are redrawn in code and would move the date), else the
    master (its modification time). Plates and maps: when the code last drew the file.
    Returns (ISO date, basis); (None, reason) when the file is missing."""
    p = ROOT / master
    plain = Path(str(p).replace("_captioned.jpg", ".jpg"))
    src = plain if (form not in ("map", "plate") and plain != p and plain.exists()) else p
    if not src.exists(): return None, "unknown"
    t = src.stat().st_mtime
    basis = ("drawn in code: date the file was last drawn" if form in ("map", "plate")
             else "last change to the picture (captions excluded), from the image file")
    return datetime.date.fromtimestamp(t).isoformat(), basis


def form_of(kind, rows, cols):
    if kind in MAP_KINDS: return "map"
    if kind in PLATE_KINDS: return "plate"
    return "photo" if rows * cols == 1 else "photo-grid"


def grid_from_image(sigs, path):
    """Rows and cols from thin white gutters (used only when no caption spec or labels say otherwise)."""
    im = Image.open(path)
    if im.format == "JPEG": im.draft("L", (960, 540))
    im = im.convert("L").resize((960, 540))
    px = im.load(); W, H = im.size
    def runs(lines, length, get):
        hits = [i for i in range(lines) if sum(1 for j in range(0, length, 2) if get(i, j) > 232) / ((length + 1) // 2) > 0.96]
        hits = [i for i in hits if 0.04 * lines < i < 0.96 * lines]
        groups = 0; prev = None
        for i in hits:
            if prev is None or i > prev + 1: groups += 1
            prev = i
        return groups
    cols = runs(W, H, lambda i, j: px[i, j]) + 1
    rows = runs(H, W, lambda i, j: px[j, i]) + 1
    return rows, cols


# ---------------------------------------------------------------- export
def main():
    ap = argparse.ArgumentParser(); ap.add_argument("--out", default=str(ROOT / "content")); ap.add_argument("--quiet", action="store_true")
    ap.add_argument("--merge", action="store_true", help="3-way merge edited files whose upstream changed (no conflicts only)")
    ap.add_argument("--rebase", nargs="+", default=[], metavar="PATH",
                    help="record today's export as the base of these edited files (paths relative to content/, or 'all')")
    a = ap.parse_args()
    OUT = Path(a.out)
    EDIT.update(out=OUT, merge=a.merge, rebase={p.removeprefix("content/") for p in a.rebase})
    E = json.load(open(B / "enc_sections.json"))
    D = enc_data()
    sys.dont_write_bytecode = True; sys.path.insert(0, str(B))  # no .pyc in bible/
    import enc_pages  # noqa: E402  (credits and image note shared with the current pages)
    sigs = Sigs(); specs = caption_specs()
    wid_by_name = {w["name"]: w["id"] for w in D["worlds"]}

    # ---- site.json
    sec_meta = {s["id"]: s for s in E["sections"]}
    chapters = [dict(id=c["id"], title=c["title"], lead=c.get("lead", ""), sections=list(c["sections"])) for c in E["chapters"]]
    ch_of = {sid: c["id"] for c in E["chapters"] for sid in c["sections"]}
    all_sids = [sid for c in E["chapters"] for sid in c["sections"]]
    all_sids += [s["id"] for s in E["sections"] if s["id"] not in all_sids]
    sec_titles = {s["id"]: s["title"] for s in E["sections"]}; sec_titles.setdefault("story", "Story engine and seeds")
    I = E["intro"]
    site = dict(schema=SCHEMA, title="Four Suns", subtitle="Encyclopedia", eyebrow=I["eyebrow"], intro=I["premise"],
                how_to_read=I["how"], credits=[dict(name=k, text=v) for k, v in (E.get("credits") or enc_pages.CREDITS)],
                images_note=enc_pages.IMAGES_NOTE, canon_general=dict(intro=E["canon_general"]["intro"],
                kinds=[dict(name=k, text=v) for k, v in E["canon_general"]["kinds"]], note=E["canon_general"]["note"]),
                worlds=[w["id"] for w in D["worlds"]], chapters=chapters,
                sections=[dict(id=sid, title=sec_titles[sid], chapter=ch_of.get(sid, chapters[-1]["id"]),
                               groups=list(sec_meta.get(sid, {}).get("groups", [])), textual=bool(sec_meta.get(sid, {}).get("textual")))
                          for sid in all_sids],
                generated=dict(by="scripts/export_content.py", date=datetime.date.today().isoformat(),
                               sources=["bible/build.py", "bible/enc_sections.json", "renders/current/", "canon/", "docs/canon/"]))
    write_json(OUT / "site.json", site)

    # ---- glossary.json (see_also: other terms named in the definition, same world or general)
    G = E["glossary"]
    gl = [dict(id=slug(f"{wid_by_name.get(wn, 'general')}-{t}"), term=t, world=wid_by_name.get(wn), definition=d) for t, wn, d in G]
    for g in gl:
        g["see_also"] = [h["id"] for h in gl if h is not g and (h["world"] in (g["world"], None))
                         and re.search(r"(?<![\w-])" + re.escape(h["term"]) + r"(?![\w-])", g["definition"], re.I)]
    assert len({g["id"] for g in gl}) == len(gl), "glossary ids collide"
    write_json(OUT / "glossary.json", gl)

    report = {}
    for order, w in enumerate(D["worlds"]):
        wid = w["id"]; ec = E["worlds"][wid]; fo = FOLDER[wid]
        cands = candidates(wid)
        aplus = {}
        ap_f = ROOT / f"reviews/grades_aplus_{wid}.json"
        if ap_f.exists():
            AP = json.load(open(ap_f))
            for it in AP["items"]: aplus[(it.get("file") or "", it.get("key"), it["title"])] = (it, AP.get("date"), rel(ap_f))
        panel = {}
        for item, g, note in w["grades"]: panel.setdefault(item, []).append((g, note))
        fids = {}; nfig = 0
        ptexts = panel_texts(OUT, wid); pwarn = []

        def export_fig(f, sid, group):
            nonlocal nfig
            fid = fig_id(wid, f["kind"], f["title"])
            if fid in fids:
                if fids[fid] == f["url"]: return fid
                raise SystemExit(f"figure id collision: {fid} ({fids[fid]} vs {f['url']})")
            fids[fid] = f["url"]
            bfile = B / f["url"]
            m = find_master(sigs, str(bfile), cands)
            spec = specs.get(m["path"])
            labels = list(f.get("labels") or [])
            labels_from = "figure index" if labels else None
            if spec:
                rows, cols = spec["rows"], spec["cols"]
                if not labels and spec["labels"] and len(spec["labels"]) == rows * cols:
                    labels = spec["labels"]; labels_from = "caption spec (" + spec["spec"] + ")"
            elif len(labels) == 9: rows, cols = 3, 3
            elif len(labels) == 6: rows, cols = 3, 2   # the city grids: two across, three down
            elif f["kind"] in PLATE_KINDS | MAP_KINDS | {"anchor", "scale"}: rows, cols = 1, 1
            else: rows, cols = grid_from_image(sigs, ROOT / m["path"])
            form = form_of(f["kind"], rows, cols)
            n = rows * cols
            cells = [dict(n=i + 1, label=(labels[i] if i < len(labels) else None)) for i in range(n)] if n > 1 else []
            for c in cells:   # reader captions (content/panels/<wid>.json)
                r = ptexts.get(fid, {}).get(c["n"])
                if not r: continue
                if r.get("label") not in (None, c["label"]) and r.get("label") != ondisk_label(OUT, wid, fid, c["n"]):
                    pwarn.append(f"{fid} #{c['n']}"); continue
                c["text"] = r["text"].strip()
                if r.get("pending_rerender"): c["pending_rerender"] = True
            # grade: as published in the panel grades (build.py); the A+ review (reviews/grades_aplus_<wid>.json, per file)
            # settles titles that occur twice (architecture and wardrobe timelines) and adds the grade after queued fixes
            it = None
            files = {rel(bfile)}
            mt_ = re.match(r"(arch|ward)_t(\d)$", f["kind"])
            if mt_: files.add(f"bible/full/{wid}_{mt_.group(1)}_timeline_part_{mt_.group(2)}.jpg")  # enc copies of arch timelines
            for (file, key, title), v in aplus.items():
                if file in files: it = v; break
            if not it:
                for (file, key, title), v in aplus.items():
                    if key == f["kind"] and re.sub(r"^(arch|ward): ", "", title) == f["title"]: it = v; break
            pg = panel.get(f["title"], [])
            if len(pg) > 1 and it:
                pg = [x for x in pg if x[0] == it[0].get("grade_now")] or pg[:1]
                # same title and grade twice (architecture and dress timelines): pick the note that quotes this file's issue
                iss = [g_["issue"][:60] for g_ in it[0].get("gaps") or [] if g_.get("issue")]
                pg = [x for x in pg if any(i_ in x[1] or x[1].split("Main issue: ")[-1][:60] in i_ for i_ in iss)] or pg
            grade = None
            if pg:
                grade = dict(grade=pg[0][0], note=pg[0][1], after_fixes=it[0].get("grade_after_fixes") if it else None,
                             date=it[1] if it else None, source="bible/build.py panel.grades")
            elif it:
                grade = dict(grade=it[0].get("grade_now"), note=it[0].get("note") or "", after_fixes=it[0].get("grade_after_fixes"),
                             date=it[1], source=it[2])
            sec_title = sec_titles.get(sid, "") if sid else "City fact board"
            mt, basis = image_date(m["path"], form)
            fig = dict(id=fid, world=wid, section=sid, group=group, title=f["title"], caption=f["caption"], kind=f["kind"], form=form,
                       rows=rows, cols=cols, cells=cells, labels_from=labels_from,
                       master=dict(path=m["path"], width=m["width"], height=m["height"]),
                       bible_url=f["url"],
                       alt=alt_text(w, sec_title, f, form, rows, cols, [c["label"] for c in cells if c["label"]] if n > 1 else []),
                       grade=grade,
                       credits=dict(made_with="drawn in code" if form in ("map", "plate") else "generated image, directed and reviewed by the agent team", date=mt, date_basis=basis),
                       tags=[wid, sid or "infobox", f["kind"], form])
            write_json(OUT / "figures" / wid / f"{fid}.json", fig); nfig += 1
            return fid

        # sections (same order as the page)
        sids = []
        for n_s, s in enumerate(w["sections"]):
            sid = s["id"]; sids.append(sid)
            groups = []
            for g in s["groups"]:
                groups.append(dict(name=g["name"], lead=g.get("lead", ""), row=bool(g.get("row")),
                                   figures=[export_fig(f, sid, g["name"]) for f in g["figs"]]))
            lf = [x["id"].removeprefix("lf-") for x in s.get("lf") or []]
            front = dict(id=sid, world=wid, title=s["title"], chapter=s["ch"], order=n_s, textual=bool(s.get("textual")),
                         groups=groups, longform=lf, to_make=list(s.get("to_make") or []))
            write_md(OUT / "worlds" / wid / "sections" / f"{sid}.md", front, s.get("lead", ""))
        ibx = {k: (export_fig(v, None, None) if k == "factboard" else fig_id(wid, v["kind"], v["title"])) if v else None
               for k, v in w["ibx"].items()}
        # long-form texts (verbatim Markdown)
        lids = []
        for spec_lf in ec.get("longform", []):
            parts = [(ROOT / fp).read_text() for fp in spec_lf["files"] if (ROOT / fp).exists()]
            if not parts: continue
            lid = spec_lf["id"].removeprefix("lf-"); lids.append(lid)
            write_md(OUT / "worlds" / wid / "longform" / f"{lid}.md",
                     dict(id=lid, world=wid, title=spec_lf["title"], lead=spec_lf.get("lead", ""), sources=spec_lf["files"]),
                     "\n\n".join(p.rstrip("\n") for p in parts))
        # world.json
        ib = [[k, v] for k, v in ec["infobox"].items()]
        world = dict(id=wid, order=order, name=w["name"], universe=w["universe"],
                     turning_point=dict(year=int(w["year"]) if w.get("year") else None, text=enc_pages.strip_year(w["turn"])),
                     capital=w["capital"], core=w["core"], tension=w["tension"], accent=w["accent"], pattern=w["pattern"],
                     lead=w["lead"], infobox=ib, infobox_figures=ibx, sections=sids, longform=lids,
                     canon_folder=f"canon/{fo}", canon_notes=w["notes"], people_note=w.get("people", ""),
                     review=[dict(verdict=v, text=t) for v, t in w["review"]],
                     grades_summary=dict(items=[dict(item=i, grade=g, note=n) for i, g, n in w["grades"]], fixes=w["fixes"]),
                     missing=[dict(priority=p, item=i, why=y) for p, i, y in w["missing"]],
                     kit=[dict(item=k, done=bool(v)) for k, v in w["kit"]],
                     gaps=w.get("gaps", []), to_make_notes={k: v for k, v in (ec.get("to_make") or {}).items() if v})
        write_json(OUT / "worlds" / wid / "world.json", world)
        # geo
        for gf in ("world_states.json", "city_plan.json"):
            src = ROOT / "canon" / fo / gf
            if src.exists():
                put(OUT / "geo" / wid / gf, src.read_bytes())
        report[wid] = dict(sections=len(sids), figures=nfig, longforms=len(lids))
        for x in pwarn: print(f"  WARNING  panel text skipped, label differs from content/panels/{wid}.json: {x}")
    sigs.save()
    gone, orphans = prune(OUT)
    if not a.quiet:
        if gone: print(f"removed {gone} file(s) no longer exported")
        for wid, r in report.items(): print(f"{wid}: {r['sections']} sections, {r['figures']} figures, {r['longforms']} long-form texts")
        print("content/ written:", rel(OUT))
    n_ed = sum(1 for p in OUT.rglob("*") if ".upstream" not in p.relative_to(OUT).parts and is_edited(p))
    if n_ed or EDIT["recorded"]:
        print(f"edited files kept as they are: {n_ed} (bases in {rel(OUT / '.upstream')}, today's export in {rel(UPSTREAM)})")
    if EDIT["recorded"]: print(f"  base recorded for {len(EDIT['recorded'])} newly edited file(s)")
    if EDIT["rebased"]: print(f"  base moved to today's export for {len(EDIT['rebased'])} file(s): " + ", ".join(EDIT["rebased"][:8])
                              + (" ..." if len(EDIT["rebased"]) > 8 else ""))
    for r_ in EDIT["merged"]: print(f"  MERGED   {r_}: upstream changes taken where the editor had not touched the key")
    for r_, c in EDIT["conflicts"]: print(f"  CONFLICT {r_}: changed both upstream and by the editor: {', '.join(c)}")
    for r_ in EDIT["notices"]:
        print(f"  NOTICE   {r_}: edited, and its upstream changed since the edit. Compare "
              f"{rel(OUT / '.upstream' / r_)} (edit base) with {rel(UPSTREAM / r_)} (today), merge by hand or run --merge, "
              f"then --rebase {r_}")
    for r_ in orphans: print(f"  NOTICE   {r_}: edited, but no longer exported upstream (kept; delete it by hand if it should go)")
    return report


if __name__ == "__main__":
    main()
