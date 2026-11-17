# builds the photorealism test: 4 subjects x 5 models (17 Nov 2026)
import json,os
os.chdir(os.path.dirname(os.path.abspath(__file__)))
M={
 'gpt25':('openai/gpt-image-2.5-flare',lambda p:{"prompt":p,"aspect_ratio":"16:9","resolution":"4K","quality":"max","background":"opaque"}),
 'gpt26':('openai/gpt-image-2.6-flare',lambda p:{"prompt":p,"aspect_ratio":"16:9","resolution":"4K","quality":"max","background":"opaque"}),
 'nbpro':('google/nano-banana-pro',lambda p:{"prompt":p,"aspect_ratio":"16:9","resolution":"4K"}),
 'sd55':('bytedance/seedream-5-5',lambda p:{"prompt":p,"width":3840,"height":2160,"background":"opaque"}),
 'krea2':('krea/krea-2/large',lambda p:{"prompt":p,"aspect_ratio":"16:9","resolution":"1K","creativity":"raw"}),
}
J=[]
for w in ['maya','mexica','inca','haud']:
    p='\n'.join(l for l in open(f'prompt_{w}.txt').read().splitlines() if not l.startswith('#')).strip()
    for k,(model,f) in M.items(): J.append({"key":f"pt_{w}_{k}","model":model,"input":f(p)})
json.dump(J[:10],open('jobs_a.json','w'),indent=1); json.dump(J[10:],open('jobs_b.json','w'),indent=1)
print(len(J),[j['key'] for j in J])
