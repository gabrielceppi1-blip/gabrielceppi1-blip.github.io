"""lieu_rp.py : terrain, matieres du sol et objets des trois reperes (RP=aq|ob|ci). Un seul sol : le terrain, peint."""
import json
_t=open('/tmp/claude-0/s/676820219990/scratchpad/equipes/aerodrome/donnees/lieu_vd.py',encoding='utf8').read();exec(_t.split('def formes(G)')[0].replace('import plan_vd as PB','import plan_rp29 as PB').replace('from plan_vd import W','from plan_rp29 import W').replace("D+'pylib'","SC+'equipes/aerodrome/pylib'").replace("'VENT-DEBOUT'",'PB.NOM'))
P9=PB.P9;contour=PB.contour_l;dedans=PB.dedans;FO={};NIV={};BATS=[];ZB={n:b['z'] for n,b in PB.BAT.items()};I=[];ARB=[];BUI=[];SHOP=[999.,999.,None,180];RP=P9.SC;PAV=PB.PAV
def droutes(G,x,y):
    u,v=L(np.asarray(x,float),np.asarray(y,float));d=np.full(np.shape(u),1e9)
    for P in PB.routes(G,175):
        for a,b in zip(P,P[1:]): d=np.minimum(d,PB.dseg(u,v,a,b))
    return d
def ligne(P,u,v):
    u,v=np.asarray(u,float),np.asarray(v,float);D_=np.full(u.shape,1e9);Z=np.zeros(u.shape)
    for a,b in zip(P,P[1:]):
        l=math.dist(a[:2],b[:2]);t=np.clip(((u-a[0])*(b[0]-a[0])+(v-a[1])*(b[1]-a[1]))/l**2,0,1);d=np.hypot(u-a[0]-t*(b[0]-a[0]),v-a[1]-t*(b[1]-a[1]));w=d<D_;D_=np.where(w,d,D_);Z=np.where(w,a[2]+t*(b[2]-a[2]),Z)
    return D_,Z
rect=lambda x0,x1,y0,y1,u=U,v=V:np.hypot(np.maximum(np.maximum(x0-u,u-x1),0),np.maximum(np.maximum(y0-v,v-y1),0));eau=lambda u,v:np.full(np.shape(u),-99.)
dPA=sh.distance(PAV,sh.points(U,V));dB={n:sh.distance(sh.Polygon(PB.contour_b(n)),sh.points(U,V)) for n in PB.BAT};dBT=np.min(list(dB.values()),0);dCO=sh.distance(sh.Polygon(PB.contour_l()),sh.points(U,V))
def plat(h,d,z,l): w=1-s01(d/l);return h*(1-w)+z*w
def talus(u,v): return np.minimum(np.where(u<54.5,15.42,15.42-.25*(u-54.5))-np.maximum(np.abs(v)-2.3,0)*.72,15.42-np.maximum(51.6-u,0)*1.15)
def refait(H,S,G):
    ZL=P9.ZL;h0=H[I0:I1,J0:J1].copy();h=h0-ZL;dr=droutes(G,_x,_y);n1,n2=bruit(9.,1),bruit(2.4,2)
    if RP=='aq':
        t=talus(U,V)+.10*n2*s01((np.abs(V)-2.6)/2.);k=.55;hc=np.where(rect(35,80,-24,24)<6,k*np.log(np.exp(np.clip(h/k,-40,60))+np.exp(np.clip(t/k,-40,60))),h);w=1-s01((np.abs(V)-1.9)/.8);hc=np.where((U>50.5)&(t>h),hc*(1-w)+np.maximum(t,h)*w,hc)
        hc=plat(hc,rect(-70.3,-62.4,-4.6,5.2),P9.ZT-.05,4.5);hc=np.where(rect(-68.6,-63.8,-2.4,2.4)<.01,P9.ZT-.5,hc)
        for R_ in P9.CHEMINS: d,z=ligne(R_,U,V);w=1-s01((d-1.5)/4.);hc=hc*(1-w)+z*w
        hc=plat(hc,rect(-70.3,-62.4,3.2,5.),P9.ZT-.05,1.2)
    elif RP=='ob':
        r=np.hypot(U,V);hc=plat(h,np.maximum(r-13.3,0),-.05,8.);g=math.radians(-20);b=PB.BAT['maison'];x,y=(U-b['u'])*math.cos(g)+(V-b['v'])*math.sin(g),-(U-b['u'])*math.sin(g)+(V-b['v'])*math.cos(g);hc=plat(hc,rect(-5.2,5.2,-4.8,4.6,x,y),-.05,5.5)
        for R_ in P9.CHEMINS: d,z=ligne(R_,U,V);w=1-s01((d-1.7)/4.6);hc=hc*(1-w)+z*w
        hc=np.where((r<5.3)|(rect(-2.6,2.6,-1.9,1.9,x,y)<.01),-.5,hc)
    else:
        d=rect(-37,40.5,-27,27);z=P9.CH(U);
        for u0 in P9.RANGS: z=z+.40*np.exp(-((U-u0)/.85)**2)*s01((np.abs(V)-4.3)/1.2)*(1-s01((np.abs(V)-21.)/1.5))*np.where((V<0)|(V>4.6),1,0)
        w=1-s01(d/17.);hc=h*(1-w)+(z+.03*n1*s01((dPA-1)/2))*w
        for n in('cabine','buvette','entree'):
            b=PB.BAT[n];xs,ys=[p[0] for p in b['P']],[p[1] for p in b['P']];u,v=U-b['u'],V-b['v'];hc=plat(hc,rect(min(xs)-1.3,max(xs)+1.3,min(ys)-1.3,max(ys)+1.3,u,v),b['z']-.07,2.4)
            if n!='entree': hc=np.where(rect(min(xs)+.9,max(xs)-.9,min(ys)+.9,max(ys)-.9,u,v)<.01,b['z']-.4,hc)
        b=PB.BAT['ecran'];hc=plat(hc,rect(32.,38.6,-9.6,9.2),b['z']-.03,3.)
    m=s01((dr-3.)/3.5)*(1-s01((np.hypot(U,V)-122)/14.))
    if RP=='ci': m=np.maximum(m,0)*np.where((U<-33)&(dr<3.4),0,1)
    HB=h*(1-m)+hc*m+ZL;H[I0:I1,J0:J1]=HB;ch=np.abs(HB-h0);NIV.clear();NIV.update(route=float(ch[dr<2.8].max()) if (dr<2.8).any() else 0.,h0=h0,change=ch,dr=dr,autres={q['nom']:int(((ch>.03)&sh.contains(sh.Polygon([L(*p) for p in q['contour']]).buffer(0),sh.points(U,V))).sum()) for q in G['petits']+G['quartiers'] if q['nom']!=P9.NOM and math.dist(q['centre'][:2],P9.O)<260})
    BATS[:]=[['entrepot_rp_'+n,b['u'],b['v'],b['z'],b['a']] for n,b in PB.BAT.items()]
    # matieres : 0 terre, 1 sable, 2 roche, 8 herbe, 9 mouille, 11 galets
    K=S[:,I0:I1,J0:J1];h=HB-ZL;gy,gx=np.gradient(h);pe=np.hypot(gx,gy);t=lambda l,g,a,b:s01((bruit(l,g)-a)/(b-a));voie=1-s01((dPA-.2-.25*n2)/.8);zone=(1-s01((dCO-1.)/5.))*(dr>2.6);mm=nd.gaussian_filter(np.maximum(zone,(ch>.06)&(dr>3.)).astype(float),1.2)*(dr>2.6)
    te=np.clip(t(3.,24,1.3,2.2)*.6+s01((pe-.62)/.3)*t(2.,25,.3,1.2)*.7,0,1);
    if RP=='aq': te=np.maximum(te,(1-s01((np.minimum(dB['blocs'],dB['aqueduc'])-.3)/1.6))*.55)
    if RP=='ob': te=np.maximum(te,np.exp(-((dB['maison']-.4)/.6)**2)*.5)
    if RP=='ci': te=np.maximum(te,np.max([np.exp(-((U-u0+3.)/1.3)**2)*(np.abs(V)<20)*.55 for u0 in P9.RANGS],0))
    ga=voie*(.75+.12*n2);nu=1-voie
    for k_,v in {0:np.clip(nu*(16+150*te)+voie*80,0,255),1:np.clip(voie*130,0,255),2:0*nu,5:0*nu,7:0*nu,8:nu*(172+26*n2)*(1-.75*te),9:0*nu,10:0*nu,11:255*np.clip(ga,0,1)}.items(): K[k_][:]=np.clip(K[k_]*(1-mm)+v*mm,0,255).astype('u1')
    K[3][mm>.4]=np.where(voie>.5,132,60).astype('u1')[mm>.4];K[4][mm>.4]=250;objets(G);return ZL
def objets(G):
    I.clear();ARB.clear();BUI.clear();q=random.Random(12);I.extend([list(o) for o in P9.OBJ]);ARB.extend([n,float(u),float(v),round(q.uniform(0,360))] for n,u,v in P9.ARBRES);BUI.extend([n,u,v,round(q.uniform(0,360)),t] for n,u,v,t in P9.BUIS)
