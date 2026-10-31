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
        ops=[]
        for pn in range(1,10):
            fks={'fj_%s_var_%s_%d'%(folder,k,pn),'fj_%s_var_%s_%d'%(wid,k,pn)}
            for f2 in sorted(glob.glob('work/r14[1-9]_*/results.json')):
                if os.path.dirname(f2)=='work/r144_haud_4': continue
                for r2 in json.load(open(f2)):
                    if r2.get('key') in fks and r2.get('url'):
                        fp="renders/full/%s.png"%I(r2['url'])
                        if os.path.exists(fp): ops.append({"op":"insert","src":fp,"idx":pn-1})
        if ops:
            json.dump([{"out":out,"base":out,"rows":3,"cols":3,"ops":ops}],open(f'work/atlas/asm_varx_{k}.json','w'))
            subprocess.check_call([sys.executable,'scripts/assemble.py',f'work/atlas/asm_varx_{k}.json'],stdout=subprocess.DEVNULL)
        labels=[(l if len(l)<=44 else l[:44].rsplit(' ',1)[0].rstrip(',;:-')) for l in j['labels']]
        VL=json.load(open('work/var_labels.json')) if os.path.exists('work/var_labels.json') else {}
        labels=VL.get(out,labels)
        json.dump({k:{"src":out,"dst":cap,"rows":3,"cols":3,"labels":labels}},open(f'work/atlas/cap_varx_{k}.json','w'))
        subprocess.check_call([sys.executable,'scripts/caption.py',f'work/atlas/cap_varx_{k}.json'],stdout=subprocess.DEVNULL)
        t=j.get('title') or k
        t=t.split(':',1)[1].strip() if ':' in t else t
        title='Variation: '+t[:60]
        VT=json.load(open('work/var_titles.json')) if os.path.exists('work/var_titles.json') else {}
        title=VT.get(title,title)
        r=subprocess.run([sys.executable,'scripts/bible_set_image.py',wid,'ward',title,cap,'--sub','Studio variation sheet, nine personas']+([] if '--replace' in sys.argv else ['--add']),capture_output=True,text=True)
        print(k,r.stdout.strip()[-70:],r.stderr.strip()[-80:])
