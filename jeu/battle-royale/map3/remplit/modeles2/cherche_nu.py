"""cherche_nu.py FEUILLE NB "nom=recherche" … : modeles gratuits (CC0, CC Attribution), NB par famille ; essai/f_<FEUILLE>.jpg et .json"""
import json,sys,urllib.request,urllib.parse,io,re,concurrent.futures as F
from PIL import Image,ImageDraw,ImageFont
D='/tmp/claude-0/s/676820219990/scratchpad/equipes/remplit/modeles2/';P=sys.argv[1];NB=int(sys.argv[2]);C=[a.split('=',1) for a in sys.argv[3:]];f=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',11)
def lit(u): return urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':'models-list'}),timeout=25).read()
NON=re.compile(r'forza|gta|grand theft|ripped|call of duty|\bcod\b|fortnite|pubg|warzone|csgo|cs2|valve|half.?life|need for speed|nfs|lego|anime|minecraft|roblox|star wars|star trek|stalker|s\.t\.a\.l|metro 20|tarkov|payday|last of us|left 4|dayz|\barma\b|halo\b|gears of|red dead|witcher|skyrim|fallout|cyberpunk|breaking bad|simpson|disney|pixar|cars 3|transformer|jurassic|walking dead|resident evil|silent hill|among us|mario|pokemon|zelda|overwatch|apex|valorant|team fortress|tf2|battlefield [0-9v]|far cry|mafia|sci.?fi|futur|robot|character|girl|zombie|cartoon|stylized|voxel|blockbench|chibi|toon',re.I)
def cherche(c):
    R={}
    for li in('by','cc0'):
        try:
            for r in json.loads(lit('https://api.sketchfab.com/v3/search?'+urllib.parse.urlencode(dict(type='models',q=c[1],downloadable='true',license=li,sort_by='-likeCount',count=24))))['results']:
                t=r['name']+' '+' '.join(q['name'] for q in r.get('tags',[]))+' '+(r.get('description') or '')[:400]
                if 250<(r.get('faceCount') or 0)<140000 and not NON.search(t): R[r['uid']]=r
        except Exception as e: print(c[0],li,str(e)[:60])
    L=sorted(R.values(),key=lambda r:-r['likeCount'])[:NB];O=[]
    for r in L:
        t=sorted(r['thumbnails']['images'],key=lambda i:abs(i['width']-256))[0]['url']
        try: im=Image.open(io.BytesIO(lit(t))).convert('RGB').resize((190,107))
        except Exception: im=Image.new('RGB',(190,107))
        O.append((dict(uid=r['uid'],nom=r['name'],auteur=r['user']['displayName'],licence=r['license']['label'],faces=r['faceCount'],likes=r['likeCount']),im))
    return c[0],O
with F.ThreadPoolExecutor(8) as x: R=list(x.map(cherche,C))
A=[(n,i,o,im) for n,O in R for i,(o,im) in enumerate(O)];W=Image.new('RGB',(1520,121*((len(A)+7)//8)),(20,20,24));d=ImageDraw.Draw(W);J={n:[o for o,_ in O] for n,O in R}
for q,(n,i,o,im) in enumerate(A): x,y=q%8*190,q//8*121;W.paste(im,(x,y));d.text((x+3,y+107),f"{n}{i+1} {o['faces']/1000:.0f}k {o['nom']}"[:29],fill=(255,210,90),font=f)
W.save(D+f'essai/f_{P}.jpg',quality=84);json.dump(J,open(D+f'essai/f_{P}.json','w'),ensure_ascii=False);print(W.size,{n:len(o) for n,o in J.items()})
