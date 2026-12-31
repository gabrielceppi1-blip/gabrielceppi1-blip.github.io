"""lieu29.py : terrain, matieres du sol et objets de VENT-DEBOUT (plan29). z = 0 : la piste ; le beton, le bitume et le trottoir sont le modele entrepot_vd_sol, le terrain passe 7 cm dessous."""
import json
_t=open('/tmp/claude-0/s/676820219990/scratchpad/equipes/aerodrome/donnees/lieu_vd.py',encoding='utf8').read();exec(_t.split('def formes(G)')[0].replace('import plan_vd as PB','import plan_vd29 as PB').replace('from plan_vd import W','from plan_vd29 import W'))
P9=PB.P9;contour=PB.contour_l;dedans=PB.dedans;FO={};NIV={};BATS=[];ZB={n:0. for n in PB.BAT};I=[];ARB=[];COF=[];BUI=[];SHOP=[*PB.SHOP,None,205]
def droutes(G,x,y):
    u,v=L(np.asarray(x,float),np.asarray(y,float));d=np.full(np.shape(u),1e9)
    for P in PB.routes(G,175):
        for a,b in zip(P,P[1:]): d=np.minimum(d,PB.dseg(u,v,a,b))
    return d
bo=lambda q:sh.box(q[0],q[2],q[1],q[3]);PISTE_=bo(P9.PISTE);TAXI_=sh.union_all([bo(P9.TAXI)]+[sh.box(u-5,P9.PISTE[3]-.5,u+5,P9.TAXI[2]+.5) for u in P9.BRETELLES]).union(PISTE_).buffer(5).buffer(-5);RUE_=sh.union_all([sh.LineString(P9.RUE).buffer(P9.RUE_L,cap_style='flat',join_style='round'),bo(P9.PARVIS)]).buffer(3).buffer(-3);AIRE_=sh.union_all([bo(P9.AIRE),bo(P9.PORTAIL)]).buffer(2).buffer(-2)
BIT_=TAXI_.union(RUE_);PAV=sh.union_all([BIT_,AIRE_]);BAT_=sh.union_all([sh.Polygon(PB.contour_b(n)) for n in PB.BAT]);_p=sh.points(U,V);dPA=sh.distance(PAV,_p);dBI=sh.distance(BIT_,_p);dBA=sh.distance(BAT_,_p);dED=sh.distance(PAV.boundary,_p)
def refait(H,S,G):
    h0=H[I0:I1,J0:J1].copy();De=dedans(contour(G),U,V);dr=droutes(G,_x,_y);ZL=23.10;h=h0-ZL;d=np.minimum(dPA,np.maximum(dBA-2.,0.));n1,n2=bruit(5.,1),bruit(2.2,2)
    # a flat place that joins the land around in 14 m; under the paving 7 cm lower; a level strip under each fence line
    cible=h*s01((d-3.)/14.)+(.10*n1+.03*n2)*s01((d-1.5)/4.);cible=np.where((dPA<.05)&(dED>.75),-.07+PB.pente(U),cible)
    cible=np.where((dPA<.05)&(dED<=.75),-.05+PB.pente(U),cible)
    gv,gu=P9.GRILLE_V,P9.PORTE_U;fz=.45
    for a,b,z in(((gu-126.,gv),(gu+130.,gv),fz),): k=1-s01((PB.dseg(U,V,a,b)-1.2)/3.2);cible=cible*(1-k)+z*k
    for uu,v1 in((gu+130.,gv+32.),(gu-126.,gv+28.)): k=(1-s01((PB.dseg(U,V,(uu,gv),(uu,v1))-1.2)/3.2))*(dPA>1.);cible=cible*(1-k)+fz*(1-s01((V-gv-2.)/22.))*k
    k=(1-s01((np.hypot(np.maximum(abs(U-gu)-4.4,0),np.maximum(abs(V-gv+1.)-5.,0)))/2.));cible=np.where(dPA<.05,cible,cible*(1-k)+(fz*.9*s01((-38.-V)/5.))*k)      # the way in at the gate
    m=np.where(De|(d<9.),1.,0.)*s01((dr-3.2)/3.4);m=np.maximum(nd.gaussian_filter(m,1.2)*(dr>3.2),(d<.6)*(dr>4.2));HB=np.where(m>1e-3,h*(1-m)+cible*m+ZL,h0);H[I0:I1,J0:J1]=HB
    FO.clear();FO.update(rue=BIT_,trot=sh.Polygon(),place=AIRE_,routes=None);NIV.clear();NIV.update(base=H.copy(),creux=np.zeros_like(H));BATS[:]=[['entrepot_vd_'+n,b['u'],b['v'],0.,b['a']] for n,b in PB.BAT.items()]+[['entrepot_vd_sol',0.,0.,0.,0.]]
    K=S[:,I0:I1,J0:J1];t=lambda l,g,a,b:s01((bruit(l,g)-a)/(b-a));z=((d<16.)&De|(d<5.))&(dr>3.6);mm=nd.gaussian_filter(z.astype(float),1.2)*(dr>3.6);f=lambda D_,l:1-s01((D_-.1)/l);voie=f(np.minimum(dPA,dBA),.7);nu=1-voie
    te=t(3.,24,1.1,2.);ga=t(2.4,25,1.2,2.);ha=t(2.6,23,.9,1.6);use=np.exp(-((np.minimum(dPA,dBA)-.6)/.7)**2)*t(1.8,31,-.4,.8)       # worn earth and small stones in the last metre before the concrete
    che=(1-s01((abs(U-gu)-2.6)/1.2))*((V<-37.5)&(V>-49.));te=np.maximum(np.maximum(te,use*.8),che*.8);ga=np.maximum(ga,np.maximum(use*.7,che))
    for k_,v in {0:nu*(20+165*te),1:0*nu,2:0*nu,5:0*nu,7:255*np.clip(voie,0,1),8:nu*np.where(ha>.5,150+55*ha,112+16*n2)*(1-.75*te),11:nu*190*ga*(1-ha)}.items(): K[k_][:]=np.clip(K[k_]*(1-mm)+v*mm,0,255).astype('u1')
    ton=np.where(dBI<.5,236,51);K[3][mm>.4]=ton[mm>.4].astype('u1');K[10][mm>.5]=0;objets(G);return ZL
def objets(G):
    I.clear();ARB.clear();BUI.clear();q=random.Random(12);ES=('arbre_peuplier','arbre_erable','arbre_peuplier','arbre_hetre')
    for n,u,v,z,a in P9.OBJ: I.append([n,u,v,(None if n=='vd_manche' else z),a])
    for k,u in enumerate(range(-112,120,16)): ARB.append([ES[k%4],float(u),59.4,round(q.uniform(0,360))])          # one row behind the service street
    for u,v in((-126.,8.),(-128.,-8.),(126.,42.),(136.,34.),(141.,14.)): ARB.append(['arbre_erable',u,v,round(q.uniform(0,360))])
