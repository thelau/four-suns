#!/usr/bin/env python3
"""Put an image into a Visual Bible slot and rebuild the page. No model needed.

  python3 scripts/bible_set_image.py <world> <section> <title> <image> [--url URL] [--sub "subtitle"] [--add]
    world   : mexica | inca | maya | haud           (ids used in bible/build.py)
    section : world | arch | ward | life             (life = cities, maps, vehicles, food)
    title   : card title as shown, e.g. "Cities", "2035, everyday", "City anchor", "Timeline, part 1"
    image   : local file used for the thumbnail (use the CAPTIONED file for grids)
    --url   : what "Open full render" links to. Krea URL for straight renders. For composites omit it:
              the image is copied to bible/full/<world>_<slug>.jpg and that relative path is used
              (remember to publish bible/full/* with the page).
    --add   : append a new card instead of replacing the one with that title.
  python3 scripts/bible_set_image.py --rebuild       # just rebuild bible/four-suns-visual-bible.html

The page data lives inside bible/build.py as worlds=json.loads('...'); travellers=json.loads('...').
Thumbnails (1024px JPEG, base64) live in bible/thumbs_all.json keyed by the card URL.
"""
import base64, io, json, re, subprocess, sys
from pathlib import Path
from PIL import Image
ROOT = Path(__file__).resolve().parent.parent; B = ROOT / "bible"

def load():
    s = (B / "build.py").read_text()
    a = s.index("worlds=json.loads(") + len("worlds=json.loads("); b = s.index(")\ntravellers=")
    return s, a, b, json.loads(eval(s[a:b]))

def rebuild():
    subprocess.check_call([sys.executable, "-I", "build.py", "thumbs_all.json", "template.html", "", "four-suns-visual-bible.html"], cwd=B)

if __name__ == "__main__":
    if sys.argv[1] == "--rebuild": rebuild(); sys.exit()
    world, section, title, image = sys.argv[1:5]; args = sys.argv[5:]
    opt = lambda k: args[args.index(k) + 1] if k in args else None
    url = opt("--url")
    if not url:
        slug = re.sub(r"[^a-z0-9]+", "_", title.lower()).strip("_")
        if section in ("arch", "ward") and slug.startswith("timeline"): slug = section + "_" + slug  # arch and ward timelines must not share a file
        url = f"full/{world}_{slug}.jpg"; (B / "full").mkdir(exist_ok=True)
        Image.open(image).convert("RGB").save(B / url, quality=88)
    T = json.load(open(B / "thumbs_all.json"))
    im = Image.open(image).convert("RGB"); im.thumbnail((1024, 1024)); bb = io.BytesIO(); im.save(bb, "JPEG", quality=70)
    T[url] = "data:image/jpeg;base64," + base64.b64encode(bb.getvalue()).decode()
    json.dump(T, open(B / "thumbs_all.json", "w"))
    s, a, b, W = load()
    w = next(x for x in W if x["id"] == world)
    cards = w[section]
    hit = [c for c in cards if c[0] == title]
    if hit and "--add" not in args:
        hit[0][2] = url
        if opt("--sub"): hit[0][1] = opt("--sub")
    else:
        card = [title, opt("--sub") or "", url] + ([None] if section == "ward" else [])
        cards.append(card)
    s = s[:a] + repr(json.dumps(W, ensure_ascii=False)) + s[b:]
    (B / "build.py").write_text(s); rebuild(); print("set", world, section, title, "->", url)
