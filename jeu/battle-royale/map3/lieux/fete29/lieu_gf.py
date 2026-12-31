"""lieu_vt.py : terrain, matieres du sol et objets de VERTIGE, repere (u, v, z) de plan_vt.py ; tout est lu sur le terrain du moment."""
import json,math,os,random,importlib.util,numpy as np
from scipy import ndimage as nd
import plan_gf as PB
from plan_gf import W,L,O,TOUR,S as SC,D
N,R_=2561,1280;s01=lambda t:(lambda t:t*t*(3-2*t))(np.clip(t,0,1));NOM='GRAND-FRISSON'
_t=open(SC+'equipes/beton/donnees/lieu_bf.py',encoding='utf8').read();import gzip
for k in('lis_sol','ecrit_sol'): exec('def '+k+_t.split('def '+k)[1].split('\ndef ')[0])
RY=165;I0,I1,J0,J1=[int(round(q)) for q in(R_-O[1]-RY,R_-O[1]+RY,R_+O[0]-RY,R_+O[0]+RY)];yy,xx=np.mgrid[I0:I1,J0:J1];_x,_y=xx-R_,R_-yy;U,V=L(_x,_y)
def bruit(l,g): b=nd.gaussian_filter(np.random.default_rng(g).standard_normal(U.shape),l,mode='wrap');return b/b.std()
sys_=__import__('sys');sys_.path.insert(0,SC+'equipes/vertige/pylib');sys_.path.insert(0,SC+'equipes/fete29/donnees')
import shapely as sh
import un_sol as US
CLOS=PB.CLOS;OUVERTS=('roue','chute','phare')      # poses a meme le pave : le sol passe dessous
def formes(G):
    """one floor for the whole fair: street, paving (one kind), lawns share the grounds without hole nor overlap (un_sol.py)"""
    w=lambda P:[W(*q) for q in P];ba={n:sh.Polygon(w(PB.contour_b(n))) for n in PB.BAT if n not in('roue','chute')};ba['phare']=sh.Point(*W(PB.BAT['phare']['u'],PB.BAT['phare']['v'])).buffer(3.3)
    pl=sh.union_all([sh.Polygon(w(PB.PLACE)),*[sh.LineString(w(P)).buffer(l,cap_style='flat') for P,l in PB.ALLEES],*[sh.Polygon(w(P)) for P in PB.COURS]]).buffer(2.).buffer(-3.).buffer(1.).difference(sh.union_all([sh.LineString(w(P)).buffer(3.76) for P in PB.routes(G,175)]))
    AX=[w(P) for P,_ in PB.RUES];o=US.zones([(a,l) for a,(_,l) in zip(AX,PB.RUES)],ba,sh.Polygon(w(CLOS)),[w(P) for P in PB.routes(G,175)],pl,[sh.Polygon(w(P)) for P in(PB.PARKING,*PB.LOTS)]);o['place']=sh.union_all([o['place'],o['trot']],grid_size=.001);o['place']=sh.union_all([q for q in sh.get_parts(o['place'].buffer(.03).buffer(-.03)) if q.area>3. and (q.distance(sh.union_all(list(ba.values())))<1. or q.distance(o['rue'])<.5)]).difference(o['rue']);o['trot']=sh.Polygon();o['axes']=AX;return o
def enceinte(H,ZL): return US.enceinte(PB.TOUR_,PB.OUVRE,lambda u,v:float(US.RV.lit(H,*W(u,v)))-ZL,(0.,5.),h=2.45,ecart=4.)
FO={};NIV={}
contour=PB.contour_l;dedans=PB.dedans
def droutes(G,x,y):
    u,v=L(np.asarray(x,float),np.asarray(y,float));d=np.full(np.shape(u),1e9)
    for P in PB.routes(G,175):
        for a,b in zip(P,P[1:]): d=np.minimum(d,PB.dseg(u,v,a,b))
    return d
DB={n:PB.dpoly(U,V,PB.contour_b(n)) for n in PB.BAT};DBM=np.minimum.reduce(list(DB.values()));RU=PB.drue(U,V)
def empreinte(): return DBM
BATS=[];ZB={};GHP=PB.tourne(PB.GH['P'],PB.GH['u'],PB.GH['v'],PB.GH['a']);DGH=PB.dpoly(U,V,GHP);DPL=PB.dpoly(U,V,PB.PLAT)
def refait(H,S,G):
    """changes H and S in place, gives the height of the local z = 0 (the square)"""
    h0=H[I0:I1,J0:J1].copy();De=dedans(contour(G),U,V);co=PB.coeur(G,U,V);dr=droutes(G,_x,_y);pl=dedans(PB.PLAT,U,V);ZL=round(float(np.median(h0[pl])),2);h=h0-ZL
    hs=nd.gaussian_filter(h,9.)*.75;ZB.clear();gr={}
    for n,b in PB.BAT.items(): ZB[n]=.10 if n=='manege' else round(float(np.median(hs[DB[n]<1.5]))+.10,2)
    ZB.update(entree=3.6,direction=3.7,autos=2.5,glaces=2.1,gaufre=1.1,hante=.95,roue=1.05,chute=.85,phare=.65,manege=.05)      # au niveau de la place : plus de talus entre eux (29 dec.)
    n1,n2=bruit(5.,1),bruit(2.2,2);dal=np.minimum(DPL,np.minimum.reduce([PB.dseg(U,V,a,b)-w for P,w in PB.ALLEES for a,b in zip(P,P[1:])]));cible=hs.copy();PP=[(u_,v_) for u_,v_ in PB.portes()]
    a,b=PB.ALLEES[0][0];ban=(abs(V-a[1])<7)&(U>a[0]-2)&(U<b[0]+2);iu=np.clip(np.round(U+200).astype(int),0,400);nb_=np.bincount(iu[ban],minlength=401);pr=np.bincount(iu[ban],hs[ban],401)/np.maximum(nb_,1);ou=np.nonzero(nb_)[0];pr=np.interp(np.arange(401),ou,pr[ou]);zr_=float(np.median(h[np.hypot(U+78,V+8)<3]));print('route a l entree %.2f'%zr_,'autour',{q:round(float(np.median(h[np.hypot(U-q[0],V-q[1])<1.5])),2) for q in((-44,-34),(-36,-34),(-20,-35),(5,-38),(16,-44),(20,-48),(25,-66),(-79,8),(-79,30),(-72,-20))});x_=np.arange(401)-200.;pr=nd.gaussian_filter1d(np.where(x_<30,np.interp(x_,[-75,-62,-55,2,30],[zr_,3.54,3.54,0,0]),pr),3.);_d=PB.dseg(U,V,a,b);ka=np.where(V<a[1],1-s01((_d-12.)/11.),1-s01((_d-10.)/6.));cible=cible*(1-ka)+np.interp(U+200,np.arange(401),pr)*ka
    a,b=PB.ALLEES[1][0];ban=(abs(U-a[0])<4.5)&(V>a[1]+4)&(V<b[1]+2);iv=np.clip(np.round(V+200).astype(int),0,400);nb_=np.bincount(iv[ban],minlength=401);p2=np.bincount(iv[ban],hs[ban],401)/np.maximum(nb_,1);p2[185:197]=np.interp(a[0]+200,np.arange(401),pr);nb_[185:197]=1;ou=np.nonzero(nb_)[0];p2=np.interp(np.arange(401),ou,p2[ou]);x_=np.arange(401)-200.;p2=nd.gaussian_filter1d(np.interp(x_,[-8,-3,54],[p2[192],p2[196],p2[252]]),3.);k2=(1-s01((PB.dseg(U,V,a,b)-4.)/5.))*(1-ka);cible=cible*(1-k2)+np.interp(V+200,np.arange(401),p2)*k2      # la rue des maneges, pareil
        # la grande allee : une seule pente reguliere, plate en travers
    k=1-s01((DPL-1.)/10.);kg=1-s01((DGH-.5)/7.);cible=cible*(1-kg)+(ZB['gare']-.14)*kg;cible=cible*(1-k)-.02*k;km=1-s01((DB['manege']-5.)/5.);cible=cible*(1-km)-.02*km      # paves plats au pied du manege
    poi=np.zeros(U.shape);som=np.zeros(U.shape)
    for n,d0_ in DB.items():
        d=np.minimum.reduce([np.where(d0_<0,d0_,d0_+(0. if PB.BAT[n]['g']=='M' else 1.7)),*[np.maximum(np.hypot(U-a_,V-b_)+.2,0.) for a_,b_ in PP if float(PB.dpoly(np.array(a_),np.array(b_),PB.contour_b(n)))<1.]]);e=1-s01((d-2.8)/7.);w=e**2/(np.maximum(d-2.2,0)+.12)**2;poi=np.maximum(poi,e);cible_=ZB[n]-(0. if n in(*OUVERTS,'manege') else .06);som+=w;gr['_']=gr.get('_',0)+w*cible_
    cible=cible*(1-poi)+gr['_']/np.maximum(som,1e-9)*poi;pp=np.minimum.reduce([np.hypot(U-a_,V-b_) for a_,b_ in PP]);w_=s01((DBM-1.2)/2.)*s01((pp-2.6)/1.6)
    for _ in range(4): cible=cible*(1-w_)+nd.gaussian_filter(cible,1.9)*w_      # no crest between two flat pieces
    dpk=PB.dpoly(U,V,PB.PARKING);kp=1-s01((dpk-1.)/9.);cible=cible*(1-kp)+round(float(np.median(hs[dpk<0])),2)*kp      # le parking est plat
    ins=np.minimum(PB.dpoly(U,V,CLOS),DBM-1.);m=(1-s01((ins-3.)/11.))*s01((dr-3.8)/1.8);m0_=m;m=np.maximum(m,np.maximum(kp,1-s01((np.minimum(dal,DB['manege']-5.)-5.)/7.))*s01((dr-4.4)/4.));HB=np.where(m>1e-3,h*(1-m)+cible*m+ZL,h0)
    # the streets lie 12 cm lower than the pavements; the step fades where they meet the road round the town
    FO.clear();FO.update(formes(G));pt=sh.points(_x.astype(float),_y.astype(float));dR,dP=[sh.distance(FO[k],pt) for k in('rue','place')];dT=np.full(U.shape,99.);fade=s01((dr-5.)/5.)*.12
    objets(G)
    # le jeu ne penche pas un objet : le sol est mis a plat sous chaque grand objet (sauf la chaussee), et se raccorde en 2 m
    obj=[[q[0],q[1],q[2],q[4]] for q in I if q[3] is None and PB.HAUTS.get(q[0],(0,0))[0]>=1.2 and q[0] in GRANDS]
    libre=s01((dR-.2)/1.4)*s01((DBM-2.6)/1.2)*s01((dr-4.6)/1.5);som=np.zeros_like(HB);poi=np.zeros_like(HB);mx=np.zeros_like(HB)
    for q in obj:
        a,b=PB.HAUTS.get(q[0],(.9,.7));t=math.radians(q[3]);X,Y=abs((U-q[1])*math.cos(t)+(V-q[2])*math.sin(t)),abs(-(U-q[1])*math.sin(t)+(V-q[2])*math.cos(t));e=np.hypot(np.maximum(X-a-.35,0),np.maximum(Y-b-.35,0));w=1-s01(e/3.6)
        if (e<=0).sum()<2: continue
        z_=float(np.median(HB[e<=.5]));k_=w**2/(e+.15);som+=k_*z_;poi+=k_;mx=np.maximum(mx,w)
    mx=mx*libre;HB=np.where(poi>0,HB*(1-mx)+som/np.maximum(poi,1e-9)*mx,HB)
    NIV.clear();NIV.update(base=H.copy(),creux=np.zeros_like(H));NIV['base'][I0:I1,J0:J1]=HB;NIV['creux'][I0:I1,J0:J1]=fade;H[I0:I1,J0:J1]=HB-fade*(dR<.5)*(DBM>.8)
    BATS[:]=[['entrepot_gf_'+n,b['u'],b['v'],ZB[n],b['a']] for n,b in PB.BAT.items()]+[['entrepot_gf_coaster',PB.GH['u'],PB.GH['v'],ZB['gare'],PB.GH['a']]];BATS.extend(['entrepot_gf_mur%d'%k,q['u'],q['v'],0.,0.] for k,q in enumerate(json.load(open(D+'donnees/enceinte.json')) if os.path.exists(D+'donnees/enceinte.json') else []))
    # ---- what the ground is made of
    K=S[:,I0:I1,J0:J1];t=lambda l,g,a,b:s01((bruit(l,g)-a)/(b-a));z=(co|(DBM<4))&(dr>3.6);mm=nd.gaussian_filter(z.astype(float),1.2)*(dr>3.6)
    f=lambda d,l:1-s01((d-.1)/l);rue,tro,dp=f(dR,.7),f(dT,1.3),f(dP,.7);voie=np.maximum(np.maximum(rue,tro),dp);nu=1-voie;mm=np.maximum(mm,rue*(dr>1.5))
    ton=np.where(rue>.45,236,np.where(dp>.5,13,51));te=t(3.,24,.9,1.9);ga=t(2.4,25,1.,1.9);ha=t(2.6,23,.9,1.6)
    for k_,v in {0:nu*(26+40*te),1:0*nu,2:0*nu,5:0*nu,7:255*np.clip(voie,0,1),8:nu*(138+14*n2),11:nu*14}.items(): K[k_][:]=np.clip(K[k_]*(1-mm)+v*mm,0,255).astype('u1')
    vq=(mm>.4)&(voie>.3);K[3][vq]=ton[vq].astype('u1');K[10][mm>.5]=0;K[10][PB.dpoly(U,V,PB.PISTE)<1.]=0;K[8][PB.dpoly(U,V,PB.PISTE)<1.]=0;return ZL
bruit_s=lambda u,v:.5+.25*math.sin(u*.21+1.3*math.sin(v*.11))+.25*math.sin(v*.27+1.7*math.sin(u*.07+1))
I=[];ARB=[];COF=[];BUI=[]
def _w(n,x,y): b=PB.BAT[n];return PB.tourne([(x,y)],b['u'],b['v'],b['a'])[0]
P0=.05      # the pitch stands 5 cm up
MAIN=PB.FIXES;BAIE_=47.6
try: PIEDS=np.array(json.load(open(D+'donnees/gh_pieds.json')))
except Exception: PIEDS=np.zeros((0,2))
def objets(G):
    """the hand-made list: [name, u, v, z or None = on the ground, turn]"""
    I.clear();ARB.clear();COF.clear();BUI.clear();q=random.Random(12);BT={n:PB.contour_b(n) for n in PB.BAT};PO=PB.portes()
    dp=lambda u,v:float(PB.dpoly(np.array(u,float),np.array(v,float),PB.PISTE))
    def pris(n,u,v,a,m=.25,lim=None):
        hx,hy=PB.HAUTS.get(n,(.6,.6));t=math.radians(a);K=[(u+x*math.cos(t)-y*math.sin(t),v+x*math.sin(t)+y*math.cos(t)) for x in np.linspace(-hx,hx,7) for y in(-hy,0,hy)];A,B=np.array(K).T
        if min(float(PB.dpoly(A,B,c).min()) for c in BT.values())<m or n not in('gf_portique','gf_arche') and float(PB.drue(A,B).min())<.3 or min(math.hypot(a_-u_,b_-v_) for a_,b_ in PO for u_,v_ in K)<1.5: return True
        if len(PIEDS) and ((abs((PIEDS[:,0]-u)*math.cos(t)+(PIEDS[:,1]-v)*math.sin(t))<hx+.35)&(abs(-(PIEDS[:,0]-u)*math.sin(t)+(PIEDS[:,1]-v)*math.cos(t))<hy+.35)).any(): return True
        for o in I[:lim]:
            h2=PB.HAUTS.get(o[0],(.6,.6));t2=math.radians(o[4]);X=(A-o[1])*math.cos(t2)+(B-o[2])*math.sin(t2);Y=-(A-o[1])*math.sin(t2)+(B-o[2])*math.cos(t2)
            if ((abs(X)<h2[0]+.3)&(abs(Y)<h2[1]+.3)).any(): return True
        return False
    RATE.clear()
    for n,u,v,a in MAIN:
        k=next(((du,dv) for r in(0,1.,2.,3.,4.,5.) for t in range(8 if r else 1) for du,dv in((r*math.cos(t*.785),r*math.sin(t*.785)),) if not pris(n,u+du,v+dv,a)),None)
        if k is None: RATE.append((n,u,v));continue
        u,v=round(u+k[0],2),round(v+k[1],2);I.append([n,u,v,P0 if dp(u,v)<-.3 else None,a])
    k0=len(I);[pris(q[0],q[1],q[2],q[4],.12,k0) or I.append(list(q)) for q in PB.cloture()]
    for P,w in PB.ALLEES:
        P=np.array(P);d=np.r_[0,np.cumsum(np.hypot(*np.diff(P,axis=0).T))]
        for k,s in [(k,s) for s in np.arange(6.,d[-1]-3,14.) for k in((0,1) if w>4 else (1,))]:
            f=lambda s:np.array([np.interp(s,d,P[:,0]),np.interp(s,d,P[:,1])]);a,b=f(s-.5),f(s+.5);n=np.array([-(b-a)[1],(b-a)[0]]);n/=np.hypot(*n);c=f(s)+n*(w-.2)*(1 if k%2 else -1);pris('gf_lampe',*c,0,.8) or I.append(['gf_lampe',round(c[0],2),round(c[1],2),None,k*50])
    for P,w in PB.RUES:
        s=6.;P=np.array(P);d=np.r_[0,np.cumsum(np.hypot(*np.diff(P,axis=0).T))];k=0
        while s<d[-1]-3:
            f=lambda s:np.array([np.interp(s,d,P[:,0]),np.interp(s,d,P[:,1])]);a,b=f(s-.5),f(s+.5);n=np.array([-(b-a)[1],(b-a)[0]]);c=f(s)+n*(w+.8)*(1 if k%2 else -1);pris('gf_lampe',*c,0,.5) or I.append(['gf_lampe',round(c[0],2),round(c[1],2),None,round(math.degrees(math.atan2(n[1],n[0])),1)]);g=f(s+5.)+n*w*.3;I.append(['vt_plaque',round(g[0],2),round(g[1],2),None,k*37%360]);k+=1;s+=18.
    AS=[('vt_banc',4.2,v,90) for v in(-1,9)]+[('vt_banc',28.4,v,-90) for v in(3.,)]+[('vt_bac',u,v,0) for u in(4,28) for v in(-18.6,16)]+[('gf_parasol',u,-18.4,0) for u in(6.9,10.4,21.6,25.1)]+[('vt_banc',u,-2.2,180) for u in(-52,-24.4,0)]+[]+[('vt_bac',u,v,90) for u in(-67.5,) for v in(-14.4,-1.6)]+[('vt_poubelles',u,v,a) for u,v,a in((-49.6,58.4,0),(-10,-20.4,180))]+[('vt_velos',-66.6,-21.6,90),('vt_banc',-20.8,34.6,-90),('vt_bac',-28.8,17.6,90)]
    for n,u,v,a in AS: pris(n,u,v,a,.25) or I.append([n,u,v,None,a])
    I.append(['gf_places',BAIE_,-60.5,None,0])
    ES=('arbre_erable','arbre_hetre','arbre_bouleau','arbre_chene')          # trees in rows, no scattered bush
    for (a,b),(c,d),n in(((-29,-25),(-1,-25),5),((-44,69.6),(8,69.6),6),((-66,11),(-66,26),3),((33,-49.4),(66,-49.4),5)):
        for k in range(n):
            q_=k/max(1,n-1);u,v=a+(c-a)*q_,b+(d-b)*q_
            if min(float(PB.dpoly(np.array(u),np.array(v),PB.contour_b(m))) for m in PB.BAT)>2.6 and float(PB.drue(np.array(u),np.array(v)))>1.2 and float(droutes(G,*W(np.array(u),np.array(v))))>4.8 and all(math.hypot(u-o[1],v-o[2])>2.2 for o in I): ARB.append([ES[(k+int(abs(b)))%4],u,v,k*77%360])
RATE=[];GRANDS={q[0] for q in PB.FIXES if not q[0].startswith(('gf_drapeaux','gf_barriere','gf_arche'))}
