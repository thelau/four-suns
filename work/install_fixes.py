#!/usr/bin/env python3
"""install_fixes.py <workdir> <world>: after apply_fixes.py, copy outputs to renders/current/<world>/ and update Bible cards."""
import json,sys,subprocess,shutil,os
from pathlib import Path
R=Path(__file__).resolve().parent.parent; os.chdir(R)
wd,world=sys.argv[1:3]; pl=json.load(open(f'{wd}/placement.json')); S=json.load(open(f'{wd}/out/summary.json'))
wid={'mexica':'mexica','inca':'inca','maya':'maya','haudenosaunee':'haud','haud':'haud'}[world]
folder={'haud':'haudenosaunee'}.get(world,world)
done=set()
for t,v in S.items():
    card=[p['bible_card'] for p in pl.values() if p['target']==t][0]
    cap=f'{wd}/out/{t}_captioned.jpg'; img=f'{wd}/out/{t}.jpg'
    use=cap if os.path.exists(cap) else img
    shutil.copy(img,f'renders/current/{folder}/{t}.jpg')
    if os.path.exists(cap): shutil.copy(cap,f'renders/current/{folder}/{t}_captioned.jpg')
    subprocess.check_call([sys.executable,'scripts/bible_set_image.py',card['world'],card['section'],card['title'],use])
print('installed',list(S))
