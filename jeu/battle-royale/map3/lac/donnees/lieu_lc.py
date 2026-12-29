"""lieu_lc.py : terrain, matieres du sol et objets du LAC. z = 0 : la surface de l'eau."""
import json
_t=open('/tmp/claude-0/s/676820219990/scratchpad/equipes/aerodrome/donnees/lieu_vd.py',encoding='utf8').read();exec(_t.split('def formes(G)')[0].replace('import plan_vd as PB','import plan_lc29 as PB').replace('from plan_vd import W','from plan_lc29 import W').replace("D+'pylib'","SC+'equipes/aerodrome/pylib'").replace("'VENT-DEBOUT'",'"LE LAC"'))
from shapely import affinity as AF
P9=PB.P9;contour=PB.contour_l;dedans=PB.dedans;FO={};NIV={};BATS=[];ZB={n:b['z'] for n,b in PB.BAT.items()};I=[];ARB=[];BUI=[];SHOP=[999.,999.,None,180]
def droutes(G,x,y):
    u,v=L(np.asarray(x,float),np.asarray(y,float));d=np.full(np.shape(u),1e9)
    for P in PB.routes(G,175):
        for a,b in zip(P,P[1:]): d=np.minimum(d,PB.dseg(u,v,a,b))
    return d
LAC,ILE,CHEMIN,RAMPE=PB.LAC,PB.ILE,PB.CHEMIN,PB.RAMPE;PAV=PB.PAV
def signe(g,u,v): p=sh.points(np.asarray(u,float),np.asarray(v,float));d=sh.distance(g.exterior,p);return np.where(sh.contains(g,p),-d,d)
def ligne(P,u,v):
    """distance to a line of (u, v, z), and z at the nearest place, and how far along"""
    u,v=np.asarray(u,float),np.asarray(v,float);D_=np.full(u.shape,1e9);Z=np.zeros(u.shape);A=np.zeros(u.shape);s=0.
    for a,b in zip(P,P[1:]):
        l=math.dist(a[:2],b[:2]);t=np.clip(((u-a[0])*(b[0]-a[0])+(v-a[1])*(b[1]-a[1]))/l**2,0,1);d=np.hypot(u-a[0]-t*(b[0]-a[0]),v-a[1]-t*(b[1]-a[1]));w=d<D_;D_=np.where(w,d,D_);Z=np.where(w,a[2]+t*(b[2]-a[2]),Z);A=np.where(w,s+t*l,A);s+=l
    return D_,Z,A
dS,dI=signe(LAC,U,V),signe(ILE,U,V);dR,zR,aR=ligne(P9.RIV,U,V);_a=lambda i:float(ligne(P9.RIV,*[np.array([q]) for q in P9.RIV[i-205][:2]])[2][0]);A218,A226,A247,A253=[_a(i) for i in(218,226,247,253)]
dCH=np.minimum(sh.distance(CHEMIN,sh.points(U,V)),sh.distance(RAMPE,sh.points(U,V)))
rect=lambda x0,x1,y0,y1:np.hypot(np.maximum(np.maximum(x0-U,U-x1),0),np.maximum(np.maximum(y0-V,V-y1),0))
def eau(u,v):
    """height of the water (local), -99 where there is none"""
    d,z,a=ligne(P9.RIV,u,v);return np.where(signe(LAC,u,v)<0,0.,np.where(d<11,z,-99.))
PLs=lambda u,v:np.exp(-(np.hypot(u-P9.PLAGE_[0],v-P9.PLAGE_[1])/15.)**2);ROs=lambda u,v:np.exp(-(np.hypot((u-53),(v-48))/13.)**2)
AUTRES=[]
def refait(H,S,G):
    ZL=P9.ZL;h0=H[I0:I1,J0:J1].copy();h=h0-ZL;dr=droutes(G,_x,_y);n1,n2,n3=bruit(9.,1),bruit(3.2,2),bruit(1.5,3);be,ro=PLs(U,V),ROs(U,V);b_=PB.BAT['hangar']
    la=8.+7.*np.exp(-(np.hypot(U-68,(V-13)*.8)/13.)**2)+2.5*be+1.2*n1;pen=np.clip(.66+.07*n1+.35*ro,.52,1.05);x=dS-la;x=np.where(x<-2,0,np.where(x>2,x,(x+2)**2/8));fb=.95*(1-np.exp(-np.maximum(dS,0)/3.2));f=fb+pen*x+(.22*n2+.08*n3)*s01((dS-la-1)/5.)
    k=2.2;h1=-k*np.log(np.exp(-np.clip(h/k,-20,40))+np.exp(-np.clip(f/k,-20,40)));h1=np.where(dS<la-2,np.minimum(np.maximum(h,fb),np.minimum(f,fb+.02*n3)),h1);t=s01((dS-la+2)/4.);h1=np.where(dS<la+2,(1-t)*np.where(dR>9.5,fb,np.minimum(h1,fb))+t*h1,h1)
    q=np.minimum(-dS,dI);pr=np.interp(q,[0,3,7,12,20,30],[0,.42,1.2,2.25,3.0,3.3])*(1-be)+np.interp(q,[0,6,12,18,26],[0,.36,.95,2.,3.])*be;pr=pr*(1+.05*n2);isl=np.interp(-dI,[0,2,5,8,12,17],[0,.36,.95,1.55,1.95,2.15])+.05*n2*s01(-dI/6)
    ch=zR+np.where(aR<(A226+A247)/2,np.interp(dR,[0,3.5,6,7.5,10,60],[-1.0,-.9,-.2,.35,1.,40.]),np.interp(dR,[0,3.5,6.5,8,9.5,60],[-1.05,-1.,-.1,.4,.9,40.]));w=s01((aR-A218-2)/9.)*(1-s01((aR-A247-24)/9.))
    hc=np.where(dS<0,np.where(dI<0,isl,-pr),h1);c2=np.minimum(hc,ch);sud=(aR>A247-3)&(dR<10)&(dS>0);c2=np.where(sud,np.maximum(c2,np.minimum(ch,zR-1.05+0*c2)),c2);hc=np.where(dI<0,hc,hc*(1-w)+c2*w)
    ri=(dS>0)&(dR>8.3)&(dR<13)&((aR>A218+3)&(aR<A226+1.5)|(aR>A247+1)&(aR<A253-4));hc=np.where(ri,np.maximum(hc,zR+.4),hc)
    # le gue : le lit remonte a 25 cm sous l'eau
    dg=np.hypot(U-P9.GUE[0],V-P9.GUE[1]);al=np.abs(aR-float(ligne(P9.RIV,np.array([P9.GUE[0]]),np.array([P9.GUE[1]]))[2][0]));hc=np.where((dg<13)&(dR<9),np.maximum(hc,zR-.25-.85*s01((al-2.2)/2.6)),hc)
    # les pentes douces qui remontent du lac
    for R_ in P9.RAMPES: d,z,a=ligne(R_,U,V);w=1-s01((d-1.6)/4.2);hc=hc*(1-w)+z*w
    def plat(hc,d,z,l): w=1-s01(d/l);return hc*(1-w)+z*w
    c=PB.BAT['chapelle'];hc=np.where(dI<0,plat(hc,rect(c['u']-6.6,c['u']+10.6,c['v']-5.6,c['v']+4.6),P9.ZC-.03,3.6),hc);hc=np.where(rect(c['u']-4.9,c['u']+8.8,c['v']-3.4,c['v']+3.4)<.01,P9.ZC-.4,hc)
    u,v=b_['u'],b_['v'];hc=np.where(U>u-1.5,plat(hc,rect(u+5.2,u+9.,v-5.4,v+5.4),P9.DK-.02,3.),hc);hc=np.where(rect(u-1.,u+5.2,v-4.6,v+4.6)<.01,np.minimum(hc,P9.DK-.4),hc);hc=np.where(rect(u-8.5,u-1.2,v-2.1,v+2.1)<.01,np.minimum(hc,-.8),hc)
    for u,v,z,r in PB.BOUTS: hc=plat(hc,np.maximum(np.hypot(U-u,V-v)-r,0),z-.03,2.6)
    m=s01((dr-5.)/5.)*(1-s01((np.hypot(U,V)-112)/14.));AUTRES.clear()
    for q in G['petits']+G['quartiers']:      # jamais dans un autre lieu (LE LAVOIR n'est plus sur la map reduite)
        if q['nom'] in('LE LAC','LE LAVOIR') or math.hypot(q['centre'][0]-P9.O[0],q['centre'][1]-P9.O[1])>420: continue
        d=signe(sh.Polygon([L(*p) for p in q['contour']]).buffer(0),U,V);AUTRES.append((q['nom'],d));m=m*s01((d-.5)/5.)
    m=np.where(np.hypot(U,V)>126,0,m);HB=h*(1-m)+hc*m+ZL;H[I0:I1,J0:J1]=HB;print('autres lieux : terrain change dedans',{n:int(((np.abs(HB-h0)>.03)&(d<0)).sum()) for n,d in AUTRES if d.min()<0});NIV.clear();NIV.update(change=float(np.abs(HB-h0)[dr<5].max()) if (dr<5).any() else 0.,h0=h0,base=H.copy());h=HB-ZL
    BATS[:]=[['entrepot_lc_'+n,b['u'],b['v'],b['z'],b['a']] for n,b in PB.BAT.items()]
    # matieres : 0 terre, 1 sable, 2 roche, 8 herbe, 9 mouille, 11 galets
    K=S[:,I0:I1,J0:J1];wl=eau(U,V);pf=wl-h;tou=np.abs(HB-h0)>.03;gy,gx=np.gradient(h);pe=np.hypot(gx,gy);mo=np.clip(1-(h-np.where(wl<-50,0,wl))/.5,0,1)*(np.minimum(np.abs(dS),dR)<9);t=lambda l,g,a,b:s01((bruit(l,g)-a)/(b-a))
    voie=(1-s01((dCH-.75)/.55))*(pf<0);sab=np.where(dI<4,1-s01((-dI-.45-.6*n2)/1.),(1-s01((dS-(.3+8.5*be)-.6*n2)/1.4)))*(np.minimum(np.abs(dS),np.abs(dI))<14);roc=np.maximum(s01((pe-.86)/.25)*s01((n2+.6)/1.),ro*s01((pe-.55)/.2))*(dS>1);ga=np.maximum(np.clip(sab*(.45+.35*n2),0,1),(pf>-.1)*.9)
    te=np.clip(t(3.,24,1.5,2.3)*.7+s01((pe-.6)/.3)*t(2.,25,.3,1.2)*.8,0,1);nu=(1-sab)*(1-voie)*(1-roc)*(pf<-.03);mm=nd.gaussian_filter((tou&(dr>4)).astype(float),1.)*(dr>4)
    for k_,v in {0:np.clip(nu*(18+150*te)+225*voie,0,255),1:np.where(pf>0,132,np.clip(255*sab*(1-voie),0,255)),2:255*roc*(1-voie),5:0*nu,7:0*nu,8:nu*(165+30*n2)*(1-.7*te),9:255*np.where(pf>0,1,mo),10:0*nu,11:255*np.clip(np.where(pf>0,.9,ga*(1-voie)+.35*voie),0,1)}.items(): K[k_][:]=np.clip(K[k_]*(1-mm)+v*mm,0,255).astype('u1')
    K[3][mm>.4]=np.where(pf>0,132,np.where(sab>.5,132,60)).astype('u1')[mm>.4];K[4][mm>.4]=250;objets(G);return ZL
def objets(G):
    I.clear();ARB.clear();BUI.clear();q=random.Random(12);I.extend([list(o) for o in P9.objets()]);r=lambda:round(q.uniform(0,360))
    BUI.append(['arbre_chene',15.5,-3.,40,1.75]);BUI.extend([['lc_saule',u,v,a,t] for u,v,t,a in P9.SAULES]);BUI.extend([['lc_roseaux',round(float(u),2),round(float(v),2),r(),round(q.uniform(.85,1.15),2)] for u,v in PB.roseaux()])
    B_=PB.bord;BUI.extend([[n,*B_(u,v,k,g),r(),t] for n,u,v,k,g,t in [('rocher_3',52.,48.,1.6,LAC,.75),('rocher_2',45.,51.5,1.4,LAC,.6),('rocher_1',56.,42.,1.,LAC,1.3),('rocher_1',48.6,50.,.5,LAC,.9),('rocher_0',39.,52.5,1.,LAC,1.5),('rocher_2',59.,37.,2.6,LAC,.45),('rocher_0',54.,45.,.5,LAC,1.3),('rocher_1',-12.,14.,-1.2,ILE,.8),('rocher_0',-4.,19.,-.9,ILE,1.3),('rocher_1',6.,21.,-1.1,ILE,.7),('rocher_2',22.,-7.,-1.8,ILE,.35),('rocher_0',13.,-12.,-.8,ILE,1.2),('rocher_0',-60.,-9.,.8,LAC,1.2),('rocher_1',36.,-31.,.9,LAC,.6)]])
    BUI.extend([[n,*B_(u,v,k,g),r(),t] for n,u,v,k,g,t in [('buisson_0',-62.,-9.,9.5,LAC,1.1),('buisson_1',-60.,-13.,9.2,LAC,.9),('buisson_or',-59.,-16.,9.8,LAC,1.),('buisson_0',24.,-29.,9.6,LAC,1.),('buisson_roux',21.,-29.,10.6,LAC,.9),('buisson_1',62.,29.,9.4,LAC,1.),('buisson_0',61.,33.,9.8,LAC,1.2),('buisson_0',14.8,20.,-3.4,ILE,.8),('buisson_or',-7.,-9.,-3.,ILE,.8),('buisson_1',9.5,-13.,-2.8,ILE,.7)]])
