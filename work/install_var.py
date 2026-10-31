#!/usr/bin/env python3
import json,re,os,subprocess,sys
from PIL import Image
os.chdir('/Users/laurentthevenet/Documents/four-suns')
cfg=[('mexica','mexica','work/r120m2'),('inca','inca','work/r120i'),('maya','maya','work/r120m'),('haud','haudenosaunee','work/r120h')]
NAMES={'inca_var_youth':'youth and street','inca_var_work':'workers and occupations','inca_var_suyu':'the four Suyu and provinces','inca_var_status':'status, offices and clergy','inca_var_weather':'weather and altitude','inca_var_visitors':'visitors from trading partners'}
only=[a for a in sys.argv[1:] if a!='--replace']; REPL='--replace' in sys.argv
import glob
fix={}
for f in glob.glob('work/r127_*/results.json')+glob.glob('work/r135/results.json'):
    for r in json.load(open(f)):
        if r.get('url'): fix[r['key']]=r
import re as _re
EXCL={'work/r144_haud_4'}; EXKEY={'fj_inca_var_inca_var_visitors_4'} if not glob.glob('work/r145_inca_*/results.json') else set()
for f in sorted(glob.glob('work/r14[1-9]_*/results.json')):
    if os.path.dirname(f) in EXCL: continue
    for r in json.load(open(f)):
        if r.get('key') in EXKEY: continue
        m=_re.match(r'fj_[a-z]+_var_(.+)_(\d)$',r.get('key','')) if r.get('url') else None
        if m: fix['w_%s_%s'%(m.group(1),m.group(2))]=r
I=lambda u:re.search(r'/([0-9a-f-]{36})-image',u).group(1)
for wid,folder,d in cfg:
    if only and wid not in only: continue
    jobs=json.load(open(d+'/jobs.json')); res={r['key']:r for r in json.load(open(d+'/results.json'))}
    for n,j in enumerate(jobs,1):
        k=j['key']; png=f"renders/full/{I(res[k]['url'])}.png"
        if not os.path.exists(png): print('missing',k); continue
        out=f'renders/current/{folder}/var_{k}.jpg'; cap=out.replace('.jpg','_captioned.jpg')
        Image.open(png).convert('RGB').save(out,quality=92)
        ops=[]
        for pn in range(1,10):
            fk=f'w_{k}_{pn}' if f'w_{k}_{pn}' in fix else f'v_{k}_{pn}'
            if fk in fix:
                fp=f"renders/full/{I(fix[fk]['url'])}.png"
                if os.path.exists(fp): ops.append({"op":"insert","src":fp,"idx":pn-1})
        if ops:
            json.dump([{"out":out,"base":out,"rows":3,"cols":3,"ops":ops}],open(f'work/atlas/asm_var_{k}.json','w'))
            subprocess.check_call([sys.executable,'scripts/assemble.py',f'work/atlas/asm_var_{k}.json'],stdout=subprocess.DEVNULL)
        labels=[(l if len(l)<=44 else l[:44].rsplit(' ',1)[0].rstrip(',;:-')) for l in j['labels']]
        VL=json.load(open('work/var_labels.json')) if os.path.exists('work/var_labels.json') else {}
        labels=VL.get(out,labels)
        json.dump({k:{"src":out,"dst":cap,"rows":3,"cols":3,"labels":labels}},open(f'work/atlas/cap_var_{k}.json','w'))
        subprocess.check_call([sys.executable,'scripts/caption.py',f'work/atlas/cap_var_{k}.json'],stdout=subprocess.DEVNULL)
        t=j.get('title') or f'Variation sheet {n}'
        t=t.split(':',1)[1].strip() if t.startswith('Wardrobe variation:') else t
        t=NAMES.get(k,t)
        title='Variation: '+t[:60]
        VT=json.load(open('work/var_titles.json')) if os.path.exists('work/var_titles.json') else {}
        title=VT.get(title,title)
        r=subprocess.run([sys.executable,'scripts/bible_set_image.py',wid,'ward',title,cap,'--sub','Studio variation sheet, nine personas']+([] if REPL else ['--add']),capture_output=True,text=True)
        print(k,r.stdout.strip()[-80:],r.stderr.strip()[-120:])
