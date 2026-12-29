import json,numpy as np
from PIL import Image,ImageDraw
S='/tmp/claude-0/s/676820219990/scratchpad/equipes/';W=json.load(open(S+'final/etat/pret/m2_reseau.json'))['W'];L=[('entree_19_3',-174,-312),('entree_4_2',607,586),('entree_21_2',575,-260),('rue_10',480,270),('entree_14_2',440,147),('entree_21_3',620,-168),('entree_22_1',273,-615),('entree_4_1',757,463)]
Z=4.5;I=Image.new('RGB',(1720,860),(120,150,90));d=ImageDraw.Draw(I)
for k,(n,cx,cy) in enumerate(L):
    ox,oy=(k%4)*430,(k//4)*430;J=Image.new('RGB',(428,428),(110,140,85));e=ImageDraw.Draw(J)
    for w in W:
        p=np.array(w['P'])*[1,-1];p=[(214+(x-cx)*Z,214-(y-cy)*Z) for x,y in p]
        if not any(-80<a<510 and -80<b<510 for a,b in p): continue
        c=(40,40,40) if w['genre']=='rail' else (225,60,40) if w['nom']==n else (250,225,150) if w['nom'].startswith(('entree','rue')) else (235,235,235)
        e.line(p,fill=c,width=int(w['l']*Z*.8),joint='curve')
    e.text((8,8),n,fill=(0,0,0));I.paste(J,(ox,oy))
I.save('entrees.png')
