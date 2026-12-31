"""cherche.py PLANCHE "nom=recherche" … : modeles gratuits (Sketchfab CC0 / CC Attribution, telechargeables), 6 par famille, planche de vignettes planche_<PLANCHE>.jpg + choix_<PLANCHE>.json"""
import json,sys,urllib.request,urllib.parse,io,concurrent.futures as F
from PIL import Image,ImageDraw,ImageFont
P=sys.argv[1];C=[a.split('=',1) for a in sys.argv[2:]];f=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',13)
def lit(u): return urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':'models-list'}),timeout=25).read()
NON=('forza','gta','ripped','call of duty','cod ','fortnite','pubg','warzone','csgo','cs2','valve','half-life','need for speed','nfs','lego','anime','minecraft','roblox','toyota','bmw','mercedes','ford ','audi','volkswagen','vw ','porsche','ferrari','honda','nissan','volvo','scania','renault','peugeot','citroen','dacia','fiat','chevrolet','dodge','jeep','tesla','coca','pepsi','shell','esso','cartoon','stylized','voxel')
def cherche(c):
    R={}
    for li in('by','cc0'):
        try:
            for r in json.loads(lit('https://api.sketchfab.com/v3/search?'+urllib.parse.urlencode(dict(type='models',q=c[1],downloadable='true',license=li,sort_by='-likeCount',count=24))))['results']:
                n=r['name'].lower()
                if 700<(r.get('faceCount') or 0)<90000 and not any(k in n for k in NON): R[r['uid']]=r
        except Exception as e: print(c[0],li,e)
    L=sorted(R.values(),key=lambda r:-r['likeCount'])[:6];O=[]
    for r in L:
        t=sorted(r['thumbnails']['images'],key=lambda i:abs(i['width']-360))[0]['url']
        try: im=Image.open(io.BytesIO(lit(t))).convert('RGB');im=im.resize((300,170))
        except Exception: im=Image.new('RGB',(300,170))
        O.append((dict(uid=r['uid'],nom=r['name'],auteur=r['user']['displayName'],licence=r['license']['label'],faces=r['faceCount'],likes=r['likeCount']),im))
    return c[0],O
with F.ThreadPoolExecutor(10) as x: R=list(x.map(cherche,C))
W=Image.new('RGB',(1800,205*len(R)),(20,20,24));d=ImageDraw.Draw(W);J={}
for j,(n,O) in enumerate(R):
    J[n]=[o for o,_ in O]
    for i,(o,im) in enumerate(O): W.paste(im,(i*300,j*205));d.text((i*300+4,j*205+172),f"{n} {i+1} · {o['faces']//1000}k",fill=(255,210,90),font=f);d.text((i*300+4,j*205+187),o['nom'][:36],fill=(230,230,230),font=f)
W.save(f'planche_{P}.jpg',quality=86);json.dump(J,open(f'choix_{P}.json','w'),ensure_ascii=False,indent=0);print({n:len(o) for n,o in J.items()})
