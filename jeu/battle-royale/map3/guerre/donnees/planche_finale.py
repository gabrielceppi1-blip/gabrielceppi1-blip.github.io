"""planche_finale.py : ../planche.jpg (objets et scenes) et ../carte.jpg (places numerotees)"""
import json,math
from PIL import Image,ImageDraw,ImageFont
S='/tmp/claude-0/s/676820219990/scratchpad/equipes/';D=S+'guerre/';F=lambda n:ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',n)
o=Image.open(D+'essai/objets.jpg');s=Image.open(D+'essai/scenes.jpg');W=2100;o=o.resize((W,o.height*W//o.width));s=s.resize((W,s.height*W//s.width));p=Image.new('RGB',(W,o.height+s.height+8),(255,255,255));p.paste(o,(0,0));p.paste(s,(0,o.height+8));p.save(D+'planche.jpg',quality=84)
m=Image.open(S+'final/vite/tout31/data/m2_plan.webp').convert('RGB').resize((1500,1500));c=Image.new('RGB',(2100,1500),(26,28,30));c.paste(m,(0,0));d=ImageDraw.Draw(c);k=1500/2560;P=json.load(open(D+'donnees/places.json'));X=json.load(open(D+'donnees/fixes.json'));L=[(q['nom'],q['x'],q['y'],q['sc'] in('cave','bunker','passage')) for q in P]+[(q['nom'],q['coffre'][0],q['coffre'][1],True) for q in X]
L.sort(key=lambda q:q[3]);r=1000*k;u,v=1400*k,1230*k;d.ellipse((u-r,v-r,u+r,v+r),outline=(255,255,255),width=2)
for i,(n,x,y,se) in enumerate(L): u,v=(x+1280)*k,(1280-y)*k;t=(40,170,90) if se else (205,50,40);d.ellipse((u-15,v-15,u+15,v+15),fill=t,outline=(255,255,255),width=3);d.text((u,v),str(i+1),fill=(255,255,255),font=F(16),anchor='mm');d.ellipse((1530,30+i*52,1562,62+i*52),fill=t);d.text((1546,46+i*52),str(i+1),fill=(255,255,255),font=F(16),anchor='mm');d.text((1576,32+i*52),n[:1].upper()+n[1:],fill=(240,240,235),font=F(22))
d.text((1530,1400),'rouge : scènes de guerre',fill=(255,140,130),font=F(20));d.text((1530,1432),'vert : cachettes',fill=(130,230,170),font=F(20));c.save(D+'carte.jpg',quality=86)
h=p.height*1500//W;z=Image.new('RGB',(1500,h+1080));z.paste(p.resize((1500,h)),(0,0));z.paste(c.resize((1500,1071)),(0,h+6));z.save(D+'essai/tout.jpg',quality=84);print('PLANCHE',z.size)
CA=json.load(open(S+'campagne/donnees/places.json'));print('au plus pres de la campagne',min((round(math.hypot(q[1]-c_['x'],q[2]-c_['y'])),q[0],c_['nom']) for q in L for c_ in CA),'| au plus loin du centre',max((round(math.hypot(q[1]-120,q[2]-50)),q[0]) for q in L))
