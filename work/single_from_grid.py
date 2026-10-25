"""usage: single_from_grid.py <jobs.json> <gridkey> <outdir> <spec.json>
spec.json: {"newkey": {"panel": N, "extra": "text appended to scene", "replace": [["old","new"],...]}}
Builds single 16:9 frame jobs from a 3x3 grid job prompt (PANELS: 1 ... 2 ...)."""
import json,sys,re,copy,os
jobs,gk,out,spec=sys.argv[1:5]
g=[j for j in json.load(open(jobs)) if j['key']==gk][0]; p=g['input']['prompt']
head=p[:p.index('PANELS')]; tail=p[p.index('NEVER:'):] if 'NEVER:' in p else ''
body=p[p.index('PANELS'):(p.index('NEVER:') if 'NEVER:' in p else len(p))]
body=body[body.index(':')+1:].strip()
parts=re.split(r'(?:(?<=\.)|(?<=^))\s*(?=[1-9] [A-Z])',body)
panels={}
for s in parts:
    m=re.match(r'([1-9]) (.*)',s.strip(),re.S)
    if m: panels[int(m.group(1))]=m.group(2).strip()
head=re.sub(r'(?:one image, )?3x3 grid of nine equal panels[^.]*\.','one single 16:9 frame, no caption.',head)
head=head.replace('documentary photography plate:','documentary photograph,')
head=re.sub(r'Hyper-realistic documentary photography plate:','Hyper-realistic documentary photograph,',head)
head=re.sub(r'(Wide panels?|Panels?) [\d, ]+(are| is) wide[^.]*\.\s*','',head)
head=re.sub(r'Wide panels [\d, ]+:[^.]*\.\s*','',head)
J=[]
for k,s in json.load(open(spec)).items():
    t=s['scene'] if 'scene' in s else panels[s['panel']]
    for a,b in s.get('replace',[]): assert a in t,(k,a); t=t.replace(a,b)
    j=copy.deepcopy(g); j['key']=k
    j['input']['prompt']=head+'SCENE: '+t+' '+s.get('extra','')+' '+tail
    J.append(j); print(k,len(j['input']['prompt']))
os.makedirs(out,exist_ok=True); json.dump(J,open(f'{out}/jobs.json','w'),indent=1)
