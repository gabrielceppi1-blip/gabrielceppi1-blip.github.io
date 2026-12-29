"""Matieres de FORT-SILENCE : 4 photos CC0 de Poly Haven reprises (pierre claire, vieux moellon, pave moussu, tuile) et une feuille a nous (lierre, herbe, fleurs), decoupee."""
_t=open('/tmp/claude-0/s/676820219990/scratchpad/equipes/manoir/donnees/matieres31.py',encoding='utf8').read();exec(_t.split('# --- the yard')[0].replace('equipes/temoin/','equipes/manoir/'))
import math,random
def leger(n,c=0):
    for s,q,k in(('nor',80,768),('arm',68,512)): p=O+n+'_'+s+'.webp';Image.open(p).resize((k,k),Image.LANCZOS).save(p,quality=q,method=5)
t=1024;yy,xx=np.mgrid[0:t,0:t]/t
def patine(a,g,mousse=.3,ocre=.3):
    m=np.clip((bruit(t,4,g)*.6+bruit(t,18,g+1)*.4-.54)*7,0,1)[...,None]*mousse;o=np.clip((bruit(t,3,g+2)-.52)*5,0,1)[...,None]*ocre;l=(a@np.array([.3,.6,.1],'f4'))[...,None]
    a=a*(1-o)+l*np.array([1.12,.97,.76])*o;return (a*(1-m)+l*np.array([.86,.95,.55])*m)*(.86+.28*bruit(t,3,g+3))[...,None]
a=ton(im('fspierre_col',t),(204,196,178),.85,.8);paquet('fs_pierre',patine(a,201,.22,.34),'fspierre',t,q=80,fort=1.25);leger('fs_pierre')
a=ton(im('fsvieux_col',t),(186,176,156),.85,.8);paquet('fs_vieux',patine(a,211,.42,.25),'fsvieux',t,q=78,fort=1.2);leger('fs_vieux')
a=ton(im('fspave_col',t),(186,172,144),1.,.85);paquet('fs_pave',patine(a,221,.30,.22),'fspave',t,q=78,fort=1.1);leger('fs_pave')
a=ton(im('fstuile_col',t),(192,112,72),.8,.8);paquet('fs_tuile',patine(a,231,.34,.16),'fstuile',t,q=78,fort=1.2);leger('fs_tuile')
# --- the sheet of leaves: 0-.5 ivy (hangs from the top), .5-.75 grass, .75-1 grass with flowers
W_,H_=2048,1024;r=random.Random(5);I=Image.new('RGBA',(W_,H_+512),(84,112,52,0));d=ImageDraw.Draw(I)
def feuille(x,y,s,a,c):
    P=[(0,-1),(.34,-.45),(.95,-.35),(.55,.12),(.62,.72),(0,.42),(-.62,.72),(-.55,.12),(-.95,-.35),(-.34,-.45)];ca,sa=math.cos(a),math.sin(a);Q=[(x+(p*ca-q*sa)*s,y+(p*sa+q*ca)*s) for p,q in P];d.polygon(Q,fill=c+(255,));k=tuple(min(255,int(v*1.28)) for v in c);d.line([Q[0],Q[5]],fill=k+(255,),width=max(1,int(s*.09)));d.line([Q[2],((Q[5][0]+Q[0][0])/2,(Q[5][1]+Q[0][1])/2),Q[8]],fill=k+(255,),width=max(1,int(s*.06)))
for col in range(3):      # three curtains, each with free sides, narrower and narrower
    cx=170.7+341.3*col;pro=lambda y,k=col:148*(1-.62*(y/H_)**1.4)*(.82+.18*math.sin(y*.016+k*2.1))
    for i in range(9):
        x=cx+r.uniform(-105,105);L=r.uniform(.5,.97)*H_;y=r.uniform(.0,.12)*H_;P=[(x,y)]
        while y<L: y+=14;x+=r.uniform(-7,7)-(x-cx)*.012;P.append((x,y))
        d.line(P,fill=(92,74,48,255),width=5)
    for i in range(860):
        y=20+(H_-90)*r.random()**.86;l=pro(y);x=cx+max(-1.,min(1.,r.gauss(0,.52)))*l;s=r.uniform(14,25);g=(.60+.55*(i/860))*r.uniform(.86,1.14);c=(int(72*g),int(100*g),int(48*g)) if r.random()<.94 else (int(122*g),int(112*g),int(54*g))
        if math.sin(x*.05+col)*math.sin(y*.021+col*3)>-.62: feuille(x,y+16,s,math.pi+r.uniform(-.9,.9),c)
for c0 in(1024,1536):
    for i in range(420):
        x=c0+256+r.gauss(0,1)*86;x=min(max(x,c0+30),c0+482);h=r.uniform(.35,.96)*H_*(1-abs(x-c0-256)/420);b=r.uniform(-.34,.34)+(x-c0-256)/700;w=r.uniform(4,8);g=.75+.5*r.random();c=(int(136*g),int(160*g),int(78*g)) if r.random()<.8 else (int(200*g),int(186*g),int(116*g));P=[(min(max(x+b*h*u**1.8,c0+6),c0+505),H_-h*u) for u in(0,.25,.5,.75,1)]
        for (p,q),(p2,q2),k in zip(P,P[1:],(1,.85,.6,.3)): d.line([(p,q),(p2,q2)],fill=c+(255,),width=max(2,int(w*k*1.4)))
        if c0>1500 and i%7==0:
            x,y=P[-1];e=((214,64,44),(236,196,72),(240,236,222),(214,64,44))[i//7%4]
            for k in range(6): u=k*1.047;d.ellipse([x+14*math.cos(u)-12,y+14*math.sin(u)-10,x+14*math.cos(u)+12,y+14*math.sin(u)+10],fill=e+(255,))
            d.ellipse([x-7,y-7,x+7,y+7],fill=(80,62,30,255))
# the row below: four bunches that stand out of the walls (ivy, ivy, red and white flowers, yellow flowers)
def fleur_(x,y,s,e,n=6):
    for k in range(n): u=k*2*math.pi/n+x;d.ellipse([x+s*math.cos(u)-s*.8,y+s*math.sin(u)-s*.8,x+s*math.cos(u)+s*.8,y+s*math.sin(u)+s*.8],fill=e+(255,))
    d.ellipse([x-s*.5,y-s*.5,x+s*.5,y+s*.5],fill=(224,178,60,255))
for k in(0,1):
    cx,cy=256+512*k,H_+256
    for i in range(16):
        a=r.uniform(.15,math.pi-.15);l=r.uniform(150,235);d.line([(cx+r.uniform(-60,60),cy-40),(cx+math.cos(a)*l*.6,cy+math.sin(a)*l*.55),(cx+math.cos(a)*l,cy+math.sin(a)*l)],fill=(98,82,50,255),width=5)
    for i in range(430):
        a=r.uniform(0,2*math.pi);q=r.random()**.62*(200+34*math.sin(a*3+k));x,y=cx+math.cos(a)*q,cy+math.sin(a)*q*(.92 if math.sin(a)<0 else 1.);g=(.62+.62*(i/430))*r.uniform(.85,1.15);s=r.uniform(17,31);c=((70,98,46),(82,106,50))[k] if r.random()<.94 else (124,114,54);feuille(min(max(x,cx-222),cx+222),min(max(y,H_+34),H_+478),s,math.pi+(a-math.pi/2)*.35+r.uniform(-.7,.7),tuple(min(255,int(v*g)) for v in c))
for k,E in((2,((206,48,40),(236,232,220),(224,92,84))),(3,((240,196,52),(246,240,224),(238,160,44)))):
    cx=256+512*k;y0=H_+508
    for i in range(300):
        a=r.uniform(-1.15,1.15);l=r.uniform(120,430)*(1-abs(a)*.28);x=cx+math.sin(a)*l*.62;y=y0-math.cos(a)*l;g=r.uniform(.7,1.25);x=min(max(x,cx-232),cx+232)
        if i%3==0: d.line([(cx+r.uniform(-50,50),y0),((cx+x)/2,(y+y0)/2+20),(x,y)],fill=(int(80*g),int(106*g),int(50*g),255),width=5)
        feuille(x,min(y+26,y0-30),r.uniform(16,30),r.uniform(0,6.28),(int(76*g),int(106*g),int(48*g)))
    for i in range(74):
        a=r.uniform(-1.2,1.2);l=r.uniform(210,470)*(1-abs(a)*.28);x=min(max(cx+math.sin(a)*l*.62,cx-226),cx+226);y=max(y0-math.cos(a)*l,H_+30);fleur_(x,y,r.uniform(8,13),E[i%3])
I=I.resize((1536,1152),Image.LANCZOS);A=np.asarray(I).copy();A[...,3]=np.where(A[...,3]>110,255,0);Image.fromarray(A).save(O+'fs_feuille_col.webp',quality=82,method=5,exact=True)
P=[Image.open(O+f'fs_{n}_col.webp').convert('RGB').resize((256,256)) for n in('pierre','vieux','pave','tuile')];Z=Image.new('RGB',(1024+512,256),(150,170,190));[Z.paste(p,(i*256,0)) for i,p in enumerate(P)];f=I.resize((342,256));Z.paste(f,(1024,0),f);Z.save(O+'../essai/mat.jpg',quality=80)
