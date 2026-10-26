#!/usr/bin/env python3
"""Build resume batches containing ONLY jobs without a rendered url.
usage: python3 work/resume_wave.py r144   -> work/r144x_<world>_<n>/jobs.json (8 per batch) + prints the list.
Render each work/<wave>x_* with the krea-renderer agent, fetch with scripts/fetch_results.py, then install with
WAVE=<wave>x python work/fixjobs_tool.py install <world> (the key names fj_<world>_<image>_<panel> are unchanged)."""
import json,glob,os,sys
os.chdir('/Users/laurentthevenet/Documents/four-suns')
wave=sys.argv[1]; tot=0
for w in ('mexica','inca','maya','haud'):
    done=set()
    for f in glob.glob(f'work/{wave}_{w}_*/results.json'):
        try:
            for r in json.load(open(f)):
                if r.get('url') and r.get('key'): done.add(r['key'])
        except Exception: pass
    miss=[]
    for f in sorted(glob.glob(f'work/{wave}_{w}_*/jobs.json')):
        for j in json.load(open(f)):
            if j['key'] not in done: miss.append(j)
    for i in range(0,len(miss),8):
        d=f'work/{wave}x_{w}_{i//8}'; os.makedirs(d,exist_ok=True); json.dump(miss[i:i+8],open(d+'/jobs.json','w'),indent=1)
    print(w,len(miss),'jobs in',(len(miss)+7)//8,'batches'); tot+=len(miss)
print('total',tot)
