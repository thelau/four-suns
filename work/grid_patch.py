#!/usr/bin/env python3
"""grid_patch.py <world_id> <folder> <image> <card title> <rows> <cols> file.json:key:idx ...
Pastes single-frame re-renders into renders/current/<folder>/<image>.jpg (4K), recaptions with the card's labels, replaces the Bible card."""
import json,re,sys,os,subprocess
os.chdir('/Users/laurentthevenet/Documents/four-suns')
wid,folder,image,title,rows,cols=sys.argv[1:7]; rows=int(rows); cols=int(cols); fixes=sys.argv[7:]
I=lambda u:re.search(r'/([0-9a-f-]{36})-image',u).group(1)
base=f'renders/current/{folder}/{image}.jpg'; dst=f'renders/current/{folder}/{image}_captioned.jpg'
ops=[]
for fx in fixes:
    p,k,i=fx.split(':'); r=[x for x in json.load(open(p)) if x['key']==k][0]
    ops.append({"op":"insert","src":f"renders/full/{I(r['url'])}.png","idx":int(i)})
os.makedirs('work/atlas',exist_ok=True)
asm=[{"out":base,"base":base,"rows":rows,"cols":cols,"ops":ops}]
f=f'work/atlas/asm_{folder}_{image}_gp.json'; json.dump(asm,open(f,'w'))
subprocess.check_call([sys.executable,'scripts/assemble.py',f])
E_=json.load(open('bible/enc_sections.json'))
labels=None
for c in E_['worlds'][wid]['cards']:
    if c['title']==title and c.get('labels') and (not os.environ.get('SECTION') or c.get('src')==os.environ['SECTION']): labels=c['labels']
sub=''
src=[l for l in open('bible/build.py') if l.startswith('worlds=json.loads(')][0]
W=json.loads(eval(src.rstrip()[len('worlds=json.loads('):-1]))
for w in W:
    if w['id']==wid:
        for sec in ('life','arch','ward','world'):
            for c in w.get(sec,[]):
                if c[0]==title and (not os.environ.get('SECTION') or sec==os.environ['SECTION']): sub=c[1]; section=sec
if labels and rows*cols>1:
    json.dump({image:{"src":base,"dst":dst,"rows":rows,"cols":cols,"labels":labels}},open(f'work/atlas/cap_{folder}_{image}_gp.json','w'))
    subprocess.check_call([sys.executable,'scripts/caption.py',f'work/atlas/cap_{folder}_{image}_gp.json'])
else:
    import shutil; shutil.copy(base,dst)
subprocess.check_call([sys.executable,'scripts/bible_set_image.py',wid,section,title,dst,'--sub',sub])
print('grid_patched',wid,image,len(ops))
