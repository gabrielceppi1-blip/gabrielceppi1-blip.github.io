import sys; sys.path.insert(0,'/tmp/claude-0/s/676820219990/scratchpad/v25/corps/outils')
from PIL import Image,ImageDraw,ImageFont
import os,glob
C='/tmp/claude-0/s/676820219990/scratchpad/v25/corps/';V='/tmp/claude-0/s/676820219990/scratchpad/v25/vues/'
FO=[f for f in ('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf','/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf') if os.path.exists(f)] or glob.glob('/usr/share/fonts/**/*Bold.ttf',recursive=True)
ft=lambda t:ImageFont.truetype(FO[0],t);R=lambda n:Image.open(C+f'rendus/{n}.png').convert('RGB')
NOMS={'1':'Athlétique','2':'Lourd','3':'Sculpté','4':'Rocketbox','5':'Sculpté costaud'};SRC={'1':'MakeHuman, CC0','2':'MakeHuman, CC0','3':'Blender Studio, CC0','4':'Microsoft Rocketbox, MIT','5':'Blender Studio + MakeHuman, CC0'}
def txt(d,x,y,t,s,c=(245,246,240)): d.text((x,y),t,font=ft(s),fill=c,stroke_width=max(1,s//14),stroke_fill=(35,42,36))
if sys.argv[1]=='lignes':
    for s,f in(('h','hommes'),('f','femmes')):
        W=Image.new('RGB',(1920,1360+430),(70,84,74));W.paste(R('ligne_'+s),(0,0));W.paste(R('lignedos_'+s),(0,680));d=ImageDraw.Draw(W)
        for i in range(6):
            x=i*320+12
            if i==0: txt(d,x,12,'Actuel',52)
            else: txt(d,x,2,str(i),92);txt(d,x+70,20,NOMS[str(i)],25);txt(d,x+70,52,SRC[str(i)].split(',')[0] if i!=5 else 'mélange 2 + 3',19)
            v=R(f'visage_act_{s}' if i==0 else f'{i}{s}_visage').resize((320,317)).crop((0,0,320,317));W.paste(v,(i*320,1360))
        b=W.crop((0,0,1920,1677));b.save(V+f+'.jpg',quality=90);print(f,b.size)
else:
    for k in sys.argv[1:]:
        W=Image.new('RGB',(1920,100+2*1380),(58,70,61));d=ImageDraw.Draw(W);txt(d,20,2,k,80);txt(d,100,12,NOMS[k],44);txt(d,100,62,SRC[k],24);y=100
        for s,H in(('h','Homme 1,82 m'),('f','Femme 1,72 m')):
            x=0
            for n,t in(('face',H),('profil','Profil'),('dos','Dos')): W.paste(R(f'{k}{s}_{n}'),(x,y));txt(d,x+10,y+8,t,26);x+=384
            W.paste(R(f'{k}{s}_visage'),(x,y));txt(d,x+10,y+8,'Visage',26);y+=760;x=0
            for n,t in(('accroupi','Accroupi'),('genou','Genou levé, torse tourné'),('leves','Bras levés'),('plie','Coude plié à 130°')): W.paste(R(f'{k}{s}_{n}'),(x,y));txt(d,x+10,y+8,t,24);x+=384
            W.paste(R(f'{k}{s}_ouverte'),(x,y));W.paste(R(f'{k}{s}_poing'),(x,y+310));txt(d,x+10,y+8,'Main ouverte',24);txt(d,x+10,y+318,'Poing fermé',24);y+=620
        W.save(V+f'candidat_{k}.jpg',quality=88);print(k,W.size)
