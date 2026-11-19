#!/usr/bin/env python3
"""fixjobs_tool.py build <w> | install <w>   (reviews/fixjobs_<w>.json -> work/r141_<w>/jobs.json -> grid_patch)"""
import os
import json,re,os,sys,copy,subprocess,glob
os.chdir('/Users/laurentthevenet/Documents/four-suns')
mode,w=sys.argv[1:3]
folder={'mexica':'mexica','inca':'inca','maya':'maya','haud':'haudenosaunee'}[w]
TPL={'mexica':('work/r116a/jobs.json','fx2_mex_lea_rural_8'),'inca':('work/r113a/jobs.json','fx_inc_lea_defence_1'),'maya':('work/r113b/jobs.json','fx_may_lea_health_3'),'haud':('work/r114/jobs.json','fx_hau_lea_defence_1')}[w]
TAIL={'mexica':"no brass scales, tablets, slab phones, laptops, logos, horses, cattle, brimmed hats, Greek key, brick, towers on stepped or tiered bases, wedding-cake or chimney-thin towers, spired or domed tops, glass or pink slab towers, lattice pylons",
'inca':"banners, flags, crosses, pitched, gabled or hipped roofs, tile roofs, church towers, spires, tapering or wedding-cake towers, castle keeps, glass or concrete slab blocks, brick houses, lattice pylons, brimmed, bowler or peaked hats, pollera skirts, horses, tablets, slab phones, Greek key",
'maya':"tapering or ledged towers, glass slabs, lone towers, orange sky, lush green, Roman arches, cobalt paint, baseball caps, hoodies, rebozo or guayabera on Maya, Maya bands on foreigners, crosses, candles, slab phones or tablets, horses in streets, brand marks, baroque ornament",
'haud':"flags or banners, X-braced or open-frame structures, buildings over five storeys, brick walls, pitched, gabled or domed roofs, painted roofs or walls, wide bead friezes, wall fireplaces, antique trams or carriages, sunset glow, animal plaques on vehicles, yellow platform lines, cars, trucks, tablets, slab phones, brimmed hats, ball caps, tree or animal prints, matching bead borders on everyone, Haudenosaunee beadwork on guests"}[w]
GRID={'cities':(3,2),'anchor':(1,1),'scale_dusk':(1,1),'scale_rush':(1,1),'scale_infra':(1,1)}
def titles(stem):
    econ={'mexica':'Economy and money','inca':'Economy without money','maya':'Economy, money and work','haud':'Economy and money'}[w]
    rel='Religion and ritual' if w=='inca' else 'Religion and ritual calendar'
    arch35='2035 by place type' if w=='inca' else '2035 by building type'
    T={'anchor':('world','City anchor'),'arch_t1':('arch','Timeline, part 1'),'arch_t2':('arch','Timeline, part 2'),'arch35':('arch',arch35),'ward_t1':('ward','Timeline, part 1'),'ward_t2':('ward','Timeline, part 2'),
    'context':('ward','2035 in context'),'everyday':('ward','2035, everyday'),'occasions':('ward','2035, occasions'),'cities':('life','Cities'),'vehicles':('life','Vehicles'),'food':('life','Food'),'scale_dusk':('life','Scale: dusk view'),'scale_rush':('life','Scale: rush hour'),'scale_infra':('life','Scale: infrastructure'),
    'ai':('life','AI, devices and media'),'religion':('life',rel),'governance':('life','Governance and law'),'economy':('life',econ),'interiors':('life','Interiors'),
    'display_1':('life','Display: Markets and commerce'),'display_2':('life','Display: Civic, state and religious display'),'digital_1':('life','Digital: Screens in public'),'digital_2':('life','Digital: Devices in hands and homes'),
    'geo_1':('life','Geopolitics: Leaders and offices'),'geo_2':('life','Geopolitics: State visits and embassies'),
    'atlas_above':('life','Atlas: From above and afar'),'atlas_transport':('life','Atlas: Inside the transport'),'atlas_daynight':('life','Atlas: Day and night'),'atlas_districts':('life','Atlas: Districts'),
    'atlas_seasons':('life','Atlas: Seasons'),'atlas_people':('life','Atlas: People of the city'),'atlas_tourists':('life','Atlas: Tourists and visitors'),'atlas_defence':('life','Atlas: Defence and civil protection'),
    'atlas_leisure':('life','Atlas: Sport, music and objects'),'atlas_health':('life','Atlas: Health and education'),'atlas_rural':('life','Atlas: Rural life and farming')}
    return T.get(stem)
fj=json.load(open(f'reviews/fixjobs_{os.environ.get("WAVE","")+"_" if os.environ.get("WAVE") else ""}{w}.json')); fj=fj if isinstance(fj,list) else fj.get('jobs') or fj.get('fixjobs')
fj=[x for x in fj if isinstance(x,dict) and x.get('scene')]
for x in fj: x['image']=re.sub(r'\.jpg$','',str(x['image'])); x['panel']=int(re.sub(r'\D','',str(x['panel'])) or 1)
# KEYS="atlas_above_p5,var_mex_var_youth_p1" builds only those jobs; OUT=work/r152_mexica writes one batch there (16 Nov 2026)
KEYS=[k for k in os.environ.get('KEYS','').split(',') if k]
if KEYS: fj=[x for x in fj if f"{x['image']}_p{x['panel']}" in KEYS]
if mode=='build':
    T=[j for j in json.load(open(TPL[0])) if j['key']==TPL[1]][0]; p=T['input']['prompt']
    head=re.sub(r'2035, [^.]*\.','2035.',p[:p.index('WORLD:')] if 'WORLD:' in p else p[:p.index('PEOPLE')],count=1)
    head=head.replace('plaques show a plain turtle never antlers','vehicle plaques show the white pine only, never a turtle, never antlers')
    if 'CLOTHING RULE:' in head: head=head[:head.index('CLOTHING RULE:')]
    # 19 Nov 2026 (docs/08 r155, work/r160-r161): photographer-style head, never "hyper-realistic" or a camera brand;
    # "The Mexica Federation 2035." becomes "The Mexica Federation, 2035." (historic jobs still drop that sentence below)
    head=re.sub(r'^Hyper-realistic documentary photograph, one single 16:9 frame, no caption\.\s*[^.]*Alexa 35 look\.\s*','One single 16:9 photograph, no caption. ',head)
    head=re.sub(r'(\w) 2035\.',r'\1, 2035.',head,count=1)
    assert head.startswith('One single 16:9 photograph, no caption. ') and 'yper-real' not in head and 'Alexa' not in head, head[:160]
    CORE=open(f'canon/{folder}/core_block.txt').read().strip() if os.path.exists(f'canon/{folder}/core_block.txt') else ''
    # evolution and exchange (1 Nov 2026): the ornament sheet governs locally made ornament only; foreigners keep their own patterns
    head=head.replace('Reference image 2 is the ornament sheet: every pattern, border and livery uses only these motifs and colours.','Reference image 2 is the ornament sheet: it governs locally made ornament only; imported and plain items carry none, and foreign residents and guests wear their own patterns, never these motifs.')
    INFL=open(f'canon/{folder}/influence_block.txt').read().strip() if os.path.exists(f'canon/{folder}/influence_block.txt') else ''
    MB=json.load(open('renders/manifest.json'))
    SHEETURL={k:v['url'] for k,v in MB['current_bible'].get(folder,MB['current_bible'].get(w,{})).items() if isinstance(v,dict) and v.get('url') and k in ('ward_t1','ward_t2','occasions','everyday')}
    if w=='haud': SHEETURL['everyday']=MB['references']['hau_everyday_sheet_v2']
    VARURL={}
    for rf in glob.glob('work/r120*/results.json')+glob.glob('work/r136*/results.json'):
        for r in json.load(open(rf)):
            if r.get('url'): VARURL[r['key']]=r['url']
    J=[]; seen=set()
    for x in fj:
        k=f"fj_{w}_{x['image']}_{x['panel']}"
        if k in seen: continue
        seen.add(k); j=copy.deepcopy(T); j['key']=k
        for q in ('labels','section','title','replaces_url','rows','cols'): j.pop(q,None)
        r1=(x.get('ref1') or 'everyday').split('/')[-1].replace('.jpg','')
        historic=r1 in ('ward_t1','ward_t2') or x['image']=='arch_t1' or (x['image']=='arch_t2' and x['panel']<9) or x['image'] in ('ward_t1','ward_t2') or (x['image']=='vehicles' and re.match(r'.{0,140}?\b1[0-9]{3}s?\b',x['scene']))
        core=CORE
        if w=='maya' and re.search(r"highland|Q'umarkaj|pine ridge|mountain",x['scene'],re.I): core=core.replace('dead-flat straight horizon; ','')
        h=re.sub(r'\s*[^.]*2035[^.]*\.\s*',' ',head,count=1) if historic else head
        skipcore=historic or x.get('no_core') or x.get('core') is False
        infl=INFL if (INFL and not historic and x.get('influence') is not False and x['image']!='city_kit') else ''
        pr=h+(('CORE: '+core+' ') if (core and not skipcore) else '')+(('EXCHANGE: '+infl+' ') if infl else '')+'SCENE: '+x['scene'].strip()+' ONE single continuous photograph of one scene, never a collage. NO TEXT RULE: no letters, numbers, glyphs, logos or flags. NEVER: text, '+(TAIL.replace('antique trams or carriages, ','') if historic else TAIL)+'.'
        if r1=='none':
            j['input']['image_urls']=j['input']['image_urls'][1:]
            pr=re.sub(r'Reference image 1 is the wardrobe sheet: dress people from it, copy clothing only\. Reference image 2 is the ornament sheet','Reference image 1 is the ornament sheet',pr)
        elif r1 in SHEETURL: j['input']['image_urls'][0]=SHEETURL[r1]
        elif r1!='everyday':
            rk=re.sub(r'^var_','',r1)
            if rk in VARURL: j['input']['image_urls'][0]=VARURL[rk]
            else: print('no url for ref1',x['ref1'])
        # 14 Nov 2026: a job with "ornament": false gets no ornament sheet (it spread painted friezes over every wall of
        # the architecture pictures, r151); the hook band on tower parapets is then asked for in words only
        if x.get('ornament') is False:
            j['input']['image_urls']=[u for u in j['input']['image_urls'] if 'ornament' not in u]
            pr=re.sub(r'Reference image \d is the ornament sheet:[^.]*\.\s*','',pr)
        # city kit sheet (canon/<folder>/city_kit.md) as an extra reference for skyline/tower scenes, once it is hosted
        KIT=MB.get('references',{}).get(f'{w}_city_kit')
        if KIT and x['image']!='city_kit' and not historic and re.search(r'tower|skyline|city beyond|rooftops|across the (?:city|valley|lake)|district',x['scene'],re.I):
            j['input']['image_urls'].append(KIT)
            pr=pr.replace('SCENE: ',f'Reference image {len(j["input"]["image_urls"])} is the city kit sheet: copy building forms only. SCENE: ',1)
        # code-drawn structure references go LAST (local paths; the renderer uploads them)
        for rp in x.get('refs_last') or []: j['input']['image_urls'].append(rp)
        j['input']['prompt']=pr; J.append(j)
        if len(pr)>3000: print('long prompt',k,len(pr))
    n=0
    if os.environ.get('OUT'):
        os.makedirs(os.environ['OUT'],exist_ok=True); json.dump(J,open(os.environ['OUT']+'/jobs.json','w'),indent=1); print(w,len(J),'jobs in',os.environ['OUT']); sys.exit()
    for i in range(0,len(J),8):
        d=f'work/{os.environ.get('WAVE','r141')}_{w}_{i//8}'; os.makedirs(d,exist_ok=True); json.dump(J[i:i+8],open(d+'/jobs.json','w'),indent=1); n+=1
    print(w,len(J),'jobs in',n,'batches')
else:
    res={}
    for f in glob.glob(f'work/{os.environ.get("WAVE","r141")}_{w}_*/results.json'):
        for r in json.load(open(f)):
            if r.get('url') and os.path.exists(f"renders/full/{re.search(r'/([0-9a-f-]{36})-image',r['url']).group(1)}.png"): res[r['key']]=(f,r)
    groups={}
    for x in fj:
        k=f"fj_{w}_{x['image']}_{x['panel']}"
        if k in res:
            if x['image'].startswith('var_'): continue  # variation sheets: work/install_var.py / install_varx.py
            if x.get('new_image'): continue  # new grids: work/install_newgrids.py
            tt=titles(x['image'])
            if not tt: print('no title',x['image']); continue
            r_,c_=GRID.get(x['image'],(3,3)); groups.setdefault(x['image'],[]).append((res[k][0],k,x['panel']-1 if r_*c_>1 else 0))
    for img,fx in groups.items():
        sec,title=titles(img); r_,c_=GRID.get(img,(3,3))
        env=dict(os.environ,SECTION=sec)
        cmd=[sys.executable,'work/grid_patch.py',w,folder,img,title,str(r_),str(c_)]+[f'{f}:{k}:{i}' for f,k,i in fx]
        r=subprocess.run(cmd,capture_output=True,text=True,env=env); print(img,len(fx),r.stdout.strip().splitlines()[-1:],r.stderr.strip()[-150:])
    for x in fj:
        k=f"fj_{w}_{x['image']}_{x['panel']}"
        if x.get('new_caption') and k in res and not x.get('new_image'):
            subprocess.run([sys.executable,'work/fix_caption.py',folder,x['image'],f"{x['panel']}={x['new_caption']}"])
