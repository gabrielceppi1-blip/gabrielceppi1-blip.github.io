"""pose_montagnes.py : ce qu'on pose sur les trois montagnes. pose(X) : X.H doit deja etre le sol avec les montagnes (relief.monte). Memes places a chaque fois. Coffres -> coffres.json, tyrolienne -> PL['tyroliennes']."""
import os,json,math,numpy as np
from scipy.ndimage import gaussian_filter as gf,maximum_filter as mf
from scipy.spatial import cKDTree
ICI=os.path.dirname(os.path.abspath(__file__))+'/'
def bruit(sh,l,seed): f=gf(np.random.default_rng(seed).standard_normal(sh),l);return f/f.std()
def pose(X):
    z=np.load(ICI+'relief.npz');SO={n:[float(v) for v in z[n+'_s']] for n in('grande','douce','chalet')};P={n:z[n+'_P'].astype(float) for n in SO};TP=cKDTree(np.concatenate(list(P.values())))
    for n,(x,y,h) in SO.items():
        if abs(X.sol(x,y)-h)>2: print('!! montagnes : le sol de',n,'est a %.1f au lieu de %.1f : relief.monte pas applique, RIEN POSE'%(X.sol(x,y),h));return
    MN=[];CO=[];NV=[]
    def libre(x,y,r,m=.4,sent=1.9):
        """comme X.libre, mais sans la limite du cercle (la grande deborde) et jamais sur un sentier"""
        if X.eau(x,y) or X.route(x,y)[0]<r+4 or TP.query((x,y))[0]<r*.8+sent: return False
        for k in X.TO.query_ball_point((x,y),r+m+X.rmax):
            o=X.O[k]
            if math.hypot(o[0]-x,o[1]-y)<min(o[2],12)+r+m: return False
        return all(math.hypot(o[0]-x,o[1]-y)>=o[2]+r+m for o in MN)
    def pour(n,x,y,a,dz=0.,e=1,r=None,z=None,sent=1.9):
        r=X.rayon(n)*e if r is None else r
        if not libre(x,y,r,.15,sent): X.refus.append((n,round(x,1),round(y,1)));return False
        ok=X.met(n,x,y,a,dz,e,True,z);NV.append((n,x,y,a,e));MN.append((x,y,r));return ok
    def scene(x,y,cap,L):
        c,t=math.cos(math.radians(cap)),math.sin(math.radians(cap))
        for o in L:
            n,u,v,a=o[:4];k=dict(o[4]) if len(o)>4 else {};pour(n,x+u*c-v*t,y+u*t+v*c,a+cap,**k)
    def assis(n,x,y,e,part=.62):
        """de combien descendre l'objet pour que son pied touche le sol tout autour (0 a ...), et si plus de la moitie disparait : None"""
        lo,hi=X.DI[n][:2];r=part*hi[0]*e;h=X.sol(x,y);dz=min([X.sol(x+r*math.cos(w),y+r*math.sin(w))-h for w in np.arange(0,6.2,.785)]+[0.])-.03*e-max(lo[2],-.12)*e
        return None if -dz>.6*hi[2]*e else dz
    def coffre(x,y,a,nom,dz=0.): CO.append([round(x,2),round(y,2),round(X.sol(x,y)+dz,2),round(a%360,1),nom]);X.neufs.append((x,y,.6,'coffre'));MN.append((x,y,.5))
    # ---- LA DOUCE : le camping. Feu au centre, trois tentes differentes ouvertes vers lui, le cote sud-est libre (arrivee du sentier, depart de la tyrolienne)
    x,y,_=SO['douce'];fx,fy=x-1.,y+.8
    pour('ev_feu',fx,fy,20,r=1.,sent=1.)
    for n,a,d,t in(('ev_rondin_a',118,2.1,28),('ev_rondin_b',192,2.1,102)): pour(n,fx+d*math.cos(math.radians(a)),fy+d*math.sin(math.radians(a)),t,-.04,r=.6)
    pour('ev_tente_a',x+6.6,y+4.6,180+180+32,-.12,r=2.7);pour('ev_tente_c',x-7.7,y+.6,2,-.03,r=2.1);pour('ev_tente_d',x-5.2,y-6.,62,-.08,r=1.7)
    T=(x+6.4,y-2.0);pour('ca_tablepique',*T,24,-.02,r=1.);X.met('ev_lanterne',T[0]+.1,T[1]+.05,0,.79,1,True);pour('ev_glaciere',T[0]+1.9,T[1]+.5,200,r=.4);pour('ev_lanterne',x-5.2,y+2.9,40,r=.15);pour('ev_bagages',x-5.2,y-2.3,75,r=.5);pour('mo_velos',x-1.5,y-7.,10,-.04,r=1.2)
    coffre(x-7.4,y+3.7,0,'LE CAMPING');coffre(x-7.6,y-3.6,20,'LE CAMPING');coffre(x+2.2,y+5.6,210,'LE CAMPING')
    for n,u,v,a,e,d in(('rocher_3',-13.9,-1.3,-14,.62,-.8),('rocher_2',-9.3,8.9,-42,.75,-1.),('rocher_1',-11.4,3.8,30,1.,-.75)): pour(n,x+u,y+v,a,d,e,r=1.)
    # ---- la tyrolienne du camping vers LA BERGERIE
    a=math.radians(300);D=(x+11.8*math.cos(a),y+11.8*math.sin(a));A=(-476.,330.);TY=dict(n='Descente du camping',de=[round(D[0],2),round(D[1],2),round(X.sol(*D)+3.6,2)],a=[A[0],A[1],round(X.sol(*A)+3.2,2)],sens='descend',long=round(math.dist(D,A),1),releve=[0,0],sol_de=round(X.sol(*D),2),sol_a=round(X.sol(*A),2))
    ab=np.array(A)-np.array(D);lg=float(np.hypot(*ab));tt=np.linspace(0,1,120);LG=np.array(D)+ab*tt[:,None];cz=TY['de'][2]+(TY['a'][2]-TY['de'][2])*tt;TY['libre']=round(float(min(cz[4:-4]-2.6-np.array([X.sol(*p) for p in LG[4:-4]]))),1)
    X.PL['tyroliennes']=[t for t in X.PL['tyroliennes'] if t['n']!=TY['n']]+[TY]
    def corridor(x,y): q=((np.array((x,y))-D)@ab)/lg**2;q=min(1.06,max(-.06,q));p=np.array(D)+ab*q;return math.hypot(x-p[0],y-p[1])
    # ---- LE CHALET : la cabane de rondins au bout du replat, facade et banc vers le centre de la map (cap 200)
    x,y,_=SO['chalet'];cx,cy,cap=x+9.6,y+1.,290;c,t=math.cos(math.radians(cap)),math.sin(math.radians(cap))
    pour('ca_cabane_rondins',cx,cy,cap,0,r=3.2);coffre(cx-1.75*c-1.45*t,cy-1.75*t+1.45*c,cap,'LE CHALET',.15)
    scene(cx,cy,cap,[('ca_buches',-4.25,.4,90,dict(r=.85)),('ca_billot',-5.6,-3.4,25,dict(r=1.1)),('ca_brouette',-2.6,-4.6,200,dict(r=.7)),('ca_tonneau',2.6,-3.2,0,dict(r=.4))])
    pour('ca_banc',x-.8,y-1.6,290,-.03,r=.8);pour('ca_cloture_a',x+2.,y-4.2,6,-.05,r=1.);pour('ca_cloture_b',x+5.6,y-4.4,-4,-.05,r=.9)
    # ---- LA GRANDE : petit poste d'observation, tourne vers le centre de la map (cap 134)
    x,y,_=SO['grande'];cap=122.;q=(x+1.3,y-1.6);k=math.radians(cap-136.35);r=lambda u,v:(q[0]+u*math.cos(k)-v*math.sin(k),q[1]+u*math.sin(k)+v*math.cos(k))
    X.met('gu_bache_toit',*q,cap,0,1,True);NV.append(('gu_bache_toit',*q,cap,1))
    for n,u,v,a in(('gu_radio',.38,-1.24,135.9),('gu_table_carte',-.95,.92,136.84)): X.met(n,*r(u,v),a+cap-136.35,0,1,True);NV.append((n,*r(u,v),a+cap-136.35,1))
    MN.append((*q,2.9));pour('gu_sacs_c',x-3.6,y+3.4,134,-.05,r=1.9);pour('gu_sacs_l',x+2.1,y-6.6,212,-.08,r=1.2);pour('gu_caisses',x+5.5,y-5.4,122,-.03,r=.9);X.met('gu_caisse_v',x+3.4,y-.5,32,0,1,True)
    # ---- les cairns : trois pierres empilees au bord des sentiers, tous les 42 m, cote du vide
    def cairn(x,y,s):
        h=X.sol(x,y)-.05-.3*X.pente(x,y,1);R=np.random.default_rng(s)
        for e,o in((.62,0.),(.44,.30),(.27,.52)): X.met('rocher_0',x+R.uniform(-.05,.05),y+R.uniform(-.05,.05),R.uniform(0,360),0,round(e,2),True,h+o)
    nc=0
    for i,(n,Q) in enumerate(P.items()):
        ds=np.r_[0,np.cumsum(np.hypot(*np.diff(Q,axis=0).T))];tg=np.gradient(gf(Q,(3,0)),axis=0)
        for j,s in enumerate(np.arange(6,ds[-1]-8,42.)):
            m=int(np.searchsorted(ds,s));B=[]
            for w in range(m,min(m+12,len(Q))):
                n_=np.array([-tg[w,1],tg[w,0]])/np.hypot(*tg[w])
                for g in(1,-1): p=Q[w]+g*2.3*n_;(libre(*p,.45,.2,1.7) and X.pente(*p,1)<.8) and B.append((X.sol(*(Q[w]+g*3.5*n_)),*p))
                if B: break
            if B: cairn(*min(B)[1:],i*100+j);nc+=1
    # ---- la vegetation et les pierres, en taches
    cpt={}
    for i,(n,(sx,sy,sh)) in enumerate(SO.items()):
        a,b,c,d=[int(v) for v in z[n+'_c']];R=z[n+'_R'];s=np.s_[1280-d:1280-c+1,a+1280:b+1281];Z=X.H[s];gy,gx=np.gradient(gf(Z,1.1));sl=np.hypot(gx,gy);B1,B2,B3=[bruit(Z.shape,l,700+10*i+e) for e,l in enumerate((8.5,14,4))];par=gf(mf((sl>.95).astype(float),9),2);g=np.random.default_rng(900+i);k=lambda x,y:(int(round(d-y)),int(round(x-a)))
        haut={'grande':75.,'douce':99.,'chalet':93.}[n];degage={'grande':12.,'douce':17.,'chalet':17.}[n]
        def semis(pas,test):
            G=[(x,y) for x in np.arange(a+2,b-2,pas) for y in np.arange(c+2,d-2,pas)];J=g.uniform(-.42,.42,(len(G),2))*pas;S=g.random((len(G),3))
            for (x,y),(u,v),r3 in zip(G,J,S):
                x+=u;y+=v;p=k(x,y)
                if not(1<p[0]<Z.shape[0]-2 and 1<p[1]<Z.shape[1]-2) or R[p]<1. or math.hypot(x-sx,y-sy)<degage or (n=='douce' and corridor(x,y)<7.5): continue
                test(x,y,p,r3)
        def pierre(x,y,p,r):
            if .28<sl[p]<.85 and par[p]>.3 and B3[p]>.55 and r[0]<.75:
                e=round(.45+1.1*r[1]**2,2);m='rocher_3' if B2[p]+r[2]>.5 else 'rocher_2'
                dz=assis(m,x,y,e)
                if dz is not None and libre(x,y,1.6*e,.3,2.4): X.met(m,x,y,math.degrees(math.atan2(-gy[p],gx[p]))+(r[2]-.5)*30,dz,e,True);MN.append((x,y,2*e));cpt[n+' rochers']=cpt.get(n+' rochers',0)+1
        def arbre(x,y,p,r):
            est=n=='douce' and x>sx+12 and y<sy+30
            if sl[p]<.88 and Z[p]<haut and B1[p]>({'grande':.3,'douce':.5,'chalet':.15}[n] if not est else 1.15)+.6*r[0]*(B1[p]<1.1):
                t=(Z[p]-20)/max(sh-20,1);m='sapin_pin' if B2[p]+t>1.1 else ('sapin_n1','sapin_n2','sapin_n3')[int((r[1]*1.7+(B2[p]>0))%3)];e=round((1.08-.28*t)*(.82+.36*r[2]),2)
                if libre(x,y,.9,.9,2.8): X.met(m,x,y,r[1]*360,-.08-.3*sl[p],e,True);MN.append((x,y,1.));cpt[n+' sapins']=cpt.get(n+' sapins',0)+1
        def buisson(x,y,p,r):
            if sl[p]<.8 and Z[p]<haut+12 and (.1<B1[p]<.75 or par[p]>.4) and B3[p]>.35:
                m=('buisson_0','buisson_1','buisson_3','buisson_or','buisson_roux')[int((r[0]*2.4+2*(B2[p]>.4))%5)];e=round(.7+.6*r[1],2)
                dz=assis(m,x,y,e)
                if dz is not None and libre(x,y,.8*e,.4,2.3): X.met(m,x,y,r[2]*360,dz,e,True);MN.append((x,y,.8*e));cpt[n+' buissons']=cpt.get(n+' buissons',0)+1
        semis(4.8,pierre);semis(4.4,arbre);semis(4.6,buisson)
    json.dump(CO,open(ICI+'coffres.json','w'),ensure_ascii=False)
    print('montagnes :',cpt,nc,'cairns',len(CO),'coffres','tyrolienne',TY);X.montagnes=NV
