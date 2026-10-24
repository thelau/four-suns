import sys,json
from PIL import Image,ImageDraw,ImageFont
import numpy as np
def gutters(arr,axis,n):
    # find bright gutter lines: mean brightness along axis
    m=arr.mean(axis=2).mean(axis=axis)
    L=len(m); cuts=[]
    for k in range(1,n):
        c=int(L*k/n); w=int(L*0.04)
        seg=m[c-w:c+w]; cuts.append(c-w+int(seg.argmax()))
    return [0]+cuts+[L]
def caption(src,dst,rows,cols,labels):
    im=Image.open(src).convert('RGB'); a=np.asarray(im).astype(float)
    xs=gutters(a,0,cols); ys=gutters(a,1,rows)
    d=ImageDraw.Draw(im,'RGBA')
    fs=max(18,int(im.width/95))
    f=None
    for fp in ['/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf','/Library/Fonts/DejaVuSans-Bold.ttf',
               '/System/Library/Fonts/Supplemental/Arial Bold.ttf','/System/Library/Fonts/Helvetica.ttc']:
        try: f=ImageFont.truetype(fp,fs); break
        except OSError: pass
    f=f or ImageFont.load_default()
    i=0
    for r in range(rows):
        for c in range(cols):
            x0=xs[c]+int(fs*0.9); y1=ys[r+1]-int(fs*0.9)
            t=labels[i]; i+=1
            bb=d.textbbox((0,0),t,font=f); w=bb[2]-bb[0]; h=bb[3]-bb[1]
            pad=int(fs*0.45)
            d.rounded_rectangle([x0,y1-h-2*pad,x0+w+2*pad,y1],radius=int(fs*0.4),fill=(18,16,14,205))
            d.text((x0+pad,y1-h-pad-bb[1]),t,font=f,fill=(246,240,230,255))
    im.save(dst)
if __name__=='__main__':
    spec=json.load(open(sys.argv[1]))
    for k,v in spec.items():
        caption(v['src'],v['dst'],v['rows'],v['cols'],v['labels'])
        print('captioned',k)
