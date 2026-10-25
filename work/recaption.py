import json,os,subprocess,sys,shutil
os.chdir('/Users/laurentthevenet/Documents/four-suns')
FX={'mexica':('mexica','mexica'),'inca':('inca','inca'),'maya':('maya','maya'),'haudenosaunee':('haudenosaunee','haud')}
KEY={'maya':{'arch_t1':'arch_tl1','arch_t2':'arch_tl2'},'haudenosaunee':{'cities':'hau_cities'}}
TITLE={'cities':('life','Cities'),'vehicles':('life','Vehicles'),'arch_t1':('arch','Timeline, part 1'),'arch_t2':('arch','Timeline, part 2'),'arch35':('arch','2035 by building type')}
jobs=[('mexica','vehicles'),('mexica','arch_t1'),('mexica','cities'),('maya','cities'),('maya','arch_t2'),('maya','arch35'),('haudenosaunee','cities'),('inca','cities'),('inca','vehicles'),('inca','arch_t1'),('inca','arch_t2')]
cap={};todo=[]
for w,t in jobs:
    fx=json.load(open(f'canon/{w}/fixpass.json'))['jobs']; k=KEY.get(w,{}).get(t,t)
    lab=[j['labels'] for j in fx if j['key']==k and j.get('labels')]
    if t=='arch35' and w=='maya': lab=[j['labels'] for j in fx if j['key']=='arch35']
    if not lab: print('no labels',w,t); continue
    rows,cols=(2,3) if t=='cities' else (3,3)
    folder=f'renders/current/{w}'
    cap[f'{w}_{t}']={"src":f"{folder}/{t}.jpg","dst":f"work/recap/{w}_{t}_captioned.jpg","rows":rows,"cols":cols,"labels":lab[-1]}
    todo.append((w,t))
os.makedirs('work/recap',exist_ok=True); json.dump(cap,open('work/recap/cap.json','w'))
subprocess.check_call([sys.executable,'scripts/caption.py','work/recap/cap.json'])
for w,t in todo:
    shutil.copy(f'work/recap/{w}_{t}_captioned.jpg',f'renders/current/{w}/{t}_captioned.jpg')
    sec,title=TITLE[t]
    subprocess.check_call([sys.executable,'scripts/bible_set_image.py',FX[w][1],sec,title,f'work/recap/{w}_{t}_captioned.jpg'])
