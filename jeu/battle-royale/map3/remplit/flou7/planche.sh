#!/bin/bash
# planche.sh : avant / apres (avant/pret et essai/pret) -> planche.jpg
cd $(dirname $(realpath $0)); PY=/tmp/claude-0/s/676820219990/scratchpad/blender/env/bin/python
V="rp_camion_citerne:-50:12:9:0,0,1.35:36 rp_camion_citerne:0:4:4.6:0,.2,1.5:26 rp_camion_bache:-50:12:9:0,0,1.5:36 rp_camion_bache:-25:5:4.4:0,-1.9,1.1:26 rp_camion_fret:130:12:9:0,0,1.5:36 rp_camion_fret:0:4:4.6:0,1,1.8:26 gu_camion_b:-50:12:9:0,0,1.5:36 gu_camion_b:-80:4:4:1.8,-.4,1.1:26 tf_conteneur_bleu:-55:12:8.5:0,0,1.2:36 tf_conteneur_bleu:-90:0:2.8:.6,-1,1.35:26"
export L=460 HT=400 COL=10 E=28; $PY -W ignore rendu6.py avant/pret img/pa.jpg $V >/dev/null 2>&1; $PY -W ignore rendu6.py essai/pret img/pb.jpg $V >/dev/null 2>&1
W="rp_camion_citerne:-50:12:9:0,0,1.35:36 nu_distrib:-125:8:3.7:0,0,.95:42"; export CO=far; $PY -W ignore rendu6.py avant/pret img/la.jpg $W >/dev/null 2>&1; $PY -W ignore rendu6.py essai/pret img/lb.jpg $W >/dev/null 2>&1
$PY - <<'Q'
from PIL import Image,ImageDraw,ImageFont
a,b,c,d=[Image.open('img/%s.jpg'%x) for x in('pa','pb','la','lb')];W,H=460,400;f=ImageFont.truetype('/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf',19);G=Image.new('RGB',(W*4,(H+26)*6),'white');D=ImageDraw.Draw(G)
T=['CAMION-CITERNE','CAMION BACHE','CAMION DE BOISSONS','CAMION MILITAIRE','CONTENEUR']
R=[[(a,2*i,n+' avant'),(b,2*i,n+' apres'),(a,2*i+1,'de pres, avant'),(b,2*i+1,'de pres, apres')] for i,n in enumerate(T)]+[[(c,0,'CITERNE de loin, avant'),(d,0,'de loin, apres'),(c,1,'DISTRIBUTEUR de loin, avant'),(d,1,'de loin, apres')]]
for i,r in enumerate(R):
    for k,(im,j,t) in enumerate(r): G.paste(im.crop((j*W,0,j*W+W,H)),(k*W,i*(H+26)+26));D.text((k*W+6,i*(H+26)+3),t,font=f,fill='black')
G.save('planche.jpg',quality=86)
Q
