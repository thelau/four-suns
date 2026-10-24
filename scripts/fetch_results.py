#!/usr/bin/env python3
"""Download the images of a finished Krea round (no model, no Krea call).

Usage
  python3 scripts/fetch_results.py work/r19            # reads work/r19/results.json
  python3 scripts/fetch_results.py work/r19 --only key1 key2

Input: results.json written by the krea-renderer agent: [{"key", "job_id", "url"}, ...]
For each completed entry:
  - downloads the image to renders/full/<id>.png (skipped if already there; id = file name of the url minus "-image.png")
  - writes a 1800 px preview to <round>/<key>.jpg
  - appends "<key> <id>" to <round>/map.txt (once per key)
  - adds the round to renders/manifest.json["rounds"][<round name>] = {key: id}
"""
import argparse, json, sys, urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
FULL = ROOT / "renders" / "full"


def image_id(url):
    name = url.split("?")[0].rsplit("/", 1)[-1]
    for suf in ("-image.png", ".png", ".jpg", ".jpeg", ".webp"):
        if name.endswith(suf):
            return name[: -len(suf)]
    return name


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("round"); ap.add_argument("--only", nargs="*")
    a = ap.parse_args()
    rd = Path(a.round) if Path(a.round).is_absolute() else ROOT / a.round
    results = json.load(open(rd / "results.json"))
    FULL.mkdir(parents=True, exist_ok=True)
    mapf = rd / "map.txt"
    seen = {l.split()[0] for l in mapf.read_text().splitlines() if l.strip()} if mapf.exists() else set()
    got = {}
    for r in results:
        key, url = r.get("key"), r.get("url")
        if not url or (a.only and key not in a.only):
            if not url: print("skip (no url)", key)
            continue
        iid = image_id(url)
        dst = FULL / f"{iid}.png"
        if not dst.exists():
            urllib.request.urlretrieve(url, dst)
        try:
            from PIL import Image
            im = Image.open(dst).convert("RGB"); im.thumbnail((1800, 1800)); im.save(rd / f"{key}.jpg", quality=82)
        except Exception as e:
            print("preview failed", key, e)
        if key not in seen:
            with open(mapf, "a") as f: f.write(f"{key} {iid}\n")
            seen.add(key)
        got[key] = iid
        print("ok", key, iid)
    man = ROOT / "renders" / "manifest.json"
    m = json.load(open(man))
    m.setdefault("rounds", {}).setdefault(rd.name, {}).update(got)
    json.dump(m, open(man, "w"), indent=1)
    print(f"fetched {len(got)}/{len(results)}; map at {mapf}")


if __name__ == "__main__":
    main()
