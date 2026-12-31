#!/bin/bash
# planche.sh : avant / apres des quatre objets, entiers puis a 2 m -> planche.jpg (avant = final/etat/pret en lecture, apres = essai/pret)
cd $(dirname $(realpath $0)); mkdir -p img; PY=/tmp/claude-0/s/676820219990/scratchpad/blender/env/bin/python; A=../../final/etat/pret
V="id_phare:-60:8:50:0,0,15.3:42 id_phare:-60:0:6.2:0,0,1.9:28 rp_cuve_gaz:-62:16:10:0,0,1.6:38 rp_cuve_gaz:-80:6:3.4:-.9,-.5,1.9:26 nu_distrib:-125:8:3.7:0,0,.95:42 nu_distrib:-90:0:2.4:.05,0,1.2:36 vd_citerne:-60:12:20.5:0,0,1.6:38 vd_citerne:-68:6:3:5.2,-1,1.6:26"
export L=460 HT=400 COL=8 E=32; $PY -W ignore rendu6.py $A img/pa.jpg $V >/dev/null 2>&1; $PY -W ignore rendu6.py essai/pret img/pb.jpg $V >/dev/null 2>&1
$PY - <<'P'
from PIL import Image,ImageDraw,ImageFont
a,b=Image.open('img/pa.jpg'),Image.open('img/pb.jpg');W,H=460,400;f=ImageFont.truetype('/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf',19);G=Image.new('RGB',(W*4,(H+26)*4),'white');D=ImageDraw.Draw(G)
T=[('PHARE','13 points par metre','341'),('CUVE A GAZ','21','519'),('DISTRIBUTEUR','13','531'),('CITERNE','17','405 (cabine 105)')]
for i,(n,p,q) in enumerate(T):
    for k,(im,j,t) in enumerate(((a,2*i,n+' avant'),(b,2*i,n+' apres'),(a,2*i+1,'de pres, avant : '+p),(b,2*i+1,'de pres, apres : '+q))): G.paste(im.crop((j*W,0,j*W+W,H)),(k*W,i*(H+26)+26));D.text((k*W+6,i*(H+26)+3),t,font=f,fill='black')
G.save('planche.jpg',quality=88)
P
