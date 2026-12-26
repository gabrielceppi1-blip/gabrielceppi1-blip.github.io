import json,sys,urllib.request as U,os
from concurrent.futures import ThreadPoolExecutor as X
D='/tmp/claude-0/s/676820219990/scratchpad/v25/armes/dl/'
def go(uid):
    d=D+uid[:8];f=d+'/m.glb'
    if os.path.exists(f):return uid[:8]+' deja'
    os.makedirs(d,exist_ok=True);err=''
    for t in range(2):
        try:
            m=json.load(U.urlopen(U.Request(f'https://api.sketchfab.com/v3/models/{uid}',headers={'User-Agent':'Mozilla/5.0'}),timeout=40))
            j=json.load(U.urlopen(U.Request(f'https://api.sketchfab.com/v3/models/{uid}/download',headers={'User-Agent':'Mozilla/5.0'}),timeout=40));g=j.get('glb')
            if not g:return uid[:8]+' pas de glb'
            if os.statvfs(D).f_bavail*os.statvfs(D).f_frsize<g['size']+1.2e9:return uid[:8]+' disque court'
            r=U.urlopen(U.Request(g['url'],headers={'User-Agent':'Mozilla/5.0'}),timeout=240)
            with open(f+'.x','wb') as o:
                while(b:=r.read(1<<20)):o.write(b)
            os.rename(f+'.x',f);open(d+'/credit.txt','w').write(f"{m['name']} — {m['user']['displayName']} — {m['viewerUrl']} — {(m.get('license')or{}).get('label')} 4.0");return f"{uid[:8]} {os.path.getsize(f)//1000000} Mo {(m.get('license')or{}).get('label')}"
        except Exception as e:err=repr(e)[:200]
    return uid[:8]+' ERR '+err
with X(3) as x:
    for r in x.map(go,sys.argv[1:]):print(r,flush=True)
