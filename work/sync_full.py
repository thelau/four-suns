import glob,json,os,io,base64,sys,numpy as np
from PIL import Image
os.chdir('/Users/laurentthevenet/Documents/four-suns')
F={'mexica':'mexica','inca':'inca','maya':'maya','haud':'haudenosaunee'}
import time
def opn(f):
    for i in range(6):
        try: return Image.open(f).convert('RGB')
        except OSError: time.sleep(3)
    raise
def sig(im): return np.asarray(im.convert('L').resize((96,54)),dtype=float)
cand={}
for w,fo in F.items():
    for p in glob.glob(f'renders/current/{fo}/*_captioned.jpg'):
        cand[p]=(w,sig(opn(p)))
T=json.load(open('bible/thumbs_all.json')); upd=0; rep=[]
dry='--dry' in sys.argv
for f in sorted(glob.glob('bible/full/*.jpg')):
    n=os.path.basename(f); w=n.split('_')[0]
    if w not in F: continue
    s=sig(opn(f)); res=sorted(((np.abs(s-v[1]).mean(),p) for p,v in cand.items() if v[0]==w))
    d,p=res[0]
    m=(res[1][0]-d) if len(res)>1 else 99
    if not ((d<=14 and m>=1.0) or (d<30 and m>=8)): rep.append((n,round(d,1),p,round(res[1][0],1) if len(res)>1 else None)); continue
    if os.path.getmtime(p)>os.path.getmtime(f):
        upd+=1; rep.append(('UPD',n,os.path.basename(p),round(d,1)))
        if not dry:
            im=opn(p).convert('RGB'); im.save(f,quality=88)
            t=im.copy(); t.thumbnail((1024,1024)); bb=io.BytesIO(); t.save(bb,'JPEG',quality=70)
            T['full/'+n]='data:image/jpeg;base64,'+base64.b64encode(bb.getvalue()).decode()
if not dry: json.dump(T,open('bible/thumbs_all.json','w'))
print('updated',upd); [print(r) for r in rep if r[0]!='UPD'][:40]
