"""vue.py x,y[,nom] … : les voies et les objets vus du ciel, 44 m de cote, en une planche"""
import sys,json,os
from PIL import Image,ImageDraw
import numpy as np
from voies_t import voies
E='essai/';V,M=voies(E+'pret/');I=json.load(open(E+'pret/m2_carte.json'))['inst'];FI={(o[0],o[1],o[2]):o for o in json.load(open('apres.json'))};CO={'chaussee':(90,90,95),'bordure':(210,205,190),'dalle':(170,165,150),'marquage':(255,255,255),'ballast':(140,110,80),'rail_loin':(60,40,30),'platelage':(150,110,60)}
W=json.load(open(E+'data/m2_reseau.json'))['W'];S=420;R=float(os.environ.get('R',22));A=[a.split(',') for a in sys.argv[1:]];nc=min(4,len(A));im=Image.new('RGB',(nc*S,-(-len(A)//nc)*S),(96,120,70));d=ImageDraw.Draw(im)
for k,a in enumerate(A):
    x,y=float(a[0]),float(a[1]);t=Image.new('RGB',(S,S),(96,120,70));g=ImageDraw.Draw(t);px=lambda p:[((q[0]-x+R)/2/R*S,(R-q[1]+y)/2/R*S) for q in p];b=(V[:,:,0].min(1)<x+R)&(V[:,:,0].max(1)>x-R)&(V[:,:,1].min(1)<y+R)&(V[:,:,1].max(1)>y-R)
    for m,c in CO.items():
        for T in V[b&(M==m)]: g.polygon(px(T),fill=c)
    for w in W:
        P=[(p[0],-p[1]) for p in w['P'] if abs(p[0]-x)<R+3 and abs(-p[1]-y)<R+3]
        if len(P)>1: g.line(px(P),fill=(230,60,40) if not w['rail'] else (40,40,200),width=1);g.text(px(P[len(P)//2:])[0],w['nom'],fill=(255,240,0))
    for (n,u,v),o in FI.items():
        if abs(u-x)<R and abs(v-y)<R and o[8]>.4 and max(o[6:8])<14:
            c,s=np.cos(np.radians(o[4])),np.sin(np.radians(o[4]));h=[(u+i*c-j*s,v+i*s+j*c) for i,j in((-o[6]/2,-o[7]/2),(o[6]/2,-o[7]/2),(o[6]/2,o[7]/2),(-o[6]/2,o[7]/2))];g.polygon(px(h),outline=(200,0,200))
    g.text((4,4),','.join(a),fill=(255,255,255));im.paste(t,(k%nc*S,k//nc*S))
im.save('vue.png')
