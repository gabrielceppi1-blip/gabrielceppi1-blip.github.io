"""plan.py : plan.jpg, le plan vu du dessus pour le joueur (telephone)"""
import json,math,numpy as np
from PIL import Image,ImageDraw
from fond import fond,police,XA,YB
k=1.;I,d,q,PL=fond(k);f=json.load(open('ligne.json'));L=np.array(f['voie']);V=np.load('base_train.npz')['V'];Q=json.load(open('liste.json'))['ancienne_voie_quittee']
RO,NO,BL=(226,30,36,255),(25,28,34,255),(255,255,255,255);ol=max(Q,key=lambda v:v[1]-v[0]);P=[q(*p) for p in V[ol[0]:ol[1],:2]]
for i in range(0,len(P)-9,16): d.line(P[i:i+9],fill=(70,70,74,255),width=7)
P=[q(*p) for p in L[:,:2]];d.line(P,fill=BL,width=17,joint='curve');d.line(P,fill=RO,width=11,joint='curve')
for a,b in f['tunnels']:
    d.line(P[a:b],fill=NO,width=19,joint='curve')
    for i in range(a+6,b-6,16): d.line(P[i:i+8],fill=(255,214,60,255),width=8)
g={n for n,_,_ in f['gares']}
for n,x,y in PL['noms']:
    v=next((z for z in PL['quartiers'] if z['nom']==n),None);a,b=q(x,y);b-=(16 if n=='GARE-MINUIT' else 0);d.text((a,b),n,fill=NO if v else (60,60,60),font=police(25 if v else 15),anchor='mm',stroke_width=4 if v else 3,stroke_fill=BL)
for i,(n,s,_) in enumerate(f['gares']):
    x,y=P[s];d.ellipse((x-25,y-25,x+25,y+25),fill=BL);d.ellipse((x-21,y-21,x+21,y+21),fill=RO);d.text((x,y),str(i+1),fill=BL,font=police(29),anchor='mm')
W=1500;x0=int((I.width-W)/2)-20;M=I.crop((130,20,130+W,1520));F=Image.new('RGB',(W,1500+110+420),(247,245,240));F.paste(M,(0,110));e=ImageDraw.Draw(F)
e.text((40,55),'LA NOUVELLE LIGNE DE TRAIN',fill=NO[:3],font=police(52),anchor='lm')
y=1640
for i,(n,s,_) in enumerate(f['gares']):
    c,l=divmod(i,3);x=40+c*490;yy=y+l*62;e.ellipse((x,yy,x+44,yy+44),fill=RO[:3]);e.text((x+22,yy+22),str(i+1),fill=(255,255,255),font=police(26),anchor='mm');e.text((x+58,yy+22),n+(' (départ)' if i==0 else ' (arrivée)' if i==len(f['gares'])-1 else ''),fill=NO[:3],font=police(30),anchor='lm')
y=1870;e.line((40,y,120,y),fill=RO[:3],width=12);e.text((140,y),'le train, aller et retour (%s km)'%('%.1f'%(f['long']/1000)).replace('.',','),fill=NO[:3],font=police(28),anchor='lm')
e.line((790,y,870,y),fill=NO[:3],width=20);[e.line((796+j*18,y,804+j*18,y),fill=(255,214,60),width=8) for j in range(4)];e.text((890,y),'tunnel (%d)'%len(f['tunnels']),fill=NO[:3],font=police(28),anchor='lm')
y=1940;[e.line((40+j*28,y,56+j*28,y),fill=(70,70,74),width=8) for j in range(3)];e.text((140,y),"ancienne voie : plus de train, wagons abandonnés et herbe",fill=NO[:3],font=police(28),anchor='lm')
F.save('plan.jpg',quality=88);print(F.size)
