"""lieu_er.py : terrain, matieres du sol et objets de @NOM@. z = 0 : la cour ; rues, dalles et terrains de sport sont le modele entrepot_pv_sol, le terrain passe 7 cm dessous."""
import json
_t=open('/tmp/claude-0/s/676820219990/scratchpad/equipes/aerodrome/donnees/lieu_vd.py',encoding='utf8').read();exec(_t.split('def formes(G)')[0].replace('import plan_vd as PB','import plan_pv29 as PB').replace('from plan_vd import W','from plan_pv29 import W').replace("D+'pylib'","SC+'equipes/aerodrome/pylib'").replace("NOM='VENT-DEBOUT'","NOM=PB.NOM"))
from shapely import affinity as AF
P9=PB.P9;contour=PB.contour_l;dedans=PB.dedans;FO={};NIV={};BATS=[];ZB={n:0. for n in PB.BAT};I=[];ARB=[];BUI=[];SHOP=[*PB.P9.DEPART,None,0]
def droutes(G,x,y):
    u,v=L(np.asarray(x,float),np.asarray(y,float));d=np.full(np.shape(u),1e9)
    for P in PB.routes(G,175):
        for a,b in zip(P,P[1:]): d=np.minimum(d,PB.dseg(u,v,a,b))
    return d
Z_=P9.surfaces(sh,AF);BIT_=Z_['ru'];AIRE_=sh.union_all([Z_[k] for k in('da','al','bk','sp')]);PAV=sh.union_all([BIT_,AIRE_]);BAT_=Z_['bat'];_p=sh.points(U,V);dPA=sh.distance(PAV,_p);dBI=sh.distance(BIT_,_p);dBA=sh.distance(BAT_,_p);dED=sh.distance(PAV.boundary,_p);dCL=np.full_like(U,1e3);dCH=np.minimum.reduce([PB.dseg(U,V,a,b) for a,b in zip(PB.CHEMIN,PB.CHEMIN[1:])])
def TERRE(c):
    """le ravin du pont, la fosse de la tranchee"""
    if PB.QUI=='pont': return np.minimum(c,P9.ravin(U,V)-np.where(dPA<1.4,.06,0.))
    if PB.QUI=='tuyaux': return np.where(sh.distance(Z_['bk'],_p)<1.45,-1.78,c)
    return c
def refait(H,S,G):
    h0=H[I0:I1,J0:J1].copy();dr=droutes(G,_x,_y);ZL=P9.ZL;h=h0-ZL;d=np.minimum(dPA,np.maximum(dBA-1.,0.));n1,n2=bruit(5.,1),bruit(2.2,2);pe=PB.pente(U,V);clo=sh.contains(PB._R,_p)
    # flat inside the fence, joins the land around in 14 m ; under the paving 7 cm lower
    lis=np.where(clo,0.,1.);lis=nd.gaussian_filter(lis,1.);cible=h*s01((d-2.)/13.)*lis+(.05*n1+.02*n2)*s01((d-1.5)/4.)-.02
    k=1-s01((dCL-1.)/3.);cible=cible*(1-k)-.02*k;cible=np.where((dPA<.05)&(dED>.75),-.07+pe,cible);cible=np.where((dPA<.05)&(dED<=.75),-.05+pe,cible);cible=np.where((dPA<1.4)&(dPA>=.05),np.minimum(cible,-.05),cible);cible=np.where((dBA<.05),-.12,cible);cible=TERRE(cible)
    m=np.where((d<16.)|clo,1.,0.)*s01((dr-3.0)/2.4);m=np.maximum(nd.gaussian_filter(m,1.)*(dr>3.),((d<.6)|(dCL<1.4)|clo&(dCL<30))*(dr>3.3));HB=np.where(m>1e-3,h*(1-m)+cible*m+ZL,h0);w=(dBI<.5)&(dr>1.2);lim=np.maximum(pe,-.70);HB[w]=np.minimum(HB[w],(ZL+lim-.05)[w]);H[I0:I1,J0:J1]=HB
    FO.clear();FO.update(rue=BIT_,trot=sh.Polygon(),place=AIRE_,routes=None);NIV.clear();NIV.update(base=H.copy(),creux=np.zeros_like(H));BATS[:]=[['entrepot_pv_'+n,b['u'],b['v'],0.,b['a']] for n,b in PB.BAT.items()]+[['entrepot_pv_'+n,0.,0.,0.,0.] for n in('sol_'+PB.QUI,)]
    K=S[:,I0:I1,J0:J1];t=lambda l,g,a,b:s01((bruit(l,g)-a)/(b-a));z=(clo|(d<9.)|(dCL<2.)|(dCH<2.4))&(dr>1.2);mm=nd.gaussian_filter(z.astype(float),1.)*(dr>1.2);f=lambda D_,l:1-s01((D_-.1)/l);voie=f(np.minimum(dPA,dBA),.7);nu=1-voie
    te=t(3.,24,1.3,2.2);ga=t(2.4,25,1.5,2.3);ha=t(2.6,23,.9,1.6);use=np.exp(-((np.minimum(dPA,dBA)-.7)/1.1)**2)*t(1.8,31,-.6,.7);te=np.maximum(te,use*.9);ch_=1-s01((dCH-.75-.25*n1)/.8);te=np.maximum(te,ch_);ga=np.maximum(ga,ch_*.35)       # worn earth in the last metre before the paving
    for k_,v in {0:nu*(20+165*te),1:0*nu,2:0*nu,5:0*nu,7:255*np.clip(voie,0,1),8:nu*np.where(ha>.5,150+55*ha,112+16*n2)*(1-.75*te),11:nu*190*ga*(1-ha)}.items(): K[k_][:]=np.clip(K[k_]*(1-mm)+v*mm,0,255).astype('u1')
    ton=np.where(dBI<.5,236,51);K[3][mm>.4]=ton[mm>.4].astype('u1');K[10][mm>.5]=0;objets(G);return ZL
def objets(G):
    I.clear();ARB.clear();BUI.clear();q=random.Random(12);I.extend([list(o) for o in PB.OBJ]);ARB.extend([P9.ARBRE[n],float(u),float(v),round(q.uniform(0,360))] for u,v,n in P9.ARBRES)
