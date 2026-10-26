#!/usr/bin/env python3
"""Equalise row heights / gutters of a text-free grid jpg: detect white gutters, cover-crop each cell to equal size, re-lay with 12px gutters.
usage: normalize_grid.py <jpg> <rows> <cols>  (writes in place, backs up to work/norm_bak/)"""
import sys,os,shutil,numpy as np,cv2
p,rows,cols=sys.argv[1],int(sys.argv[2]),int(sys.argv[3])
im=cv2.imread(p); H,W=im.shape[:2]
white=(im.min(axis=2)>238)
def runs(frac,n):
    idx=np.where(frac>float(os.environ.get('THR','0.96')))[0]; out=[]
    for i in idx:
        if out and i==out[-1][1]+1: out[-1][1]=i
        else: out.append([i,i])
    out=[r for r in out if r[0]>0 and r[1]<n-1]
    return out
def segs(g,n,k):
    # drop thin noise, keep k-1 widest gutters
    g=sorted(g,key=lambda r:r[0]-r[1])[:k-1]; g=sorted(g)
    if len(g)!=k-1: return None
    b=[0]+[x for r in g for x in (r[0],r[1]+1)]+[n]
    return [(b[2*i],b[2*i+1]) for i in range(k)]
def find(prof,n,k):
    for t in (0.96,0.93,0.9,0.87,0.82,0.77):
        os.environ['THR']=str(t); rr=[r for r in runs(prof,n) if r[1]-r[0]<=30]
        sg=segs(rr,n,k)
        if sg and all(b-a>n/(k*2.2) for a,b in sg): return sg
    return None
if os.environ.get('GUT'):
    a,b=os.environ['GUT'].split('|'); mk=lambda t,n:[(x[0],x[1]) for x in zip([0]+[int(g.split('-')[1])+1 for g in t.split(',')],[int(g.split('-')[0]) for g in t.split(',')]+[n])]
    ys=mk(a,H); xs=mk(b,W)
else:
    ys=find(white.mean(axis=1),H,rows); xs=find(white.mean(axis=0),W,cols)
if not ys or not xs: print('gutters not found',p,rows,cols); sys.exit(2)
hs=[b-a for a,b in ys]; ws=[b-a for a,b in xs]
print(p,'rows',hs,'cols',ws)
if not sys.argv[4:] and (max(hs)-min(hs))/max(hs)<0.015 and (max(ws)-min(ws))/max(ws)<0.015: print('already even'); sys.exit(0)
TR={}
for t in sys.argv[4:]:
    a,b,c_=t.split(':'); TR[(int(a),int(b))]=int(c_)
g=12; ch=(H-g*(rows-1))//rows; cw=(W-g*(cols-1))//cols
out=np.full((H,W,3),255,np.uint8)
for r,(y0,y1) in enumerate(ys):
    for c,(x0,x1) in enumerate(xs):
        cell=im[y0:y1-TR.get((r,c),0),x0:x1]; h,w=cell.shape[:2]
        s=max(cw/w,ch/h); nw,nh=int(round(w*s))+1,int(round(h*s))+1
        cell=cv2.resize(cell,(nw,nh),interpolation=cv2.INTER_AREA if s<1 else cv2.INTER_CUBIC)
        oy=(nh-ch)//2; ox=(nw-cw)//2
        out[r*(ch+g):r*(ch+g)+ch, c*(cw+g):c*(cw+g)+cw]=cell[oy:oy+ch,ox:ox+cw]
os.makedirs('work/norm_bak',exist_ok=True); shutil.copy(p,'work/norm_bak/'+p.replace('/','_'))
cv2.imwrite(p,out,[cv2.IMWRITE_JPEG_QUALITY,93]); print('normalised')
