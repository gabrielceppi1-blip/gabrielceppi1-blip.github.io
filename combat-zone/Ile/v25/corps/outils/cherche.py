import json,urllib.request as U,urllib.parse as P
from concurrent.futures import ThreadPoolExecutor as X
Q=['male base mesh rigged','female base mesh rigged','muscular man rigged','athletic man rigged','soldier rigged fingers','base mesh male realistic','base mesh female realistic','athletic woman rigged','rigged human male','rigged human female','realistic human rigged','military man rigged','female soldier rigged','male character rigged realistic','female character rigged realistic','bodybuilder rigged','man t-shirt pants rigged','tactical man rigged','character creator male','human anatomy male base mesh','fighter woman rigged']
def go(a):
    q,l=a; u='https://api.sketchfab.com/v3/search?'+P.urlencode(dict(type='models',q=q,downloadable='true',license=l,sort_by='-likeCount',count=24))
    try: return json.load(U.urlopen(U.Request(u,headers={'User-Agent':'Mozilla/5.0'}),timeout=25))['results']
    except Exception as e: print('ERR',q,l,e); return []
S={}
with X(6) as x:
    for r in x.map(go,[(q,l) for q in Q for l in ('by','cc0')]):
        for m in r: S[m['uid']]=dict(n=m['name'],f=m['faceCount'],l=m['likeCount'],lic=(m.get('license') or {}).get('label'),by=m['user']['displayName'],an=m.get('animationCount'),url=m['viewerUrl'],img=max(m['thumbnails']['images'],key=lambda i:(i['width']<=720)*i['width'])['url'])
json.dump(S,open('/tmp/claude-0/s/676820219990/scratchpad/v25/corps/liste.json','w'))
for u,s in sorted(S.items(),key=lambda t:-t[1]['l'])[:150]: print(u[:8],s['l'],s['f'],s['an'],s['lic'][:14],s['n'][:55],'|',s['by'][:18])
