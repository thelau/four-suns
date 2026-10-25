"""usage: paste_back.py <outdir> <grid_results.json> <grid_key> <fix_results.json> key:idx,key:idx ...
base = full-res png of grid; writes <outdir>/<grid_key>.jpg (+assemble json) and <outdir>/<grid_key>_captioned.jpg via scripts."""
import json,re,sys,subprocess
out,gres,gk,fres=sys.argv[1:5]; pairs=[p.split(':') for p in sys.argv[5:]]
I=lambda r:re.search(r'/([0-9a-f-]{36})-image',r['url']).group(1)
g=[r for r in json.load(open(gres)) if r['key']==gk][0]
F={r['key']:I(r) for r in json.load(open(fres))}
ops=[{"op":"insert","src":f"renders/full/{F[k]}.png","idx":int(i)} for k,i in pairs]
json.dump([{"out":f"{out}/{gk}.jpg","base":f"renders/full/{I(g)}.png","rows":3,"cols":3,"ops":ops}],open(f'{out}/asm_{gk}.json','w'))
