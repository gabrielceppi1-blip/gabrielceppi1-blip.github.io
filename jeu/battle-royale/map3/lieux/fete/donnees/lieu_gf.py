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
sys_=__import__('sys');sys_.path.insert(0,SC+'equipes/vertige/pylib');sys_.path.insert(0,SC+'equipes/fete/donnees')
import shapely as sh
def formes(G):
    """streets, paved ring round the stands and forecourt, pavements of the houses, in true shapes"""
    w=lambda P:[W(*q) for q in P];AX=[w(P) for P,_ in PB.RUES];ro=sh.union_all([sh.LineString(w(P)).buffer(.01) for P in PB.routes(G,175)]);ba={n:sh.Polygon(w(PB.contour_b(n))) for n in PB.BAT};pel=sh.Polygon(w(PB.PISTE));T=[n for n in PB.BAT if PB.BAT[n]['g']=='T'];im=sh.union_all([b.buffer(1.7 if PB.BAT[n]['g']=='B' else .02,join_style='mitre') for n,b in ba.items() if n not in('scene','regie')]+[pel])
    ru=sh.union_all([sh.LineString(a).buffer(l,quad_segs=6) for a,(_,l) in zip(AX,PB.RUES)]+[sh.Polygon(w(PB.PARKING))]).buffer(2.4).buffer(-2.4).difference(ro.buffer(1.2)).difference(im);ru=sh.union_all([g for g in sh.get_parts(ru) if g.area>30])
    try: VH=[q for q in json.load(open(D+'donnees/bots_gf.json'))['garde']+json.load(open(D+'donnees/ajouts_gf.json')) if q[0].startswith(('gf_camion','vt_cami')) and q[3] is None]
    except Exception: VH=[]
    bay=sh.union_all([sh.Polygon(w(PB.tourne(PB.rc(-a-.9,a+.9,-c-.8,c+.8),q[1],q[2],q[4]))) for q in VH if q[0] in PB.HAUTS for a,c in(PB.HAUTS[q[0]],)]+[sh.Point(0,0).buffer(.01)])
    pl=sh.union_all([sh.Polygon(w(PB.PLACE)).buffer(2.),*[sh.LineString(w(P)).buffer(l,quad_segs=5) for P,l in PB.ALLEES],*[ba[n].buffer(3.) for n in('roue','manege','chute','phare')],sh.union_all([ba[n].buffer(5.2) for n in T]+[pel.buffer(3.)]).buffer(5.).buffer(-5.)]).buffer(-1.4).buffer(2.8).buffer(-1.4).difference(ru).difference(im).difference(ro.buffer(5.))
    tr=sh.union_all([ru.buffer(1.7),sh.union_all([ba[n].buffer(3.) for n in ba if n not in T]),bay]).buffer(1.2).buffer(-1.2).difference(ro.buffer(5.)).difference(ru).difference(pl).difference(im);tr=sh.union_all([g for g in sh.get_parts(tr) if g.geom_type=='Polygon' and g.area>1.])
    return dict(rue=ru,trot=tr,place=pl,axes=AX,routes=ro,bati=im)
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
    ZB.update(gaufre=.35,roue=.7,chute=.6,manege=.05)      # au niveau de la place : plus de talus entre eux (29 dec.)
    n1,n2=bruit(5.,1),bruit(2.2,2);dal=np.minimum(DPL,np.minimum.reduce([PB.dseg(U,V,a,b)-w for P,w in PB.ALLEES for a,b in zip(P,P[1:])]));cible=hs+.10*n1*s01((RU-1.)/3.)*s01((DBM-4)/4.)*s01((dal-3.)/5.)
    a,b=PB.ALLEES[0][0];ban=(abs(V-a[1])<7)&(U>a[0]-2)&(U<b[0]+2);iu=np.clip(np.round(U+200).astype(int),0,400);nb_=np.bincount(iu[ban],minlength=401);pr=np.bincount(iu[ban],hs[ban],401)/np.maximum(nb_,1);ou=np.nonzero(nb_)[0];pr=nd.gaussian_filter1d(np.interp(np.arange(401),ou,pr[ou]),6.);_d=PB.dseg(U,V,a,b);ka=np.where(V<a[1],1-s01((_d-12.)/11.),1-s01((_d-10.)/6.));cible=cible*(1-ka)+np.interp(U+200,np.arange(401),pr)*ka
    a,b=PB.ALLEES[1][0];ban=(abs(U-a[0])<4.5)&(V>a[1]+4)&(V<b[1]+2);iv=np.clip(np.round(V+200).astype(int),0,400);nb_=np.bincount(iv[ban],minlength=401);p2=np.bincount(iv[ban],hs[ban],401)/np.maximum(nb_,1);p2[185:197]=np.interp(a[0]+200,np.arange(401),pr);nb_[185:197]=1;ou=np.nonzero(nb_)[0];p2=nd.gaussian_filter1d(np.interp(np.arange(401),ou,p2[ou]),6.);k2=(1-s01((PB.dseg(U,V,a,b)-4.)/5.))*(1-ka);cible=cible*(1-k2)+np.interp(V+200,np.arange(401),p2)*k2      # la rue des maneges, pareil
        # la grande allee : une seule pente reguliere, plate en travers
    k=1-s01((DPL-1.)/10.);kg=1-s01((DGH-.5)/7.);cible=cible*(1-kg)+(ZB['gare']-.14)*kg;cible=cible*(1-k)-.02*k;km=1-s01((DB['manege']-5.)/5.);cible=cible*(1-km)-.02*km      # paves plats au pied du manege
    poi=np.zeros(U.shape);som=np.zeros(U.shape)
    for n,d in DB.items(): e=1-s01((d-2.4)/6.);w=e/(np.maximum(d,0)+.6);poi=np.maximum(poi,e);som_=w;cible_=ZB[n]-(.17 if PB.BAT[n]['g']=='B' else .07);som+=som_;gr['_']=gr.get('_',0)+som_*cible_
    cible=cible*(1-poi)+gr['_']/np.maximum(som,1e-9)*poi;du=np.minimum.reduce([np.where(d<(-.4 if PB.BAT[n]['g']=='B' else -2.2),-1.,1.) for n,d in DB.items()]);cible=np.where(du<0,cible-.5,cible);cible=np.where(PB.dpoly(U,V,PB.PISTE)<-.6,-.12,cible)
    dpk=PB.dpoly(U,V,PB.PARKING);kp=1-s01((dpk-1.)/9.);cible=cible*(1-kp)+round(float(np.median(hs[dpk<0])),2)*kp      # le parking est plat
    m=s01((dr-4.4)/4.)*np.where(De,1.,0.);m0_=m;m=nd.gaussian_filter(np.maximum(s01((nd.distance_transform_edt(co))/7.),(DBM<5.)*1.)*m,1.)*(dr>4.4);m=np.maximum(m,np.maximum(kp,1-s01((np.minimum(dal,DB['manege']-5.)-5.)/7.))*s01((dr-4.4)/4.));HB=np.where(m>1e-3,h*(1-m)+cible*m+ZL,h0)
    # the streets lie 12 cm lower than the pavements; the step fades where they meet the road round the town
    FO.clear();FO.update(formes(G));pt=sh.points(_x.astype(float),_y.astype(float));dR,dT,dP=[sh.distance(FO[k],pt) for k in('rue','trot','place')];fade=s01((dr-5.)/5.)*.12
    objets(G)
    # le jeu ne penche pas un objet : le sol est mis a plat sous chaque grand objet (sauf la chaussee), et se raccorde en 2 m
    import sys as _sy;obj=[[q[0],q[1],q[2],q[4]] for q in I if q[3] is None and q[0] in PB.HAUTS]+([[q[0],q[1],q[2],q[4]] for q in json.load(open(D+'donnees/ajouts_gf.json')) if q[3] is None] if 'pose' not in _sy.argv and os.path.exists(D+'donnees/ajouts_gf.json') else [])
    libre=s01((dR-.2)/1.4)*s01((DBM-2.6)/1.2)*s01((dr-4.6)/1.5);som=np.zeros_like(HB);poi=np.zeros_like(HB);mx=np.zeros_like(HB)
    for q in obj:
        a,b=PB.HAUTS.get(q[0],(.9,.7));t=math.radians(q[3]);X,Y=abs((U-q[1])*math.cos(t)+(V-q[2])*math.sin(t)),abs(-(U-q[1])*math.sin(t)+(V-q[2])*math.cos(t));e=np.hypot(np.maximum(X-a-.35,0),np.maximum(Y-b-.35,0));w=1-s01(e/3.)
        if (e<=0).sum()<2: continue
        z_=float(np.median(HB[e<=.5]));k_=w**2/(e+.15);som+=k_*z_;poi+=k_;mx=np.maximum(mx,w)
    mx=mx*libre*(PB.dpoly(U,V,PB.PISTE)>.5);HB=np.where(poi>0,HB*(1-mx)+som/np.maximum(poi,1e-9)*mx,HB)
    NIV.clear();NIV.update(base=H.copy(),creux=np.zeros_like(H));NIV['base'][I0:I1,J0:J1]=HB;NIV['creux'][I0:I1,J0:J1]=fade;H[I0:I1,J0:J1]=HB-fade*(dR<.5)*(DBM>.8)
    BATS[:]=[['entrepot_gf_'+n,b['u'],b['v'],ZB[n],b['a']] for n,b in PB.BAT.items()]+[['entrepot_gf_coaster',PB.GH['u'],PB.GH['v'],ZB['gare'],PB.GH['a']]]
    # ---- what the ground is made of
    K=S[:,I0:I1,J0:J1];t=lambda l,g,a,b:s01((bruit(l,g)-a)/(b-a));z=(co|(DBM<4))&(dr>3.6);mm=nd.gaussian_filter(z.astype(float),1.2)*(dr>3.6)
    f=lambda d,l:1-s01((d-.1)/l);rue,tro,dp=f(dR,.7),f(dT,1.3),f(dP,.7);voie=np.maximum(np.maximum(rue,tro),dp);nu=1-voie;mm=np.maximum(mm,rue*(dr>1.5))
    ton=np.where(rue>.45,236,np.where(dp>.5,13,51));te=t(3.,24,.9,1.9);ga=t(2.4,25,1.,1.9);ha=t(2.6,23,.9,1.6);pied=np.exp(-((DBM-2.9)/.5)**2)*t(1.6,31,.3,1.)+np.exp(-((dR-.35)/.35)**2)*(dR>0)*t(1.4,32,.7,1.4)*.8   # weeds at the foot of the walls and along the kerbs
    for k_,v in {0:nu*(28+150*te),1:0*nu,2:0*nu,5:0*nu,7:255*np.clip(voie,0,1),8:nu*np.where(ha>.5,150+50*ha,104+16*n2)*(1-.75*te)+(1-nu)*np.clip(pied,0,1)*92*(rue<.3),11:nu*200*ga*(1-ha)}.items(): K[k_][:]=np.clip(K[k_]*(1-mm)+v*mm,0,255).astype('u1')
    K[3][mm>.4]=ton[mm>.4].astype('u1');K[10][mm>.5]=0;K[10][PB.dpoly(U,V,PB.PISTE)<1.]=0;K[8][PB.dpoly(U,V,PB.PISTE)<1.]=0;return ZL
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
    AS=[('vt_banc',4.2,v,90) for v in(-1,9)]+[('vt_banc',28.4,v,-90) for v in(3.,)]+[('vt_bac',u,v,0) for u in(4,28) for v in(-18.6,16)]+[('gf_parasol',u,-18.4,0) for u in(6.9,10.4,21.6,25.1)]+[('vt_banc',u,-2.2,180) for u in(-52,-24.4,0)]+[]+[('vt_bac',u,v,90) for u in(-67.5,) for v in(-14.4,-1.6)]+[('vt_poubelles',u,v,a) for u,v,a in((-49.6,58.4,0),(-10,-20.4,180))]+[('vt_velos',-70,-26,90),('vt_banc',-20.8,34.6,-90),('vt_bac',-28.8,17.6,90)]
    for n,u,v,a in AS: pris(n,u,v,a,.25) or I.append([n,u,v,None,a])
    I.append(['gf_places',BAIE_,-60.5,None,0])
    ES=('arbre_erable','arbre_hetre','arbre_bouleau','arbre_chene')          # trees in rows, no scattered bush
    for (a,b),(c,d),n in(((-29,-25),(-1,-25),5),((-44,69.6),(8,69.6),6),((-66,11),(-66,26),3),((33,-49.4),(66,-49.4),5)):
        for k in range(n):
            q_=k/max(1,n-1);u,v=a+(c-a)*q_,b+(d-b)*q_
            if min(float(PB.dpoly(np.array(u),np.array(v),PB.contour_b(m))) for m in PB.BAT)>2.6 and float(PB.drue(np.array(u),np.array(v)))>1.2 and float(droutes(G,*W(np.array(u),np.array(v))))>4.8 and all(math.hypot(u-o[1],v-o[2])>2.2 for o in I): ARB.append([ES[(k+int(abs(b)))%4],u,v,k*77%360])
RATE=[]
