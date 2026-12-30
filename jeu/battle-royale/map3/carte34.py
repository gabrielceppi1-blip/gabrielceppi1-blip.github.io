"""carte32.py : la carte de la V3.2 (map serree) pour le joueur (noms, cercle, surprises numerotees) -> carte32.jpg"""
import json,math
from PIL import Image,ImageDraw,ImageFont
S='/tmp/claude-0/s/676820219990/scratchpad/equipes/';F=S+'final/etat/data/';P=json.load(open(F+'m2_placements.json'));W=1700;im=Image.open(F+'m2_plan.webp').convert('RGB').resize((W*2560//1900,)*2,Image.LANCZOS);k=im.width/2560
x0,y0=int((165-950+1280)*k),int((1280-70-950)*k);im=im.crop((x0,y0,x0+W,y0+W));q=lambda x,y:((x+1280)*k-x0,(1280-y)*k-y0);o=Image.new('L',im.size,120);d=ImageDraw.Draw(o);c=q(165,70);r=822*k;d.ellipse((c[0]-r,c[1]-r,c[0]+r,c[1]+r),fill=0);im.paste(Image.new('RGB',im.size,(10,24,40)),(0,0),o);d=ImageDraw.Draw(im);d.ellipse((c[0]-r,c[1]-r,c[0]+r,c[1]+r),outline=(255,255,255),width=4)
fo=lambda s:ImageFont.truetype('/usr/share/fonts/opentype/inter/InterDisplay-Bold.otf',s);Gd={n['nom'] for n in P['quartiers'] if not n.get('petit')};NV={'LE LAC','LES GÉANTES','LE VIEIL AQUEDUC',"L'OBSERVATOIRE",'LE GRAND ÉCRAN'}
SU=[('Bateau échoué',-528,-160),('Cabane dans les arbres',685,-273),('Campement',-298,-284),('Montgolfière',634,164),('Cave secrète',520,-790),('Abri en forêt',-292,646),('Avion cassé',-645,-104),('Bunker',-395,340),('Petite station',929,-383),('Station du dépanneur',-244,787),('Arrêt de bus et cabanons','','')]
import sys;sys.path.insert(0,S+'serre');import tisse as TS
SU=[(n,*(map(float,TS.T(x,y)) if x!='' else (x,y))) for n,x,y in SU]
G=dict((n,(x,y)) for n,x,y in SU if x!='')
SU=[('Métro (entrée 1)',26,190),('Métro (entrée 2)',-57,248),('Grande antenne',333,-521),('Phare',-541,-180),('Trois éoliennes',51,764),('Train tombé du pont',282,462),('Canon géant',600,-45),('Sous-marin échoué',262,-716),('Tour en ruine',714,219),('Ange de pierre',-128,190),('Bombe géante',55,11),('Péniche en travers',-130,-185),('Montagne, camping',-507,417),('Montagne, chalet',903,344),('Bois de la Douce',-575,300),('Bois des Guetteurs',795,-170),('Cabane perchée',*G['Cabane dans les arbres']),('Montgolfière',*G['Montgolfière']),('Avion cassé',*G['Avion cassé']),('Bunker',*G['Bunker'])]
STA=[(-217,744),(-389,-500),(875,-268),(143,-557),(-187,-262),(128,-217),(-217,160),(281,-16)]
for x,y in STA:
    a,b=q(x,y);d.rounded_rectangle((a-15,b-15,a+15,b+15),7,fill=(38,120,70),outline=(255,255,255),width=3);d.text((a,b),'S',font=fo(20),fill=(255,255,255),anchor='mm')
V=[q(p[0],p[1]) for p in P['rail']['voie']];LT=[(780,938),(2140,2258)]      # le train (V3.7) : pointilles sous terre
for l,f in((9,(20,24,30)),(5,(255,255,255))):
    for i in range(0,len(V)-6,6):
        if not any(u<i<v for u,v in LT) or i%24<12: d.line([V[i],V[i+6]],fill=f,width=l)
for g in P['rail']['gares']: a,b=q(g['x'],g['y']);d.rounded_rectangle((a-15,b-15,a+15,b+15),7,fill=(36,92,190),outline=(255,255,255),width=3);d.text((a,b),'G',font=fo(20),fill=(255,255,255),anchor='mm')
for n in P['inst']:      # les grands panneaux ou l'on monte (V3.7)
    if n.startswith('r3_pub'):
        for w in P['inst'][n]: a,b=q(w[0],w[1]);d.rectangle((a-16,b-10,a+16,b+10),fill=(240,176,48),outline=(255,255,255),width=2);d.text((a,b),'PUB',font=fo(13),fill=(20,24,30),anchor='mm')
for n,x,y in [(a,b,c+(42 if a=='LE POTAGER' else 0)) for a,b,c in P['noms']]:
    g=n in Gd;v=n in NV;d.text(q(x,y),n,font=fo(30 if g else 23),fill=(255,222,89) if v else (255,255,255),stroke_width=4,stroke_fill=(16,30,44),anchor='mm')
for i,(n,x,y) in enumerate(SU):
    if x=='': continue
    a,b=q(x,y);d.ellipse((a-17,b-17,a+17,b+17),fill=(214,60,48),outline=(255,255,255),width=3);d.text((a,b),str(i+1),font=fo(21),fill=(255,255,255),anchor='mm')
L=[(i,n) for i,(n,x,_) in enumerate(SU) if x!=''];h=60;B=Image.new('RGB',(W,W+5*h+30),(18,30,42));B.paste(im,(0,0));d=ImageDraw.Draw(B)
for j,(i,n) in enumerate(L):
    x,y=30+(j%5)*335,W+42+(j//5)*h;d.ellipse((x,y-17,x+34,y+17),fill=(214,60,48));d.text((x+17,y),str(i+1),font=fo(21),fill=(255,255,255),anchor='mm');d.text((x+44,y),n,font=fo(25),fill=(255,255,255),anchor='lm')
x,y=30,W+42+4*h;d.rounded_rectangle((x+2,y-15,x+32,y+15),7,fill=(38,120,70),outline=(255,255,255),width=2);d.text((x+17,y),'S',font=fo(20),fill=(255,255,255),anchor='mm');d.text((x+44,y),'Station-service (8), on y répare sa voiture',font=fo(25),fill=(255,255,255),anchor='lm')
x+=640;d.rectangle((x+1,y-10,x+33,y+10),fill=(240,176,48),outline=(255,255,255),width=2);d.text((x+17,y),'PUB',font=fo(13),fill=(20,24,30),anchor='mm');d.text((x+44,y),'Grand panneau où l’on monte (14)',font=fo(25),fill=(255,255,255),anchor='lm')
x+=560;d.rounded_rectangle((x+2,y-15,x+32,y+15),7,fill=(36,92,190),outline=(255,255,255),width=2);d.text((x+17,y),'G',font=fo(20),fill=(255,255,255),anchor='mm');d.text((x+44,y),'Gare du train (9)',font=fo(25),fill=(255,255,255),anchor='lm')
B.save(S+'final/carte32.jpg',quality=88);print(B.size)
