"""lieu_ml.py : terrain, sols et objets de MORTE-LUNE ; tout est lu sur le terrain du moment. `python lieu_ml.py <pret>` ecrit niveaux.json (hauteur de chaque batiment)"""
import json,math,os,random,sys,gzip,numpy as np
from scipy import ndimage as nd
import plan_ml as PB
from plan_ml import W,L,O,TOUR,S as SC,D,M
N,R_=2561,1280;s01=lambda t:(lambda t:t*t*(3-2*t))(np.clip(t,0,1));NOM=PB.NOM
_t=open(SC+'equipes/beton/donnees/lieu_bf.py',encoding='utf8').read()
for k in('lis_sol','ecrit_sol'): exec('def '+k+_t.split('def '+k)[1].split('\ndef ')[0])
RY=112;I0,I1,J0,J1=[int(round(q)) for q in(R_-O[1]-RY,R_-O[1]+RY,R_+O[0]-RY,R_+O[0]+RY)];yy,xx=np.mgrid[I0:I1,J0:J1];_x,_y=xx-R_,R_-yy;U,V=L(_x,_y)
def bruit(l,g): b=nd.gaussian_filter(np.random.default_rng(g).standard_normal(U.shape),l,mode='wrap');return b/b.std()
sys.path.insert(0,SC+'equipes/vertige/pylib')
import shapely as sh
contour=PB.contour_l;dedans=PB.dedans;ZB={};FO={};NIV={}
def droutes(G,x,y):
    u,v=L(np.asarray(x,float),np.asarray(y,float));d=np.full(np.shape(u),1e9)
    for P in PB.routes(G,175):
        for a,b in zip(P,P[1:]):
            if math.hypot(*a)<190: d=np.minimum(d,PB.dseg(u,v,a,b))
    return d
DB={n:PB.dpoly(U,V,PB.contour_b(n)) for n in PB.BAT};DBM=np.minimum.reduce(list(DB.values()))
PLAT=dict(manoir=PB.tourne(PB.rc(-26.6,26.6,-14.2,14.),*PB.MA),gloriette=PB.BASSIN)
def formes():
    w=lambda P:[W(*q) for q in P];im=sh.union_all([sh.Polygon(w(PB.contour_b(n))).buffer(.6) for n in PB.BAT if n!='gloriette']);ha=sh.union_all([sh.LineString(w(s)).buffer(.75) for s in PB.segs()]);T_=sh.LineString(w(PB.TUN)).buffer(4.2).union(sh.Point(W(*PB.TUN[1])).buffer(5.4));ba=sh.Polygon(w(PB.BASSIN)).buffer(1.9)
    al=sh.union_all([sh.LineString(w(P)).buffer(l,quad_segs=5) for P,l in PB.CHEMINS]);co=sh.Point(W(*M(0.,-24.))).buffer(8.).union(sh.Polygon(w(PB.tourne(PB.rc(-11.,11.,-15.,-9.),*PB.MA))).buffer(1.5)).union(sh.Point(W(*M(0,25.))).buffer(5.4)).union(sh.Point(W(*M(0,-52.))).buffer(4.4)).union(sh.Polygon(w([M(*q) for q in PB.rc(29.,51.6,-16.6,-3.)]))).union(sh.Polygon(w([M(*q) for q in PB.rc(62.6,78.4,-12.4,-4.)])))
    pl=al.union(co).buffer(1.2).buffer(-1.2).difference(ha).difference(im).difference(T_).difference(ba);pl=sh.union_all([g for g in sh.get_parts(pl) if g.area>3]);return dict(place=pl,bati=im,routes=sh.union_all([sh.LineString(w(P)) for P in PB.routes(G_[0],175)]))
G_=[None]
TAILLE=dict(ml_parterre=(2.7,1.8),ml_parterre2=(2.7,1.8),ml_parterre3=(1.8,1.8),ml_fontaine=(3.4,3.4),ml_serre=(2.8,1.7),ml_carre=(1.9,1.),ml_carre2=(1.9,1.),ml_carre3=(1.9,1.),ml_grille=(3.7,.8),ml_grille2=(3.2,.8),ml_tonnelle=(1.7,1.7),ml_statue_lune=(1.1,1.1),ml_salon=(1.2,1.2),ml_banc=(1.,.3),ml_breche=(2.,1.2),ml_if=(.8,.8),ml_if2=(.9,.9),ml_if3=(1.,1.),ml_citronnier=(.6,.6),ml_urne=(.4,.4),ml_lampe=(.25,.25),ml_brouette=(.9,.4),ml_porte_a=(1.4,.35),ml_porte_b=(1.6,.35))
I=[];ARB=[]
def objets():
    """[name, u, v, turn] : hedges, walls, gates, then the garden, place by place"""
    I.clear();ARB.clear();TH_=(1.5,2.,2.5,3.,3.5,4.,4.5);TM_=(1.,1.5,2.,2.5,3.,3.5,4.,4.5,5.)
    def pieces(a,b,T,mx,nom):
        l=math.dist(a,b);n=max(1,math.ceil(l/mx-1e-6));p=l/n;t=next(q for q in T if q>=p-.02);g=math.degrees(math.atan2(b[1]-a[1],b[0]-a[0]))
        for i in range(n): f=(i+.5)/n;I.append(['%s_%d'%(nom,round(t*10)),a[0]+(b[0]-a[0])*f,a[1]+(b[1]-a[1])*f,g+(180 if i%2 else 0)])
    [pieces(a,b,TH_,4.5,'ml_haie') for a,b in PB.HAIES];[pieces(a,b,TM_,5.,'ml_mur'+'ab'[k%3!=0]) for k,(a,b) in enumerate(PB.MURS)];[pieces(a,b,TM_,5.,'ml_mura') for a,b in PB.seg_enceinte()]
    P_=lambda a,b,t:(a[0]+(b[0]-a[0])*t,a[1]+(b[1]-a[1])*t);PO=[]
    for k,t,w,g in PB.TROUS:
        a,b=PB.ENCEINTE[k],PB.ENCEINTE[(k+1)%len(PB.ENCEINTE)];c=P_(a,b,t);an=math.degrees(math.atan2(b[1]-a[1],b[0]-a[0]));PO.append(c)
        if g=='breche': e=((b[0]-a[0])/math.dist(a,b),(b[1]-a[1])/math.dist(a,b));[I.append(['ml_breche',c[0]+s*e[0]*(w/2+.2),c[1]+s*e[1]*(w/2+.2),an+90*s+20]) for s in(-1,1)]
        else: I.append([{'grille':'ml_grille','grille2':'ml_grille2'}.get(g,'ml_porte_a' if w<2.1 else 'ml_porte_b'),*c,an])
    for k,(a,b,t,w) in enumerate(PB.GAPS[PB.NG0:PB.NG1]): c=P_(a,b,t);PO.append(c);I.append(['ml_porte_a' if w<2.1 else 'ml_porte_b',*c,math.degrees(math.atan2(b[1]-a[1],b[0]-a[0]))])
    for a,b,t,w in PB.GAPS[:PB.NG0]: PO.append(P_(a,b,t))
    k=0
    for n,u,v,a,_,_ in PB.SUJETS: nn=dict(ml_calvaire='ml_tonnelle').get(n,n);k+=n=='ml_if';I.append([nn,u,v,a])
    SG=PB.segs();fix=len(I);CH=[(a,b,l) for P,l in PB.CHEMINS for a,b in zip(P,P[1:])]
    def lib(u,v,m,route=.3):
        A,B_=np.array(u),np.array(v)
        if not bool(dedans(PB.ENCEINTE,A,B_)) or min(float(PB.dpoly(A,B_,PB.contour_b(n))) for n in PB.BAT if n!='gloriette')<m+1.2 or float(PB.dpoly(A,B_,PB.BASSIN))<m+1.6: return False
        if min(float(PB.dseg(A,B_,a,b)) for a,b in SG)<m+.65 or any(math.hypot(u-a,v-b)<m+1.7 for a,b in PO) or min(float(PB.dseg(A,B_,a,b))-l for a,b,l in CH)<m*.75-.2+route: return False
        return all(math.hypot(u-o[1],v-o[2])>m+.35+max(TAILLE.get(o[0],(.6,.6))) for o in I if not o[0].startswith(('ml_haie','ml_mur')))
    def met(n,u,v,a,route=.3):
        hx,hy=TAILLE.get(n,(.6,.6));g=math.radians(a);ok=all(lib(u+x*hx*math.cos(g)-y*hy*math.sin(g),v+x*hx*math.sin(g)+y*hy*math.cos(g),.3,route) for x in(-1,-.33,.33,1) for y in(-1,0,1));ok and I.append([n,u,v,a]);return ok
    G=lambda n,x,y,a,r=.0:met(n,*M(x,y),PB.MA[2]+a,r)
    I.append(['ml_tonnelle',*PB.LX(0.,0.),PB.MA[2]]);NON=[]
    def G(n,x,y,a=0): met(n,*M(x,y),PB.MA[2]+a,0.) or NON.append((n,x,y))
    for e in(-1,1):      # tout est symetrique de part et d'autre de l'axe
        for y in(19.6,34.6): G('ml_parterre',e*8.8,y)
        G('ml_banc',e*3.2,37.2,90);G('ml_banc',e*4.4,-37.5,90);G('ml_banc',e*4.4,-44.5,90);G('ml_urne',e*3.1,46.);[G('ml_lampe',e*x,y) for x,y in((4.2,-32.),(4.2,-51.),(3.1,32.),(3.1,18.6))]
    [G('ml_citronnier',x,22.2) for x in(35.,40.,45.,50.,55.)];[G('ml_lampe',x,7.1) for x in(33.,39.,56.2)];G('ml_banc',36.,6.9);G('ml_banc',53.4,6.9);G('ml_banc',63.,22.2);G('ml_banc',76.,22.2);G('ml_brouette',-32.4,-33.4)
    for i,x in enumerate((-46.9,-42.05,-35.9,-31.05)):      # le potager, au cordeau
        for j,y in enumerate((6.5,-2.4,-6.8)):
            if j or i<2: G(('ml_carre','ml_carre3','ml_carre2')[(i+j)%3],x,y)
    G('ml_serre',-33.6,6.8)
    AR=[('arbre_erable',e*22.6,y,.9) for e in(-1,1) for y in(-20.5,-26.,-36.,-41.5)]+[('arbre_hetre',21.4,y,.85) for y in(17.5,32.,39.)]+[('arbre_bouleau',x,14.6,.9) for x in(34.,40.5,47.,53.5)]+[('arbre_chene',x,43.,.85) for x in(35.,43.,51.,59.)]+[('arbre_chene',x,-32.6,.85) for x in(34.,42.,50.,58.)]+[('arbre_erable',x,y,.5) for x in(-45.,-40.,-35.,-30.) for y in(-18.6,-24.4,-35.6,-41.4)]
    for k,(n,x,y,t) in enumerate(AR):
        u,v=M(x,y);A,B_=np.array(u),np.array(v)
        if bool(dedans(PB.ENCEINTE,A,B_)) and min(float(PB.dseg(A,B_,a,b)) for a,b in SG)>1.2 and min(float(PB.dpoly(A,B_,PB.contour_b(q))) for q in PB.BAT if q!='gloriette')>2.6 and float(PB.dpoly(A,B_,PB.BASSIN))>3. and min(float(PB.dseg(A,B_,a,b))-w for a,b,w in CH)>.6: ARB.append([n,u,v,(k*77)%360,t])
        else: NON.append((n,x,y))
    print('poses a la main',len([o for o in I if not o[0].startswith(('ml_haie','ml_mur'))]),'haies et murs',len([o for o in I if o[0].startswith(('ml_haie','ml_mur'))]),'arbres',len(ARB),'refuses',NON)
def refait(H,S,G):
    """changes H and S in place, gives the height of the local z = 0 (the foot of the manor)"""
    G_[0]=G;h0=H[I0:I1,J0:J1].copy();dr=droutes(G,_x,_y);de=PB.dpoly(U,V,PB.ENCEINTE);ZL=round(float(np.median(h0[DB['manoir']<0])),2);h=h0-ZL;hs=nd.gaussian_filter(h,5.);ZB.clear()
    for n in PB.BAT: ZB[n]=0. if n=='manoir' else round(float(np.median(hs[(DB[n]<1.5) if n not in PLAT else (PB.dpoly(U,V,PLAT[n])<0)]))+.05,2)
    ZB['etang']=ZB['gloriette'];tg=(0.,round(ZB['ecuries']*.3,3),ZB['ecuries']);cible=hs+.10*bruit(5.,1)*s01((DBM-4)/4.);so=np.zeros_like(h);sw=np.zeros_like(h);pm=np.zeros_like(h)
    def plat(d,z,la=7.):
        e=1-s01(d/la);w=e**2/(np.maximum(d,0)+.35);so[:]+=w*z;sw[:]+=w;pm[:]=np.maximum(pm,e)
    for n in PB.BAT: plat((PB.dpoly(U,V,PLAT[n]) if n in PLAT else DB[n])-2.4,ZB[n]-.17)
    p=PB.TUN;l=[math.dist(p[0],p[1]),math.dist(p[1],p[2])]
    def axe(a,b): e=((b[0]-a[0]),(b[1]-a[1]));t=np.clip(((U-a[0])*e[0]+(V-a[1])*e[1])/(e[0]**2+e[1]**2),0,1);return PB.dseg(U,V,a,b),t
    d1,t1=axe(p[0],p[1]);d2,t2=axe(p[1],p[2]);dn=np.hypot(U-p[1][0],V-p[1][1]);plat(np.minimum(d1-4.6,dn-6.),tg[0]+(tg[1]-tg[0])*t1,6.);plat(d2-4.6,tg[1]+(tg[2]-tg[1])*t2,6.)
    cible=cible*(1-pm)+so/np.maximum(sw,1e-9)*pm;objets()
    so=np.zeros_like(h);sw=np.zeros_like(h);mx=np.zeros_like(h)      # le sol est mis a plat sous chaque grand objet
    for n,u,v,a in I:
        if n not in TAILLE or max(TAILLE[n])<.7: continue
        a_,b_=TAILLE[n];t=math.radians(a);X,Y=abs((U-u)*math.cos(t)+(V-v)*math.sin(t)),abs(-(U-u)*math.sin(t)+(V-v)*math.cos(t));e=np.hypot(np.maximum(X-a_-.3,0),np.maximum(Y-b_-.3,0));w=1-s01(e/2.2);k=w**2/(e+.15);z=float(cible[e<=.6].mean()) if (e<=.6).any() else 0.;so+=k*z;sw+=k;mx=np.maximum(mx,w*(pm<.98))
    cible=np.where(sw>0,cible*(1-mx)+so/np.maximum(sw,1e-9)*mx,cible);m=s01((4.-de)/4.)*s01((dr-4.4)/3.);HB=h*(1-m)+cible*m;NIV['base']=H.copy();NIV['base'][I0:I1,J0:J1]=HB+ZL
    for n,d in DB.items(): HB=np.where(d<-.45,ZB[n]-.6,HB) if n!='gloriette' else HB
    x,y=PB.inv('manoir',U,V) if 0 else (None,None);q=lambda n,P:PB.dpoly(U,V,PB.tourne(P,*[PB.BAT[n][k] for k in 'uva']));HB=np.where(q('manoir',PB.rc(16.6,23.4,-10.4,7.4))<1.45,-3.55,HB);HB=np.where(q('ecuries',PB.rc(-14.2,-8.4,-3.8,3.8))<1.45,ZB['ecuries']-3.55,HB);HB=np.where(PB.dpoly(U,V,PB.BASSIN)<.45,np.minimum(HB,ZB['etang']-1.),HB)
    tu=np.minimum(d1,99);HB=np.where((d1<2.95)&(t1>0),np.minimum(HB,tg[0]+(tg[1]-tg[0])*t1-3.43),HB);HB=np.where(d2<2.95,np.minimum(HB,tg[1]+(tg[2]-tg[1])*t2-3.43),HB);HB=np.where(dn<4.3,np.minimum(HB,tg[1]-3.43),HB);H[I0:I1,J0:J1]=HB+ZL;NIV['ZL']=ZL
    FO.clear();FO.update(formes());dP=sh.distance(FO['place'],sh.points(_x.astype(float),_y.astype(float)));K=S[:,I0:I1,J0:J1];t=lambda l,g,a,b:s01((bruit(l,g)-a)/(b-a));mm=nd.gaussian_filter(((de<1.5)&(dr>3.6)).astype(float),1.2)*(dr>3.6);voie=1-s01((dP-.1)/.9);gr=(1-s01((dP-.3)/2.4))*(.45+.55*t(1.6,8,-.3,.8));SG=np.minimum.reduce([PB.dseg(U,V,a,b) for a,b in PB.segs()]);pied=np.exp(-((SG-.8)/.6)**2)*t(1.6,31,-.2,.8)+np.exp(-((DBM-2.9)/.6)**2)*t(1.6,33,0.,1.);te=t(3.,24,.9,1.9);ha=t(2.6,23,.7,1.5);nu=1-voie
    for k_,v in {0:nu*(24+120*te),1:0*nu,2:0*nu,5:0*nu,7:255*voie,8:np.clip(nu*(np.where(ha>.5,150+50*ha,112+16*bruit(2.2,2))*(1-.6*te))*(1-.8*gr)+90*pied*nu,0,235),11:nu*215*np.clip(gr+.5*t(2.4,25,1.1,1.9),0,1)}.items(): K[k_][:]=np.clip(K[k_]*(1-mm)+v*mm,0,255).astype('u1')
    K[3][mm>.4]=np.where(voie>.5,13,51)[mm>.4].astype('u1');K[10][mm>.5]=0;return ZL
def poses(H,ZL):
    """everything that is laid: [name, x, y, z, turn] in the world; the buildings first"""
    sol=lambda x,y:float(nd.map_coordinates(H,[[R_-y],[x+R_]],order=1)[0]);o=[]
    for n,b in PB.BAT.items(): x,y=W(b['u'],b['v']);o.append(['entrepot_ml_'+n,x,y,ZL+ZB[n],(TOUR+b['a'])%360])
    x,y=W(*M(69.5,9.5));o.append(['entrepot_ml_etang',x,y,ZL+ZB['etang'],(TOUR+PB.MA[2])%360]);x,y=W(*PB.TUN[1]);o.append(['entrepot_ml_tunnel',x,y,ZL+round(ZB['ecuries']*.3,3),TOUR%360]);nb=len(o)
    for q in o[:nb]:      # les vrais meubles, chacun a sa place dans son batiment
        f_=D+'pret/'+q[0]+'.json';g=math.radians(q[4]);c,s=math.cos(g),math.sin(g)
        if os.path.exists(f_): o+=[[m,q[1]+x*c-y*s,q[2]+x*s+y*c,q[3]+z,(q[4]+a)%360] for m,x,y,z,a in json.load(open(f_))['assets'][q[0]].get('meubles',[])]
    for n,u,v,a in I:
        g=math.radians(TOUR+a);x,y=W(u,v)
        if n.startswith(('ml_haie','ml_mur')): l=int(n.split('_')[-1])/20;z=[NIVs(x+f*l*math.cos(g),y+f*l*math.sin(g)) for f in(-1,-.5,0,.5,1)];z=(min(z)+max(z))/2 if max(z)-min(z)<1. else min(z)+.5
        else: m=max(.35,.8*max(TAILLE.get(n,(.6,.6))));z=min(NIVs(x+a_*m*.7,y+b_*m*.7) for a_ in(-1,0,1) for b_ in(-1,0,1))
        o.append([n,x,y,z,(TOUR+a)%360])
    return o,nb
def NIVs(x,y): return float(nd.map_coordinates(NIV['base'],[[R_-y],[x+R_]],order=1)[0])
if __name__=='__main__':
    P=sys.argv[1].rstrip('/')+'/';C=json.load(open(P+'m2_carte.json'));G=json.load(open(P+'m2_jeu.json'));H,S=lis_sol(P+'m2_sol.bin.gz',C);ZL=refait(H,S,G);json.dump(ZB,open(D+'donnees/niveaux.json','w'));o,nb=poses(H,ZL);from collections import Counter;print('ZL',ZL,ZB,len(I),'objets',len(ARB),'arbres, place',round(FO['place'].area),'m2');print(Counter(q[0] for q in o if not q[0].startswith(('ml_haie','ml_mur','entrepot'))))
