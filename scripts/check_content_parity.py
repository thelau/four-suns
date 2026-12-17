#!/usr/bin/env python3
"""Parity check: content/ (scripts/export_content.py) against the current encyclopedia pages.

  python3 scripts/check_content_parity.py            # content/ vs bible/pub/<wid>.html + reference.html + index.html,
                                                     # and vs a fresh render of today's sources (temp dir, bible/ untouched)
  python3 scripts/check_content_parity.py --pub-only # only bible/pub
  python3 scripts/check_content_parity.py --fresh-only # only the fresh render (what CI runs: bible/pub is git-ignored)
  python3 scripts/check_content_parity.py -v         # print every difference in full

Compared per world: chapters (title, lead) and sections (id, chapter, title, lead) in page order; the world lead, the
"still to make" line, the infobox (rows, map and fact-board images); the history box (year, turning point) and the dress
code; every group (name as shown, lead, row layout) with its figures in order (file, title, caption, panel labels);
attached long-form texts (id, title, lead, and the HTML md2html makes from the Markdown, byte for byte); the "to make"
line; the grades block (canon notes, grades, fixes, review notes, still to make, kit). Site-wide: hub premise and
how-to-read, glossary, canon notes, credits.

Edited files (`edited: true`, content/EDITING.md) are compared through their upstream copy (today's export), so the
check still proves the exporter matches the pages; the edited files are listed, not counted.
Intentional differences (reported, not counted):
  - labels-added: grids whose panel labels exist only as captions drawn into the image (no figure index on the page);
    content/ carries them from the caption spec so alt text and the site can use them.
A difference against bible/pub that disappears against the fresh render is reported as "pub stale" (bible/pub was built
before the latest edit of build.py / enc_sections.json / canon; rebuild it with scripts/package_encyclopedia.py).
Exit 0 when content/ has 0 differences against the fresh render (and, with --pub-only, against bible/pub).
"""
import argparse, ast, html as _h, json, os, re, subprocess, sys, tempfile
from html.parser import HTMLParser
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
B = ROOT / "bible"
C = ROOT / "content"


# ---------------------------------------------------------------- tiny DOM
class Node:
    __slots__ = ("tag", "a", "kids", "parent")

    def __init__(self, tag, a, parent):
        self.tag, self.a, self.kids, self.parent = tag, dict(a), [], parent

    def cls(self):
        return (self.a.get("class") or "").split()

    def text(self):
        return "".join(k if isinstance(k, str) else k.text() for k in self.kids)

    def els(self):
        return [k for k in self.kids if isinstance(k, Node)]

    def find_all(self, pred, deep=True):
        out = []
        for k in self.els():
            if pred(k): out.append(k)
            if deep: out += k.find_all(pred, True)
        return out

    def find(self, pred, deep=True):
        r = self.find_all(pred, deep)
        return r[0] if r else None

    def inner_html(self):
        o = []
        for k in self.kids:
            if isinstance(k, str): o.append(_h.escape(k, quote=False))
            else:
                at = "".join(f' {n}="{_h.escape(v, quote=True)}"' if v is not None else f" {n}" for n, v in k.a.items())
                o.append(f"<{k.tag}{at}>{k.inner_html()}</{k.tag}>")
        return "".join(o)


VOID = {"meta", "link", "img", "br", "hr", "input", "source"}


class P(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True); self.root = Node("#root", {}, None); self.cur = self.root

    def handle_starttag(self, tag, attrs):
        n = Node(tag, attrs, self.cur); self.cur.kids.append(n)
        if tag not in VOID: self.cur = n

    def handle_startendtag(self, tag, attrs):
        self.cur.kids.append(Node(tag, attrs, self.cur))

    def handle_endtag(self, tag):
        n = self.cur
        while n is not None and n.tag != tag: n = n.parent
        if n is not None and n.parent is not None: self.cur = n.parent

    def handle_data(self, d):
        self.cur.kids.append(d)


def dom(path):
    p = P(); p.feed(Path(path).read_text()); return p.root


has = lambda c: (lambda n: c in n.cls())
tag = lambda t: (lambda n: n.tag == t)


# ---------------------------------------------------------------- md2html, taken verbatim from bible/build_enc.py
def load_md2html():
    src = (B / "build_enc.py").read_text()
    fn = next(n for n in ast.parse(src).body if isinstance(n, ast.FunctionDef) and n.name == "md2html")
    ns = {"re": re}; exec(compile(ast.Module([fn], []), "build_enc.py:md2html", "exec"), ns)
    return ns["md2html"]


md2html = load_md2html()


def norm_html(h):
    """Parse and re-serialise, so escaping differences (&#x27; vs ') do not count."""
    p = P(); p.feed(h); return p.root.inner_html()


# ---------------------------------------------------------------- content/ reader
# Files an editor marked `edited: true` (content/EDITING.md) are meant to differ from the pages. The check reads their
# upstream copy instead (today's export, work/_export_cache/upstream/<path>, written by export_content.py; else the edit
# base content/.upstream/<path>), so it still proves that the exporter matches the pages, and lists the edited files.
UPSTREAM = ROOT / "work" / "_export_cache" / "upstream"
EDITED = {}   # rel path -> where it was read from


def _is_edited(p):
    t = p.read_text()
    if p.suffix == ".md":
        return t.startswith("---\n") and re.search(r"^edited:\s*true\s*$", t[4:].split("\n---\n", 1)[0], re.M) is not None
    try: o = json.loads(t)
    except ValueError: return False
    if isinstance(o, dict): return o.get("edited") is True
    return isinstance(o, list) and any(isinstance(x, dict) and x.get("edited") is True for x in o)


def src(path):
    """The file to compare: the content/ file itself, or the upstream copy of an edited one."""
    p = Path(path)
    if not _is_edited(p): return p
    r = p.resolve().relative_to(C.resolve()).as_posix()
    for alt in (UPSTREAM / r, C / ".upstream" / r):
        if alt.exists(): EDITED[r] = str(alt.relative_to(ROOT)) if alt.is_relative_to(ROOT) else str(alt); return alt
    EDITED[r] = None; return p


def front(path):
    """Read the YAML front matter that export_content.py writes (block style, JSON-quoted scalars)."""
    t = Path(src(path)).read_text(); assert t.startswith("---\n")
    head, body = t[4:].split("\n---\n", 1)
    lines = [l for l in head.split("\n") if l.strip()]
    pos = 0

    def ind(l): return len(l) - len(l.lstrip(" "))

    def val(s):
        s = s.strip(); return json.loads(s) if s not in ("", "~") else None

    def block(level):
        nonlocal pos
        if pos < len(lines) and lines[pos].lstrip().startswith("- ") or (pos < len(lines) and lines[pos].strip() == "-"):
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

    return block(0), body.rstrip("\n")


def load_content():
    site = json.load(open(src(C / "site.json"))); gl = json.load(open(src(C / "glossary.json")))
    worlds = {}
    for wid in site["worlds"]:
        wd = C / "worlds" / wid; w = json.load(open(src(wd / "world.json")))
        w["_secs"] = []
        for sid in w["sections"]:
            fm, body = front(wd / "sections" / f"{sid}.md"); fm["lead"] = body; w["_secs"].append(fm)
        w["_lf"] = {}
        for lid in w["longform"]:
            fm, body = front(wd / "longform" / f"{lid}.md"); fm["body"] = body; w["_lf"][lid] = fm
        w["_figs"] = {p.stem: json.load(open(src(p))) for p in (C / "figures" / wid).glob("*.json")}
        worlds[wid] = w
    return site, gl, worlds


# ---------------------------------------------------------------- expected (from content/) and observed (from a page), same shape
def fig_view(f):
    return dict(url=f["bible_url"], title=f["title"], caption=f["caption"],
                labels=[c["label"] for c in f["cells"]] if f.get("labels_from") in ("figure index", "encyclopedia") else [])


def expect_world(site, w):
    F = w["_figs"]; chs = {c["id"]: c for c in site["chapters"]}
    secs = w["_secs"]; out = {}
    out["lead"] = w["lead"]; out["still"] = " · ".join(w["gaps"]) if w["gaps"] else None
    out["infobox"] = [list(x) for x in w["infobox"]] + [["Central question", w["tension"]]]
    ibf = w["infobox_figures"]
    out["infobox_imgs"] = [F[ibf[k]]["bible_url"] for k in ("map", "factboard") if ibf.get(k)]
    seen_ch = []
    for s in secs:
        if s["chapter"] not in seen_ch: seen_ch.append(s["chapter"])
    out["chapters"] = []
    for cid in seen_ch:
        if cid == "overview": continue
        sids = [s for s in secs if s["chapter"] == cid]
        if len(sids) == 1 and sids[0]["title"] == chs[cid]["title"]: continue  # solo chapter: no chapter head
        out["chapters"].append(dict(id=cid, title=chs[cid]["title"], lead=chs[cid].get("lead", "")))
    out["sections"] = []
    for s in secs:
        e = dict(id=s["id"], chapter=s["chapter"], title=s["title"], lead=s["lead"])
        if s["id"] == "history":
            tp = w["turning_point"]; e["divbox"] = [str(tp["year"]) if tp["year"] else "☀", tp["text"]]
        if s["id"] == "dress" and w.get("people_note"): e["dress_code"] = w["people_note"]
        gs = s.get("groups") or []
        e["groups"] = []
        for g in gs:
            show = bool(g["name"]) and (len(gs) > 1 or bool(g["lead"]))
            e["groups"].append(dict(name=g["name"] if show else "", lead=g["lead"] or "", row=bool(g["row"]),
                                    figs=[fig_view(F[fid]) for fid in g.get("figures") or []]))
        e["lf"] = [dict(id="lf-" + lid, title=w["_lf"][lid]["title"], lead=w["_lf"][lid].get("lead") or "",
                        html=norm_html(md2html(w["_lf"][lid]["body"]))) for lid in s.get("longform") or []]
        e["to_make"] = " · ".join(s["to_make"]) if s.get("to_make") and not s.get("textual") else None
        if s["id"] == "grades":
            n = w["canon_notes"]; gsum = w["grades_summary"]
            e["grades"] = dict(notes=[n.get("attested") or "", n.get("invented") or ""],
                               grades=[[g["item"], g["grade"], g["note"]] for g in gsum["items"]],
                               fixes=gsum["fixes"] if gsum["items"] else [],
                               review=[[r["verdict"], r["text"]] for r in w["review"]],
                               missing=[[m["priority"], m["item"], m["why"] or ""] for m in w["missing"]],
                               kit=[[k["item"], k["done"]] for k in w["kit"]])
        out["sections"].append(e)
    added = [F[fid]["id"] for s in secs for g in s.get("groups") or [] for fid in g.get("figures") or []
             if (F[fid].get("labels_from") or "").startswith("caption spec")]
    return out, added


def observe_world(path):
    R = dom(path); out = {}
    lm = R.find(has("lead-main")); out["lead"] = lm.find(tag("p"), False).text()
    st = lm.find(has("still"), False); out["still"] = st.text() if st else None
    ib = R.find(has("infobox"))
    out["infobox"] = [[d.find(tag("dt")).text(), d.find(tag("dd")).text()] for d in ib.find(tag("dl")).els()]
    out["infobox_imgs"] = [a.a["data-full"] for a in ib.find_all(has("ib-img"))]
    out["chapters"] = []
    for h in R.find_all(has("chhead")):
        l = h.find(has("chl"), False)
        out["chapters"].append(dict(id=h.a["id"][3:], title=h.find(tag("h2"), False).text(), lead=l.text() if l else ""))
    out["sections"] = []
    for s in R.find_all(lambda n: n.tag == "section" and "sec" in n.cls()):
        e = dict(id=s.a["id"], chapter=s.a.get("data-ch"), title=s.els()[0].text())
        p = s.find(lambda n: n.tag == "p" and "lead" in n.cls(), False); e["lead"] = p.text() if p else ""
        if e["id"] == "history":
            d = s.find(has("div-box"), False); e["divbox"] = [d.find(has("yr")).text(), d.find(tag("p")).text()]
        dc = s.find(lambda n: n.tag == "details" and "dress" in n.cls(), False)
        if dc: e["dress_code"] = dc.find(tag("p")).text()
        e["groups"] = []
        for g in s.find_all(has("grp"), False):
            h3 = g.find(tag("h3"), False); gl = g.find(has("glead"), False); figs = g.find(has("figs"), False)
            fl = []
            for f in figs.find_all(has("fig"), False):
                cap = f.find(tag("figcaption"), False)
                idx = f.find(has("idx"), False)
                fl.append(dict(url=f.a["data-url"], title=cap.find(tag("b")).text(), caption=cap.find(tag("span")).text(),
                               labels=[li.text() for li in idx.find_all(tag("li"))] if idx else []))
            e["groups"].append(dict(name=h3.text() if h3 else "", lead=gl.text() if gl else "", row="row" in figs.cls(), figs=fl))
        e["lf"] = []
        for d in s.find_all(has("lfd"), False):
            l = d.find(has("lfl"), False)
            e["lf"].append(dict(id=d.a["data-lf"], title=re.sub(r": read the full entry$", "", d.find(tag("summary"), False).text()),
                                lead=l.text() if l else "", html=d.find(has("lfb"), False).inner_html()))
        tm = s.find(has("tomake"), False); e["to_make"] = tm.text() if tm else None
        if e["id"] == "grades":
            cn = s.find(has("canon"), False); nt = cn.find(has("nt"))
            notes = [re.sub(r"^(Attested \(real\)|Invented \(this world\))", "", d.text()) for d in nt.els()]
            grades = [[g.find(tag("b")).text(), g.find(has("g")).text(), g.find(tag("p")).text()] for g in cn.find_all(has("grade"))]
            fx = cn.find(has("fixes")); rv = cn.find(has("rev")); ms = cn.find(has("miss")); kt = cn.find(has("kit"))
            review = [["good" if "good" in li.cls() else li.a.get("class"), li.text()[len(li.find(tag("b")).text()) + 1:]]
                      for li in (rv.find_all(tag("li")) if rv else [])]
            missing = []
            for li in (ms.find_all(tag("li")) if ms else []):
                b = li.find(tag("b")).text(); sm = li.find(tag("small")); why = sm.text() if sm else ""
                t = li.text()[len(b) + 1:]; t = t[:len(t) - len(why)] if why else t
                missing.append([b, t, why])
            kit = [[sp.text()[2:], "y" in sp.cls()] for sp in (kt.els() if kt else [])]
            e["grades"] = dict(notes=notes, grades=grades, fixes=[li.text() for li in fx.find_all(tag("li"))] if fx else [],
                               review=review, missing=missing, kit=kit)
        out["sections"].append(e)
    return out


def observe_site(pub):
    hub = dom(pub / "index.html"); ref = dom(pub / "reference.html")
    o = dict(premise=hub.find(has("premise")).text(),
             how=[li.text() for li in hub.find(has("how")).find_all(tag("li"))])
    gloss = []
    for col in ref.find_all(has("gcol")):
        h = col.find(tag("h3")); a = h.find(tag("a")); wn = h.text()[:len(h.text()) - len(a.text())] if a else h.text()
        for t in col.find_all(has("term")):
            b = t.find(tag("b")).text(); gloss.append([b, wn, t.text()[len(b):]])
    o["glossary"] = gloss
    canon = ref.find(lambda n: n.tag == "section" and n.a.get("id") == "canon")
    o["canon_intro"] = canon.find(has("lead")).text()
    o["canon_kinds"] = [[d.find(tag("b")).text(), d.text()[len(d.find(tag("b")).text()):]] for d in canon.find(has("nt")).els()]
    o["canon_note"] = canon.find(has("fine")).text()
    cred = ref.find(has("cred"))
    o["credits"] = [[d.find(tag("dt")).text(), d.find(tag("dd")).text()] for d in cred.els()]
    return o


def expect_site(site, gl, worlds):
    name = {wid: w["name"] for wid, w in worlds.items()}
    # glossary on the page is grouped by world, in first-appearance order
    order = []
    for g in gl:
        if g["world"] not in order: order.append(g["world"])
    gloss = [[g["term"], name.get(g["world"], "General"), g["definition"]] for wo in order for g in gl if g["world"] == wo]
    return dict(premise=site["intro"], how=site["how_to_read"], glossary=gloss, canon_intro=site["canon_general"]["intro"],
                canon_kinds=[[k["name"], k["text"]] for k in site["canon_general"]["kinds"]], canon_note=site["canon_general"]["note"],
                credits=[[c["name"], c["text"]] for c in site["credits"]])


# ---------------------------------------------------------------- comparison
def compare(exp, obs, path=""):
    d = []
    if isinstance(exp, dict) and isinstance(obs, dict):
        for k in exp:
            if k not in obs: d.append((path + "." + k, "missing on page", exp[k], None)); continue
            d += compare(exp[k], obs[k], path + "." + k)
        for k in obs:
            if k not in exp: d.append((path + "." + k, "only on page", None, obs[k]))
    elif isinstance(exp, list) and isinstance(obs, list):
        key = lambda x: x.get("id") or x.get("url") or x.get("name") if isinstance(x, dict) else None
        if len(exp) != len(obs):
            d.append((path, f"count {len(exp)} in content vs {len(obs)} on page",
                      [key(x) or x for x in exp][:60], [key(x) or x for x in obs][:60]))
        for i, (a, b) in enumerate(zip(exp, obs)):
            k = key(a); d += compare(a, b, f"{path}[{k if k else i}]")
    elif exp != obs:
        d.append((path, "differs", exp, obs))
    return d


def fresh_pages():
    td = tempfile.mkdtemp(prefix="enc_parity_")
    import atexit, shutil; atexit.register(shutil.rmtree, td, True)
    data = os.path.join(td, "enc_data.json")
    subprocess.check_call([sys.executable, "-I", "build_enc.py", "--external-thumbs", os.path.join(td, "thumbs"), "--data-json", data,
                           "thumbs_all.json", "template_enc.html", "enc_sections.json", "-"], cwd=B, stdout=subprocess.DEVNULL)
    sys.dont_write_bytecode = True; sys.path.insert(0, str(B)); import enc_pages  # noqa: E402  (no .pyc in bible/)
    enc_pages.render(json.load(open(data)), Path(td) / "pub")
    return Path(td) / "pub"


def short(v, n=160):
    s = json.dumps(v, ensure_ascii=False) if not isinstance(v, str) else v
    return s if len(s) <= n else s[:n] + f"... ({len(s)} chars)"


def run(site, gl, worlds, pub, label, verbose):
    diffs = {}
    for wid, w in worlds.items():
        exp, _ = expect_world(site, w)
        diffs[wid] = compare(exp, observe_world(pub / f"{wid}.html"), wid)
    diffs["site"] = compare(expect_site(site, gl, worlds), observe_site(pub), "site")
    return diffs


def main():
    ap = argparse.ArgumentParser(); ap.add_argument("--pub-only", action="store_true"); ap.add_argument("--fresh-only", action="store_true", help="skip bible/pub (git-ignored build output; CI)"); ap.add_argument("-v", action="store_true")
    ap.add_argument("--content", default=None, help="content folder to check (default: content/)")
    a = ap.parse_args()
    global C
    if a.content: C = Path(a.content)
    site, gl, worlds = load_content()
    print("Parity: content/ against the encyclopedia pages")
    for wid, w in worlds.items():
        nf = sum(len(g.get("figures") or []) for s in w["_secs"] for g in s.get("groups") or [])
        _, added = expect_world(site, w)
        print(f"  {wid}: {len(w['_secs'])} sections, {nf} figures in sections (+{len(w['_figs']) - nf} infobox only), "
              f"{len(w['_lf'])} long-form texts; intentional: labels-added on {len(added)} grids")
    if EDITED:
        miss = [r for r, v in EDITED.items() if v is None]
        print(f"  edited files (content/EDITING.md): {len(EDITED)}, compared through their upstream copies"
              + (f"; {len(miss)} have no upstream copy yet (run scripts/export_content.py) and are compared as edited" if miss else ""))
        if a.v:
            for r, v in sorted(EDITED.items()): print(f"    edited {r} <- {v or 'edited file (no upstream copy)'}")
    if a.fresh_only:
        fresh_d = run(site, gl, worlds, fresh_pages(), "fresh", a.v)
        pub_d = {s: [] for s in fresh_d}
    else:
        pub_d = run(site, gl, worlds, B / "pub", "bible/pub", a.v)
        fresh_d = None if a.pub_only else run(site, gl, worlds, fresh_pages(), "fresh", a.v)
    fresh_keys = {x[0] for v in (fresh_d or {}).values() for x in v}
    ok = True
    for scope in pub_d:
        pd = pub_d[scope]
        real = [x for x in pd if fresh_d is None or x[0] in fresh_keys]
        stale = [x for x in pd if fresh_d is not None and x[0] not in fresh_keys]
        fd = (fresh_d or {}).get(scope, [])
        print(f"\n[{scope}] vs bible/pub: {len(pd)} difference(s)" + (f" ({len(stale)} pub stale)" if stale else "")
              + ("" if fresh_d is None else f" | vs fresh render of today's sources: {len(fd)}"))
        for p, why, e, o in (fd if fresh_d is not None else real):
            ok = False; print(f"  DIFF {p}: {why}\n     content: {short(e, 10**6 if a.v else 160)}\n     page:    {short(o, 10**6 if a.v else 160)}")
        for p, why, e, o in stale:
            print(f"  pub stale {p}: {why}\n     content/fresh: {short(e, 10**6 if a.v else 120)}\n     bible/pub:     {short(o, 10**6 if a.v else 120)}")
    if fresh_d is None:
        ok = all(not v for v in pub_d.values())
    total_pub = sum(len(v) for v in pub_d.values()); total_fresh = sum(len(v) for v in (fresh_d or {}).values())
    print(f"\nRESULT: {'PASS' if ok else 'FAIL'}: {total_pub} difference(s) vs bible/pub"
          + ("" if fresh_d is None else f", {total_fresh} vs a fresh render of today's sources"))
    sys.exit(0 if ok else 1)


if __name__ == "__main__":
    main()
