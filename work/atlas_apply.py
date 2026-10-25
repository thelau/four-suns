#!/usr/bin/env python3
"""atlas_apply.py <world_folder> <bible_id> <chapter_slug> <title> <sub> <base_results.json> <grid_key> <caption.json> [fixresults.json:key:idx ...]
Builds renders/current/<folder>/atlas_<slug>.jpg (+_captioned) from the grid's 4K png with single-frame fixes pasted, adds a Bible card (section life)."""
import json,re,sys,os,subprocess,shutil
os.chdir('/Users/laurentthevenet/Documents/four-suns')
folder,bid,slug,title,sub,base_res,gk,capf=sys.argv[1:9]; fixes=sys.argv[9:]
I=lambda u:re.search(r'/([0-9a-f-]{36})-image',u).group(1)
g=[r for r in json.load(open(base_res)) if r['key']==gk][0]
ops=[]
for f in fixes:
    path,key,idx=f.split(':'); r=[x for x in json.load(open(path)) if x['key']==key][0]
    ops.append({"op":"insert","src":f"renders/full/{I(r['url'])}.png","idx":int(idx)})
out=f'renders/current/{folder}/atlas_{slug}.jpg'; dst=out.replace('.jpg','_captioned.jpg')
os.makedirs('work/atlas',exist_ok=True)
asm=[{"out":out,"base":f"renders/full/{I(g['url'])}.png","rows":3,"cols":3,"ops":ops}]
json.dump(asm,open(f'work/atlas/asm_{folder}_{slug}.json','w'))
subprocess.check_call([sys.executable,'scripts/assemble.py',f'work/atlas/asm_{folder}_{slug}.json'])
labels=json.load(open(capf))[gk]['labels']
json.dump({gk:{"src":out,"dst":dst,"rows":3,"cols":3,"labels":labels}},open(f'work/atlas/cap_{folder}_{slug}.json','w'))
subprocess.check_call([sys.executable,'scripts/caption.py',f'work/atlas/cap_{folder}_{slug}.json'])
subprocess.check_call([sys.executable,'scripts/bible_set_image.py',bid,'life',title,dst,'--sub',sub,'--add'] if not os.environ.get('REPLACE') else [sys.executable,'scripts/bible_set_image.py',bid,'life',title,dst,'--sub',sub])
print('ok',gk)
