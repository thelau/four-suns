import glob,json,os,subprocess,sys
os.chdir('/Users/laurentthevenet/Documents/four-suns')
idx={}
for f in sorted(glob.glob('work/atlas/cap_*.json'),key=os.path.getmtime):
    try:
        for k,v in json.load(open(f)).items():
            if isinstance(v,dict) and v.get('src') and v.get('labels'): idx[v['src']]=(f,k,v)
    except Exception: pass
skip=('anchor','scale_','factboard','cities','world_map','regional','ward_t','map')
for folder in ('mexica','inca','maya','haudenosaunee'):
    for p in sorted(glob.glob(f'renders/current/{folder}/*.jpg')):
        n=os.path.basename(p)
        if n.endswith('_captioned.jpg') or any(n.startswith(s) for s in skip): continue
        if p not in idx: continue
        v=idx[p][2]; r=subprocess.run([sys.executable,'work/normalize_grid.py',p,str(v['rows']),str(v['cols'])],capture_output=True,text=True)
        last=r.stdout.strip().splitlines()[-1] if r.stdout.strip() else r.stderr[-80:]
        print(n,last)
        if last=='normalised':
            f,k,v=idx[p]; json.dump({k:{**v,'src':p,'dst':p.replace('.jpg','_captioned.jpg')}},open(f'work/atlas/cap_norm_{folder}_{n[:-4]}.json','w'))
            subprocess.run([sys.executable,'scripts/caption.py',f'work/atlas/cap_norm_{folder}_{n[:-4]}.json'],capture_output=True)
