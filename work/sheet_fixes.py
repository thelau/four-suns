import json,re,sys
from PIL import Image
wd=sys.argv[1]
I=lambda u:re.search(r'/([0-9a-f-]{36})-image',u).group(1)
R=[(r['key'],I(r['url'])) for r in json.load(open(f'{wd}/results.json')) if r.get('url')]
n=len(R); cols=2; rows=(n+1)//2
sh=Image.new('RGB',(1500,422*rows),'white')
for k,(key,i) in enumerate(R): sh.paste(Image.open(f'renders/full/{i}.png').convert('RGB').resize((750,422)),((k%2)*750,(k//2)*422))
sh.save(f'{wd}/sheet.jpg',quality=88); print([k for k,_ in R])
