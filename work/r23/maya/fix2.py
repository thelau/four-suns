import sys; sys.path.insert(0,'../../../scripts')
import numpy as np, cv2
from PIL import Image
R='../../../renders/current/maya/'
def patch(src,dst,boxes):
    a=cv2.cvtColor(np.asarray(Image.open(src).convert('RGB')),cv2.COLOR_RGB2BGR)
    g=cv2.cvtColor(a,cv2.COLOR_BGR2GRAY).astype(float)
    m=np.zeros(g.shape,np.uint8)
    for x0,y0,x1,y1,d in boxes:
        sub=g[y0:y1,x0:x1]; med=np.median(sub)
        mm=(sub<med-d).astype(np.uint8)*255
        mm=cv2.dilate(mm,np.ones((3,3),np.uint8),iterations=1)
        m[y0:y1,x0:x1]=mm; print(dst,'masked px',int((mm>0).sum()))
    a=cv2.inpaint(a,m,3,cv2.INPAINT_TELEA)
    Image.fromarray(cv2.cvtColor(a,cv2.COLOR_BGR2RGB)).save(dst,quality=95)
patch(R+'everyday.jpg','everyday.jpg',[(3228,2028,3246,2046,40),(3258,2049,3273,2063,18),(3072,2050,3087,2064,18)])
patch('ward_t2_base.jpg','ward_t2.jpg',[(628,1445,647,1457,55)])
