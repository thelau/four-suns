import json,re,os,sys
from PIL import Image
os.chdir('/Users/laurentthevenet/Documents/four-suns')
I=lambda u:re.search(r'/([0-9a-f-]{36})-image',u).group(1)
rows=[(6,632),(683,1292),(1337,1927)]; cols=[(6,1272),(1287,2553),(2568,3834)]
GW=1270;GH=714;G=15
R={r['key']:I(r['url']) for r in json.load(open('work/r88/results.json'))}
L1=["1530s, man","1530s, clan mother","1580s, council runner","1650s, trade cloth","1700s, envoy","1760s, council speaker","1800s, moosehair embroidery","1820s, lacrosse player","1880s, bridge builder"]
L2=["1900s, clan mother","1930s, evening","1950s, skywalker","1970s, ribbon work","1990s, bomber","2012, summer gathering","2027, seventh generation juror","2030, lake ferry pilot","2035, office"]
def build(name,src,repl,labels):
    im=Image.open(src).convert('RGB'); canvas=Image.new('RGB',(3*GW+2*G,3*GH+2*G),'white')
    for r,(y0,y1) in enumerate(rows):
        for c,(x0,x1) in enumerate(cols):
            i=r*3+c
            if i in repl: cell=Image.open(f'renders/full/{repl[i]}.png').convert('RGB')
            else:
                cell=im.crop((x0,y0,x1,y1)); w,h=cell.size; tw=int(h*16/9); l=(w-tw)//2; cell=cell.crop((l,0,l+tw,h))
            canvas.paste(cell.resize((GW,GH),Image.LANCZOS),(c*(GW+G),r*(GH+G)))
    canvas.save(f'work/ward/{name}.jpg',quality=92)
    return {name:{"src":f"work/ward/{name}.jpg","dst":f"work/ward/{name}_captioned.jpg","rows":3,"cols":3,"labels":labels}}
cap={}
cap.update(build('ward_t1','work/ward/ward_t1_orig.jpg',{},L1))
cap.update(build('ward_t2','work/ward/ward_t2_orig.jpg',{1:R['hau_tp_ward_t2_r1c2'],7:R['hau_tp_ward_t2_r3c2']},L2))
json.dump(cap,open('work/ward/cap.json','w'))
