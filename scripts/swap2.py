import sys,json
from PIL import Image
import numpy as np
def bands(a,axis,n,thr=235):
    # axis=0 -> vertical gutters (columns), returns list of (start,end) cell spans
    g=a.mean(axis=2)
    prof=g.mean(axis=axis)            # brightness per column (axis=0) or row (axis=1)
    L=len(prof); spans=[]; cuts=[]
    for k in range(1,n):
        c=int(L*k/n); w=int(L*0.04)
        seg=prof[c-w:c+w]; peak=c-w+int(seg.argmax())
        lo=peak
        while lo>0 and prof[lo-1]>thr: lo-=1
        hi=peak
        while hi<L-1 and prof[hi+1]>thr: hi+=1
        cuts.append((lo,hi))
    edges=[0]+[x for lo,hi in cuts for x in (lo,hi+1)]+[L]
    return [(edges[2*i],edges[2*i+1]) for i in range(n)]
def swap(dst_p,src_p,rows,cols,idx,out_p):
    D=Image.open(dst_p).convert("RGB"); S=Image.open(src_p).convert("RGB")
    a=np.asarray(D).astype(float); b=np.asarray(S).astype(float)
    xd,yd=bands(a,0,cols),bands(a,1,rows); xs,ys=bands(b,0,cols),bands(b,1,rows)
    for i in idx:
        r,c=divmod(i,cols)
        bs=(xs[c][0],ys[r][0],xs[c][1],ys[r][1]); bd=(xd[c][0],yd[r][0],xd[c][1],yd[r][1])
        tw,th=bd[2]-bd[0],bd[3]-bd[1]; sw,sh=bs[2]-bs[0],bs[3]-bs[1]
        if sw/sh>tw/th:  # source wider: trim sides
            nw=int(round(sh*tw/th)); x0=bs[0]+(sw-nw)//2; bs=(x0,bs[1],x0+nw,bs[3])
        else:            # source taller: trim top/bottom
            nh=int(round(sw*th/tw)); y0=bs[1]+(sh-nh)//2; bs=(bs[0],y0,bs[2],y0+nh)
        D.paste(S.crop(bs).resize((tw,th),Image.LANCZOS),bd[:2])
        print("swapped",i,"src",bs,"dst",bd)
    D.save(out_p)
if __name__=="__main__":
    for j in json.load(open(sys.argv[1])): swap(**j)
