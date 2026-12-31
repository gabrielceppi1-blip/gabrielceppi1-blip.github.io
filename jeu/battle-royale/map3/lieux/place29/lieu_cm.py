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
def zones_l(G):
    """ONE ground (rule 11), local metres: street, grey pavement (follows the slope to the road), light stone of each level (dal, flat), lawn. No gap, no overlap, up to the walls and 0.3 m into them"""
    U_=sh.union_all;P_=sh.Polygon;F=PB.F;g_=lambda a,b,k:(a,float(PB.ligne(k,a))+b);ln=lambda k,a,b,d:[g_(float(u),d,k) for u in np.unique(np.r_[np.linspace(a,b,30),np.clip([PB.UO,PB.UE],a,b)])];aire=lambda g,a:U_([q for q in sh.get_parts(g) if q.geom_type=='Polygon' and q.area>a])
    ro=U_([sh.LineString(p) for p in PB.routes(G,175) if len(p)>1]);C={n:P_(PB.contour_b(n)) for n in PB.BAT};murs=U_([c for n,c in C.items() if n!='halle']);ba=murs.buffer(-.3,join_style='mitre')
    ru=U_([sh.LineString(p).buffer(l,quad_segs=10,cap_style='flat' if l<4 else 'round') for p,l in PB.RUES]+[sh.box(PB.COUR[0],PB.COUR[2],PB.COUR[1],PB.COUR[3])]);ru=ru.buffer(1.8).buffer(-1.8);ru=ru.buffer(-.8).buffer(.8);ru=aire(ru.difference(murs.buffer(1.5,join_style='mitre')).difference(ro.buffer(1.2)),30.)
    co_=sh.box(PB.COUR[0]-2.1,PB.COUR[2]-2.1,52.6,PB.COUR[3]);bord=ru.difference(sh.box(PB.COUR[0]-3,-60,PB.COUR[1]+.01,-40.4)).buffer(2.1,quad_segs=8).union(co_).buffer(1.2).buffer(-1.2).difference(sh.box(52.6,-60,54.3,-42.5)).union(ru)
    c0=P_([F('O',0,-44,0),F('O',0,-44,-13.5),(-46.5,-41),(-46.5,-66),(52.6,-66),(52.6,-39.4),(59.5,-36.),F('E',0,41.6,-14.2),F('E',0,41.6,0)]+ln(0,1,22,0)[::-1]).intersection(sh.box(-80,-63.4,80,80)).difference(ro.buffer(5.4));c0=max(sh.get_parts(c0),key=lambda q:q.area);c0=U_([c0,sh.box(3.1,-65.,12.9,-60.).difference(ro.buffer(4.35))])
    ex=[[],[],[],[]]
    for k,(a,b) in enumerate(PB.VOL): ex[k]+=[sh.box(c,a,d,b) for c,d in PB.VOLU[k]]
    for f,k,x0,x1,l in PB.RUEL: ex[k].append(P_([F(f,k,x,y) for x,y in((x0,-l),(x1,-l),(x1,.0),(x0,.0))]))
    ex[1].append(sh.box(4.1,4.3,11.9,13.));voie=sh.box(PB.FUN['u']-2.,PB.FUN['v0']-.4,PB.FUN['u']+2.,PB.FUN['v1']+.6);X=((-50,64),(-41,53),(-30,49));W_=((-55,71),(-45,58),(-30,49));T=[c0]
    for k in range(3):
        a,b=X[k];h=P_(ln(k,a,b,0)+ln(k+1,a,b,0)[::-1]) if k<2 else P_(ln(2,a,b,0)+PB.NORD[::-1]);T.append(U_([h,P_(ln(k,*W_[k],0)+ln(k,*W_[k],2.8)[::-1])]))
    pente=U_([ro.buffer(5.3),*[sh.LineString(p).interpolate(0).buffer(16.).intersection(sh.LineString(p).buffer(8.2)) for p,l in PB.RUES if l<4]])
    J=PB.JARDIN;ve=sh.box(J[0],J[2],J[1],J[3]).difference(sh.box(PB.ALLEE[0],PB.ALLEE[2],PB.ALLEE[1],PB.ALLEE[3])).buffer(-.6).buffer(.6)
    dal=[]
    for k in range(4):
        q=T[k].difference(U_([ba,*ex[k],voie]));q=q.difference(U_([bord,pente])) if k==0 else q.difference(ve) if k==3 else q
        if k==0: q=aire(q.buffer(-.4,join_style='mitre').buffer(.4,join_style='mitre').intersection(q),12.)
        dal.append(aire(q,.05))
    tr=U_([T[0],bord]).difference(U_([ru,dal[0],ba,*ex[0],voie,ro.buffer(5.).difference(sh.box(3.1,-66,12.9,-60)),ro.buffer(4.35)]));tr=aire(tr.buffer(-.02).buffer(.02),.6)
    return dict(rue=ru,trot=tr,dal=dal,vert=ve,ro=ro,murs=murs,ba=ba,clos=U_([*T,bord,ru]),ex=ex,voie=voie)
ZO={}
def formes(G):
    """the same shapes in the frame of the world"""
    if not ZO: ZO.update(zones_l(G))
    m=lambda g:sh.transform(g,lambda a:np.stack(W(a[:,0],a[:,1]),1));AX=[[W(*q) for q in P] for P,_ in PB.RUES];d=[m(g) for g in ZO['dal']]
    return dict(rue=m(ZO['rue']),trot=m(ZO['trot']),place=sh.union_all(d),dal=d,vert=m(ZO['vert']),axes=AX,routes=m(ZO['ro']).buffer(.01),bati=m(sh.union_all([ZO['murs'],ZO['voie'],*sum(ZO['ex'],[])])),clos=m(ZO['clos']))
def nappes(h1):
    """street, grey pavement and kerbs draped on the ground; the light stone is a model (dalles.json)"""
    import rues_vt as RV
    hq=lambda x,y:RV.lit(h1,x,y);nb=lambda x,y:RV.lit(NIV['base'],x,y);zt=lambda x,y:np.maximum(nb(x,y),hq(x,y))+.014;zr=lambda x,y:np.maximum(nb(x,y)-RV.lit(NIV['creux'],x,y),hq(x,y))+.012;DP=[g.buffer(.3) for g in FO['dal']]
    def zs(x,y):
        z=zt(x,y)
        for k,g in enumerate(DP): z=np.where(sh.contains_xy(g,x,y),NIV['ZL']+PB.HE*k+.012,z)
        return z
    pav=sh.union_all([FO['trot'],FO['place']]).buffer(.03);sh.prepare(pav);m=lambda g:sh.transform(g,lambda a:np.stack(W(a[:,0],a[:,1]),1))
    def lignes(g,sans=None):
        O=[];b=sh.intersection(g.boundary,pav.buffer(.06))
        if sans is not None: b=b.difference(sans)
        for q in sh.get_parts(sh.line_merge(b)):
            if q.geom_type!='LineString' or q.length<1.2: continue
            v=[]
            for t in np.linspace(.15,.85,7): p,e=q.interpolate(q.length*t),q.interpolate(q.length*t+.1);d=np.array([e.x-p.x,e.y-p.y]);d/=np.hypot(*d)+1e-9;v.append(pav.contains(sh.Point(p.x-d[1]*.25,p.y+d[0]*.25)))
            O.append(q if sum(v)>3 else q.reverse())
        return O
    # the outer edge has its low stone only where grass touches it: not along a wall, a house, a stair, the street
    mur=[sh.LineString([a[:2],a[2:4]]).buffer(.45) for a in PB.MURETS]+[sh.LineString([(float(u),float(PB.ligne(k,u))) for u in np.linspace(-57+10*k,72-9*k,140)]).buffer(.5) for k in range(3)]+[sh.LineString(PB.NORD).buffer(.6),ZO['murs'].buffer(.5),ZO['voie'].buffer(.6),*[e.buffer(.6) for e in sum(ZO['ex'],[])]]
    sans=sh.union_all([m(sh.union_all(mur)),FO['rue'].buffer(.15),FO['vert'].buffer(.1),FO['routes'].buffer(5.6).intersection(m(sh.box(2.,-68,14.,-60)))]);tout=sh.union_all([FO['trot'],FO['place'],FO['rue']]).buffer(.02)
    F=RV.nappe('chaussee rue','sol_asphalte',FO['rue'],zr,FO['axes'])+RV.nappe('dalle paves','sol_trottoir',FO['trot'],zt)
    F+=RV.bordures(lignes(FO['rue']),zs,zr)+RV.bordures(lignes(FO['vert'],m(sh.union_all(mur))),zs,lambda x,y:hq(x,y)-.02,.14)+RV.bordures(lignes(tout,sans),zs,lambda x,y:hq(x,y)-.02,.14);return F
def droutes(G,x,y):
    u,v=L(np.asarray(x,float),np.asarray(y,float));return np.minimum(1e9,PB.mini(PB.dseg(u,v,a,b) for P in PB.routes(G,175) for a,b in zip(P,P[1:])))
DB={n:PB.dpoly(U,V,PB.contour_b(n)) for n in PB.BAT};DBM=np.minimum.reduce(list(DB.values()))
def empreinte(): return DBM
def refait(H,S,G):
    """changes H and S in place, gives the height of the local z = 0 (the square)"""
    h0=H[I0:I1,J0:J1].copy();CO=contour(G);De=dedans(CO,U,V);dr=droutes(G,_x,_y);dc=np.maximum(0,-PB.dpoly(U,V,CO));dp=PB.dpoly(U,V,PB.PLACE);ZL=round(float(np.median(h0[dp<0])),2);h=h0-ZL;re=PB.relief(U,V,dr,dc);re=np.where((U<-8)|(V<33),re,re)
    FO.clear();FO.update(formes(G));pt=sh.points(_x.astype(float),_y.astype(float));dcl=sh.distance(FO['clos'],pt)
    pw=np.maximum(1-s01((dcl-1.)/12.),s01(re/1.2));hs=nd.gaussian_filter(h,5.);cible=hs*(1-pw)+re
    tr=(abs(U-PB.FUN['u'])<3.05)&(V>PB.FUN['v0']-1.5)&(V<PB.FUN['v1']+.5);cible=np.where(tr,np.minimum(cible,PB.zfun(np.maximum(V,PB.FUN['v0']))-.55),cible)
    for n,d in DB.items(): z=PB.BAT[n]['z'];ZB[n]=round(z+.04,2);cible=cible if n=='halle' else np.where(d<-1.3,np.minimum(cible,z-.55),cible)
    # the two streets climb gently from the road (12 %), then everything is flat
    hn=nd.gaussian_filter(h,2.);sd=np.clip((U-13.)/3.,0,1)
    for P_,l_ in PB.RUES:
        if l_>4: continue
        L_=sh.LineString([W(*q) for q in P_]);s_=sh.line_locate_point(L_,pt);d_=sh.distance(L_,pt);z0=float(np.median(hn[(np.hypot(U-P_[0][0],V-P_[0][1])<2.5)]));q=(1-s01((s_-4.)/12.))*(1-s01((d_-5.)/3.))*s01((DBM-1.)/2.)*(V<PB.ligne(0,U)-1.);cible=cible*(1-q)+np.minimum(z0,z0)*q;sd=sd*(1-(1-s01((d_-4.)/3.))*(s_<18))
    wid=np.where(dcl<.01,3.-1.9*sd,3.-1.9*sd+3.*s01(dcl/5.)*(1-sd));m=s01((dr-5.3-.8*sd)/np.where(sd>.5,1.,wid))*s01(dc/7.);m=m*(1-s01(dcl/2.6)*s01((U-52.2)/.8)*s01((-41.8-V)/1.4)*(V>-60))      # behind the wall of the yard the bank falls at once
    z_=h*(1-m)+cible*m;w_=s01((6.-sh.distance(FO['rue'],pt))/3.)*s01((dr-4.6)/1.2)*(U>50.5);z_=z_*(1-w_)+nd.gaussian_filter(z_,1.4)*w_;z_=np.where(DBM<1.5,h*(1-m)+cible*m,z_);h,cible,m=np.where(w_>0,z_,h),np.where(w_>0,z_,cible),m      # no fold in the ramp of the street of the post office
    for k,g in enumerate(FO['dal']): d_=sh.distance(g,pt);k_=(d_<1.5)&(dr>4.4)&(re<PB.HE*k+.3);cible=np.where(k_&(cible*m+h*(1-m)>PB.HE*k),PB.HE*k,cible);m=np.where(k_&(h>PB.HE*k),np.maximum(m,1-s01((d_-.7)/.8)),m)
    HB=np.where((m>1e-3)|(w_>0),h*(1-m)+cible*m+ZL,h0);dR,dT,dP=[sh.distance(FO[k],pt) for k in('rue','trot','place')];fade=s01((dr-5.)/5.)*.12;objets(G)
    NIV.clear();NIV.update(ZL=ZL,base=H.copy(),creux=np.zeros_like(H));NIV['base'][I0:I1,J0:J1]=HB;NIV['creux'][I0:I1,J0:J1]=fade;H[I0:I1,J0:J1]=HB-fade*(dR<.5)*(DBM>.8)
    K=S[:,I0:I1,J0:J1];t=lambda l,g,a,b:s01((bruit(l,g)-a)/(b-a));co=PB.coeur(G,U,V);z=(co|(DBM<4)|(re>.3))&(dr>4.);mm=nd.gaussian_filter(z.astype(float),1.2)*(dr>4.);f=lambda d,l:1-s01((d-.1)/l);rue,tro,dq=f(dR,.7),f(dT,1.3),f(dP,.7);voie=np.maximum(np.maximum(rue,tro),dq);nu=1-voie;mm=np.maximum(mm,rue*(dr>1.5));ton=np.where(rue>.45,236,np.where(dq>.5,13,51));ha=t(2.6,23,.9,1.6);pied=np.exp(-((DBM-.6)/.5)**2)*t(1.6,31,.6,1.2)
    for k_,v in {0:nu*20,1:0*nu,2:0*nu,5:0*nu,7:255*np.clip(voie,0,1),8:nu*(120+60*ha)+(1-nu)*np.clip(pied,0,1)*60*(rue<.3),11:0*nu}.items(): K[k_][:]=np.clip(K[k_]*(1-mm)+v*mm,0,255).astype('u1')
    K[3][mm>.4]=ton[mm>.4].astype('u1');K[10][(mm>.5)&(voie>.2)]=0;ZB['halle']=-.07;BATS[:]=[['entrepot_cm_'+n,b['u'],b['v'],ZB[n],b['a']] for n,b in PB.BAT.items()]+[['entrepot_cm_'+n,0,0,0.,0] for n in('marches','ouest','est')];return ZL
def objets(G):
    I.clear();ARB.clear();BUI.clear()
    zo=lambda u,v:next((round(PB.HE*k+.03,2) for k in(3,2,1,0) if ZO['dal'][k].buffer(.2).contains(sh.Point(u,v))),None);PO=PB.portes_sol()
    for n,u,v,a in PB.OBJ: k=niveau(u,v);I.append([n,round(u,2),round(v,2),round(PB.HE*k+.03,2) if k and not n.startswith(('gm_','tv_','vt_cam')) else zo(u,v),round(a,1)])
    g=PB.BAT['garage'];(u,v),=PB.tourne([(.2,.4)],g['u'],g['v'],g['a']);I.append(['tv_citadine',round(u,2),round(v,2),.05,round(g['a']+90,1)])      # a true car in the garage
    LP=[(PB.AXE+s*14.,v) for s in(-1,1) for v in(-30.3,-48.7)]+[(PB.AXE+s*9.5,-62.4) for s in(-1,1)]+[(PB.AXE+s*25.,41.) for s in(-1,1)]       # in line with the trees of the square; by the gate
    for f,k,X in(('O',0,(-3.,-16.,-30.)),('E',0,(9.,24.,38.)),('O',1,(-3.,-20.,-33.)),('E',1,(4.,18.,29.)),('O',2,(-4.,-16.)),('E',2,(8.,20.))):      # on the terraces: against the balustrade, never in the middle nor before a door or a lane
        for x in X:
            c=[x+d for d in(0,1,-1,2,-2,3,-3,4,-4)];ok=lambda x:min(math.hypot(PB.F(f,k,x,.7)[0]-q[2],PB.F(f,k,x,.7)[1]-q[3]) for q in PO)>1.9 and all(not(g==f and kk==k and x0-1.<x<x1+1.) for g,kk,x0,x1,l in PB.RUEL) and all(not(g==f and kk==k and abs(x-xx)<w/2+1.) for g,kk,xx,w,y0,y1 in PB.PASS);LP.append(PB.F(f,k,next((q for q in c if ok(q)),x),.7))
    for u,v in LP: k=niveau(u,v);I.append([PB.LAMPE,round(u,2),round(v,2),round(PB.HE*k+.03,2) if k else zo(u,v),0])
    q=random.Random(7);C=contour(G);T=[];ES=('arbre_erable','arbre_hetre','arbre_erable','arbre_bouleau');[ARB.append(['arbre_erable',u,v,(i*77)%360]) for i,(u,v) in enumerate(PB.ARBRES)]
    pav=sh.union_all([FO[k] for k in('rue','trot','place','bati')]);sh.prepare(pav)
    for _ in range(1500):       # a few trees on the outer slopes only: the frame of the hill, never in the streets
        u,v=q.uniform(-78,80),q.uniform(-80,80)
        if len(T)<24 and pav.distance(sh.Point(W(u,v)))>6 and bool(dedans(C,np.array(u),np.array(v))) and float(droutes(G,*W(np.array(u),np.array(v))))>8 and all(math.hypot(u-a,v-b)>10 for a,b in T): T.append((u,v));ARB.append([ES[len(T)%4],u,v,round(q.uniform(0,360))])
