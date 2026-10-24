"""HISTORY ONLY: the 23-24 Oct patch used in the claude.ai session (absolute scratchpad paths). For new work use scripts/bible_set_image.py."""
import json, base64, io, os, sys
from PIL import Image
os.chdir(os.path.dirname(os.path.abspath(__file__)))
S = "/tmp/claude-0/-home-claude/e3ced52e-f5fd-53f2-bbe0-a6c86f31de92/scratchpad/"
s = open("build.py").read()
a = s.index("worlds=json.loads(") + len("worlds=json.loads("); b = s.index(")\ntravellers=")
W = json.loads(eval(s[a:b]))
c = s.index("travellers=json.loads(") + len("travellers=json.loads("); d = s.index(")\n", c)
TR = json.loads(eval(s[c:d]))
F = json.load(open(S + "r16/final.json"))
T = json.load(open("thumbs_all.json"))
FILES = {}

def ref(w, slot):
    e = F[w][slot]
    thumb = S + e["thumb"]
    if e["url"]:
        key = e["url"]
    else:
        key = f"full/{w}_{slot}.jpg"
        im = Image.open(thumb if os.path.exists(thumb) else S + e["full"]).convert("RGB")
        out = f"full/{w}_{slot}.jpg"; im.save(out, quality=88); FILES[key] = out
    im = Image.open(thumb).convert("RGB"); im.thumbnail((1024, 1024)); bb = io.BytesIO(); im.save(bb, "JPEG", quality=70)
    T[key] = "data:image/jpeg;base64," + base64.b64encode(bb.getvalue()).decode()
    return key

names = {"mexica": "mexica", "inca": "inca", "maya": "maya", "haud": "haudenosaunee"}
anchor_sub = {"mexica": "Tenochtitlan, 2035: canal market, twin-stair Templo Mayor", "inca": "Qosqo, 2035: the Qorikancha avenue",
              "maya": "Ichkaansiho', 2035: a drought morning at street level", "haud": "Onondaga, 2035: October on the longhouse spine"}
for w in W:
    k = w["id"]; n = names[k]; fk = k
    w["world"] = [["City anchor", anchor_sub[k], ref(fk, "anchor")]]
    w["arch"] = [["Timeline, part 1", w["arch"][0][1], ref(fk, "arch_t1")], ["Timeline, part 2", w["arch"][1][1], ref(fk, "arch_t2")],
                 [w["arch"][2][0], w["arch"][2][1], ref(fk, "arch35")]]
    old = w["ward"]
    w["ward"] = [["Timeline, part 1", old[0][1], ref(fk, "ward_t1"), None], ["Timeline, part 2", old[1][1], ref(fk, "ward_t2"), None],
                 ["2035, everyday", "Nine everyday looks, studio", ref(fk, "everyday"), None],
                 ["2035, occasions", "Nine occasion looks, studio", ref(fk, "occasions"), None],
                 ["2035 in context", old[4][1].replace(", re-rendering", ""), ref(fk, "context"), None]]
    L = {x[0]: x for x in w["life"]}
    w["life"] = [["Cities", L["Cities"][1], ref(fk, "cities")], L["World map"], L["Regional map"],
                 ["Vehicles", L["Vehicles"][1], ref(fk, "vehicles")], ["Food", L["Food"][1], ref(fk, "food")]]
    sp = json.load(open(S + f"sync/{n}/spec.json"))
    pb = sp["people_block"]; w["people"] = pb.split(":", 1)[1].strip() if pb.upper().startswith("PEOPLE") else pb
    p = json.load(open(S + f"review2/{n}_panel.json"))
    miss = []
    for m in p["missing"]:
        area = m["area"]
        if k == "mexica" and area in ("2035 in context (street grid)", "Traveller arrival key frame"): continue
        miss.append([m.get("priority", "should"), area, m.get("why it matters for the film", "")])
    order = {"must": 0, "should": 1, "could": 2}; miss.sort(key=lambda x: order.get(x[0], 3))
    w["missing"] = miss
# Mexica traveller key frame
for t in TR:
    if t["world"] == "Mexica":
        t["images"] = [["Traveller sheet", "Ximena, four views", t["images"][0][2]],
                       ["Key frame", "Arrival in the Templo Mayor plaza", ref("mexica", "keyframe")]]
G = json.load(open(S + "r16/grades_bible.json"))
for w in W:
    g = G[w["id"]]; w["panel"] = {"grades": g["grades"], "fixes": g["fixes"]}; w["review"] = g["review"]
s = s[:a] + repr(json.dumps(W, ensure_ascii=False)) + s[b:]
c = s.index("travellers=json.loads(") + len("travellers=json.loads("); d = s.index(")\n", c)
s = s[:c] + repr(json.dumps(TR, ensure_ascii=False)) + s[d:]
open("build.py", "w").write(s)
json.dump(T, open("thumbs_all.json", "w"))
json.dump(FILES, open("files_v11.json", "w"), indent=1)
print("ok", len(FILES), "full files")
