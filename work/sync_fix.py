#!/usr/bin/env python3
import json,os,glob,re,subprocess,sys,time
os.chdir('/Users/laurentthevenet/Documents/four-suns')
PY=sys.executable; t0=time.time(); pend=[]
for d in sorted(glob.glob('work/r141_*')):
    rf=d+'/results.json'
    if not os.path.exists(rf): pend.append((d,'no results',0)); continue
    try: R=json.load(open(rf))
    except Exception: continue
    J=json.load(open(d+'/jobs.json')); have=[r for r in R if r.get('url')]
    missing=[r for r in have if not os.path.exists('renders/full/%s.png'%re.search(r'/([0-9a-f-]{36})-image',r['url']).group(1))]
    if missing and time.time()-t0<80:
        subprocess.run(['timeout','90',PY,'scripts/fetch_results.py',d],capture_output=True)
        missing=[r for r in have if not os.path.exists('renders/full/%s.png'%re.search(r'/([0-9a-f-]{36})-image',r['url']).group(1))]
    if len(have)<len(J) or missing: pend.append((d,'partial',len(have)-len(missing),len(J)))
for w in sys.argv[1:]:
    if os.path.exists(f'reviews/fixjobs_{w}.json'):
        r=subprocess.run([PY,'work/fixjobs_tool.py','install',w],capture_output=True,text=True); print(w,'installed groups:',len(r.stdout.strip().splitlines()),r.stderr.strip()[-100:])
print('pending',pend)
