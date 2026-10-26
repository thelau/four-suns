import json,glob,os,subprocess,sys
os.chdir('/Users/laurentthevenet/Documents/four-suns')
VL=json.load(open('work/var_labels.json'))
caps={}
for f in glob.glob('work/atlas/cap_*.json'):
    try: d=json.load(open(f))
    except Exception: continue
    for k,v in d.items():
        if isinstance(v,dict) and v.get('src') in VL: caps.setdefault(v['src'],[]).append(f)
for src,labels in VL.items():
    if 'mexica/var_mex_var_youth' in src:
        subprocess.run([sys.executable,'work/normalize_grid.py',src,'3','3'])
    spec={os.path.basename(src)[:-4]:{"src":src,"dst":src.replace('.jpg','_captioned.jpg'),"rows":3,"cols":3,"labels":labels}}
    for f in caps.get(src,[]):
        d=json.load(open(f))
        for v in d.values():
            if isinstance(v,dict) and v.get('src')==src: v['labels']=labels
        json.dump(d,open(f,'w'),ensure_ascii=False)
    json.dump(spec,open('work/atlas/cap_vl_tmp.json','w'),ensure_ascii=False)
    r=subprocess.run([sys.executable,'scripts/caption.py','work/atlas/cap_vl_tmp.json'],capture_output=True,text=True)
    print(src,len(caps.get(src,[])),r.stdout.strip()[-30:],r.stderr[-100:],flush=True)
print('DONE')
