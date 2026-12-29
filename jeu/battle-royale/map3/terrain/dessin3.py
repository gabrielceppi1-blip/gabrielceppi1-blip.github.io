"""dessin3.py : PLAN3.jpg, le plan que le joueur regarde (2000 x 2000)"""
from plan3 import *;from PIL import Image,ImageDraw,ImageFont,ImageFilter
from scipy import ndimage as nd
T=ICI+'../travail/';H=np.load(T+'H0.npy');Z=dict(np.load(T+'champs.npz'));K=2;MINI=len(__import__('sys').argv)>1;x0,y0,W=(-1280,-1280,2560) if MINI else (-1215,-1130,2330);k=(1 if MINI else 2800/2330);p=lambda x,y:((x-x0)*k,(W-(y-y0))*k)
i0=R-(y0+W);C=lambda a:nd.zoom(a[i0:i0+W,x0+R:x0+R+W],k,order=1)
h=C(H);M=C(Z['MOU']);co=C(Z['co']);dr=C(Z['e']);n=h.shape[0];g=np.gradient(nd.gaussian_filter(h,1.2));om=np.clip((.8+g[1]*k*.62+g[0]*k*.62)/np.sqrt(1+(g[0]**2+g[1]**2)*k*k),.5,1.28);pe=np.hypot(*g)*k
yy,xx=np.mgrid[0:n,0:n]/k;r=lambda l,s:bruit(xx/l,yy/l,s)
mix=lambda c,w,q:c*(1-w[...,None])+np.array(q,float)*w[...,None];s01=lambda a,b,x:(lambda t:t*t*(3-2*t))(np.clip((x-a)/(b-a),0,1))
c=np.zeros((n,n,3))+[150,166,104];c=mix(c,s01(.35,.75,r(60,1)*.6+r(14,2)*.4),[176,176,122]);c=mix(c,s01(.56,.8,r(26,4)*.5+r(7,5)*.5)*.7,[190,168,126]);c=mix(c,s01(30,75,h)*.5,[142,150,108]);c=mix(c,s01(.62,1.1,pe),[156,146,130]);c=mix(c,s01(128,168,h+r(9,7)*26),[244,247,250])
c=mix(c,s01(24,5,co+(r(12,8)-.5)*9)*(h<8),[240,222,170]);c=c*om[...,None]**.9*1.05
sea=co<0;c=np.where((h<0)[...,None]&(co<4)[...,None],mix(np.zeros((n,n,3))+[126,204,212],s01(0,170,-co),[44,120,166]),c);c=mix(c,s01(1,-1,dr)*(co>0),[92,176,204]);ec=(np.abs(co+4+r(18,9)*5)<1.6)&(h<.4);c[ec]=[236,248,250]
im=Image.fromarray(np.clip(c,0,255).astype('u1'));A=Image.new('RGBA',im.size);d=ImageDraw.Draw(A)
r_=np.random.default_rng(5)
import os
if os.path.exists(T+'arbres.json'): Tr=json.load(open(T+'arbres.json'))
else:
    Tr=[]
    for _ in range(9000):
        x,y=r_.uniform(-1200,1200),r_.uniform(-1080,1200);i,j=int(R-y),int(x+R)
        if Z['MOU'][i,j]>14 and Z['dv'][i,j]>7 and Z['da'][i,j]>7 and Z['e'][i,j]>6 and Z['co'][i,j]>30 and H[i,j]<125 and bruit(x/90,y/90,12)>.44-.2*(Z['MOU'][i,j]>120): Tr.append((x,y))
for x,y in Tr:
    X_,Y_=p(x,y);q=3.2*k*r_.uniform(.7,1.2);d.ellipse((X_-q+4,Y_-q+4,X_+q+4,Y_+q+4),fill=(30,40,20,70));d.ellipse((X_-q,Y_-q,X_+q,Y_+q),fill=(78,int(r_.uniform(98,122)),66,255))
# lieux : une dalle de couleur, des blocs
for l in LIEUX:
    B=[];
    for a in np.linspace(0,2*math.pi,120,endpoint=False):
        lo,hi=0,240
        for _ in range(16):
            m=(lo+hi)/2
            if float(l.d(np.array([l.x+m*math.cos(a)]),np.array([l.y+m*math.sin(a)]))[0])<1: lo=m
            else: hi=m
        B.append(p(l.x+lo*math.cos(a),l.y+lo*math.sin(a)))
    co_=tuple(int(l.coul[i:i+2],16) for i in(1,3,5));d.polygon([(a+6,b+7) for a,b in B],fill=(40,40,30,60));d.polygon(B,fill=co_+(215,));d.line(B+B[:1],fill=(70,62,50,255),width=4,joint='curve')
def bat(l,u,v,a,b,t=0,c=(238,234,222),z=8):
    ca,sa=math.cos(math.radians(t)),math.sin(math.radians(t));Q=[l.monde(u+i*ca-j*sa,v+i*sa+j*ca) for i,j in((-a,-b),(a,-b),(a,b),(-a,b))];q=[p(*w) for w in Q];d.polygon([(x+z*.7,y+z*.9) for x,y in q],fill=(40,36,30,110));d.polygon(q,fill=c+(255,),outline=(70,64,54,255))
def rond(l,u,v,a,c=(238,234,222),z=8,t=None):
    x,y=p(*l.monde(u,v));a*=k;d.ellipse((x-a+z*.7,y-a+z*.9,x+a+z*.7,y+a+z*.9),fill=(40,36,30,110));d.ellipse((x-a,y-a,x+a,y+a),fill=c+(255,),outline=(70,64,54,255),width=3)
    if t: b=t*k;d.ellipse((x-b,y-b,x+b,y+b),fill=(120,112,96,255),outline=(70,64,54,255))
for l in LIEUX:
    n_=l.nom
    if l.petit: rr=np.random.default_rng(l.k);[bat(l,u,v,rr.uniform(4,8),rr.uniform(3,5),rr.uniform(-20,20),(230,214,184),6) for u,v in((-14,-6),(9,7),(12,-11))];continue
    rr=np.random.default_rng(l.k);G=l.genre
    if n_=='FORT-SILENCE': rond(l,0,0,92,(206,196,176),18,60);rond(l,0,0,22,(206,196,176),10);continue
    if n_=='COUP-FRANC': x=[bat(l,0,0,100,80,0,(236,238,236),16),bat(l,0,0,66,46,0,(108,170,84),0)];continue
    if n_=='HAUTE-TENSION': [rond(l,u,v,22,(236,234,228),18,13) for u,v in((-60,30),(-8,34),(-60,-30))];bat(l,48,0,34,44,0,(150,176,190));continue
    if n_=='GRAND-FRISSON': rond(l,-30,26,24,(250,250,250),18,19);rond(l,34,-20,14,(240,196,72));rond(l,-24,-34,12,(98,168,206));bat(l,36,34,18,10,20,(214,96,96));continue
    if n_=='CENT-MARCHES': [bat(l,0,0,60-14*i,52-13*i,0,(232-12*i,222-12*i,198-10*i),5) for i in range(3)];rond(l,0,0,7,(240,206,96),26);continue
    if n_=='VENT-DEBOUT': bat(l,0,-22,118,13,0,(112,116,116),0);[bat(l,u,28,19,14,0,(196,208,212)) for u in(-70,-22,30)];continue
    if n_=='PIERRE-FENDUE': [rond(l,-10,0,62-15*i,(196-14*i,176-13*i,146-12*i),0) for i in range(4)];continue
    if n_=='GARE-MINUIT': bat(l,0,22,62,14,0,(206,112,84));bat(l,0,-26,92,14,0,(170,190,198));continue
    if n_=='MORTE-LUNE': bat(l,0,6,30,18,0,(236,196,104),14);bat(l,-24,-14,10,14,0,(236,196,104),14);bat(l,24,-14,10,14,0,(236,196,104),14);continue
    if n_=='SANG-FROID': bat(l,0,0,46,14,0,(244,246,246),14);bat(l,0,0,14,42,0,(244,246,246),14);x,y=p(l.x,l.y);d.rectangle((x-5,y-14,x+5,y+14),fill=(214,60,56));d.rectangle((x-14,y-5,x+14,y+5),fill=(214,60,56));continue
    m=34 if G=='S' else 14;V=[];nb=0
    for _ in range(900):
        a,b=(rr.uniform(7,17),rr.uniform(5,10)) if n_ not in('VERTIGE','BÉTON-FRAIS') else (rr.uniform(12,19),rr.uniform(9,14));u,v=rr.uniform(-l.a+14,l.a-14),rr.uniform(-l.b+12,l.b-12)
        if l.net(*l.monde(u,v))>-13 or any(abs(u-q[0])<a+q[2]+5 and abs(v-q[1])<b+q[3]+5 for q in V): continue
        V.append((u,v,a,b));pal=[(238,234,222),(214,206,190),(202,120,90),(122,152,172),(222,190,120)] if n_ not in('COUDE-À-COUDE','BOIS-DEBOUT') else [(178,128,84),(150,106,70),(196,150,100)];bat(l,u,v,a,b,rr.uniform(-6,6),pal[rr.integers(len(pal))],14 if n_ in('VERTIGE','BÉTON-FRAIS') else 7);nb+=1
        if nb>=m: break
im=Image.alpha_composite(im.convert('RGBA'),A);d=ImageDraw.Draw(im)
def voie(P,l,c,b=None,e=5):
    q=[p(*a[:2]) for a in P]
    if b: d.line(q,fill=b,width=int(l*k+e),joint='curve')
    d.line(q,fill=c,width=max(3,int(l*k)),joint='curve')
for r in ROUTES:
    if r['genre']=='chemin': q=r['pts'];[voie(q[i:i+3],3.4,(226,206,164)) for i in range(0,len(q)-2,3)]
for ph in(0,1):
    for r in sorted(ROUTES,key=lambda r:r['largeur']):
        if r['genre']!='chemin': voie(r['pts'],r['largeur']*1.25,(248,240,218) if r['nom']!='autoroute' else (252,206,96),None) if ph else voie(r['pts'],r['largeur']*1.25+4,(92,78,58))
au=np.array(ROUTES[0]['pts']);q=[p(*a) for a in au]
for a,b in zip(q[::4],q[2::4]): d.line([a,b],fill=(255,255,255),width=4)
pont=[a for a in au if -200<a[0]<280]
# le rail sur piliers : ombre, tablier, traverses
RA=np.array(RAIL);hr=RA[:,2]-np.array([H[int(R-y),int(x+R)] for x,y,_ in RA]);sh=Image.new('RGBA',im.size);e=ImageDraw.Draw(sh);q=[p(*a[:2]) for a in RA]
for i in range(len(q)):
    a,b=q[i],q[(i+1)%len(q)];z=max(0,min(16,hr[i]))
    if z>2.5: e.line([(a[0]+z*1.1,a[1]+z*1.4),(b[0]+z*1.1,b[1]+z*1.4)],fill=(30,30,30,120),width=int(6*k))
im=Image.alpha_composite(im,sh.filter(ImageFilter.GaussianBlur(2)));d=ImageDraw.Draw(im)
for i in range(len(q)):
    a,b=q[i],q[(i+1)%len(q)]
    if hr[i]<-6: 
        if i%4<2: d.line([a,b],fill=(70,66,60),width=5)
        continue
    d.line([a,b],fill=(58,54,50),width=int(6.2*k))
for i in range(len(q)):
    a,b=q[i],q[(i+1)%len(q)]
    if hr[i]<-6: continue
    d.line([a,b],fill=(214,84,62),width=int(4*k))
    if i%4<2: d.line([a,b],fill=(255,244,232),width=5)
F='/usr/share/fonts/opentype/inter/';fo=lambda s,n='InterDisplay-Bold.otf':ImageFont.truetype(F+n,s)
def mot(x,y,t,f,c,b=(255,255,255),w=6): d.text((x,y),t,font=f,fill=c,stroke_width=w,stroke_fill=b,anchor='mm')
if MINI:
    m=im.convert('RGB').resize((1024,1024),Image.LANCZOS);[m.save(ICI+'../'+q,quality=86) for q in('data/m2_plan.webp','pret/m2_mini.webp')];print('mini-carte');raise SystemExit
BO=[]
def pose_mot(X_,Y_,L,choix):
    """L : [(texte, police, couleur, bord)] ; la place qui ne touche aucun autre nom"""
    w=max(d.textlength(a,font=f) for a,f,*_ in L)+14;hs=[f.size*1.02 for _,f,*_ in L];hh=sum(hs)+6;b=None
    for dx,dy in choix:
        x=min(max(X_+dx*w/2,w/2+10),n-w/2-10);y=min(max(Y_+dy,hh/2+8),n-hh/2-8);q=(x-w/2,y-hh/2,x+w/2,y+hh/2);c=sum(max(0,min(q[2],o[2])-max(q[0],o[0]))*max(0,min(q[3],o[3])-max(q[1],o[1])) for o in BO)+abs(dx)*30+abs(dy)*.4
        if b is None or c<b[0]: b=(c,x,y,q)
    BO.append(b[3]);y=b[3][1]+3
    for (a,f,c,bd),h_ in zip(L,hs): mot(b[1],y+h_/2,a,f,c,w=bd);y+=h_
BO.append((0,0,800,240))
gr=[(0,0)]+[(0,s*v) for v in(18,36,54,72) for s in(1,-1)]+[(s*.3,t_*v) for s in(1,-1) for v in(0,30,60) for t_ in(1,-1)]
for l in GRANDS: X_,Y_=p(l.x,l.y);pose_mot(X_,Y_,[(l.nom,fo(43),(24,26,30),8),(l.quoi,fo(33,'Inter-SemiBoldItalic.otf'),(168,52,36),6)],gr)
for l in LIEUX:
    if l.petit: X_,Y_=p(l.x,l.y);pose_mot(X_,Y_,[(l.nom,fo(29),(74,58,38),5)],[(0,v) for v in(l.b*k+20,-l.b*k-20,l.b*k+44,-l.b*k-44)]+[(s*1.3,v) for s in(1,-1) for v in(0,26,-26)])
[mot(*p(x,y),m_,fo(60),(236,248,252),(36,100,140),4) for m_,x,y in(('LA BAIE',-500,-292),('LA MER',-130,-1075))];mot(-99,-99,'',fo(9),(236,248,252),(36,100,140),4)
d.rounded_rectangle((34,34,770,236),24,fill=(255,255,255,235));d.text((62,50),'La nouvelle map',font=fo(54),fill=(24,26,30));d.text((62,120),'24 grands lieux, %d petits'%(len(LIEUX)-24),font=fo(36),fill=(168,52,36));d.text((62,178),'rouge : train sur piliers · jaune : autoroute sur pont',font=fo(25,'Inter-SemiBoldItalic.otf'),fill=(90,84,74))
x,y=n-420,n-70;L=400*k;d.line([(x-L/2,y),(x+L/2,y)],fill=(255,255,255),width=8);mot(x,y-32,'400 mètres',fo(36),(255,255,255),(36,100,140),4)
im.convert('RGB').resize((2200,2200),Image.LANCZOS).save(ICI+'../PLAN3.jpg',quality=88);print('PLAN3.jpg',os.path.getsize(ICI+'../PLAN3.jpg')//1000,'Ko')
