import json,urllib.request as U,urllib.parse as P,sys
from concurrent.futures import ThreadPoolExecutor as X
Q=[l.strip() for l in open(sys.argv[1]) if l.strip()]; out=sys.argv[2]
def go(a):
    q,l=a
    u='https://api.sketchfab.com/v3/search?'+P.urlencode(dict(type='models',q=q,downloadable='true',license=l,sort_by='-likeCount',count=24))
    for _ in range(2):
        try: return [(q,m) for m in json.load(U.urlopen(U.Request(u,headers={'User-Agent':'Mozilla/5.0'}),timeout=25))['results']]
        except Exception as e: er=e
    print('ERR',q,l,er); return []
S={}
with X(5) as x:
    for r in x.map(go,[(q,l) for q in Q for l in ('by','cc0')]):
        for q,m in r:
            if m['uid'] not in S: S[m['uid']]=dict(q=q,n=m['name'],f=m['faceCount'],l=m['likeCount'],lic=(m.get('license') or {}).get('label'),by=m['user']['displayName'],url=m['viewerUrl'],tex=((m.get('archives')or{}).get('glb')or{}).get('textureMaxResolution'),sz=((m.get('archives')or{}).get('glb')or{}).get('size'),img=max(m['thumbnails']['images'],key=lambda i:(i['width']<=400)*i['width'])['url'])
json.dump(S,open(out,'w'))
for q in Q:
    print('##',q)
    for u,s in sorted([(u,s) for u,s in S.items() if s['q']==q],key=lambda t:-t[1]['l'])[:16]: print(' ',u[:8],s['l'],s['f'],s['tex'],round((s['sz']or 0)/1e6,1),s['lic'][:14],s['n'][:52],'|',s['by'][:18])
