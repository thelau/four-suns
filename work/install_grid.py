#!/usr/bin/env python3
"""install_grid.py <world_id> <folder> <jobs-dir-or-glob results> <caption.json> -- replace whole grids from variety renders.
Usage: install_grid.py mexica mexica 'work/r136m_*/results.json' work/r134/mexica_variety_caption.json"""
import json,re,os,sys,glob,subprocess
from PIL import Image
os.chdir('/Users/laurentthevenet/Documents/four-suns')
wid,folder,rglob,capf=sys.argv[1:5]
I=lambda u:re.search(r'/([0-9a-f-]{36})-image',u).group(1)
IMG={'people':('atlas_people','Atlas: People of the city'),'tourists':('atlas_tourists','Atlas: Tourists and visitors'),'districts':('atlas_districts','Atlas: Districts'),
'daynight':('atlas_daynight','Atlas: Day and night'),'seasons':('atlas_seasons','Atlas: Seasons'),'context':('context','2035 in context')}
res={}
for f in glob.glob(rglob):
    for r in json.load(open(f)):
        if r.get('url'): res[r['key']]=r
caps=json.load(open(capf))
src=[l for l in open('bible/build.py') if l.startswith('worlds=json.loads(')][0]
W=json.loads(eval(src.rstrip()[len('worlds=json.loads('):-1]))
for k,r in res.items():
    m=re.match(r'.*_vr_(\w+)$',k)
    if not m or m.group(1) not in IMG: continue
    img,title=IMG[m.group(1)]; png=f"renders/full/{I(r['url'])}.png"
    if not os.path.exists(png): print('missing',k); continue
    out=f'renders/current/{folder}/{img}.jpg'; cap=out.replace('.jpg','_captioned.jpg')
    Image.open(png).convert('RGB').save(out,quality=92)
    c=caps.get(k) or {}; labels=c.get('labels') if isinstance(c,dict) else c
    if not labels: print('no labels',k); continue
    json.dump({k:{"src":out,"dst":cap,"rows":3,"cols":3,"labels":labels}},open(f'work/atlas/cap_vr_{k}.json','w'))
    subprocess.check_call([sys.executable,'scripts/caption.py',f'work/atlas/cap_vr_{k}.json'],stdout=subprocess.DEVNULL)
    sub='';sec='life'
    for x in W:
        if x['id']==wid:
            for s in ('life','ward','arch','world'):
                for c_ in x.get(s,[]):
                    if c_[0]==title: sub=c_[1]; sec=s
    r2=subprocess.run([sys.executable,'scripts/bible_set_image.py',wid,sec,title,cap,'--sub',sub],capture_output=True,text=True)
    print(k,title,r2.stdout.strip()[-60:],r2.stderr.strip()[-100:])
