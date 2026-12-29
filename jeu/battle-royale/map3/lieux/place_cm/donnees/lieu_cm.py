"""lieu_cm.py : terrain (colline a trois terrasses), dallages et objets de CENT-MARCHES, repere (u, v, z) de plan_cm.py ; tout est lu sur le terrain du moment."""
import json,math,os,random,sys,gzip,numpy as np
from scipy import ndimage as nd
import plan_cm as PB
from plan_cm import W,L,O,TOUR,S as SC,D
N,R_=2561,1280;s01=PB.s01;NOM=PB.NOM
_t=open(SC+'equipes/beton/donnees/lieu_bf.py',encoding='utf8').read()
for k in('lis_sol','ecrit_sol'): exec('def '+k+_t.split('def '+k)[1].split('\ndef ')[0])
RY=125;I0,I1,J0,J1=[int(round(q)) for q in(R_-O[1]-RY,R_-O[1]+RY,R_+O[0]-RY,R_+O[0]+RY)];yy,xx=np.mgrid[I0:I1,J0:J1];_x,_y=xx-R_,R_-yy;U,V=L(_x,_y)
def bruit(l,g): b=nd.gaussian_filter(np.random.default_rng(g).standard_normal(U.shape),l,mode='wrap');return b/b.std()
sys.path.insert(0,SC+'equipes/vertige/pylib')
import shapely as sh
contour=PB.contour_l;dedans=PB.dedans;FO={};NIV={};BATS=[];ZB={};I=[];ARB=[];BUI=[];RATE=[];COF=[]
def niveau(u,v): return sum(v>float(PB.ligne(k,u)) for k in range(3)) if -58<u<74 else 0
def formes(G):
    """two access streets, the square, the terraces, all paved, in true shapes"""
    w=lambda P:sh.Polygon([W(*q) for q in P]).buffer(0);AX=[[W(*q) for q in P] for P,_ in PB.RUES];ro=sh.union_all([sh.LineString([W(*q) for q in P]).buffer(.01) for P in PB.routes(G,175)]);ba=sh.union_all([w(PB.contour_b(n)).buffer(1.6 if b['g'] in 'SHO' else .05,join_style='mitre') for n,b in PB.BAT.items()])
    ln=lambda k,us,d:[(float(u),float(PB.ligne(k,u))+d) for u in us];X=((-50,64),(-41,53),(-30,49));T=[]
    for k,(a,b) in enumerate(X): us=np.linspace(a,b,40);T.append(w(ln(k,us,2.75)+(ln(k+1,us,-.2)[::-1] if k<2 else [(48,47),(41,61),(-23,61),(-29,48)])))
    cr=sh.union_all([w(ln(k,np.linspace(a-6,b+6,40),-.1)+ln(k,np.linspace(a-6,b+6,40),2.75)[::-1]) for k,(a,b) in enumerate(X)]+[w(PB.rc(17.2,21.8,-17.6,33.2))]);ru=sh.union_all([sh.LineString(a).buffer(l,quad_segs=6) for a,(_,l) in zip(AX,PB.RUES)]).difference(ro.buffer(1.2)).difference(ba)
    pl=sh.union_all([w(PB.PLACE).buffer(2.).difference(sh.union_all([w(ln(0,np.linspace(-60,74,60),-.2)+[(74,70),(-60,70)])]))]+T).difference(ba).difference(cr).difference(ru).difference(ro.buffer(5.));pl=sh.union_all([g for g in sh.get_parts(pl) if g.geom_type=='Polygon' and g.area>3]);tr=ru.buffer(1.6).difference(ru).difference(pl).difference(ba).difference(cr).difference(ro.buffer(5.));tr=sh.union_all([g for g in sh.get_parts(tr) if g.geom_type=='Polygon' and g.area>1.])
    return dict(rue=ru,trot=tr,place=pl,axes=AX,routes=ro,bati=ba.union(cr))
def droutes(G,x,y):
    u,v=L(np.asarray(x,float),np.asarray(y,float));return np.minimum(1e9,PB.mini(PB.dseg(u,v,a,b) for P in PB.routes(G,175) for a,b in zip(P,P[1:])))
DB={n:PB.dpoly(U,V,PB.contour_b(n)) for n in PB.BAT};DBM=np.minimum.reduce(list(DB.values()))
def empreinte(): return DBM
def refait(H,S,G):
    """changes H and S in place, gives the height of the local z = 0 (the square)"""
    h0=H[I0:I1,J0:J1].copy();CO=contour(G);De=dedans(CO,U,V);dr=droutes(G,_x,_y);dc=np.maximum(0,-PB.dpoly(U,V,CO));dp=PB.dpoly(U,V,PB.PLACE);ZL=round(float(np.median(h0[dp<0])),2);h=h0-ZL;re=PB.relief(U,V,dr,dc);re=np.where((U<-8)|(V<33),re,re)
    pw=np.maximum(1-s01((np.minimum(dp,DBM)-2.)/13.),s01(re/1.2));hs=nd.gaussian_filter(h,5.);cible=hs*(1-pw)+re
    tr=(abs(U-PB.FUN['u'])<3.3)&(V>PB.FUN['v0']-1.5)&(V<PB.FUN['v1']+.5);cible=np.where(tr,np.minimum(cible,PB.zfun(np.maximum(V,PB.FUN['v0']))-.55),cible)
    for n,d in DB.items(): z=PB.BAT[n]['z'];ZB[n]=round(z+.04,2);cible=np.where(d<-.3,np.minimum(cible,z-.55),cible)
    m=s01((dr-4.4)/6.)*s01(dc/7.);HB=np.where(m>1e-3,h*(1-m)+cible*m+ZL,h0);FO.clear();FO.update(formes(G));pt=sh.points(_x.astype(float),_y.astype(float));dR,dT,dP=[sh.distance(FO[k],pt) for k in('rue','trot','place')];fade=s01((dr-5.)/5.)*.12;objets(G)
    NIV.clear();NIV.update(base=H.copy(),creux=np.zeros_like(H));NIV['base'][I0:I1,J0:J1]=HB;NIV['creux'][I0:I1,J0:J1]=fade;H[I0:I1,J0:J1]=HB-fade*(dR<.5)*(DBM>.8)
    K=S[:,I0:I1,J0:J1];t=lambda l,g,a,b:s01((bruit(l,g)-a)/(b-a));co=PB.coeur(G,U,V);z=(co|(DBM<4)|(re>.3))&(dr>4.);mm=nd.gaussian_filter(z.astype(float),1.2)*(dr>4.);f=lambda d,l:1-s01((d-.1)/l);rue,tro,dq=f(dR,.7),f(dT,1.3),f(dP,.7);voie=np.maximum(np.maximum(rue,tro),dq);nu=1-voie;mm=np.maximum(mm,rue*(dr>1.5));ton=np.where(rue>.45,236,np.where(dq>.5,13,51));ha=t(2.6,23,.9,1.6);pied=np.exp(-((DBM-.6)/.5)**2)*t(1.6,31,.6,1.2)
    for k_,v in {0:nu*20,1:0*nu,2:0*nu,5:0*nu,7:255*np.clip(voie,0,1),8:nu*(120+60*ha)+(1-nu)*np.clip(pied,0,1)*60*(rue<.3),11:0*nu}.items(): K[k_][:]=np.clip(K[k_]*(1-mm)+v*mm,0,255).astype('u1')
    K[3][mm>.4]=ton[mm>.4].astype('u1');K[10][(mm>.5)&(voie>.2)]=0;BATS[:]=[['entrepot_cm_'+n,b['u'],b['v'],ZB[n],b['a']] for n,b in PB.BAT.items()]+[['entrepot_cm_'+n,0,0,0.,0] for n in('marches','ouest','est')];return ZL
def objets(G):
    I.clear();ARB.clear();BUI.clear()
    for n,u,v,a in PB.OBJ: k=niveau(u,v);I.append([n,round(u,2),round(v,2),round(PB.HE*k+.03,2) if k else None,round(a,1)])
    g=PB.BAT['garage'];(u,v),=PB.tourne([(.2,.4)],g['u'],g['v'],g['a']);I.append(['tv_citadine',round(u,2),round(v,2),.05,round(g['a']+90,1)])      # a true car in the garage
    LP=[(PB.AXE+s*9.5,v) for s in(-1,1) for v in(-31.5,-44.5,-62.)]+[PB.F(f,k,x,3.3) for f,k,X in(('O',0,(-3.,-16.,-30.)),('E',0,(9.,24.,38.)),('O',1,(-3.,-20.,-33.)),('E',1,(4.,18.,29.)),('O',2,(-4.,-16.)),('E',2,(8.,20.))) for x in X]
    for u,v in LP: k=niveau(u,v);I.append([PB.LAMPE,round(u,2),round(v,2),round(PB.HE*k+.03,2) if k else None,0])
    q=random.Random(7);C=contour(G);T=[];ES=('arbre_erable','arbre_hetre','arbre_erable','arbre_bouleau');[ARB.append(['arbre_erable',u,v,(i*77)%360]) for i,(u,v) in enumerate(PB.ARBRES)]
    pav=sh.union_all([FO[k] for k in('rue','trot','place','bati')]);sh.prepare(pav)
    for _ in range(1500):       # a few trees on the outer slopes only: the frame of the hill, never in the streets
        u,v=q.uniform(-78,80),q.uniform(-80,80)
        if len(T)<24 and pav.distance(sh.Point(W(u,v)))>6 and bool(dedans(C,np.array(u),np.array(v))) and float(droutes(G,*W(np.array(u),np.array(v))))>8 and all(math.hypot(u-a,v-b)>10 for a,b in T): T.append((u,v));ARB.append([ES[len(T)%4],u,v,round(q.uniform(0,360))])
