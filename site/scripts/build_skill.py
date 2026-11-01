#!/usr/bin/env python3
"""Build the Four Suns agent skill: site/public/skill/four-suns-skill.zip (served at /skill/four-suns-skill.zip).
Contents: SKILL.md (how an agent works with Four Suns), references/ (each civilisation's canon card, its open questions,
the making-of pages, licence and use), scripts/four_suns.py (a standard-library client for the site's API) and mcp/
(the read-only MCP server). Everything comes from ../content and ../mcp, so the skill never disagrees with the site."""
import json, os, re, zipfile, io
SITE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
REPO = os.path.dirname(SITE)
C = os.path.join(REPO, 'content')
OUT = os.path.join(SITE, 'public', 'skill', 'four-suns-skill.zip')

site = json.load(open(os.path.join(C, 'site.json')))
W = [json.load(open(os.path.join(C, 'worlds', w, 'world.json'))) for w in site['worlds']]
L = site.get('licence', {})

def card_md(w):
    p = os.path.join(C, 'worlds', w['id'], 'canon_card.json')
    if not os.path.exists(p): return None
    c = json.load(open(p))
    o = [f"# {w['universe']}: canon card", '',
         f"{w['name']}" + (f", known as {', '.join(w['known_as']['names'])}" if w.get('known_as') else '') + f". Turning point: {w['turning_point']['text']}", '',
         '## What never changes', '']
    o += [f"{i+1:02d}. **{k['name']}**: {k['text']}" for i, k in enumerate(c['constants'])]
    o += ['', '## In words (paste when describing a scene)', '', f"Wide: {c['in_words']['wide']}", '', f"Close: {c['in_words']['close']}", '',
          '## At four scales', ''] + [f"- **{s['name']}**: {s['text']}" for s in c['scales']]
    o += ['', '## Looks', ''] + [f"- **{l['name']}** ({l.get('who', '')}): {l['text']}" for l in c['looks']]
    o += ['', '## Local, hybrid and borrowed', '', c['mix'], '', '## Never', ''] + [f'- {n}' for n in c['never']]
    o += ['', '## Handled with care', ''] + [f'- {n}' for n in c['respect']]
    return '\n'.join(o) + '\n'

names = ', '.join(f"{w['universe']} ({w['id']}" + (f", {w['known_as']['names'][0]}" if w.get('known_as') else '') + ')' for w in W)
skill = f"""---
name: four-suns
description: Work with Four Suns, a civilisation design of parallel 2035 worlds where one Indigenous civilisation was never conquered ({', '.join(w['name'] for w in W)}). Use when writing, picturing, designing or answering questions about any of these civilisations, so the result stays true to its canon.
---

# Four Suns

Four Suns documents parallel universes in which one Indigenous civilisation was never conquered, each seen in 2035:
{names}. Everything in a universe follows from one turning point in history.

## Before you make anything

1. **Read the canon card** of the civilisation (references/<id>-canon.md, or `get_canon` on the MCP server, or
   /api/v1/worlds/<id>/canon.json). Keep its constants; paste its "in words" text when describing a scene.
2. **One civilisation at a time.** Each is its own universe. Never mix them or compare them.
3. **Borrow only from that civilisation's own trading partners**; nothing from our world's later history (no
   brands, flags or colonial forms).
4. **No writing inside pictures.** Captions and signs are set in type afterwards.
5. **Respect** what each card lists under "handled with care"; check references/<id>-open-questions.md before treating a
   working answer about the culture as settled.
6. **Label your work** "based on Four Suns" unless it is merged into the official canon. Say when it is AI-generated.

## Where the knowledge is

- references/<id>-canon.md: the canon card of each civilisation.
- references/<id>-open-questions.md: what only members of the culture can answer, with working answers.
- references/making-of.md: the method (canon first, consistency, exchange, review).
- references/use.md: licence, credit and canon levels.
- scripts/four_suns.py: `python3 scripts/four_suns.py <command>` reads the live site (set FOUR_SUNS_URL):
  `civs`, `canon <civ>`, `topic <civ> <topic>`, `search "<words>" [civ]`, `plate <id>`.
- mcp/: the read-only MCP server (`node mcp/server.mjs`, or `--http 8787`); tools list_civilisations, get_canon,
  get_overview, get_topic, search, get_plate, get_documents, get_glossary, get_open_questions, get_making_of, get_use,
  scene_brief.

## Licence

{L.get('summary', '')} Credit: "{L.get('credit', '')}". Contact for permissions: {L.get('contact', '')}.
"""

client = r'''#!/usr/bin/env python3
"""Four Suns API client (standard library only). FOUR_SUNS_URL=<site> python3 four_suns.py <command> [args]"""
import json, os, sys, urllib.request
BASE = os.environ.get("FOUR_SUNS_URL", "http://localhost:4321").rstrip("/")
def get(p): return json.load(urllib.request.urlopen(f"{BASE}/api/v1/{p}"))
def civs(): return get("index.json")["worlds"]
def rid(q):
    q = q.lower().removeprefix("the ")
    for w in civs():
        if q in [w["id"], w["name"].lower(), w["universe"].lower().removeprefix("the ")] + [n.lower().removeprefix("the ") for n in w.get("known_as", [])]: return w["id"]
    sys.exit(f"unknown civilisation {q}")
cmd, *a = sys.argv[1:] or ["civs"]
if cmd == "civs": out = [{k: w[k] for k in ("id", "name", "universe", "known_as", "turning_point")} for w in civs()]
elif cmd == "canon": out = get(f"worlds/{rid(a[0])}/canon.json")
elif cmd == "topic": out = get(f"worlds/{rid(a[0])}/sections/{a[1]}.json")
elif cmd == "plate": out = get(f"figures/{a[0]}.json")
elif cmd == "search":
    words = a[0].lower().split(); ids = [rid(a[1])] if len(a) > 1 else [w["id"] for w in civs()]; out = []
    for wid in ids:
        for c in get(f"worlds/{wid}.json")["chapters"]:
            for s in c["sections"]:
                sec = get(f"worlds/{wid}/sections/{s['id']}.json")
                hay = " ".join([sec["title"], sec["lead"]["text"]] + [x["label"] + " " + x["value"] for x in sec["specs"]]).lower()
                if all(x in hay for x in words): out.append({"civilisation": wid, "topic": sec["id"], "title": sec["title"], "url": sec["url"]})
else: sys.exit("commands: civs | canon <civ> | topic <civ> <topic> | search <words> [civ] | plate <id>")
print(json.dumps(out, ensure_ascii=False, indent=1))
'''

os.makedirs(os.path.dirname(OUT), exist_ok=True)
buf = io.BytesIO()
with zipfile.ZipFile(buf, 'w', zipfile.ZIP_DEFLATED) as z:
    z.writestr('four-suns/SKILL.md', skill)
    for w in W:
        md = card_md(w)
        if md: z.writestr(f"four-suns/references/{w['id']}-canon.md", md)
        oq = os.path.join(C, 'open_questions', f"{w['id']}.md")
        if os.path.exists(oq): z.write(oq, f"four-suns/references/{w['id']}-open-questions.md")
    mk = os.path.join(C, 'making_of')
    if os.path.isdir(mk):
        parts = []
        for f in sorted(os.listdir(mk)):
            t = open(os.path.join(mk, f)).read()
            m = re.match(r'^---\n([\s\S]*?)\n---\n?([\s\S]*)$', t)
            title = re.search(r'title: "(.*?)"', m.group(1)).group(1) if m else f
            parts.append(f'# {title}\n\n' + (m.group(2) if m else t))
        z.writestr('four-suns/references/making-of.md', '\n\n'.join(parts))
    z.writestr('four-suns/references/use.md', '\n\n'.join([f"# Licence and use", L.get('summary', ''), L.get('name_policy', ''), L.get('cultural', ''), L.get('ai', ''), f"Credit: {L.get('credit', '')}", f"Contact: {L.get('contact', '')}"]))
    z.writestr('four-suns/scripts/four_suns.py', client)
    for f in ('server.mjs', 'package.json'):
        p = os.path.join(REPO, 'mcp', f)
        if os.path.exists(p): z.write(p, f'four-suns/mcp/{f}')
open(OUT, 'wb').write(buf.getvalue())
print(f'skill: {OUT} ({len(buf.getvalue()) // 1024} KB)')
