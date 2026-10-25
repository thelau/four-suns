"""Package the encyclopedia for Artifact publishing into bible/pub/ (derived; gitignored).

  /private/tmp/claude-501/-Users-laurentthevenet-Documents-four-suns/49af5947-fa22-417b-87b9-1e0da33c1732/scratchpad/venv/bin/python scripts/package_encyclopedia.py [--q 82] [--width 2880]

pub/index.html (thumbnails as files), pub/thumbs/*.jpg (960 px q72), pub/full/* (<=2880 px, progressive JPEG),
pub/maps/* (copied), pub/publish_batches.json. Idempotent: outputs newer than their source are skipped.
"""
import json, os, shutil, subprocess, sys, argparse
from pathlib import Path
from PIL import Image

ap = argparse.ArgumentParser(); ap.add_argument("--q", type=int, default=82); ap.add_argument("--width", type=int, default=2880)
ap.add_argument("--batch-mb", type=float, default=30); ap.add_argument("--batch-files", type=int, default=200)
a = ap.parse_args()
B = Path(__file__).resolve().parent.parent / "bible"; PUB = B / "pub"
PUB.mkdir(exist_ok=True)

# 1. page (always rebuilt: fast, thumbnails are skipped when current)
subprocess.check_call([sys.executable, "-I", "build_enc.py", "--external-thumbs", str(PUB / "thumbs"),
                       "thumbs_all.json", "template_enc.html", "enc_sections.json", str(PUB / "index.html")], cwd=B)
assets = json.load(open(PUB / "index.html.assets.json"))

# 2. full images
def fresh(dst, src): return dst.exists() and dst.stat().st_mtime >= src.stat().st_mtime
for rel in assets["full"]:
    src, dst = B / rel, PUB / rel
    dst.parent.mkdir(parents=True, exist_ok=True)
    if rel.startswith("maps/"): continue
    if fresh(dst, src): continue
    im = Image.open(src).convert("RGB")
    if im.width > a.width: im = im.resize((a.width, round(im.height * a.width / im.width)), Image.LANCZOS)
    im.save(dst, "JPEG", quality=a.q, progressive=True, optimize=True)

# 3. maps copied as-is
(PUB / "maps").mkdir(exist_ok=True)
for f in (B / "maps").glob("*"):
    d = PUB / "maps" / f.name
    if f.is_file() and not fresh(d, f): shutil.copy2(f, d)

# 4. check + batches
missing = [r for r in assets["full"] + assets["thumbs"] if not (PUB / r).exists()]
assert not missing, missing
files = sorted(str(p.relative_to(PUB)) for p in PUB.rglob("*") if p.is_file() and p.name not in ("index.html", "index.html.assets.json", "publish_batches.json"))
batches, cur, size = [], [], 0
for r in files:
    s = (PUB / r).stat().st_size
    if cur and (size + s > a.batch_mb * 2**20 or len(cur) >= a.batch_files):
        batches.append(dict(files=cur, bytes=size)); cur, size = [], 0
    cur.append(r); size += s
if cur: batches.append(dict(files=cur, bytes=size))
for i, b in enumerate(batches, 1): b["n"] = i; b["mb"] = round(b["bytes"] / 2**20, 1)
page = (PUB / "index.html").stat().st_size
out = dict(page="index.html", page_kb=round(page / 1024),
           note="Batch 1 call: file_path=pub/index.html plus files=batch 1 (publishes the page). Later calls: same url, same file_path, files=batch n (adds files).",
           total_files=len(files) + 1, total_mb=round((sum(b["bytes"] for b in batches) + page) / 2**20, 1), batches=batches)
json.dump(out, open(PUB / "publish_batches.json", "w"), indent=1)
du = lambda pat: sum(p.stat().st_size for p in PUB.glob(pat) if p.is_file()) / 2**20
print(f"index.html {page/1024:.0f} KB | thumbs {len(list((PUB/'thumbs').glob('*.jpg')))} = {du('thumbs/*'):.1f} MB | "
      f"full {len(list((PUB/'full').glob('*.jpg')))} = {du('full/*'):.1f} MB | maps {du('maps/*'):.1f} MB | "
      f"total {out['total_mb']} MB in {len(files)+1} files, {len(batches)} batches")
