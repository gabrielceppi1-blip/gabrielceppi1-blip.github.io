"""lieu_pf.py : terrain, matieres du sol et objets de PIERRE-FENDUE. z = 0 : la cour ; le terrain passe sous le gravier et sous les gradins, porte la colline derriere le front de taille et rejoint le vrai terrain."""
import json
_t=open('/tmp/claude-0/s/676820219990/scratchpad/equipes/aerodrome/donnees/lieu_vd.py',encoding='utf8').read();exec(_t.split('def formes(G)')[0].replace('import plan_vd as PB','import plan_pf29 as PB').replace('from plan_vd import W','from plan_pf29 import W').replace("D+'pylib'","SC+'equipes/aerodrome/pylib'").replace("'VENT-DEBOUT'",'"BOTTE-D\'OR"'))
from shapely import affinity as AF
P9=PB.P9;contour=PB.contour_l;dedans=PB.dedans;FO={};NIV={};BATS=[];ZB={n:b['z'] for n,b in PB.BAT.items()};I=[];ARB=[];BUI=[];SHOP=[-9.,17.,None,180]
def droutes(G,x,y):
    u,v=L(np.asarray(x,float),np.asarray(y,float));d=np.full(np.shape(u),1e9)
    for P in PB.routes(G,175):
        for a,b in zip(P,P[1:]): d=np.minimum(d,PB.dseg(u,v,a,b))
    return d
Z_=P9.surfaces(sh,AF);AIRE_=Z_['da'];PAV=AIRE_;BAT_=Z_['trous'];ZO=sh.union_all([PAV,BAT_.buffer(1.)]);_p=sh.points(U,V);dPA=sh.distance(PAV,_p);dBA=sh.distance(BAT_,_p);dED=sh.distance(PAV.boundary,_p);dZO=sh.distance(ZO,_p);r_,th_=P9.rt(U,V)
PISTE=[(34.,13.5),(48.,12.),(62.,7.),(78.,-1.),(94.,-8.)]
def refait(H,S,G):
    h0=H[I0:I1,J0:J1].copy();ZL=P9.ZL;h=h0-ZL;dr=droutes(G,_x,_y);pe=PB.pente(U,V);n1,n2=bruit(5.,1),bruit(1.6,2)
    w=s01((dZO-1.5)/17.);h1=(-.03+.02*n2)*(1-w)+h*w;h1=np.where(dPA<.05,np.where(dED>1.2,-.09,-.05)+pe,h1);h1=np.where((dBA<.05),-.14,h1)
    R1,R2,R3=P9.R1,P9.R2,P9.R3;lo=pe-.4;a,b,c=P9.z1(th_),P9.z2(th_),P9.z3(th_);T=h1.copy();ail=s01((-91-th_)/4.)                         # ail : 1 a l'ouest du gradin 2, ou le terrain porte l'herbe
    m=(r_>R1+.2)&(r_<R2+.3)&(th_>-112)&(th_<125);T[m]=lo[m]
    m=(r_>=R2+.3)&(r_<R3+.3)&(th_>-150)&(th_<125);k=s01((r_-R2-.5)/1.3)*ail;T[m]=(lo*(1-k)+np.maximum(b-.07,np.minimum(h1,b+.3))*k)[m]
    m=(r_>=R3+.3)&(th_>-150)&(th_<140);k=np.maximum(ail,s01((r_-R3-.5)/1.3));haut=np.where(th_<-95,b,c)-.07*(1-s01((r_-R3-3.)/1.1))+.05*s01((r_-R3-4.2)/2.)*(1+n2*.6);z=lo*(1-k)+haut*k;f=s01((r_-R3-5.5)/27.);T[m]=np.maximum(z*(1-f)+h1*f,np.where(k>.99,h1,-99))[m]
    g=np.maximum(s01((dZO-1.)/7.5),(1-s01((r_-R3-4.8)/2.5))*(th_>-150)*(th_<140));T=np.where(r_>R3+4.8,h1+(T-h1)*g,T)          # la colline s'arrete avant la cour, la piste et la tour
    m=s01((dr-2.4)/2.2);HB=h*(1-m)+T*m+ZL;H[I0:I1,J0:J1]=HB
    FO.clear();FO.update(rue=sh.Polygon(),trot=sh.Polygon(),place=AIRE_,routes=None);NIV.clear();NIV.update(base=H.copy(),creux=np.zeros_like(H));BATS[:]=[['entrepot_pf_'+n,b_['u'],b_['v'],b_['z'],b_['a']] for n,b_ in PB.BAT.items()]+[['entrepot_pf_sol',0.,0.,0.,0.]]
    K=S[:,I0:I1,J0:J1];t=lambda l,g,a,b:s01((bruit(l,g)-a)/(b-a));gr=(r_>R1)&(r_<R3+3.4)&(th_>-95)&(th_<98);dP=np.where(gr,0,np.minimum(dPA,dBA));col=(r_<R3+46)&(th_>-160)&(th_<150);z=((dZO<9.)|col)&(dr>3.4);mm=nd.gaussian_filter(z.astype(float),1.2)*(dr>3.4);voie=1-s01((dP-.1)/.8);nu=1-voie
    te=t(3.,24,1.3,2.2);ga=t(2.4,25,1.5,2.3);ha=t(2.6,23,.9,1.6);use=np.exp(-((dP-.7)/.9)**2)*t(1.8,31,-.2,.9);te=np.maximum(te,use*.7);ga=np.maximum(ga,use*.5)
    for k_,v in {0:nu*(20+150*te),1:0*nu,2:0*nu,5:0*nu,7:255*voie,8:nu*np.where(ha>.5,150+55*ha,112+16*n2)*(1-.75*te),11:nu*190*ga*(1-ha)}.items(): K[k_][:]=np.clip(K[k_]*(1-mm)+v*mm,0,255).astype('u1')
    K[3][mm>.4]=51;K[10][mm>.5]=0
    dp=np.full(U.shape,1e9)
    for a_,b_ in zip(PISTE,PISTE[1:]): dp=np.minimum(dp,PB.dseg(U,V,a_,b_))
    q=(1-s01((dp-1.9-.35*n1)/1.1))*(dPA>.3)*(dr>2.);[K.__setitem__(k_,np.clip(K[k_]*(1-q)+v*q,0,255).astype('u1')) for k_,v in((0,225),(7,150),(8,0),(11,30))]      # la piste de terre jusqu'a la vraie route : peinte sur le terrain
    objets(G);return ZL
def objets(G):
    I.clear();ARB.clear();BUI.clear();q=random.Random(12);I.extend([list(o) for o in PB.OBJ]);ARB.extend([P9.ARBRE[n],float(u),float(v),round(q.uniform(0,360))] for u,v,n in P9.ARBRES);BUI.extend(list(o) for o in P9.BUIS)
