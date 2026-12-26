import json,sys,urllib.request as U,os
from concurrent.futures import ThreadPoolExecutor as X
D='/tmp/claude-0/s/676820219990/scratchpad/v16/persos/dl/'
def go(uid):
    d=D+uid[:8]; f=d+'/m.glb'
    if os.path.exists(f): return uid[:8]+' deja'
    os.makedirs(d,exist_ok=True)
    for t in range(3):
        try:
            j=json.load(U.urlopen(U.Request(f'https://api.sketchfab.com/v3/models/{uid}/download',headers={'User-Agent':'Mozilla/5.0'}),timeout=40))
            g=j.get('glb') or j.get('gltf'); k='glb' if j.get('glb') else 'zip'; b=U.urlopen(U.Request(g['url'],headers={'User-Agent':'Mozilla/5.0'}),timeout=240).read(); open(d+'/m.'+k,'wb').write(b); return f'{uid[:8]} {k} {len(b)//1000} ko'
        except Exception as e: err=repr(e)[:200]
    return uid[:8]+' ERR '+err
with X(5) as x:
    for r in x.map(go,sys.argv[1:]): print(r,flush=True)
