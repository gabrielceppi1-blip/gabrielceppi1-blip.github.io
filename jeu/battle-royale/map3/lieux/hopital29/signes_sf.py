"""signes_sf.py : la planche d'enseignes, d'affiches et d'ecrans de l'hopital. Tout est dessine 4 fois plus fin, puis chaque panneau prend la taille qu'il faut pour 256 pixels par metre (largeurs relevees dans larg.json par bat_sf et kit_sf) et tout est range dans une image de 2048 de large. Ecrit pret/sf_signes_col.webp et signes_sf.json."""
import sys,math,json,numpy as np
from PIL import Image,ImageDraw as _ID,ImageFont as _IF
from scipy.ndimage import gaussian_filter
S='/tmp/claude-0/s/676820219990/scratchpad/equipes/';O=S+'hopital29/pret/';K=4
def pts(q): return [tuple(v*K for v in p) if isinstance(p,(tuple,list,np.ndarray)) else p*K for p in q]
class Pol:
    def __init__(s,p,n): s.f=_IF.truetype(p,max(1,int(round(n*K))))
    def getlength(s,t): return s.f.getlength(t)/K
class ImageFont: truetype=staticmethod(lambda p,n:Pol(p,n))
class Trait:
    def __init__(s,im): s.d=_ID.Draw(im)
    def __getattr__(s,n):
        g=getattr(s.d,n)
        def h(xy,*a,**k):
            if 'width' in k: k['width']=max(1,int(round(k['width']*K)))
            if n=='line': k['joint']='curve'
            return g(pts(xy),*a,**k)
        return h
    def text(s,xy,t,font=None,**k): s.d.text((xy[0]*K,xy[1]*K),t,font=font.f,**k)
class ImageDraw: Draw=Trait
class _I:
    def __getattr__(s,n): return getattr(Image_,n)
    new=staticmethod(lambda m,t,c=0:Image_.new(m,(t[0]*K,t[1]*K),c))
Image_=Image;Image=_I()
# ---- panneaux
F=lambda s,b=1:ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans%s.ttf'%('-Bold' if b else ''),s);I=Image.new('RGBA',(1024,2048),(0,0,0,0));d=ImageDraw.Draw(I);CLE={}
BLC,VT_,OR_,BU,CO,JA,MT,NO=(250,250,244),(36,140,92),(226,112,40),(36,96,150),(214,92,72),(240,186,62),(150,204,182),(44,54,60)
def pan(k,x,y,w,h,txt,fond,enc,ic=None,r=None):
    CLE[k]=(x,y,w,h);d.rectangle([x+1,y+1,x+w-2,y+h-2],fill=fond+(255,));s=int(h*.60);m=h if ic else 0
    while F(s).getlength(txt)>w-m-24: s-=1
    d.text((x+m+(w-m)/2,y+h/2),txt,font=F(s),fill=enc+(255,),anchor='mm')
    if ic: icone(ic,x+h*.14,y+h*.14,h*.72,enc,fond)
def icone(k,x,y,s,c,f):
    c=c+(255,);f=f+(255,)
    if k=='croix': d.rectangle([x+s*.33,y,x+s*.67,y+s],fill=c);d.rectangle([x,y+s*.33,x+s,y+s*.67],fill=c)
    elif k=='H': d.text((x+s/2,y+s/2),'H',font=F(int(s*1.05)),fill=c,anchor='mm')
    elif k=='>': d.polygon([(x,y+s*.36),(x+s*.5,y+s*.36),(x+s*.5,y+s*.08),(x+s,y+s*.5),(x+s*.5,y+s*.92),(x+s*.5,y+s*.64),(x,y+s*.64)],fill=c)
    elif k=='coeur': d.ellipse([x,y+s*.08,x+s*.54,y+s*.6],fill=c);d.ellipse([x+s*.46,y+s*.08,x+s,y+s*.6],fill=c);d.polygon([(x+s*.04,y+s*.44),(x+s*.96,y+s*.44),(x+s*.5,y+s)],fill=c)
    elif k=='soleil': d.ellipse([x+s*.25,y+s*.25,x+s*.75,y+s*.75],fill=c);[d.line([(x+s/2+s*.33*math.cos(a),y+s/2+s*.33*math.sin(a)),(x+s/2+s*.5*math.cos(a),y+s/2+s*.5*math.sin(a))],fill=c,width=max(3,int(s*.07))) for a in np.arange(0,6.28,.785)]
pan('hopital',0,0,1024,112,'HÔPITAL SANG-FROID',BLC,VT_,'croix')
G_=[('urgences','URGENCES',OR_,BLC,'>'),('maternite','MATERNITÉ',CO,BLC,'coeur'),('pharmacie','PHARMACIE',VT_,BLC,'croix'),('labo','LABORATOIRE',BU,BLC,None),('cafet','CAFÉTÉRIA DU JARDIN',JA,NO,'soleil'),('enfants','PAVILLON DES ENFANTS',(94,170,206),BLC,'soleil'),('ecole','ÉCOLE DE SOINS',BLC,OR_,None),('linge','BLANCHISSERIE',(214,232,238),BU,None),('centrale','CENTRALE TECHNIQUE',(232,226,208),NO,None),('admin','ADMINISTRATION',(236,226,200),(120,70,40),None),('parking','PARKING VISITEURS',BU,BLC,None),('garage','GARAGE DES AMBULANCES',OR_,BLC,None),('ancienne','AILE ANCIENNE · 1908',(120,84,60),(250,238,210),None),('accueil','ACCUEIL',VT_,BLC,None)]
for i,(k,tx,a,b_,ic) in enumerate(G_): pan(k,i%2*512,116+i//2*76,512,74,tx,a,b_,ic)
P_=[('bloc','BLOC OPÉRATOIRE',VT_),('radio','RADIOLOGIE',BU),('consult','CONSULTATIONS',VT_),('ch1','CHAMBRES 101-110',MT),('ch2','CHAMBRES 201-210',MT),('ch3','CHAMBRES 301-310',MT),('rea','RÉANIMATION',OR_),('attente',"SALLE D'ATTENTE",BU),('sortie','SORTIE',VT_),('esc','ESCALIER',BU),('kine','KINÉ',OR_),('silence','SILENCE S.V.P.',(240,236,220)),('propre','LINGE PROPRE',(214,232,238)),('soussol','SOUS-SOL',NO),('heli','HÉLIPORT',OR_),('ambu','AMBULANCE',OR_)]
for i,(k,tx,a) in enumerate(P_): pan(k,i%4*256,652+i//4*52,254,50,tx,a,NO if sum(a)>560 else BLC)
for i,(k,ic,a,b_) in enumerate((('i_croix','croix',BLC,VT_),('i_H','H',BU,BLC),('i_coeur','coeur',BLC,CO),('i_fl','>',VT_,BLC),('i_sol','soleil',(94,170,206),JA))): x=i*130;CLE[k]=(x,864,128,128);d.rectangle([x+1,865,x+126,990],fill=a+(255,));icone(ic,x+20,884,88,b_,a)
CLE['P']=(650,864,128,128);d.rectangle([651,865,776,990],fill=BU+(255,));d.text((714,928),'P',font=F(100),fill=BLC+(255,),anchor='mm')
CLE['horloge']=(780,864,128,128);d.ellipse([782,866,906,990],fill=BLC+(255,),outline=NO+(255,),width=6);[d.line([(844+48*math.cos(a),928+48*math.sin(a)),(844+56*math.cos(a),928+56*math.sin(a))],fill=NO+(255,),width=4) for a in np.arange(0,6.28,.5236)];d.line([(844,928),(844+26,928-22)],fill=NO+(255,),width=7);d.line([(844,928),(844-8,928-46)],fill=OR_+(255,),width=5)
# affiches
for i,(tx,a,b_) in enumerate((('LAVEZ-VOUS LES MAINS',(120,190,214),BLC),("BUVEZ DE L'EAU",(94,160,200),JA),('DORMEZ 8 HEURES',(70,96,140),JA),('MANGEZ DES FRUITS',JA,CO),('ÉCOUTEZ VOTRE COEUR',(244,236,216),CO),('BOUGEZ !',MT,OR_))):
    x=i*170;CLE['a%d'%i]=(x,1000,168,240);d.rectangle([x+1,1001,x+166,1238],fill=BLC+(255,));d.rectangle([x+7,1007,x+160,1196],fill=a+(255,));c=b_+(255,);X,Y=x+84,1100
    if i==0: [d.rounded_rectangle([X-44+k*20,Y-52+abs(k-1.5)*10,X-28+k*20,Y+10],8*K,fill=c) for k in range(4)];d.rounded_rectangle([X-46,Y-6,X+36,Y+58],18*K,fill=c);d.rounded_rectangle([X+26,Y-4,X+60,Y+14],8*K,fill=c)
    elif i==1: d.polygon([(X-36,Y-60),(X+36,Y-60),(X+26,Y+64),(X-26,Y+64)],fill=BLC+(255,));d.polygon([(X-31,Y-26),(X+31,Y-26),(X+25,Y+60),(X-25,Y+60)],fill=(60,140,200,255))
    elif i==2: d.ellipse([X-50,Y-56,X+50,Y+44],fill=c);d.ellipse([X-22,Y-66,X+66,Y+22],fill=a+(255,));[d.text((X+20+k*16,Y+40-k*24),'z',font=F(18+k*7),fill=BLC+(255,),anchor='mm') for k in range(3)]
    elif i==3: d.ellipse([X-52,Y-30,X+4,Y+30],fill=c);d.ellipse([X-6,Y-6,X+50,Y+50],fill=VT_+(255,));d.line([(X-24,Y-30),(X-14,Y-58)],fill=NO+(255,),width=5)
    elif i==4: icone('coeur',X-50,Y-54,100,b_,a);d.line([(X-70,Y),(X-24,Y),(X-10,Y-34),(X+8,Y+34),(X+22,Y),(X+70,Y)],fill=BLC+(255,),width=6)
    else: d.ellipse([X-10,Y-66,X+18,Y-38],fill=c);d.line([(X,Y-34),(X-8,Y+12),(X-40,Y+50)],fill=c,width=15);d.line([(X-8,Y+12),(X+30,Y+34),(X+26,Y+66)],fill=c,width=15);d.line([(X-40,Y-20),(X,Y-24),(X+44,Y-2)],fill=c,width=11)
    s=22
    while F(s).getlength(tx)>150: s-=1
    d.text((X,1216),tx,font=F(s),fill=NO+(255,),anchor='mm')
rg=np.random.default_rng(4);CRA=[CO,JA,(94,170,206),VT_,OR_,(240,130,160)]
for i in range(4):  # dessins d'enfants
    x=i*160;CLE['k%d'%i]=(x,1246,158,120);d.rectangle([x+1,1247,x+156,1364],fill=(252,248,234,255));d.line([(x+6,1344),(x+150,1340)],fill=VT_+(255,),width=7);icone('soleil',x+112,1250,38,JA,BLC)
    if i%2==0: d.rectangle([x+30,1294,x+80,1340],fill=CRA[i]+(255,));d.polygon([(x+22,1296),(x+55,1264),(x+88,1296)],fill=CRA[i+1]+(255,));d.rectangle([x+48,1316,x+62,1340],fill=BU+(255,))
    else: [(d.line([(x+30+q*36,1340),(x+30+q*36,1312)],fill=VT_+(255,),width=4),d.ellipse([x+18+q*36,1290,x+42+q*36,1314],fill=CRA[(i+q)%6]+(255,))) for q in range(3)]
CLE['vue']=(644,1246,100,200);d.rectangle([645,1247,742,1444],fill=BLC+(255,));[d.text((694,1262+sum([34,28,24,20,16,13][:k])+17),s,font=F([32,25,20,16,12,9][k]),fill=NO+(255,),anchor='mm') for k,s in enumerate(('E','F P','T O Z','L P E D','P E C F D','E D F C Z P'))]
CLE['rx']=(748,1246,130,200);d.rectangle([749,1247,876,1444],fill=(34,58,74,255));[d.arc([813-46+k,1276+k*22,813+46-k,1300+k*22+14],195,345,fill=(210,232,240,255),width=5) for k in range(6)];d.line([(813,1262),(813,1430)],fill=(226,240,246,255),width=9)
CLE['ecran']=(882,1246,140,100);d.rectangle([883,1247,1020,1344],fill=(24,52,56,255));[d.line([(886,1270+k*24),(920,1270+k*24),(928,1256+k*24),(938,1284+k*24),(946,1270+k*24),(976,1270+k*24),(984,1258+k*24),(992,1280+k*24),(1000,1270+k*24),(1018,1270+k*24)],fill=((120,230,150),JA,(120,200,240))[k]+(255,),width=3) for k in range(3)]
# le plan de l'hopital
sys.path.insert(0,S+'hopital29/donnees');import plan_sf as PB
CLE['plan']=(0,1450,560,400);d.rectangle([1,1451,558,1848],fill=BLC+(255,));d.rectangle([8,1458,551,1841],fill=(206,226,200,255));p=lambda q:(280+(q[0]-8)*2.75,1662-(q[1]-4)*2.65)
[d.line([p(q) for q in P],fill=(236,234,226,255),width=int(5.4*w_)) for P,w_ in PB.RUES];TE=dict(coeur=VT_,aile_a=OR_,aile_b=VT_,aile_c=BU,urgences=OR_,maternite=CO,enfants=(94,170,206),pharmacie=VT_)
for n in PB.BAT: d.polygon([p(q) for q in PB.contour_b(n)],fill=TE.get(n,(178,170,156))+(255,),outline=BLC+(255,))
d.rectangle([8,1458,300,1490],fill=VT_+(255,));d.text((154,1474),'PLAN DE L’HÔPITAL',font=F(22),fill=BLC+(255,),anchor='mm')
pan('ambu_v',564,1450,456,60,'AMBULANCE',BLC,OR_);pan('sante',564,1514,456,60,'CAR DE SANTÉ',BLC,BU,'croix');pan('taxi',564,1578,226,60,'NAVETTE',BU,BLC);pan('interdit',794,1578,226,60,'ENTRÉE SOINS',VT_,BLC)

LG={}
for q in json.load(open(S+'hopital29/donnees/larg.json')).values():
    for k,w in q.items(): LG[k]=max(LG.get(k,0),w)
IT=[]
for k,(x,y,w,h) in CLE.items():
    c=I.crop((int((x+.5)*K)+2,int((y+.5)*K)+2,int((x+w-1)*K)-3,int((y+h-1)*K)-3));W=int(min(2040,max(LG.get(k,0)*256,96),c.width));k in LG and IT.append((k,c.resize((W,max(8,round(W*c.height/c.width))),Image_.LANCZOS)))
IT.sort(key=lambda q:-q[1].height);L=[];M=4       # rangement par etageres, les plus hauts d'abord
for k,c in IT:
    w,h=c.width+2*M,c.height+2*M;e=next((e for e in L if e[1]+w<=2048 and h<=e[2]),None)
    if e is None: e=[L[-1][0]+L[-1][2] if L else 0,0,h];L.append(e)
    CLE[k]=(e[1]+M,e[0]+M,c.width,c.height);e[1]+=w
H=(L[-1][0]+L[-1][2]+63)//64*64;A=np.zeros((H,2048,3),'f4')+.9
for k,c in IT:
    x,y,w,h=CLE[k];a=np.asarray(c.convert('RGBA'),'f4')/255;a=a[...,:3]*a[...,3:]+(1-a[...,3:])*np.array([.93,.93,.90],'f4');A[y-M:y+h+M,x-M:x+w+M]=np.pad(a,((M,M),(M,M),(0,0)),'edge')
u=gaussian_filter(np.random.default_rng(520).standard_normal((H//4,512)).astype('f4'),5,mode='wrap');u=(u-u.min())/(u.max()-u.min());u=np.asarray(Image_.fromarray(u).resize((2048,H),3));A*=(.95+.06*u)[...,None]
CLE={k:CLE[k] for k,_ in IT};CLE['_']=(2048,H);Image_.fromarray((np.clip(A,0,1)*255).astype('u1')).save(O+'sf_signes_col.webp',quality=86,method=5);json.dump(CLE,open(S+'hopital29/donnees/signes_sf.json','w'))
import os;print('planche 2048 x',H,os.path.getsize(O+'sf_signes_col.webp')//1024,'Ko ; moins de 250 px/m :',{k:round(CLE[k][2]/LG[k]) for k in LG if k in CLE and CLE[k][2]/LG[k]<249})
