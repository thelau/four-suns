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
    """Strict: only the world's own canon label lists (never another world's caption files)."""
    sp=json.load(open(f'canon/{world}/spec.json')); fx=json.load(open(f'canon/{world}/fixpass.json'))
    alias={'arch_t1':['arch_t1','arch_tl1','hau_arch_tl1'],'arch_t2':['arch_t2','arch_tl2','hau_arch_tl2'],'ward_t1':['ward_t1','ward_tl1'],'ward_t2':['ward_t2','ward_tl2'],
           'cities':['cities','hau_cities'],'context':['street'],'everyday':['everyday_fix','ward_every','everyday'],'occasions':['occasions','ward_occ']}
    keys=alias.get(target,[target])
    c=[]
    for k in keys:
        for blk in ('labels_canon','labels'):
            v=sp.get(blk,{}).get(k)
            if isinstance(v,list) and len(v)==n: c.append((blk+':'+k,v))
        for jb in fx.get('jobs',[]):
            if jb.get('key')==k and len(jb.get('labels',[]))==n: c.append(('fixpass:'+k,jb['labels']))
    # explicit grid caption files of this world for AI/religion/governance/etc
    for f in sorted(glob.glob('work/r*/caption*.json'),key=lambda p:int(re.search(r'work/r(\d+)',p).group(1))):
        try:d=json.load(open(f))
        except:continue
        for kk,v in d.items():
            if isinstance(v,dict) and len(v.get('labels',[]))==n and kk.startswith({'mexica':'mex_','inca':'inc_','maya':'may_','haudenosaunee':'hau_'}[world]) and kk.endswith('_'+{'ai':'ai_grid','governance':'gov_grid','religion':'rel_grid','economy':'eco_grid','interiors':'int_grid'}.get(target,'@@')):
                c.append((f,v['labels']))
    if not c: return None
    return (0,c[-1][1],c[-1][0])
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
