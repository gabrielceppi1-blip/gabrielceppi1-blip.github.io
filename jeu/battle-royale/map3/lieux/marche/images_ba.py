"""images_ba.py : toile rayee rouge et creme, marchandises (64 carres de couleur), eau, enseignes et cadran -> pret/ba_*.webp. Tout est dessine ici ; les autres images viennent de la ferme et du kit batir (noms bo_*, im_*)."""
import numpy as np,math,os
from PIL import Image,ImageDraw,ImageFont
S='/tmp/claude-0/s/676820219990/scratchpad/equipes/';D=S+'marche/';O=D+'pret/';rg=np.random.default_rng(7)
def sort(a,f,q=86): Image.fromarray(np.clip(a,0,255).astype('u1')).save(O+f,quality=q,method=5)
def doux(t,s): z=np.fft.ifft2(np.fft.fft2(rg.normal(0,1,(t,t)))*np.exp(-((np.fft.fftfreq(t)[:,None]**2+np.fft.fftfreq(t)[None]**2)*(s*s*20)))).real;return z/z.std()
VERT,CRE,ROUG=(38,74,56),np.array((238,226,198),'f4'),np.array((176,50,42),'f4')
# toile : 10 bandes sur 2 m, trame fine, un peu passee
t=1024;xx=(np.arange(t)[None]+.5)/t*10;k=np.floor(xx).astype(int)%2;f=xx-np.floor(xx);yy=np.arange(t)[:,None]
c=np.where(k[...,None]==0,ROUG,CRE)*np.ones((t,t,1),'f4');tr=1+.02*np.sin(np.arange(t)[None]*math.pi/2)+.02*np.sin(yy*math.pi/2);cout=1-.12*np.exp(-(np.minimum(f,1-f)/.02)**2);sort(c*(tr*cout*(1+.03*doux(t,40)+.02*doux(t,8)))[...,None],'ba_toile_col.webp')
# marchandises : 8 x 8 carres de 128 points ; l'ordre est celui de CASES dans bat_ba.py
CASES=dict(pomme=(186,40,34),verte=(142,172,62),orange=(232,128,30),citron=(238,204,66),tomate=(206,52,36),poire=(196,186,84),salade=(110,152,62),carotte=(224,112,40),
 pain=(202,146,82),croute=(166,104,52),brioche=(216,158,74),farine=(228,208,172),glace=(226,240,246),argent=(150,164,174),saumon=(226,122,96),bleute=(122,136,144),
 feuille=(74,118,56),rose=(226,120,140),blanc=(246,242,232),jaune=(242,202,62),rouge=(204,42,46),orangef=(238,140,50),ciel=(140,176,214),creme=(238,224,190),
 viande=(168,52,50),jambon=(214,136,122),gras=(238,214,196),saucisse=(150,72,56),boite_r=(178,52,44),boite_v=(52,96,72),boite_c=(230,214,176),boite_b=(74,108,144),
 livre=(120,66,48),livre2=(52,82,70),dore=(196,150,70),cuivre=(184,104,62),porcelaine=(236,236,230),faience=(92,130,170),bois=(168,122,76),bois2=(120,80,48),
 osier=(196,158,104),zinc=(158,168,170),caisse=(202,164,110),noir=(60,60,58))
A=np.zeros((1024,1024,3),'f4')+200;yy,xx=np.mgrid[0:128,0:128].astype('f4')/128
for i,(n,co) in enumerate(CASES.items()):
    g=doux(128,2.2)*.035+doux(128,9)*.05;b=np.array(co,'f4')*(1+g)[...,None]
    if n in('pomme','tomate','poire'): b=b*(1-.25*np.exp(-(yy/.12)**2))[...,None]+np.array((214,170,70),'f4')*(.35*np.clip(doux(128,6)-.6,0,1))[...,None]
    if n in('pain','croute','brioche'): z=np.clip(np.sin(xx*math.pi*10)-.55,0,1)*2;b=b*(1-.22*z[...,None])+np.array((240,214,160),'f4')*(.22*z)[...,None];b*=(1.08-.3*yy)[...,None]
    if n in('argent','bleute','saumon'): z=(np.sin(xx*64)*np.sin(yy*64))*.06;b=b*(1+z)[...,None];b=b*(.78+.55*yy)[...,None]
    if n=='viande': b=b+np.array((238,206,190),'f4')*(.5*np.clip(np.sin(xx*30+doux(128,8)*1.6)-.75,0,1))[...,None]
    if n in('caisse','bois','bois2','osier'): b=b*(1+.08*np.sin(yy*52+doux(128,10)))[...,None]
    if n=='salade': b=b*(1+.18*np.sin(xx*50+doux(128,8)*2))[...,None]
    y,x=i//8*128,i%8*128;A[y:y+128,x:x+128]=b
sort(A,'ba_prod_col.webp',88);open(D+'donnees/cases_ba.py','w').write('CASES='+repr({n:i for i,n in enumerate(CASES)})+'\n')
t=512;sort(np.array((92,150,160),'f4')*(1+.07*doux(t,9)+.05*doux(t,3))[...,None],'ba_eau_col.webp',80)
# tuiles de la ferme, terre cuite passee
q=np.asarray(Image.open(S+'ferme/pret/bo_tui_col.webp').convert('RGB'),'f4');l=q@np.array([.3,.59,.11],'f4');l=np.clip(l/l.mean(),.5,1.4)**.85;m=np.clip(q/q.reshape(-1,3).mean(0),.7,1.35);sort(np.array((160,108,86),'f4')*l[...,None]*(.8+.2*m),'ba_tui_col.webp')
# carrelage : 8 x 8 carreaux de 40 cm, creme et vert, un peu uses
t=1024;yy,xx=(np.mgrid[0:t,0:t]+.5)/128;k=(np.floor(xx)+np.floor(yy))%2;f=np.minimum(np.minimum(xx%1,1-xx%1),np.minimum(yy%1,1-yy%1));v=(1+rg.uniform(-.05,.05,(8,8)))[np.floor(yy).astype(int),np.floor(xx).astype(int)]
c=np.where(k[...,None]==0,np.array((226,214,186),'f4'),np.array((92,122,100),'f4'))*(v*(1-.4*np.exp(-(f/.012)**2))*(1+.03*doux(t,20)+.02*doux(t,4)))[...,None];sort(c,'ba_damier_col.webp')
# enseignes : fond creme, lettres vert bouteille, filet ; cadran
B=np.zeros((2048,2048,3),'f4')+CRE;B*=(1+.018*doux(2048,30)+.012*doux(2048,4))[...,None];B[1980:2044]=VERT;im=Image.fromarray(np.clip(B,0,255).astype('u1'));d=ImageDraw.Draw(im);F='/usr/share/fonts/truetype/liberation/LiberationSerif-Bold.ttf'
CEL={'raie':(0,1980,2048,64)};T=dict(nom=('BONNE-AFFAIRE',0,0,2048,300),cafe=('CAFÉ DE LA HALLE',0,300,2048,300),bouch=('BOUCHERIE · ÉPICERIE',0,600,2048,300),fruit=('FRUITS',0,900,1024,200),pain=('PAIN',1024,900,1024,200),fleur=('FLEURS',0,1100,1024,200),poisson=('POISSONS',1024,1100,1024,200),broc=('BROCANTE',0,1300,1024,200))
for k_,(s,x0,y0,w_,h_) in T.items():
    CEL[k_]=(x0,y0,w_,h_);m=8;d.rectangle((x0+m,y0+m,x0+w_-m-1,y0+h_-m-1),outline=VERT,width=m);d.rectangle((x0+m*3,y0+m*3,x0+w_-m*3-1,y0+h_-m*3-1),outline=(176,136,70),width=4);z=h_
    while True:
        fo=ImageFont.truetype(F,z);q=d.textbbox((0,0),s,font=fo)
        if q[2]-q[0]<w_*.84 and q[3]-q[1]<h_*.58: break
        z-=3
    d.text((x0+w_/2-(q[0]+q[2])/2,y0+h_/2-(q[1]+q[3])/2),s,font=fo,fill=VERT)
CEL['heure']=(1224,1400,480,480);cx,cy,r=1464,1640,236;d.rectangle((1224,1400,1703,1879),fill=(246,240,222));d.ellipse((cx-r+6,cy-r+6,cx+r-6,cy+r-6),outline=VERT,width=8);fo=ImageFont.truetype(F,50)
for i in range(60): a=i*math.pi/30;q=r-20 if i%5 else r-34;d.line((cx+q*math.sin(a),cy-q*math.cos(a),cx+(r-10)*math.sin(a),cy-(r-10)*math.cos(a)),fill=VERT,width=3 if i%5 else 9)
for i,s in enumerate(('XII','I','II','III','IIII','V','VI','VII','VIII','IX','X','XI')): a=i*math.pi/6;q=d.textbbox((0,0),s,font=fo);d.text((cx+(r-66)*math.sin(a)-(q[0]+q[2])/2,cy-(r-66)*math.cos(a)-(q[1]+q[3])/2),s,font=fo,fill=VERT)
for a,l,w_ in((math.radians(305),104,17),(math.radians(60),158,11)): d.line((cx-24*math.sin(a),cy+24*math.cos(a),cx+l*math.sin(a),cy-l*math.cos(a)),fill=(30,34,32),width=w_)
d.ellipse((cx-13,cy-13,cx+13,cy+13),fill=(30,34,32));im.save(O+'ba_lettres_col.webp',quality=88,method=5);open(D+'donnees/lettres_ba.py','w').write('CEL='+repr(CEL)+'\n');print('images faites',sum(os.path.getsize(O+f) for f in os.listdir(O))//1024,'Ko',len(CASES))
