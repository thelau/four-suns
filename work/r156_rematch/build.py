# r156 rematch: Seedream 5.5 vs GPT 2.5 / 2.6, experts' prompts and references (17 Nov 2026)
import json,os,re
os.chdir(os.path.dirname(os.path.abspath(__file__)))
PUB='canon/haudenosaunee/public/ornament_ref_public.png'   # local; the renderer uploads it
def strip_refs(p): return re.sub(r'^Reference 1.*?\n\s*\n','',p,flags=re.S).strip()
J=[]
for w in ['maya','mexica','inca','haud']:
    p=open(f'prompt_{w}.txt').read().strip(); r=json.load(open(f'refs_{w}.json')); urls=list(r['urls'])
    if w=='haud': urls.append(PUB)
    for m in ['gpt25','gpt26']:
        J.append({"key":f"rm_{w}_{m}","model":f"openai/gpt-image-{'2.5' if m=='gpt25' else '2.6'}-flare",
          "input":{"prompt":p,"aspect_ratio":"16:9","resolution":"4K","quality":"max","background":"opaque","image_urls":urls}})
    sp=open('prompt_mexica_sd55.txt').read().strip() if w=='mexica' else strip_refs(p)
    st={'maya':[], 'mexica':[{"url":r['urls'][0],"strength":0.25}], 'inca':[{"url":u,"strength":0.35} for u in r['urls']], 'haud':[{"url":r['urls'][0],"strength":0.3}]}[w]
    inp={"prompt":sp,"width":2720,"height":1530,"background":"opaque"}
    if st: inp["style_images"]=st
    J.append({"key":f"rm_{w}_sd55","model":"bytedance/seedream-5-5","input":inp})
json.dump(J,open('jobs.json','w'),indent=1)
for j in J: print(j['key'],len(j['input']['prompt']),j['input'].get('image_urls') and len(j['input']['image_urls']),len(j['input'].get('style_images',[])), j['input']['prompt'][:60].replace('\n',' '))
