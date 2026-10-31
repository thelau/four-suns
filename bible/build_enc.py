"""Build the image-led encyclopedia from the SAME data as the Visual Bible.

  cd bible && python3 -I build_enc.py thumbs_all.json template_enc.html enc_sections.json four-suns-encyclopedia.html

Data: worlds=json.loads('...') is read live from build.py (so bible_set_image.py updates show up here after a rebuild).
Placement: enc_sections.json (cards list per world, then regex `rules`, then a default) decides which section each card
goes to. New cards that match no rule land in "The city / More views".
"""
import json, sys, re, os, io, base64
HERE = os.path.dirname(os.path.abspath(__file__))
ARGS = sys.argv[1:]
EXT = None  # --external-thumbs DIR: reference thumbnails as files (DIR/<slug>.jpg, 960 px, q72) instead of base64
if "--external-thumbs" in ARGS:
    i = ARGS.index("--external-thumbs"); EXT = os.path.abspath(ARGS[i + 1]); del ARGS[i:i + 2]
DATA_JSON = None  # --data-json FILE: also dump the page data (used by enc_pages.py for the hub + per-world pages)
if "--data-json" in ARGS:
    i = ARGS.index("--data-json"); DATA_JSON = os.path.abspath(ARGS[i + 1]); del ARGS[i:i + 2]
# out_f "-" = do not write the single-page HTML (package_encyclopedia.py builds the split pages from --data-json)
thumbs_f, tpl_f, sec_f, out_f = ARGS[:4]
P = lambda f: f if os.path.isabs(f) else os.path.join(HERE, f)

# --- same data as build.py -------------------------------------------------
src = open(P("build.py")).read().split("\n")
line = [x for x in src if x.startswith("worlds=json.loads(")][0]
W = json.loads(eval(line[len("worlds=json.loads("):-1]))
T = json.load(open(P(thumbs_f)))
E = json.load(open(P(sec_f)))

folder = {"mexica": "mexica", "inca": "inca", "maya": "maya", "haud": "haudenosaunee"}
ROOT = os.path.dirname(HERE)
SEC = {s["id"]: s for s in E["sections"]}
extra_thumbs = {}
extra_src = {}


def thumb_from_file(path):
    from PIL import Image
    im = Image.open(path).convert("RGB"); im.thumbnail((1024, 1024))
    b = io.BytesIO(); im.save(b, "JPEG", quality=70)
    return "data:image/jpeg;base64," + base64.b64encode(b.getvalue()).decode()


def classify(wid, src_sec, title, explicit):
    key = f"{src_sec}:{title}".lower()
    for c in explicit:
        if c["src"] == src_sec and c["title"] == title:
            return c["section"], c["group"], c["kind"], c.get("caption"), c.get("labels")
    for r in E["rules"]:
        if re.search(r["match"], key):
            return r["section"], r["group"], r["kind"], None, None
    return "city", "More views", "other", None, None


def build_world(w):
    wid = w["id"]; ec = E["worlds"][wid]; explicit = ec["cards"]
    ward_urls = {c[2] for c in w["ward"] if c[2]}
    secs = {}  # id -> {group -> [fig]}
    infobox = {"map": None, "factboard": None, "hero": None}
    seen = set(); pending = []; kinds_present = set()
    for src_sec in ("world", "arch", "ward", "life"):
        for c in w.get(src_sec) or []:
            title, sub, url = c[0], c[1], c[2]
            section, group, kind, cap, labels = classify(wid, src_sec, title, explicit)
            if not url:
                pending.append(title); continue
            tkey = url
            # Known data fault: arch and wardrobe timelines can share one file. Use the architecture render from renders/current.
            if src_sec == "arch" and url in ward_urls and kind in ("arch_t1", "arch_t2"):
                n = kind[-1]
                fp = os.path.join(ROOT, "renders", "current", folder[wid], f"arch_t{n}_captioned.jpg")
                if os.path.exists(fp):
                    rel = f"full/{wid}_enc_arch_t{n}.jpg"
                    if not os.path.exists(P(rel)):
                        from PIL import Image
                        Image.open(fp).convert("RGB").save(P(rel), quality=88)
                    url = rel; tkey = f"enc:{wid}:arch_t{n}"
                    extra_src[tkey] = P(rel)
                    if tkey not in extra_thumbs: extra_thumbs[tkey] = thumb_from_file(fp)
            if url in seen: continue
            seen.add(url); kinds_present.add(kind)
            if labels is None: labels = E["labels"].get(f"{wid}|{kind}")
            fig = dict(title=title, caption=cap or sub, url=url, tk=tkey, labels=labels or [], kind=kind)
            if kind == "factboard": infobox["factboard"] = fig; continue
            if kind == "worldmap": infobox["map"] = fig
            if kind == "anchor": infobox["hero"] = fig
            secs.setdefault(section, {}).setdefault(group, []).append(fig)
    out_secs = []; present = set()
    for s in E["sections"]:
        sid = s["id"]; groups = secs.get(sid, {})
        if not groups and not s.get("textual"): continue
        order = [g for g in s["groups"] if g in groups] + [g for g in groups if g not in s["groups"]]
        gl = []
        for g in order:
            figs = groups[g]
            row = all(f["kind"] in E["row_kinds"] for f in figs) and len(figs) > 1
            gl.append(dict(name=g, lead=ec["group_leads"].get(f"{sid}|{g}", ""), figs=figs, row=row))
        present.add(sid)
        tm = [d for (sec, kind, d) in E["wanted"] if sec == sid and kind not in kinds_present]
        out_secs.append(dict(id=sid, title=s["title"], lead=ec["leads"].get(sid, ""), groups=gl, to_make=tm, textual=bool(s.get("textual"))))
    # gaps in sections that have no images at all
    gaps = []
    for (sec, kind, d) in E["wanted"]:
        if kind in kinds_present or kind == "divergence": continue
        if sec in present: continue
        gaps.append(d)
    for t in pending: gaps.append(f"{t} (rendering)")
    gaps = list(dict.fromkeys(gaps))
    ib = [[k, v] for k, v in ec["infobox"].items()]
    ib.append(["Central question", w["tension"]])
    year = re.match(r"(\d{4})", w["turn"])
    return dict(id=wid, name=w["name"], universe=w["universe"], accent=w["accent"], pattern=w["pattern"], turn=w["turn"],
                capital=w["capital"], core=w["core"], tension=w["tension"], lead=ec["lead"], infobox=ib, ibx=infobox,
                year=year.group(1) if year else "", sections=out_secs, gaps=gaps, people=w.get("people", ""),
                notes=ec["canon_notes"], grades=(w.get("panel") or {}).get("grades", []), fixes=(w.get("panel") or {}).get("fixes", []),
                review=w.get("review", []), missing=w.get("missing", []), kit=w.get("kit", []),
                short=ec["infobox"]["Capital"] + ", " + ec["infobox"]["Population"].replace(" (capital)", "").replace("About", "about"))



def md2html(src):
    import html as _h
    def inl(s):
        s=_h.escape(s)
        s=re.sub(r"\*\*(.+?)\*\*",r"<b>\1</b>",s); s=re.sub(r"(?<![\w*])\*(?!\s)(.+?)(?<!\s)\*(?![\w*])",r"<i>\1</i>",s); s=re.sub(r"`(.+?)`",r"<code>\1</code>",s)
        return s
    out=[]; lines=src.split("\n"); i=0; lst=None
    def close():
        nonlocal lst
        if lst: out.append("</%s>"%lst); lst=None
    while i<len(lines):
        L=lines[i].rstrip()
        if not L.strip(): close(); i+=1; continue
        m=re.match(r"^(#{1,4})\s+(.*)",L)
        if m:
            close(); n=min(len(m.group(1))+2,6); out.append("<h%d>%s</h%d>"%(n,inl(m.group(2)),n)); i+=1; continue
        if re.match(r"^\s*[-*]\s+",L):
            if lst!="ul": close(); out.append("<ul>"); lst="ul"
            out.append("<li>%s</li>"%inl(re.sub(r"^\s*[-*]\s+","",L))); i+=1; continue
        if re.match(r"^\s*\d+[.)]\s+",L):
            if lst!="ol": close(); out.append("<ol>"); lst="ol"
            out.append("<li>%s</li>"%inl(re.sub(r"^\s*\d+[.)]\s+","",L))); i+=1; continue
        if "|" in L and i+1<len(lines) and re.match(r"^\s*\|?\s*:?-{2,}",lines[i+1]):
            close(); hdr=[c.strip() for c in L.strip().strip("|").split("|")]; i+=2; rows=[]
            while i<len(lines) and "|" in lines[i] and lines[i].strip():
                rows.append([c.strip() for c in lines[i].strip().strip("|").split("|")]); i+=1
            out.append('<div class="tw"><table><thead><tr>%s</tr></thead><tbody>%s</tbody></table></div>'%("".join("<th>%s</th>"%inl(c) for c in hdr),"".join("<tr>%s</tr>"%"".join("<td>%s</td>"%inl(c) for c in r) for r in rows))); continue
        if re.match(r"^-{3,}$",L.strip()): close(); out.append("<hr>"); i+=1; continue
        close(); para=[L]; i+=1
        while i<len(lines) and lines[i].strip() and not re.match(r"^(#{1,4}\s|\s*[-*]\s|\s*\d+[.)]\s)",lines[i]) and "|" not in lines[i]:
            para.append(lines[i].rstrip()); i+=1
        out.append("<p>%s</p>"%inl(" ".join(para)))
    close(); return "\n".join(out)

worlds = [build_world(w) for w in W]
for w in worlds:
    lf=[]
    for spec in E['worlds'][w['id']].get('longform',[]):
        parts=[]
        for fp in spec['files']:
            if os.path.exists(P('../'+fp)): parts.append(md2html(open(P('../'+fp)).read()))
        if parts: lf.append(dict(id=spec['id'],title=spec['title'],html='\n'.join(parts),lead=spec.get('lead','')))
    w['longform']=lf
    # --- chapters, attached long-form texts and cross-reference image groups
    secs={s['id']:s for s in w['sections']}
    figs_by_kind={}
    for s in w['sections']:
        for g in s['groups']:
            for f in g['figs']: figs_by_kind.setdefault(f['kind'],f)
    def grp(name,lead,kinds):
        fl=[dict(figs_by_kind[k]) for k in kinds if k in figs_by_kind]
        return dict(name=name,lead=lead,figs=fl,row=False) if fl else None
    if 'history' in secs:
        g=grp('Seen through the centuries','Buildings and dress from before the turning point to 2035.',E['history_refs'])
        if g and False: secs['history']['groups'].append(g)  # cross-reference galleries removed 26 Oct: they showed the same images twice
    story=dict(id='story',title='Story engine and seeds',lead=E['worlds'][w['id']]['leads'].get('story',''),groups=[],to_make=[],textual=False)
    g=grp('Where the forces show','The institutions, beliefs, economy and armed forces the stories push against.',E['story_refs'])
    if g and False: story['groups'].append(g)  # cross-reference galleries removed 26 Oct
    w['sections'].append(story); secs['story']=story
    lfm={x['id']:x for x in lf}
    for sid,lid in E['worlds'][w['id']].get('attach',{}).items():
        if sid in secs and lid in lfm: secs[sid]['lf']=[lfm[lid]]
    w['longform']=[]
    chs=[]; placed=set()
    for c in E['chapters']:
        ids=[i for i in c['sections'] if i in secs]
        for i in ids: secs[i]['ch']=c['id']; placed.add(i)
        if ids: chs.append(dict(id=c['id'],title=c['title'],lead=c.get('lead',''),sids=ids))
    rest=[i for i in secs if i not in placed]
    for i in rest: secs[i]['ch']=chs[-1]['id']; chs[-1]['sids'].append(i)
    w['chapters']=chs
    w['sections']=[secs[i] for c in chs for i in c['sids']]
import collections as _c
for w in worlds:
    _cnt=_c.Counter(f['url'] for s in w['sections'] for g in s['groups'] for f in g['figs'])
    _d={u:n for u,n in _cnt.items() if n>1}
    if _d: print('DUP',w['id'],_d)
used = set()
for w in worlds:
    for s in w["sections"]:
        for g in s["groups"]:
            for f in g["figs"]:
                used.add(f["tk"])
    for f in (w.get("ibx") or {}).values():
        if f: used.add(f["tk"])
thumbs = {k: v for k, v in T.items() if k in used}
thumbs.update({k: v for k, v in extra_thumbs.items() if k in used})
if EXT:
    # inline tiles use the full-resolution files (lazy-loaded): 960 px thumbnails looked pixelated on retina screens
    tk2url = {}
    for w in worlds:
        for s in w["sections"]:
            for g in s["groups"]:
                for f in g["figs"]: tk2url[f["tk"]] = f["url"]
        for f in (w.get("ibx") or {}).values():
            if f: tk2url[f["tk"]] = f["url"]
    thumbs = {k: tk2url[k] for k in thumbs}
elif False:
    from PIL import Image
    os.makedirs(EXT, exist_ok=True); ext_rel = os.path.relpath(EXT, os.path.dirname(P(out_f)))
    slugs = {}
    for k in list(thumbs):
        slug = re.sub(r"[^a-z0-9]+", "_", os.path.splitext(k)[0].lower()).strip("_")
        assert slug not in slugs, slug
        slugs[slug] = k
        dst = os.path.join(EXT, slug + ".jpg")
        src_p = extra_src.get(k) or P(k)
        if not os.path.exists(src_p):  # fall back to the embedded base64 thumbnail
            if not os.path.exists(dst):
                open(dst, "wb").write(base64.b64decode(thumbs[k].split(",", 1)[1]))
        elif not os.path.exists(dst) or os.path.getmtime(dst) < os.path.getmtime(src_p):
            im = Image.open(src_p).convert("RGB")
            if im.width > 960: im = im.resize((960, round(im.height * 960 / im.width)), Image.LANCZOS)
            im.save(dst, "JPEG", quality=72, optimize=True)
        thumbs[k] = f"{ext_rel}/{slug}.jpg"
data = dict(worlds=worlds, thumbs=thumbs, intro=E["intro"], glossary=E["glossary"], canon_general=E["canon_general"])
if E.get("credits"): data["credits"] = E["credits"]
if DATA_JSON:
    os.makedirs(os.path.dirname(DATA_JSON), exist_ok=True)
    json.dump(data, open(DATA_JSON, "w"), ensure_ascii=False)
html = open(P(tpl_f)).read().replace("/*DATA*/null", json.dumps(data, ensure_ascii=False).replace("</", "<\\/"))
if out_f != "-": open(P(out_f), "w").write(html)
if EXT and out_f != "-":
    urls = sorted({f["url"] for w in worlds for s in w["sections"] for g in s["groups"] for f in g["figs"]}
                  | {f["url"] for w in worlds for f in (w.get("ibx") or {}).values() if f})
    json.dump(dict(full=urls, thumbs=[]), open(P(out_f) + ".assets.json", "w"), indent=1)
print("ok", len(html) // 1024, "KB", {w["id"]: [s["id"] for s in w["sections"]] for w in worlds})
