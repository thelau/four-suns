import json,re,sys
from PIL import Image
rd=sys.argv[1]
R=json.load(open(f'{rd}/results.json')); C=json.load(open(f'{rd}/caption.json')); out={}
for r in R:
    k=r['key']; i=re.search(r'/([0-9a-f-]{36})-image',r['url']).group(1)
    Image.open(f'renders/full/{i}.png').convert('RGB').save(f'{rd}/{k}.jpg',quality=92)
    c=C[k]; c.update(src=f'{rd}/{k}.jpg',dst=f'{rd}/{k}_captioned.jpg'); out[k]=c
json.dump(out,open(f'{rd}/caption_run.json','w')); print(list(out))
