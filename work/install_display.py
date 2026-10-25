#!/usr/bin/env python3
import json,re,os,subprocess,sys
from PIL import Image
os.chdir('/Users/laurentthevenet/Documents/four-suns')
cfg=[('mexica','mexica','work/r122/mexica_display_jobs.json'),('inca','inca','work/r122/inca_display_jobs.json'),('maya','maya','work/r122/maya_display_jobs.json'),('haud','haudenosaunee','work/r122/haud_display_jobs.json')]
I=lambda u:re.search(r'/([0-9a-f-]{36})-image',u).group(1)
res={}
for f in ('work/r122_0/results.json','work/r122_1/results.json'):
    if os.path.exists(f):
        for r in json.load(open(f)):
            if r.get('url'): res[r['key']]=r
import glob
fix={}
for f in glob.glob('work/r13*/results.json'):
    for r in json.load(open(f)):
        if r.get('url') and r['key'].startswith('d_'): fix[r['key']]=r
TITLES=['Display: Markets and commerce','Display: Civic, state and religious display']
for wid,folder,jf in cfg:
    for n,j in enumerate(json.load(open(jf))):
        k=j['key']
        if k not in res: print('no result',k); continue
        png=f"renders/full/{I(res[k]['url'])}.png"
        if not os.path.exists(png): print('missing png',k); continue
        out=f'renders/current/{folder}/display_{n+1}.jpg'; cap=out.replace('.jpg','_captioned.jpg')
        Image.open(png).convert('RGB').save(out,quality=92)
        ops=[]
        for pn in range(1,10):
            fk=f'd_{k}_{pn}'
            if fk in fix:
                fp=f"renders/full/{I(fix[fk]['url'])}.png"
                if os.path.exists(fp): ops.append({"op":"insert","src":fp,"idx":pn-1})
        if ops:
            json.dump([{"out":out,"base":out,"rows":3,"cols":3,"ops":ops}],open(f'work/atlas/asm_disp_{k}.json','w'))
            subprocess.check_call([sys.executable,'scripts/assemble.py',f'work/atlas/asm_disp_{k}.json'],stdout=subprocess.DEVNULL)
        json.dump({k:{"src":out,"dst":cap,"rows":3,"cols":3,"labels":[(l[:62]+'…' if len(l)>63 else l) for l in j['labels']]}},open(f'work/atlas/cap_disp_{k}.json','w'))
        subprocess.check_call([sys.executable,'scripts/caption.py',f'work/atlas/cap_disp_{k}.json'],stdout=subprocess.DEVNULL)
        r=subprocess.run([sys.executable,'scripts/bible_set_image.py',wid,'life',TITLES[n],cap,'--sub','Text-free public messaging: how this world advertises, informs and worships in public']+([] if '--replace' in sys.argv else ['--add']),capture_output=True,text=True)
        print(k,r.stdout.strip()[-70:],r.stderr.strip()[-100:])
