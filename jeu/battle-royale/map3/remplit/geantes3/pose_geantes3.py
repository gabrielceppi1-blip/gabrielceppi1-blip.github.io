"""pose_geantes3.py : def pose(X). A = pied des deux tours (muret, allee en paves, jeux, basket, jardin, terrasse, petites scenes) ; B = entrees du metro (totem, plan, bancs, fleches). Reutilise rues/pose_rues.py. Kit : kit/ajoute.py avant."""
import os,sys,json,math,numpy as np
ICI=os.path.dirname(os.path.abspath(__file__))+'/';sys.path[:0]=[ICI+'../rues',ICI+'../metro'];import pose_rues as pr,shapely as sh
from pose_rues import MUR,TOIT,VOIE,OBJ,PORTE,PT,EAU,COUL,K
O=(382.6,-72.1);CAP=38.;ZL=20.3;c_,s_=math.cos(math.radians(CAP)),math.sin(math.radians(CAP));W=lambda u,v:(O[0]+u*c_-v*s_,O[1]+u*s_+v*c_);L=lambda x,y:((x-O[0])*c_+(y-O[1])*s_,-(x-O[0])*s_+(y-O[1])*c_)
bo=lambda a,b,c,d:sh.box(a,b,c,d);mo=lambda g:sh.transform(g,lambda p:np.array([W(*q) for q in p]))
DALLE=sh.union_all([bo(-13.8,-13,17.8,13),bo(8.6,-32,17.8,32),bo(17,-14.3,20.5,14.3),bo(20,8.6,31.5,14.3)]);TOURS=[bo(17.3,s*23-9.5,32.7,s*23+9.5) for s in(-1,1)]
DUR=MUR|TOIT|VOIE|OBJ|PORTE|PT|EAU
AIRE=[('rp_aire_jeux',.1,21.9,0),('rp_basket',-3.,-15.9,0),('ml_serre',41,10.5,0),('g3_boules',39.6,-15.6,90)]      # peuvent couvrir un point de bots, a oter du reseau
JEUX=[('rp_balancoire',-9.6,24.2,0,1),('rp_tourniquet',-9.6,17.6,0,1),('rp_toboggan',5.2,20.6,0,1),('g3_bac_sable',3.6,27.4,0,1),('rp_arche_jeux',-7.2,28,90,1),('cm_banc',-6.4,15.1,180,1),('cm_banc',1.6,15.1,180,1),('cm_banc',-11.9,21,90,1),('mo_corbeille',4.2,15.2,180,1),('g3_pan_jeux',7.6,16.4,90,1)]
ENTREE=[('ca_cabanon_vert',-15.5,-5.3,180),('g3_pan_gardien',-18.2,-4.9,-90,1),('g3_panneau',-22.3,6.6,-90),('g3_local_poubelles',-16.5,9.4,0),('rp_sacs_poubelle',-13.2,14.2,20,1),('mo_corbeille',-18,4.6,0,1),('g3_pan_parking',-12.2,9.2,-90,1)]
BASKET=[('g3_abri_velos',5.4,-15,0,1),('rp_ping',7,-20.4,90,1),('cm_banc',-9.6,-17.5,90,1),('cm_banc',-9.6,-20.5,90,1),('mo_corbeille',-9.6,-15.4,90,1),('ca_tablepique',7,-25.4,0,1)]
PIED=[('cm_terrasse',10.6,15.4,0),('cm_terrasse',14.4,15.8,0,1),('cm_terrasse',10.8,18.9,0,1),('ht_bac',9.3,21.3,0,1),('tv_depanneuse',-28,4.8,0,1),('pt_sacs',15.8,28.6,90,1),('pt_sacs',15.9,-19.2,90,1),('pt_sacs_b',14.6,-18.2,0,1),('nu_canape',14.6,-29.8,90,1),('ml_mb_table',14.2,-26.3,90,1),('dt_diable',11.2,-24.6,40,1),('ml_mb_chaise',12.9,-24.4,20,1),('ml_mb_chaise',13.6,-23.6,200,1),('dt_plante',10.2,-24.2,0,1),('gu_bagages',-11,10,15,1),('dt_valise',-8,9.4,70,1)]
JARDIN=[('g3_potager_a',39.4,21.8,0),('g3_potager_b',43,21.8,0),('g3_potager_b',39.4,19,0,1),('g3_potager_a',43,19,0,1),('g3_pan_jardin',37.2,20.4,-90,1),('mo_poubelle',37.4,23.9,0,1),('ca_linge',41.4,26,0,1),('cm_banc',38.9,-15,-90,1),('cm_banc',38.9,-19,-90,1),('ca_tablepique',41.8,-26,0,1),
 ('cm_lampe',36.7,-28,0,1),('cm_lampe',36.7,-12,0,1),('cm_lampe',36.7,9,0,1),('cm_lampe',36.7,25,0,1),('cm_banc',36.8,-23,-90,1),('cm_banc',36.8,12.5,-90,1),('ht_bac',36.9,-5.8,90,1),('ht_bac',36.9,16.6,90,1),('mo_corbeille',36.8,14.6,-90,1)]
SOLS=[('gravier',bo(-12.4,14.2,7.4,30)),('asphalte',bo(-8.4,-23.6,2.4,-14.2)),('gravier',bo(38.0,-19.6,41.2,-11.6)),('paves_place',sh.union_all([bo(14,32.1,35.8,35),bo(33.2,-35,35.8,35),bo(14,-35,35.8,-32.1),bo(35.5,5.1,46,7.1)]))]
U0,U1,V1=-19.5,46.,36.5
def lieu_geantes(X):
    """les masques de rues/cuire_rues.py, pour le pied des tours (il n'est pas dans les quartiers)"""
    cx,cy=W(13,0);R=56.;w=int(2*R*K);g=(np.arange(w)+.5)/K-R;x,y=np.meshgrid(cx+g,cy-g);u,v=L(x,y);da=sh.contains_xy(DALLE,u,v);m=np.zeros((w,w),bool)
    for t in TOURS: m|=sh.contains_xy(t,u,v)
    for n,q in [(n,q) for n,l in X.C['inst'].items() if n.startswith(('immeuble','cheminee')) for q in l]+[(b['n'],(b['x'],b['y'],0,b['tour'])) for b in X.C['bat']]:
        if n in X.DI and math.hypot(q[0]-cx,q[1]-cy)<R*1.8 and '_gt_' not in n: m|=sh.contains_xy(sh.Polygon(pr.coins(X,n,q[0],q[1],q[3])),x,y)
    h=pr.sols(X,np.stack([x,y],-1));d,k=X.TV.query(np.c_[x.ravel(),y.ravel()]);vo=((d<X.V[k,2]).reshape(w,w)&~da).astype('u1');np.savez_compressed(ICI+'cuit/100.npz',c=np.array([cx,cy,R]),mur=m,toit=(u>17)&(u<20.6)&(abs(v)<14.4),ap=np.where(da,ZL+.05-h,0).astype('f4'),vo=vo);return pr.Lieu(X,100)
def groupe(X,s,nom,objs,et,x,y,cap,non=DUR):
    Q,w=pr.scene(s,x,y,cap,[(*o[:4],1) for o in objs],et,non,2.6)      # tout est facultatif, 2,6 m de glissement
    if not Q: X.refus.append((nom,w));return 0
    [s.met(*o) for o in Q];X.rap[nom]=(len(Q),len(objs),[o[0] for o in objs if o[0] not in {q[0] for q in Q}]);return len(Q)
def muret(X,s,liens):
    """sections de 4 m (2 m si besoin) ; un arbre ou un rocher bouche lui-meme son trou ; une ouverture de 3 m par cote la ou passent les bots"""
    n=0;tr=[];M=[];st=sh.STRtree(liens)
    for nom,a,b in(('o',(U0,-V1),(U0,V1)),('n',(U0,V1),(U1,V1)),('e',(U1,V1),(U1,-V1)),('s',(U1,-V1),(U0,-V1))):
        lg=math.dist(a,b);d=((b[0]-a[0])/lg,(b[1]-a[1])/lg);cap=CAP+math.degrees(math.atan2(d[1],d[0]));at=lambda t:W(a[0]+d[0]*t,a[1]+d[1]*t);k=int(lg//2);r=(lg-2*k)/2
        nb=[len(st.query(sh.LineString([at(r+2*i),at(r+2*i+2)]),'intersects')) for i in range(k)];P=[]                 # combien de liens de bots coupe chaque pas de 2 m
        if nom=='o': P=[i for i in range(k) if abs(r+2*i+1-V1)<4]
        else:
            if nom=='e': P=[i for i in range(k) if abs(r+2*i+1-(V1-6.1))<1.6]
            while len(P)<(6 if nom!='e' else 4): i=max((i for i in range(1,k-2) if i not in P and i+1 not in P),key=lambda i:nb[i]+nb[i+1]);P+=[i,i+1]
        i=0;prec=True
        while i<k:
            if i in P:
                if not prec: M.append(('p',at(r+2*i),cap,0))
                prec=True;i+=1;continue
            if prec: M.append(('p',at(r+2*i),cap,0))
            prec=False
            for m,q in(('g3_muret',2),('g3_muret_2',1)):
                if i+q>k or any(j in P for j in range(i,i+q)): continue
                c=at(r+2*i+q);h=[X.sol(*at(r+2*i+q*e)) for e in(0,1,2)];z=s.va(m,*c,cap,MUR|VOIE|OBJ|PORTE,.05)
                if z in('pente','x8') and max(h)-min(h)<1.1 and not (z=='x8'): z=sum(h)/3
                if isinstance(z,str): continue
                M.append((m,c,cap,sum(h)/3));n+=1;i+=q;break
            else: tr.append(tuple(round(e) for e in at(r+2*i+1)));i+=1
    for m,c,cap,z in M: poteau(X,s,c,cap) if m=='p' else s.met(m,*c,cap,z)       # poses a la fin : deux sections voisines se touchent
    return n,tr
def poteau(X,s,p,cap):
    z=s.va('g3_pilier',*p,cap,MUR|VOIE|PORTE,0)
    if not isinstance(z,str) or z=='pente': s.met('g3_pilier',*p,cap,X.sol(*p));return True
def libre12(s,n,x,y,t,non=DUR): 
    z=s.va(n,x,y,t,non,.1);return None if isinstance(z,str) or isinstance(s.va(n,x,y,t,MUR|OBJ|PORTE,1.2),str) and s.va(n,x,y,t,MUR|OBJ|PORTE,1.2)!='pente' else z
def chaussee(X,p):
    """hauteur de la vraie chaussee (sommets de m2_voies) sous les points p ; sans fichier : reseau + 9 cm"""
    from scipy.interpolate import LinearNDInterpolator as LI;import gzip;p=np.asarray(p,float);d,k=X.TV.query(p);z=X.V[k,4]+.09;f=X.P+'m2_voies.json'
    if not os.path.exists(f): return z
    if not hasattr(X,'_vo'): X._vo=pr.js(f),gzip.open(X.P+'m2_voies.bin.gz').read()
    J,V=X._vo;a0,a1=p.min(0)-2,p.max(0)+2;H=[]
    for m in J:
        if m['n'].startswith('chaussee') and m['mn'][0]<a1[0] and m['mn'][0]+m['sz'][0]>a0[0] and -m['mn'][2]>a0[1] and -m['mn'][2]-m['sz'][2]<a1[1]: H.append(np.frombuffer(V,'<u2',m['nv']*3,m['p']).reshape(-1,3)/65535*m['sz']+m['mn'])
    if not H: return z
    H=np.concatenate(H);H=H[(H[:,0]>a0[0])&(H[:,0]<a1[0])&(-H[:,2]>a0[1])&(-H[:,2]<a1[1])];q=LI(np.c_[H[:,0],-H[:,2]],H[:,1])(p);return np.where(np.isfinite(q),q,z)
def contre(s,x,y,cap):
    """totem : peut toucher un mur ou un objet d'un cote, s'il reste une bande libre de 1,2 m x 3,6 m de l'autre"""
    z=s.va('g3_totem',x,y,cap,DUR,.1)
    if isinstance(z,str): return None
    for k in range(4):
        c,q=math.cos(math.radians(cap+90*k)),math.sin(math.radians(cap+90*k))
        if all(s.va('g3_totem',x+1.25*c-e*q,y+1.25*q+e*c,cap,MUR|OBJ|PORTE,0) not in('x1','x8','x9','x16','x17','x24','x25') for e in(-1.2,0,1.2)): return z
def bandes(X,x,y,cap,l):
    """un passage pieton : bandes de 50 cm le long de la voie (meme image que rues.cases), a la hauteur de la chaussee"""
    P_=[];c,z=math.cos(math.radians(cap)),math.sin(math.radians(cap))
    for v in np.arange(-l/2+.5,l/2-.2,1.): q=np.array([(x+a*c-(v+b)*z,y+a*z+(v+b)*c) for a,b in((-1.4,-.25),(1.4,-.25),(1.4,.25),(-1.4,.25))]);P_.append(np.c_[q[:,0],chaussee(X,q)+.02,-q[:,1]])
    n=len(P_);return dict(n='marquage',m='rt_marques',P=np.concatenate(P_),N=np.tile([0,1.,0],(4*n,1)),U=np.tile(np.array([[300,1000],[724,1000],[724,925],[300,925]])/[2048,1024],(n,1)),B=np.tile(np.array([255,128,60,230],'u1'),(4*n,1)),X=np.concatenate([np.array([[0,1,2],[0,2,3]])+4*i for i in range(n)]))
from scipy.sparse import coo_matrix;from scipy.sparse.csgraph import connected_components as cc
def metro(X,F):
    import plan_mt as P;S={k:pr.Lieu(X,k) for k in(7,10)};B={}
    for n in P.BOU:
        b=P.bouche(n);l0,l1,t0,t1=P.tour(b);at=b['P'];o=np.array(at(l1,0));f=np.array(at(l1+1,0))-o;cap=math.degrees(math.atan2(f[1],f[0]));B[n]=o;s=min(S.values(),key=lambda s:math.hypot(o[0]-s.cx,o[1]-s.cy))
        if not s.dedans(*o,12): X.refus.append(('bouche hors des villes',n));continue
        [s.poly(np.array([at(*q) for q in((l0,t0),(l1+4,t0),(l1+4,t1),(l0,t1))]),PORTE)];r=[]
        # (modele, place voulue l,t ; angle dans le repere de la bouche, son x = la sortie)
        for m,l,t,a in(('g3_totem',l1,t1+1.4,0),('g3_plan',l1-1,t0-1.5,0),('nu_distrib',l1-3,t1+2.2,180),('nu_kiosque|gm_kiosque',l1+2,t0-3.5,180),('cm_banc',l1-4,t0-1.6,0),('cm_banc',l1-4,t1+1.6,180),('mo_corbeille',l1-2.4,t1+1.6,180),('mo_velos',l1-1,t1+4,0),('vt_potelets',l1+6,t1,90),('mo_affiche_03',l0,t1+1.5,90)):
            m=next(q for q in m.split('|') if q in X.DI);G=[(math.hypot(i,j),l+i,t+j) for i in np.arange(-22,22.1,.8) for j in np.arange(-22,22.1,.8)];G.sort()
            for _,i,j in G:
                x,y=at(i,j);z=libre12(s,m,x,y,cap+a)
                if z is None and m=='g3_totem': z=contre(s,x,y,cap)
                if z is not None: s.met(m,x,y,(cap+a)%360,z+(.95 if m[:9]=='mo_affich' else 0));r.append(m);break
            else: X.refus.append(('metro',n,m))
        X.rap['bouche '+n]=len(r);d,k=X.TV.query(o+f*4);v=X.V[k]
        if n!='a1' and d<16 and v[2]>1.5: F.append(bandes(X,v[0],v[1],v[3],2*v[2]))
    T=[]                                                                      # fleches : pres d'un carrefour, entre 22 et 120 m d'une bouche, a 40 m les unes des autres
    for s in S.values():
        k=0;C=[v for v,nom in zip(X.V,X.Vn) if s.dedans(*v[:2],10) and len({X.Vn[i] for i in X.TV.query_ball_point(v[:2],5)})>1]
        for v in sorted(C,key=lambda v:abs(min(math.dist(v[:2],q) for q in B.values())-45)):
            q=min(B.values(),key=lambda q:math.dist(v[:2],q));D=math.dist(v[:2],q)
            if k>2 or not 22<D<120 or any(math.dist(v[:2],t)<40 for t in T): continue
            for d in np.arange(1.7,7,.5):
                for e in range(0,360,30):
                    x,y=v[0]+(v[2]+d)*math.cos(math.radians(e)),v[1]+(v[2]+d)*math.sin(math.radians(e));be=math.degrees(math.atan2(q[1]-y,q[0]-x));a=min((v[3]+90*i for i in range(4)),key=lambda a:abs((a-be+180)%360-180));z=libre12(s,'g3_fleche',x,y,a)
                    if z is not None: break
                else: continue
                s.met('g3_fleche',x,y,a%360,z);T.append((x,y));k+=1;break
    X.rap['fleches']=len(T)
def pose(X):
    pr.ICI=ICI;pr.ME='GEANTES3';X.rap={};X._mis=[];pr.objets(X);X._bp=np.array([p[:2] for p in X.PL['bots']['points']]);F=[];et=[0];l=np.array(X.PL['bots']['liens']);li=sh.linestrings(np.stack([X._bp[l[:,0]],X._bp[l[:,1]]],1));s=lieu_geantes(X)
    for b in(0,1.5,3):
        dt=np.any([sh.contains_xy(mo(t.buffer(b)),X._bp[:,0],X._bp[:,1]) for t in TOURS],0)
        for q in li[(dt[l[:,0].astype(int)]!=dt[l[:,1].astype(int)])&np.array([abs(abs(L(*p)[1])-23)<4 and L(*p)[0]<18.5 for p in X._bp[l[:,:2].astype(int)].mean(1)])]: s.poly(np.array(q.buffer(.7).exterior.coords),PORTE)      # l'unique passage des bots vers chaque tour
    for nom,g in(('entree',ENTREE),('aire',AIRE),('jeux',JEUX),('basket',BASKET),('pied',PIED),('jardin',JARDIN)): groupe(X,s,nom,g,et,*O,CAP,DUR&~PT if nom=='aire' else DUR)
    p=[q for q in X._mis if q[0]=='g3_local_poubelles']
    if p: c=p[0][1].mean(0);X.met('rp_bacs_rang',*c,CAP,0,1,True)
    for i,(u,v) in enumerate(((-8.9,5.9),(-4.15,5.9),(-4.15,.1),(-4.15,-5.6),(-8.75,-5.9))): X.met('g3_place_%d'%(i+1),*W(u,v),CAP+(180 if v>3 else 0),0,1,True,ZL+.012)
    BA=[];dj=sh.contains_xy(mo(bo(-12.9,14,7.9,30.5)),X._bp[:,0],X._bp[:,1]);JL=sh.STRtree(li[dj[l[:,0].astype(int)]|dj[l[:,1].astype(int)]])      # la barriere s'ouvre la ou les bots entrent au parc
    for a,b in [((x,30.5),0) for x in(-11.4,-9.4,-3.9+.0,-1.9,2.4,4.4,6.4)]+[((-12.9,y),90) for y in(15.4,17.4,23.6,25.6,27.6,29.4)]+[((7.9,y),90) for y in(19,21,25,27,29)]:
        z=s.va('g3_barriere',*W(*a),CAP+b,MUR|OBJ|PORTE,.02);isinstance(z,str) or len(JL.query(sh.Polygon(pr.coins(X,'g3_barriere',*W(*a),CAP+b,1,.1)),'intersects')) or BA.append((*W(*a),CAP+b,z))
    [s.met('g3_barriere',*q) for q in BA]
    X.rap['muret']=muret(X,s,li)
    for m,U in SOLS: F.append(pr.nappe(X,mo(U),(m)))
    V=[v for v,n in zip(X.V,X.Vn) if n=='p42' and -41<L(*v[:2])[0]<-15.5];V.sort(key=lambda v:L(*v[:2])[0]);U=sh.LineString([v[:2] for v in V]).buffer(V[0][2]+.25,cap_style='flat');f=pr.nappe(X,U,'paves_place');d,k=X.TV.query(np.c_[f['P'][:,0],-f['P'][:,2]]);f['P'][:,1]=np.maximum(f['P'][:,1],np.where(d<X.V[k,2]+.5,chaussee(X,np.c_[f['P'][:,0],-f['P'][:,2]])+.035,-99));F.append(f)
    c=lambda a,b,e,g:np.array([W(*q) for q in((a,b),(e,b),(e,g),(a,g))]);T=[c(-8.2,-23.4,2.2,-23.32),c(-8.2,-14.5,2.2,-14.42),c(-8.2,-23.4,-8.12,-14.4),c(2.12,-23.4,2.2,-14.4),c(-5.4,-20.1,-5.32,-14.5),c(-.68,-20.1,-.6,-14.5),c(-5.4,-20.1,-.6,-20.02)]
    F.append(dict(n='marquage',m='rt_marques',P=np.concatenate([np.c_[q[:,0],pr.sols(X,q)+.075,-q[:,1]] for q in T]),N=np.tile([0,1.,0],(4*len(T),1)),U=np.tile(np.array([[300,1000],[724,1000],[724,925],[300,925]])/[2048,1024],(len(T),1)),B=np.tile(np.array([255,128,60,230],'u1'),(4*len(T),1)),X=np.concatenate([np.array([[0,1,2],[0,2,3]])+4*i for i in range(len(T))])))
    metro(X,F);A=sh.STRtree([sh.Polygon(p).buffer(.1) for n,p,h in X._mis if h>.42]);cp=np.unique(A.query(li,'intersects')[0]);pt=A.query(sh.points(X._bp),'intersects')[0];r=np.ones(len(l),bool);r[cp]=False;n=len(X._bp);co=lambda m:cc(coo_matrix((np.ones(m.sum()),(l[m,0].astype(int),l[m,1].astype(int))),(n,n)),False)[1];a,b=co(r|True),co(r);z,y=np.bincount(b)[b],np.bincount(a)[a];pt=np.unique(np.r_[pt,np.nonzero(z<np.minimum(20,y))[0]]);X.rap['plus grand groupe de bots']=(int(y.max()),int(z.max()));json.dump(dict(liens=[[int(v) for v in l[i]] for i in cp],points=[int(i) for i in pt]),open(ICI+'liens_coupes.json','w'));X.rap['liens coupes']=(len(cp),len(pt))
    X.rap['nappes']=(len(F),sum(len(f['X']) for f in F))
    if os.path.exists(X.P+'m2_voies.bin.gz'): pr.ecrit(X.P,F)
