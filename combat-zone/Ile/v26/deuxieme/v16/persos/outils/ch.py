import json,urllib.request as U,urllib.parse as P,sys,re,time
from concurrent.futures import ThreadPoolExecutor as X
B='/tmp/claude-0/s/676820219990/scratchpad/v16/persos/'
Q=json.load(open(B+'outils/q.json'))
def go(a):
    k,q,l,s=a; u='https://api.sketchfab.com/v3/search?'+P.urlencode(dict(type='models',q=q,downloadable='true',license=l,count=24,**({'sort_by':s} if s else {})))
    for t in range(3):
        try: return [(k,m) for m in json.load(U.urlopen(U.Request(u,headers={'User-Agent':'Mozilla/5.0'}),timeout=25))['results']]
        except Exception as e: err=e; time.sleep(2+3*t)
    print('ERR',q,l,err); return []
kinds=sys.argv[1:] or list(Q)
for kd in kinds:
    S={}
    with X(5) as x:
        for r in x.map(go,[(kd,q,l,s) for q in Q[kd] for l,s in (('by',''),('by','-likeCount'),('cc0',''))]):
            for k,m in r:
                im=[i for i in m['thumbnails']['images'] if i['width']>=200] or m['thumbnails']['images']
                S[m['uid']]=dict(uid=m['uid'],n=m['name'],f=m['faceCount'],a=m.get('animationCount',0),l=m['likeCount'],v=m['viewCount'],lic=(m.get('license') or {}).get('label'),by=m['user']['displayName'],img=min(im,key=lambda i:i['width'])['url'],d=(m.get('description')or'')[:600],tags=[t['name'] for t in m['tags']],tx=(m.get('archives',{}).get('glb')or{}).get('textureMaxResolution'),sz=(m.get('archives',{}).get('glb')or{}).get('size'))
    L=sorted(S.values(),key=lambda s:-s['l']); json.dump(L,open(B+f'outils/l_{kd}.json','w')); print(kd,len(L))
