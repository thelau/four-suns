#!/usr/bin/env python3
"""API BALANCE — DO NOT USE. Laurent renders through the Krea MCP (OAuth, workspace compute) with the
krea-renderer agent + scripts/fetch_results.py. This script draws the separate Krea API balance. Kept for reference only.

Render a batch of Krea jobs WITHOUT using the model (no LLM tokens).

Usage
  export KREA_API_TOKEN=...            # Krea > Settings > API tokens (see docs/06-cost-and-tools.md)
  python3 scripts/krea_render.py work/<batch>.json --out work/<batch>
  python3 scripts/krea_render.py work/<batch>.json --out work/<batch> --dry-run   # validate only

Batch file format (a list; this is the same shape used in prompts/*.json):
  [ {"key": "may_cities", "input": {"prompt": "...", "aspect_ratio": "16:9", "resolution": "4K",
      "quality": "max", "background": "opaque", "image_urls": ["https://...", "path/to/local.png"]}},
    ... ]
  - image_urls may be https URLs OR local file paths; local files are sent as base64 data URIs
    (the model schema accepts "external URL, base64 data URI, or uploaded asset URL").
  - Optional "depends_on": "<key>" plus "ref_from_dependency": true  -> the finished image of that key is
    prepended to image_urls (used for "render the new everyday sheet first, then use it as reference").

What it does
  submits every job (respecting dependencies and a concurrency cap), polls /jobs/{id}, retries a failed
  job once, downloads each result to renders/full/<image-id>.png, writes a 1800px preview to
  <out>/<key>.jpg and appends "<key> <image-id>" to <out>/map.txt and renders/manifest.json["rounds"][<out name>].

Endpoint facts (from Krea's schema for openai/gpt-image-2.5-flare, checked 24 Oct 2026)
  POST https://api.krea.ai/generate/image/openai/gpt-image-2.5-flare   (Bearer token)
  GET  https://api.krea.ai/jobs/{job_id}   -> status in backlogged|queued|scheduled|processing|sampling|
       intermediate-complete|completed|failed|cancelled; result.urls[0] when completed
  input: prompt (req), aspect_ratio (req: 16:9 2:1 3:2 4:3 1:1 3:4 2:3 1:2 9:16), resolution (req: 1K 2K 4K),
         quality (low medium high xhigh max), background (transparent opaque auto), image_urls (max 10)
  HTTP 402 = out of credits; 429 = too many concurrent jobs (script backs off).
"""
import argparse, base64, json, mimetypes, os, sys, time, urllib.request, urllib.error
from pathlib import Path

API = "https://api.krea.ai"
MODEL = "openai/gpt-image-2.5-flare"
ROOT = Path(__file__).resolve().parent.parent
FULL = ROOT / "renders" / "full"


def req(method, url, token, body=None):
    data = json.dumps(body).encode() if body is not None else None
    r = urllib.request.Request(url, data=data, method=method, headers={
        "Authorization": f"Bearer {token}", "Content-Type": "application/json"})
    try:
        with urllib.request.urlopen(r, timeout=120) as resp:
            return resp.status, json.loads(resp.read() or b"{}")
    except urllib.error.HTTPError as e:
        try:
            return e.code, json.loads(e.read() or b"{}")
        except Exception:
            return e.code, {"error": str(e)}


def as_url(u):
    if u.startswith("http") or u.startswith("data:"):
        return u
    p = (ROOT / u) if not os.path.isabs(u) else Path(u)
    mt = mimetypes.guess_type(str(p))[0] or "image/png"
    return f"data:{mt};base64," + base64.b64encode(p.read_bytes()).decode()


def submit(job, token, extra_refs=()):
    inp = dict(job["input"])
    refs = list(extra_refs) + list(inp.get("image_urls", []))
    if refs:
        inp["image_urls"] = [as_url(u) for u in refs][:10]
    for k in ("aspect_ratio", "resolution"):
        inp.setdefault(k, {"aspect_ratio": "16:9", "resolution": "4K"}[k])
    while True:
        code, js = req("POST", f"{API}/generate/image/{MODEL}", token, inp)
        if code == 429:
            time.sleep(20); continue
        if code == 402:
            sys.exit(f"402 out of credits / limit: {js}")
        if code >= 300:
            raise RuntimeError(f"{job['key']}: HTTP {code} {js}")
        return js["job_id"]


def download(url, key, outdir):
    image_id = url.rsplit("/", 1)[-1].replace("-image.png", "").replace(".png", "")
    FULL.mkdir(parents=True, exist_ok=True)
    dst = FULL / f"{image_id}.png"
    urllib.request.urlretrieve(url, dst)
    try:
        from PIL import Image
        im = Image.open(dst).convert("RGB"); im.thumbnail((1800, 1800)); im.save(outdir / f"{key}.jpg", quality=82)
    except Exception as e:
        print("preview failed", e)
    return image_id, url


def main():
    sys.exit("scripts/krea_render.py is disabled (API balance). Use the krea-renderer agent + scripts/fetch_results.py.")
    ap = argparse.ArgumentParser()
    ap.add_argument("batch"); ap.add_argument("--out", required=True)
    ap.add_argument("--max-concurrent", type=int, default=6); ap.add_argument("--dry-run", action="store_true")
    a = ap.parse_args()
    jobs = json.load(open(a.batch))
    for j in jobs:
        assert "key" in j and "input" in j and j["input"].get("prompt"), j
        assert len(j["input"]["prompt"]) <= 32000
    if a.dry_run:
        print(f"{len(jobs)} jobs OK"); return
    token = os.environ.get("KREA_API_TOKEN") or sys.exit("set KREA_API_TOKEN")
    outdir = ROOT / a.out if not os.path.isabs(a.out) else Path(a.out); outdir.mkdir(parents=True, exist_ok=True)
    done, running, tries, results = {}, {}, {}, {}
    pending = list(jobs)
    while pending or running:
        for j in list(pending):
            if len(running) >= a.max_concurrent: break
            dep = j.get("depends_on")
            if dep and dep not in done: continue
            extra = [done[dep][1]] if dep and j.get("ref_from_dependency") else []
            running[j["key"]] = (submit(j, token, extra), j); tries[j["key"]] = tries.get(j["key"], 0) + 1
            pending.remove(j); print("submitted", j["key"])
        time.sleep(8)
        for key, (jid, j) in list(running.items()):
            code, js = req("GET", f"{API}/jobs/{jid}", token)
            st = js.get("status")
            if st == "completed":
                done[key] = download(js["result"]["urls"][0], key, outdir); del running[key]
                with open(outdir / "map.txt", "a") as f: f.write(f"{key} {done[key][0]}\n")
                print("done", key, done[key][0])
            elif st in ("failed", "cancelled"):
                del running[key]
                if tries[key] < 2: pending.append(j); print("retrying", key, js.get("error"))
                else: print("FAILED", key, js.get("error"))
    man = ROOT / "renders" / "manifest.json"
    m = json.load(open(man)); m.setdefault("rounds", {}).setdefault(outdir.name, {}).update({k: v[0] for k, v in done.items()})
    json.dump(m, open(man, "w"), indent=1)
    print(f"finished {len(done)}/{len(jobs)}; map at {outdir/'map.txt'}")


if __name__ == "__main__":
    main()
