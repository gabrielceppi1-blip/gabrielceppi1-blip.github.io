"""carte.py : les 34 scenes et les 10 affiches de ville sur la mini-carte -> carte.jpg"""
import json,math
from PIL import Image,ImageDraw,ImageFont
D='/tmp/claude-0/s/676820219990/scratchpad/equipes/campagne/';im=Image.open(D+'essai/etat/pret/m2_mini.webp').convert('RGB');k=im.width/2560;a=im.crop((int((120-1040+1280)*k),int((1280-50-1040)*k),int((120+1040+1280)*k),int((1280-50+1040)*k))).resize((1200,1200),Image.LANCZOS);o=Image.new('RGB',(1200+430,1200),(250,248,242));o.paste(a,(0,0));d=ImageDraw.Draw(o);e=1200/2080
try: F=lambda s:ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',s);F(12)
except Exception: F=lambda s:ImageFont.load_default(s)
p=lambda x,y:((x-120+1040)*e,(50+1040-y)*e);x,y=p(120,50);d.ellipse((x-1000*e,y-1000*e,x+1000*e,y+1000*e),outline=(255,255,255),width=3)
CO=dict(cab=(200,60,40),station=(20,90,190),panneau=(240,160,20),aire=(120,50,150),haie=(30,130,60),pont=(0,140,150));NF=dict(cab='cabanons',station='stations',panneau='grandes affiches',aire='bord de route',haie='haies',pont='petit pont')
P=json.load(open(D+'donnees/places.json'));P.sort(key=lambda q:list(CO).index(q['fam']));yy=14
for i,q in enumerate(P):
    x,y=p(q['x'],q['y']);d.ellipse((x-13,y-13,x+13,y+13),fill=CO[q['fam']],outline=(255,255,255),width=2);d.text((x,y),str(i+1),font=F(14),fill=(255,255,255),anchor='mm')
    if i==0 or P[i-1]['fam']!=q['fam']: yy+=10;d.text((1215,yy),NF[q['fam']].upper(),font=F(16),fill=CO[q['fam']]);yy+=22
    d.text((1225,yy),'%d  %s'%(i+1,q['nom']),font=F(15),fill=(40,40,40));yy+=21
for q in json.load(open(D+'donnees/murs.json')): x,y=p(q['x'],q['y']);d.rectangle((x-6,y-6,x+6,y+6),fill=(255,220,60),outline=(60,40,0),width=2)
d.rectangle((1217,yy+16,1229,yy+28),fill=(255,220,60),outline=(60,40,0),width=2);d.text((1240,yy+13),'10 affiches sur des murs en ville',font=F(15),fill=(40,40,40));o.save(D+'carte.jpg',quality=88)
