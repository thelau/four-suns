#!/usr/bin/env python3
"""cities_tool.py jobs <world> | assemble <world>
jobs: reviews/cities_scenes_<world>.json -> work/r132_<world>/jobs.json
assemble: renders results r132_<world> into a clean 3-row x 2-col grid (cells cover-cropped), captions, replaces the Bible 'Cities' card."""
import json,re,os,sys,copy,subprocess
from PIL import Image
os.chdir('/Users/laurentthevenet/Documents/four-suns')
mode,w=sys.argv[1:3]
folder={'mexica':'mexica','inca':'inca','maya':'maya','haud':'haudenosaunee'}[w]
TPL={'mexica':('work/r116a/jobs.json','fx2_mex_lea_rural_8'),'inca':('work/r113a/jobs.json','fx_inc_lea_defence_1'),'maya':('work/r113b/jobs.json','fx_may_lea_health_3'),'haud':('work/r114/jobs.json','fx_hau_lea_defence_1')}[w]
TAIL={'mexica':"no brass scales, tablets, backpacks, horses, cattle, brimmed hats, Greek key, pyramid-shaped towers, glass or pink slab towers, spires",
'inca':"banners, pennants, flags, pitched or gabled or hipped roofs, spires, glass slabs, brimmed hats, horses, tablets, Greek key",
'maya':"pyramid-shaped towers, glass slabs, lush green, hills in the lowlands, cobalt, brimmed hats, rebozo, tablets",
'haud':"banners and flags on poles, lattice masts, more than one lookout tower, brick, gabled or pitched roofs, cars, tablets, brimmed hats, tree or animal prints on clothes"}[w]
if mode=='jobs':
    T=[j for j in json.load(open(TPL[0])) if j['key']==TPL[1]][0]; p=T['input']['prompt']
    head=re.sub(r'2035, [^.]*\.','2035.',p[:p.index('WORLD:')],count=1)
    J=[]
    for s in json.load(open(f'reviews/cities_scenes_{w}.json')):
        j=copy.deepcopy(T); j['key']=s['key']
        for k in ('labels','section','title','replaces_url','rows','cols'): j.pop(k,None)
        j['input']['prompt']=head+'SCENE: '+s['scene'].strip()+' Compose with the key content in the central horizontal band. ONE single continuous photograph. NO TEXT RULE: no letters, numbers, glyphs, logos or flags. NEVER: text, '+TAIL+'.'
        assert len(j['input']['prompt'])<3200; J.append(j)
    os.makedirs(f'work/r132_{w}',exist_ok=True); json.dump(J,open(f'work/r132_{w}/jobs.json','w'),indent=1); print(len(J))
else:
    I=lambda u:re.search(r'/([0-9a-f-]{36})-image',u).group(1)
    res={r['key']:r for r in json.load(open(f'work/r132_{w}/results.json')) if r.get('url')}
    sc=json.load(open(f'reviews/cities_scenes_{w}.json'))
    W,H,G=3840,2160,12; cw=(W-G)//2; ch=(H-2*G)//3
    C=Image.new('RGB',(W,H),'white')
    def cover(S,tw,th):
        sw,sh=S.size
        nh=round(sw*th/tw); y0=(sh-nh)//2; return S.crop((0,y0,sw,y0+nh)).resize((tw,th),Image.LANCZOS)
    for i,s in enumerate(sc):
        S=Image.open(f"renders/full/{I(res[s['key']]['url'])}.png").convert('RGB')
        r,c=divmod(i,2); C.paste(cover(S,cw,ch),(c*(cw+G),r*(ch+G)))
    out=f'renders/current/{folder}/cities.jpg'; cap=out.replace('.jpg','_captioned.jpg'); C.save(out,quality=92)
    json.dump({'cities':{"src":out,"dst":cap,"rows":3,"cols":2,"labels":[s['label'] for s in sc]}},open(f'work/atlas/cap_cities_{w}.json','w'))
    subprocess.check_call([sys.executable,'scripts/caption.py',f'work/atlas/cap_cities_{w}.json'],stdout=subprocess.DEVNULL)
    src=[l for l in open('bible/build.py') if l.startswith('worlds=json.loads(')][0]
    Wd=json.loads(eval(src.rstrip()[len('worlds=json.loads('):-1])); sub=''
    for x in Wd:
        if x['id']==w:
            for c_ in x['life']:
                if c_[0]=='Cities': sub=c_[1]
    subprocess.check_call([sys.executable,'scripts/bible_set_image.py',w,'life','Cities',cap,'--sub',sub])
    print('cities rebuilt',w)
