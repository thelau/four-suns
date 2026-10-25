#!/usr/bin/env python3
"""install_world.py <world> [images...]  world in mexica|inca|maya|haud. Installs every available re-render from reviews/ruling_<world>.json."""
import json,glob,re,os,subprocess,sys
os.chdir('/Users/laurentthevenet/Documents/four-suns')
w=sys.argv[1]; only=sys.argv[2:]
folder={'mexica':'mexica','inca':'inca','maya':'maya','haud':'haudenosaunee'}[w]
MAP={'atlas_above':('Atlas: From above and afar',3,3),'atlas_transport':('Atlas: Inside the transport',3,3),'atlas_daynight':('Atlas: Day and night',3,3),
'atlas_districts':('Atlas: Districts',3,3),'atlas_seasons':('Atlas: Seasons',3,3),'atlas_people':('Atlas: People of the city',3,3),
'atlas_tourists':('Atlas: Tourists and visitors',3,3),'atlas_defence':('Atlas: Defence and civil protection',3,3),'atlas_leisure':('Atlas: Sport, music and objects',3,3),
'vehicles':('Vehicles',3,3),'cities':('Cities',3,2),'arch35':('2035 by building type',3,3),'context':('2035 in context',3,3),'food':('Food',3,3),
'scale_dusk':('Scale: dusk view',1,1),'scale_rush':('Scale: rush hour',1,1),'scale_infra':('Scale: infrastructure',1,1),'anchor':('City anchor',1,1)}
res={}
for f in glob.glob('work/r12*/results.json'):
    for r in json.load(open(f)):
        if r.get('url'): res[r['key']]=(f,r)
R=[]
for rf in (f'reviews/ruling_{w}.json',f'reviews/ruling2_{w}.json'):
    if os.path.exists(rf): R+=json.load(open(rf))['rerender']
groups={}
for r in R:
    img,pn=r['image'],int(re.sub(r'\D','',str(r['panel'])) or 1)
    if only and img not in only: continue
    for pre in ('r4_','r3_','r2_','rs_','rr_'):
        k=f'{pre}{w}_{img}_{pn}'
        if k in res and os.path.exists(f"renders/full/{re.search(r'/([0-9a-f-]{36})-image',res[k][1]['url']).group(1)}.png"):
            groups.setdefault(img,[]).append((res[k][0],k,pn-1 if MAP[img][1]*MAP[img][2]>1 else 0)); break
PY=sys.executable
for img,fx in groups.items():
    if img not in MAP: print('no map',img); continue
    t,rows,cols=MAP[img]
    cmd=[PY,'work/grid_patch.py',w,folder,img,t,str(rows),str(cols)]+[f'{f}:{k}:{i}' for f,k,i in fx]
    r=subprocess.run(cmd,capture_output=True,text=True); print(img,len(fx),r.stdout.strip().splitlines()[-1:] ,r.stderr.strip()[-200:])
