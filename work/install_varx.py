#!/usr/bin/env python3
import json,re,os,subprocess,sys,glob
from PIL import Image
os.chdir('/Users/laurentthevenet/Documents/four-suns')
I=lambda u:re.search(r'/([0-9a-f-]{36})-image',u).group(1)
FOLD={'mex':('mexica','mexica'),'inca':('inca','inca'),'may':('maya','maya'),'hau':('haud','haudenosaunee')}
res={}
for f in glob.glob('work/r136*/results.json'):
    for r in json.load(open(f)):
        if r.get('url'): res[r['key']]=r
for jf in glob.glob('work/r136*/jobs.json'):
    for j in json.load(open(jf)):
        k=j['key']
        if '_varx_' not in k or k not in res: continue
        wid,folder=FOLD[k.split('_')[0]]
        png=f"renders/full/{I(res[k]['url'])}.png"
        if not os.path.exists(png): print('missing',k); continue
        out=f'renders/current/{folder}/var_{k}.jpg'; cap=out.replace('.jpg','_captioned.jpg')
        Image.open(png).convert('RGB').save(out,quality=92)
        labels=[(l[:62]+'…' if len(l)>63 else l) for l in j['labels']]
        json.dump({k:{"src":out,"dst":cap,"rows":3,"cols":3,"labels":labels}},open(f'work/atlas/cap_varx_{k}.json','w'))
        subprocess.check_call([sys.executable,'scripts/caption.py',f'work/atlas/cap_varx_{k}.json'],stdout=subprocess.DEVNULL)
        t=j.get('title') or k
        t=t.split(':',1)[1].strip() if ':' in t else t
        title='Variation: '+t[:60]
        r=subprocess.run([sys.executable,'scripts/bible_set_image.py',wid,'ward',title,cap,'--sub','Studio variation sheet, nine personas']+([] if '--replace' in sys.argv else ['--add']),capture_output=True,text=True)
        print(k,r.stdout.strip()[-70:],r.stderr.strip()[-80:])
