import sys,json
sys.path.insert(0,'/Users/laurentthevenet/Documents/four-suns/scripts')
import numpy as np
from PIL import Image
from assemble import cover
def runs(m,thr=240):
    w=m>thr; out=[];i=0
    while i<len(m):
        if w[i]:
            j=i
            while j<len(m) and w[j]: j+=1
            if j-i>=6: out.append((i,j))
            i=j
        else: i+=1
    return out
def bounds(a,n,ax):
    m=a.mean(axis=1-ax if False else (0 if ax==0 else 1))
    L=len(m); r=runs(m); e=[0]
    for lo,hi in r:
        if lo>0 and hi<L: e+=[lo,hi]
    e.append(L)
    assert len(e)==2*n,(len(e),r)
    return [(e[2*i],e[2*i+1]) for i in range(n)]
for job in json.load(open('assemble.json')):
    D=Image.open(job['base']).convert('RGB'); a=np.asarray(D.convert('L')).astype(float)
    xs=bounds(a,job['cols'],0); ys=bounds(a,job['rows'],1)
    for op in job['ops']:
        r,c=divmod(op['idx'],job['cols']); x0,x1=xs[c];y0,y1=ys[r]
        S=Image.open(op['src']).convert('RGB'); D.paste(cover(S,x1-x0,y1-y0),(x0,y0))
        print(job['out'],op['idx'],x0,y0,x1,y1)
    D.save(job['out'],quality=95)
