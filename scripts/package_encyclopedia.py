"""Package the encyclopedia for Artifact publishing into bible/pub/ (derived; gitignored).

  /private/tmp/claude-501/-Users-laurentthevenet-Documents-four-suns/49af5947-fa22-417b-87b9-1e0da33c1732/scratchpad/venv/bin/python scripts/package_encyclopedia.py [--q 82] [--width 2880] [--view-width 1400] [--view-q 80]
  ... scripts/package_encyclopedia.py --mark-published     # after a publish: record what is live, so the next run lists only changes

Pages (bible/enc_pages.py, shared styles/scripts in bible/enc_assets/):
  pub/index.html        hub (the Artifact's main page)          pub/<wid>.html   one page per world
  pub/reference.html    glossary, canon notes, credits          pub/assets/enc.css, enc.js
Images:
  pub/view/<name>.jpg   display copy, 1400 px long edge, JPEG q80 progressive (what the pages show)
  pub/full/<name>.jpg   click-through, <=2880 px wide, q82 progressive        pub/maps/*   copied as-is
Data: build_enc.py --data-json (same data as the single-page template), so bible_set_image.py / install_plates.py edits show up.
Idempotent: image outputs newer than their source are skipped. pub/_build/ holds intermediate files (never published).
pub/publish_batches.json lists every file to publish (pages + assets first, then display copies, maps, full files),
plus "changed": the files that differ from the last --mark-published snapshot (pub/_build/published.json).
"""
import json, os, shutil, subprocess, sys, argparse, hashlib
from pathlib import Path
from PIL import Image

ap = argparse.ArgumentParser(); ap.add_argument("--q", type=int, default=82); ap.add_argument("--width", type=int, default=2880)
ap.add_argument("--view-width", type=int, default=1400); ap.add_argument("--view-q", type=int, default=80)
ap.add_argument("--batch-mb", type=float, default=30); ap.add_argument("--batch-files", type=int, default=200)
ap.add_argument("--mark-published", action="store_true", help="record the current pub/ files as published, then exit")
a = ap.parse_args()
B = Path(__file__).resolve().parent.parent / "bible"; PUB = B / "pub"; BUILD = PUB / "_build"
BUILD.mkdir(parents=True, exist_ok=True)
SNAP = BUILD / "published.json"


def published_files():
    """Everything that goes to the Artifact: root *.html, assets/, view/, maps/, full/ (nothing else in pub/)."""
    out = [p for p in PUB.glob("*.html")]
    for d in ("assets", "view", "maps", "full"):
        out += [p for p in (PUB / d).rglob("*") if p.is_file() and not p.name.startswith(".")]
    return sorted(str(p.relative_to(PUB)) for p in out)


def digest(rel):
    return hashlib.sha1((PUB / rel).read_bytes()).hexdigest()


if a.mark_published:
    snap = {r: digest(r) for r in published_files()}
    json.dump(snap, open(SNAP, "w"), indent=0)
    print(f"marked {len(snap)} files as published -> {SNAP.relative_to(B.parent)}")
    sys.exit(0)

# 1. data (same pipeline as the single page), then the pages
data_f = BUILD / "enc_data.json"
subprocess.check_call([sys.executable, "-I", "build_enc.py", "--external-thumbs", str(BUILD / "thumbs"), "--data-json", str(data_f),
                       "thumbs_all.json", "template_enc.html", "enc_sections.json", "-"], cwd=B)
sys.path.insert(0, str(B))
import enc_pages  # noqa: E402
info = enc_pages.render(json.load(open(data_f)), PUB)
json.dump(info, open(BUILD / "pages.assets.json", "w"), indent=1)
for old in ("index.html.assets.json",):  # legacy single-page files
    if (PUB / old).exists(): (PUB / old).unlink()


# 2. full images (click-through) and display copies
def fresh(dst, src): return dst.exists() and dst.stat().st_mtime >= src.stat().st_mtime


def save_resized(src, dst, long_edge=None, width=None, q=82):
    im = Image.open(src).convert("RGB")
    if width and im.width > width: im = im.resize((width, round(im.height * width / im.width)), Image.LANCZOS)
    if long_edge and max(im.size) > long_edge:
        s = long_edge / max(im.size); im = im.resize((round(im.width * s), round(im.height * s)), Image.LANCZOS)
    dst.parent.mkdir(parents=True, exist_ok=True)
    im.save(dst, "JPEG", quality=q, progressive=True, optimize=True)


made = {"full": 0, "view": 0}
for rel in info["full"]:
    src, dst = B / rel, PUB / rel
    if rel.startswith("maps/"): continue  # copied below
    if not fresh(dst, src): save_resized(src, dst, width=a.width, q=a.q); made["full"] += 1
for rel in info["views"]:
    src, dst = B / rel, PUB / enc_pages.view_rel(rel)
    if not fresh(dst, src): save_resized(src, dst, long_edge=a.view_width, q=a.view_q); made["view"] += 1

# 3. maps copied as-is
(PUB / "maps").mkdir(exist_ok=True)
for f in (B / "maps").glob("*"):
    d = PUB / "maps" / f.name
    if f.is_file() and not fresh(d, f): shutil.copy2(f, d)

# 4. check: every page reference exists
need = info["pages"] + info["assets"] + info["full"] + [enc_pages.view_rel(r) for r in info["views"]]
missing = [r for r in need if not (PUB / r).exists()]
assert not missing, missing
wanted_views = {enc_pages.view_rel(r) for r in info["views"]}
stale = [p for p in (PUB / "view").glob("*.jpg") if f"view/{p.name}" not in wanted_views]
for p in stale: p.unlink()  # display copies of cards that left the pages

# 5. publish batches: pages and assets first (the site works after batch 1), then display copies, maps, full files
order = {"assets": 1, "view": 2, "maps": 3, "full": 4}
files = sorted((r for r in published_files() if r != "index.html"), key=lambda r: (order.get(r.split("/")[0], 0), r))
batches, cur, size = [], [], 0
for r in files:
    s = (PUB / r).stat().st_size
    if cur and (size + s > a.batch_mb * 2**20 or len(cur) >= a.batch_files):
        batches.append(dict(files=cur, bytes=size)); cur, size = [], 0
    cur.append(r); size += s
if cur: batches.append(dict(files=cur, bytes=size))
for i, b in enumerate(batches, 1): b["n"] = i; b["mb"] = round(b["bytes"] / 2**20, 1)
snap = json.load(open(SNAP)) if SNAP.exists() else None
changed = None
if snap is not None:
    changed = [r for r in files if snap.get(r) != digest(r)]
    if snap.get("index.html") != digest("index.html"): changed.insert(0, "index.html (the page itself: file_path)")
page = (PUB / "index.html").stat().st_size
du = lambda rels: sum((PUB / r).stat().st_size for r in rels)
per_world = {}
for pg, rels in info["page_views"].items():
    per_world[pg] = dict(view_mb=round(du([enc_pages.view_rel(r) for r in rels]) / 2**20, 1),
                         full_mb_if_shown=round(du([r for r in rels]) / 2**20, 1), images=len(rels),
                         page_kb=round((PUB / pg).stat().st_size / 1024))
out = dict(page="index.html", page_kb=round(page / 1024), pages=info["pages"],
           note="Batch 1 call: file_path=pub/index.html plus files=batch 1 (publishes the hub, the world pages, reference and assets). "
                "Later calls: same url, same file_path, files=batch n (adds files). For an update, publish only 'changed' "
                "(when present), then run package_encyclopedia.py --mark-published.",
           total_files=len(files) + 1, total_mb=round((sum(b["bytes"] for b in batches) + page) / 2**20, 1),
           changed=changed, per_page=per_world, batches=batches)
json.dump(out, open(PUB / "publish_batches.json", "w"), indent=1)
cnt = lambda d: len(list((PUB / d).glob("*.jpg")))
print(f"pages: " + ", ".join(f"{p} {(PUB / p).stat().st_size / 1024:.0f} KB" for p in info["pages"]))
print(f"view {cnt('view')} = {du(['view/' + p.name for p in (PUB / 'view').glob('*.jpg')]) / 2**20:.1f} MB (new {made['view']}) | "
      f"full {cnt('full')} = {du(['full/' + p.name for p in (PUB / 'full').glob('*.jpg')]) / 2**20:.1f} MB (new {made['full']}) | "
      f"total {out['total_mb']} MB in {len(files) + 1} files, {len(batches)} batches"
      + ("" if changed is None else f" | changed since last publish: {len(changed)}"))
for pg, v in per_world.items(): print(f"  {pg}: {v['images']} images, {v['view_mb']} MB displayed (full files would be {v['full_mb_if_shown']} MB)")
