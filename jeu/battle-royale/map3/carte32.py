"""carte32.py : la carte de la V3.2 (map serree) pour le joueur (noms, cercle, surprises numerotees) -> carte32.jpg"""
import json,math
from PIL import Image,ImageDraw,ImageFont
S='/tmp/claude-0/s/676820219990/scratchpad/equipes/';F=S+'final/etat/data/';P=json.load(open(F+'m2_placements.json'));W=1700;im=Image.open(F+'m2_plan.webp').convert('RGB').resize((W*2560//1900,)*2,Image.LANCZOS);k=im.width/2560
x0,y0=int((165-950+1280)*k),int((1280-70-950)*k);im=im.crop((x0,y0,x0+W,y0+W));q=lambda x,y:((x+1280)*k-x0,(1280-y)*k-y0);o=Image.new('L',im.size,120);d=ImageDraw.Draw(o);c=q(165,70);r=822*k;d.ellipse((c[0]-r,c[1]-r,c[0]+r,c[1]+r),fill=0);im.paste(Image.new('RGB',im.size,(10,24,40)),(0,0),o);d=ImageDraw.Draw(im);d.ellipse((c[0]-r,c[1]-r,c[0]+r,c[1]+r),outline=(255,255,255),width=4)
fo=lambda s:ImageFont.truetype('/usr/share/fonts/opentype/inter/InterDisplay-Bold.otf',s);Gd={n['nom'] for n in P['quartiers'] if not n.get('petit')};NV={'LE LAC','LES GÉANTES','LE VIEIL AQUEDUC',"L'OBSERVATOIRE",'LE GRAND ÉCRAN'}
SU=[('Bateau échoué',-528,-160),('Cabane dans les arbres',685,-273),('Campement',-298,-284),('Montgolfière',634,164),('Cave secrète',520,-790),('Abri en forêt',-292,646),('Avion cassé',-645,-104),('Bunker',-395,340),('Petite station',929,-383),('Station du dépanneur',-244,787),('Arrêt de bus et cabanons','','')]
import sys;sys.path.insert(0,S+'serre');import tisse as TS
SU=[(n,*(map(float,TS.T(x,y)) if x!='' else (x,y))) for n,x,y in SU]
for n,x,y in [(a,b,c+(42 if a=='LE POTAGER' else 0)) for a,b,c in P['noms']]:
    g=n in Gd;v=n in NV;d.text(q(x,y),n,font=fo(30 if g else 23),fill=(255,222,89) if v else (255,255,255),stroke_width=4,stroke_fill=(16,30,44),anchor='mm')
for i,(n,x,y) in enumerate(SU):
    if x=='': continue
    a,b=q(x,y);d.ellipse((a-17,b-17,a+17,b+17),fill=(214,60,48),outline=(255,255,255),width=3);d.text((a,b),str(i+1),font=fo(21),fill=(255,255,255),anchor='mm')
L=[(i,n) for i,(n,x,_) in enumerate(SU) if x!=''];h=60;B=Image.new('RGB',(W,W+2*h+30),(18,30,42));B.paste(im,(0,0));d=ImageDraw.Draw(B)
for j,(i,n) in enumerate(L):
    x,y=30+(j%5)*335,W+42+(j//5)*h;d.ellipse((x,y-17,x+34,y+17),fill=(214,60,48));d.text((x+17,y),str(i+1),font=fo(21),fill=(255,255,255),anchor='mm');d.text((x+44,y),n,font=fo(25),fill=(255,255,255),anchor='lm')
B.save(S+'final/carte32.jpg',quality=88);print(B.size)
