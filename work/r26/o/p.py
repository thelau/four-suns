import sys,json;sys.path.insert(0,'scripts')
from PIL import Image;import assemble as A, caption as C
D=Image.open('work/r26/orig/cities.jpg').convert('RGB')
for k,b in (('58c467bf-79ad-4d53-a53a-6beeb5f08be1',(0,0,1913,976)),('ac8eca7b-0eb5-41d4-825d-5ddaf8b2e5b8',(1927,1597,3840,2160))):
  S=Image.open(f'renders/full/{k}.png').convert('RGB')
  D.paste(A.cover(S,b[2]-b[0],b[3]-b[1]),b[:2])
D.save('work/r26/o/cities.jpg',quality=95)
L=json.load(open('canon/mexica/spec.json'))['labels']['cities']
C.caption('work/r26/o/cities.jpg','work/r26/o/cities_captioned.jpg',3,2,L)
lab=["2035, housing district","2035, workplace","2035, council hall","2035, household altar","2035, market","2035, telpochcalli school","2035, transit hub","2035, chinampas","2035, night"]
C.caption('renders/current/mexica/arch35.jpg','work/r26/o/arch35_captioned.jpg',3,3,lab)
