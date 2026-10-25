#!/usr/bin/env python3
import json,re,os,subprocess,sys,glob
from PIL import Image
os.chdir('/Users/laurentthevenet/Documents/four-suns')
I=lambda u:re.search(r'/([0-9a-f-]{36})-image',u).group(1)
CFG=[('mexica','mexica'),('inca','inca'),('maya','maya'),('haud','haudenosaunee')]
res={}
for f in glob.glob('work/r139_*/results.json'):
    for r in json.load(open(f)):
        if r.get('url'): res[r['key']]=r
T=['Geopolitics: Leaders and offices','Geopolitics: State visits and embassies']
for wid,folder in CFG:
    jobs=json.load(open(f'work/r138/{ {"mexica":"mexica","inca":"inca","maya":"maya","haud":"haud"}[wid] }_geo_jobs.json'))
    for n,j in enumerate(jobs):
        k=j['key']
        if k not in res: print('no result',k); continue
        png=f"renders/full/{I(res[k]['url'])}.png"
        if not os.path.exists(png): print('missing',k); continue
        out=f'renders/current/{folder}/geo_{n+1}.jpg'; cap=out.replace('.jpg','_captioned.jpg')
        Image.open(png).convert('RGB').save(out,quality=92)
        labels=[(l[:62]+'…' if len(l)>63 else l) for l in j['labels']]
        json.dump({k:{"src":out,"dst":cap,"rows":3,"cols":3,"labels":labels}},open(f'work/atlas/cap_geo_{k}.json','w'))
        subprocess.check_call([sys.executable,'scripts/caption.py',f'work/atlas/cap_geo_{k}.json'],stdout=subprocess.DEVNULL)
        r=subprocess.run([sys.executable,'scripts/bible_set_image.py',wid,'life',T[n],cap,'--sub','Leaders, state visits, embassies and posture of the world in 2035']+([] if '--replace' in sys.argv else ['--add']),capture_output=True,text=True)
        print(k,r.stdout.strip()[-70:],r.stderr.strip()[-80:])
