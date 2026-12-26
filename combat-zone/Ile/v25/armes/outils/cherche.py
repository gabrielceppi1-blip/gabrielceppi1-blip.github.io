import json,sys,urllib.request as U,urllib.parse as P,io,os
from concurrent.futures import ThreadPoolExecutor as X
from PIL import Image,ImageDraw
W='/tmp/claude-0/s/676820219990/scratchpad/v25/armes/'
def go(a):
    k,q,l=a;u='https://api.sketchfab.com/v3/search?'+P.urlencode(dict(type='models',q=q,downloadable='true',license=l,sort_by='-likeCount',count=16))
    for _ in range(2):
        try:return[(k,m)for m in json.load(U.urlopen(U.Request(u,headers={'User-Agent':'Mozilla/5.0'}),timeout=25))['results']]
        except Exception as e:err=e
    print('ERR',q,l,err);return[]
Q=json.loads(sys.argv[1]);S={}
with X(8) as x:
    for r in x.map(go,[(k,q,l)for k in Q for q in Q[k]for l in('by','cc0')]):
        for k,m in r:S.setdefault((k,m['uid']),m)
L=[]
for k in Q:
    T=[m for(j,u),m in S.items()if j==k and 2500<m['faceCount']<900000];T.sort(key=lambda m:-m['likeCount']);L+=[(k,m)for m in T[:int(sys.argv[3])]]
def im(t):
    k,m=t
    try:
        u=min((i for i in m['thumbnails']['images']if i['width']>=250),key=lambda i:i['width'])['url'];return Image.open(io.BytesIO(U.urlopen(U.Request(u,headers={'User-Agent':'Mozilla/5.0'}),timeout=25).read())).convert('RGB').resize((240,135))
    except Exception:return Image.new('RGB',(240,135))
C=8;R=(len(L)+C-1)//C;sh=Image.new('RGB',(C*240,R*150));d=ImageDraw.Draw(sh)
with X(10) as x:
    for i,g in enumerate(x.map(im,L)):
        k,m=L[i];x0,y0=i%C*240,i//C*150;sh.paste(g,(x0,y0));g2=((m.get('archives')or{}).get('glb')or{});d.text((x0+3,y0+136),f"{i} {k} {m['faceCount']//1000}k {m['likeCount']}♥ {g2.get('textureMaxResolution')} {m['name'][:18]}",fill=(255,255,0))
sh.save(W+f'log/{sys.argv[2]}.jpg',quality=85);json.dump([dict(i=i,k=k,uid=m['uid'],n=m['name'],by=m['user']['displayName'],url=m['viewerUrl'],lic=(m.get('license')or{}).get('label'),f=m['faceCount'],sz=((m.get('archives')or{}).get('glb')or{}).get('size'),d=(m.get('description')or'')[:500],tags=[t['name']for t in m['tags']][:14])for i,(k,m)in enumerate(L)],open(W+f'log/{sys.argv[2]}.json','w'));print(len(L))
