#!/usr/bin/env python3
"""Download Krea renders into renders/full/<id>.png (no auth needed; URLs are public).

  python3 scripts/download_renders.py --current        # every image the Visual Bible uses now (+ bases of composites)
  python3 scripts/download_renders.py --round r14      # every image of one round (see renders/manifest.json rounds)
  python3 scripts/download_renders.py <id> [<id> ...]  # specific ids
Files are ~15 MB each at 4K; the full history is ~4 GB, so fetch only what a task needs.
"""
import json, sys, urllib.request
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
M = json.load(open(ROOT / "renders" / "manifest.json"))
P = M["krea_url_pattern"]
FULL = ROOT / "renders" / "full"; FULL.mkdir(parents=True, exist_ok=True)

def get(i):
    dst = FULL / f"{i}.png"
    if dst.exists(): return
    urllib.request.urlretrieve(P.replace("<id>", i), dst); print("got", i)

args = sys.argv[1:]
ids = []
if "--current" in args:
    for w in M["current_bible"].values():
        for v in w.values():
            if "id" in v: ids.append(v["id"])
    for spec in ("bible/assemble_r16.json", "bible/assemble_r17.json", "bible/assemble_r18.json"):
        for job in json.load(open(ROOT / spec)):
            for p in [job["base"]] + [o.get("src", "") for o in job["ops"]]:
                stem = Path(p).stem.replace("-crop", "")
                if len(stem) == 36: ids.append(stem)
elif "--round" in args:
    ids = list(M["rounds"][args[args.index("--round") + 1]].values())
else:
    ids = args
for i in dict.fromkeys(ids): get(i)
