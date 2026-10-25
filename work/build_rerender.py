#!/usr/bin/env python3
"""build_rerender.py <ruling.json> <world> <template_jobs.json> <template_key> <outdir>
Turns a world-expert ruling 'rerender' list into single-frame Krea jobs (keys rr_<world>_<image>_<panel>)."""
import json,re,sys,os,copy
ruling,world,tj,tk,out=sys.argv[1:6]; PRE=sys.argv[6] if len(sys.argv)>6 else 'rr_'
T=[j for j in json.load(open(tj)) if j['key']==tk][0]
p=T['input']['prompt']
head=p[:p.index('WORLD:')]
head=re.sub(r'2035, [^.]*\.','2035.',head,count=1)
TAIL={'mexica':"no brass scales, tablets, backpacks, suitcases, horses, cattle, brimmed hats, Greek key or square key-fret, pyramid-shaped towers, glass slabs, spires",
'inca':"banners, pennants, flags, pitched or gabled or hipped roofs, spires, glass slabs, brick, laundry lines on towers, brimmed hats, horses, tablets, Greek key",
'maya':"pyramid-shaped towers, glass slabs, lush green, turquoise pools, saturated orange cast, raw dugout canoes, brimmed hats, rebozo, horses, tablets",
'haud':"banners and flags on poles, lattice masts, more than one lookout tower, glazed blue roofs, pitched or flat roofs, cars, tablets, brimmed hats, tree or animal prints on clothes"}[world]
J=[]
for r in json.load(open(ruling))['rerender']:
    r['panel']=int(re.sub(r'\D','',str(r['panel'])) or 1)
    j=copy.deepcopy(T); j['key']=f"{PRE}{world}_{r['image']}_{r['panel']}"
    for k in ('labels','section','title','replaces_url','rows','cols'): j.pop(k,None)
    j['input']['prompt']=head+'SCENE: '+r['scene'].strip()+' ONE single continuous photograph of one scene, never a collage. NO TEXT RULE: no letters, numbers, glyphs, logos or flags. NEVER: text, '+TAIL+'.'
    assert len(j['input']['prompt'])<3200,(j['key'],len(j['input']['prompt']))
    j['meta']={'image':r['image'],'panel':r['panel']}
    J.append(j)
os.makedirs(out,exist_ok=True); json.dump(J,open(out+'/jobs.json','w'),indent=1); print(len(J),[j['key'] for j in J])
