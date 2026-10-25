#!/usr/bin/env python3
"""apply_fixes.py <workdir> <world>  (needs results.json + placement.json in workdir; run with the scratchpad venv python)
Pastes each rendered single frame into renders/current/<world>/<target>.jpg (grid cell or whole), re-captions grids with the
right labels (found in the newest work/r*/caption.json whose labels best match the world's canon), writes outputs to
<workdir>/out/<target>.jpg + _captioned.jpg, and a summary. Does NOT touch the Bible or renders/current."""
import json,re,sys,glob,os,subprocess
from pathlib import Path
R=Path(__file__).resolve().parent.parent; os.chdir(R)
wd,world=sys.argv[1:3]; py=sys.executable
I=lambda u:re.search(r'/([0-9a-f-]{36})-image',u).group(1)
res={r['key']:I(r['url']) for r in json.load(open(f'{wd}/results.json')) if r.get('url')}
pl=json.load(open(f'{wd}/placement.json'))
canon=''.join(open(f).read() for f in glob.glob(f'canon/{world}/spec.json')+glob.glob(f'canon/{world}/fixpass.json'))
def labels_for(target,n):
    best=None
    for f in sorted(glob.glob('work/r*/caption*.json'),key=lambda p:int(re.search(r'work/r(\d+)',p).group(1))):
        try:d=json.load(open(f))
        except:continue
        for k,v in d.items():
            if isinstance(v,dict) and (k==target or k.endswith('_'+target) or k.endswith(target)) and len(v.get('labels',[]))==n:
                sc=sum(l in canon for l in v['labels'])
                if best is None or sc>=best[0]: best=(sc,v['labels'],f)
    if best is None:
        try:
            sp=json.load(open(f'canon/{world}/spec.json')); fx=json.load(open(f'canon/{world}/fixpass.json'))
            cands=[]
            for blk in ('labels_canon','labels'):
                v=sp.get(blk,{}).get(target)
                if isinstance(v,list) and len(v)==n: cands.append(v)
            for j in fx.get('jobs',[]):
                if j.get('key') in (target,target.replace('arch_t','arch_tl')) and len(j.get('labels',[]))==n: cands.append(j['labels'])
            if cands: best=(0,cands[-1],'spec/fixpass')
        except Exception as e: pass
    return best
by={}
for k,p in pl.items():
    if k in res: by.setdefault(p['target'],[]).append((k,p))
os.makedirs(f'{wd}/out',exist_ok=True); asm=[];cap={};summ={}
for t,items in by.items():
    base=f'renders/current/{world}/{t}.jpg'
    rows,cols=items[0][1]['rows'],items[0][1]['cols']
    if items[0][1]['index']=='whole':
        k,p=items[0]; im=f'renders/full/{res[k]}.png'
        from PIL import Image
        Image.open(im).convert('RGB').save(f'{wd}/out/{t}.jpg',quality=92); summ[t]=('whole',k); continue
    asm.append({"out":f"{wd}/out/{t}.jpg","base":base,"rows":rows,"cols":cols,"ops":[{"op":"insert","src":f"renders/full/{res[k]}.png","idx":p['index']} for k,p in items]})
    b=labels_for(t,rows*cols)
    if b: cap[t]={"src":f"{wd}/out/{t}.jpg","dst":f"{wd}/out/{t}_captioned.jpg","rows":rows,"cols":cols,"labels":b[1]}
    summ[t]=('grid',[k for k,_ in items],b[2] if b else 'NO LABELS')
if asm:
    json.dump(asm,open(f'{wd}/out/asm.json','w')); subprocess.check_call([py,'scripts/assemble.py',f'{wd}/out/asm.json'])
if cap:
    json.dump(cap,open(f'{wd}/out/cap.json','w')); subprocess.check_call([py,'scripts/caption.py',f'{wd}/out/cap.json'])
json.dump(summ,open(f'{wd}/out/summary.json','w'),indent=1); print(json.dumps(summ,indent=1))
