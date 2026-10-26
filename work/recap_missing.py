import json,os,subprocess,sys,glob,filecmp
os.chdir('/Users/laurentthevenet/Documents/four-suns')
miss=[]
for folder,wid in [('mexica','mexica'),('inca','inca'),('maya','maya'),('haudenosaunee','haud')]:
    for cap in sorted(glob.glob(f'renders/current/{folder}/*_captioned.jpg')):
        b=cap.replace('_captioned',''); img=os.path.basename(b)[:-4]
        if img in ('anchor','scale_dusk','scale_infra','scale_rush','factboard') or not filecmp.cmp(cap,b,False): continue
        cands=[f'work/atlas/cap_{folder}_{img}.json',f'work/atlas/cap_{folder}_{img.replace("atlas_","")}.json',f'work/atlas/cap_{folder}_{img}_gp.json']
        got=None
        for c in cands:
            if os.path.exists(c):
                d=json.load(open(c)); v=list(d.values())[0]
                if v.get('labels') and v['rows']*v['cols']>1: got=(c,v); break
        if got:
            v=got[1]; k=img
            json.dump({k:{"src":b,"dst":cap,"rows":v['rows'],"cols":v['cols'],"labels":v['labels']}},open(f'work/atlas/cap_recap_{folder}_{img}.json','w'))
            subprocess.check_call([sys.executable,'scripts/caption.py',f'work/atlas/cap_recap_{folder}_{img}.json'],stdout=subprocess.DEVNULL)
            print('recap',folder,img,got[0])
        else: miss.append((folder,img))
print('no labels:',miss)
