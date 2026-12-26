"""signes.py : data/m2_signes_col.webp = l'image des enseignes avec les noms de Montambre 2 (la recette de carte/neuf/ile27.js, signes27, faite une fois ici au lieu de l'etre dans la page)."""
import os
from PIL import Image,ImageDraw,ImageFont
S='/tmp/claude-0/s/676820219990/scratchpad/';D=S+'v27/v27/data/'
f=[d+'ind_signes_col.webp' for d in(S+'plus26/',S+'plus25/',S+'v26/lieux/modeles/',S+'v27/lieux2/images/') if os.path.exists(d+'ind_signes_col.webp')][0]
im=Image.open(f).convert('RGB');k=im.width/2048;F='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf';x=ImageDraw.Draw(im,'RGBA')
for a,b,n,s,c,e in((0,0,'ACIÉRIE BRAISE-NOIRE','fonderie · laminage · forge','#2b4a5c','#ece5d2'),(1,0,'PORT-ROUILLE','capitainerie · bureau des quais','#24505a','#ece5d2'),(1,2,'TRANSIT DU PORT','quais 1 à 3','#d9d3c1','#24324a'),(1,3,'FORT-SILENCE','3e bataillon de montagne','#39482c','#e4dcc2')):
    X,Y,L,H=(a*1024+190)*k,(b*192+26)*k,790*k,140*k;h=lambda q,al=255:tuple(int(q[i:i+2],16) for i in(1,3,5))+(al,)
    x.rectangle([X,Y,X+L,Y+H],fill=h(c,240))
    for i in range(90): r=(i*7919%97)/97;q=(i*104729%89)/89;x.rectangle([X+r*L*.97,Y+q*H*.96,X+r*L*.97+(4+i%17)*k,Y+q*H*.96+(2+i%5)*k],fill=((0,0,0) if i&1 else (255,255,255))+(24,))
    t=86
    while ImageFont.truetype(F,max(6,int(t*k))).getlength(n)>L*.96: t-=3
    x.text((X+L/2,Y+H*.40),n,font=ImageFont.truetype(F,max(6,int(t*k))),fill=h(e),anchor='mm');x.text((X+L/2,Y+H*.84),s,font=ImageFont.truetype(F,max(6,int(32*k))),fill=h(e),anchor='mm')
    for i in range(26): u=X+((i*7919+31)%101)/101*L;v=Y+((i*6151+7)%83)/83*H;r=(1.5+i%5)*k;x.ellipse([u-r,v-r,u+r,v+r],fill=(91,50,24,89))
im.save(D+'m2_signes_col.webp',quality=86,method=6);print(f,im.size,os.path.getsize(D+'m2_signes_col.webp'))
im.resize((900,int(900*im.height/im.width))).save(S+'v27/v27/vues/signes.jpg',quality=80)
