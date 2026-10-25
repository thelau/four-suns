#!/usr/bin/env python3
"""atlas_patch.py <folder> <bible_id> <slug> "<card title>" "<sub>" file.json:key:idx ...
Replaces/adds inserted panels in work/atlas/asm_<folder>_<slug>.json, reassembles, recaptions and replaces the Bible card."""
import json,re,sys,os,subprocess
os.chdir('/Users/laurentthevenet/Documents/four-suns')
folder,bid,slug,title,sub=sys.argv[1:6]; fixes=sys.argv[6:]
I=lambda u:re.search(r'/([0-9a-f-]{36})-image',u).group(1)
f=f'work/atlas/asm_{folder}_{slug}.json'; d=json.load(open(f)); ops=d[0]['ops']
for fx in fixes:
    path,key,idx=fx.split(':'); r=[x for x in json.load(open(path)) if x['key']==key][0]; idx=int(idx)
    ops[:]=[o for o in ops if o['idx']!=idx]+[{"op":"insert","src":f"renders/full/{I(r['url'])}.png","idx":idx}]
json.dump(d,open(f,'w'))
PY=sys.executable
subprocess.check_call([PY,'scripts/assemble.py',f])
c=f'work/atlas/cap_{folder}_{slug}.json'
subprocess.check_call([PY,'scripts/caption.py',c])
dst=list(json.load(open(c)).values())[0]['dst']
env=dict(os.environ,REPLACE='1')
subprocess.check_call([PY,'scripts/bible_set_image.py',bid,'life',title,dst,'--sub',sub])
print('patched',folder,slug,len(ops),'inserts')
