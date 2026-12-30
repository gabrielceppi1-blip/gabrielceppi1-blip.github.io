"""pose_rues.py : def pose(X). 9 stations de ravitaillement, cedez-le-passage, zones vides des villes (scenes + sol), mobilier le long des rues. Contenu : tables_rues.py. Masques cuits : cuit/ (cuire_rues.py, a refaire si un batiment ou une voie bouge)."""
import os,sys,json,math,gzip,glob,numpy as np
ICI=os.path.dirname(os.path.abspath(__file__))+'/';sys.path[:0]=[ICI];sys.path.append(ICI+'../../port29/pylib')
import shapely as sh
from PIL import Image,ImageDraw
from scipy.ndimage import distance_transform_edt as edt
from scipy.spatial import Delaunay
from tables_rues import *
js=lambda f:json.load(open(f,encoding='utf8'));K=4;MUR,TOIT,VOIE,OBJ,PORTE,PT,EAU,COUL=(1<<i for i in range(8));ME='RUES';JX,JY,JR=165,70,822
MOU=('dt_feuilles','dt_tapis','dt_herbe','dt_lierre','herbe','fleur','gu_epars','gu_farine','gu_fleche','gu_trappe','ev_bache','mo_grille','vt_grille','ba_grille','cf_grille_arbre','ru_','shop_etal');AIR=('fils','guirlande');BATI=('entrepot','immeuble','cheminee')
rad=math.radians;GR={}
def sols(X,p): p=np.asarray(p,float);u,v=p[...,0]+1280,1280-p[...,1];i,j=np.clip(np.floor(v).astype(int),0,2559),np.clip(np.floor(u).astype(int),0,2559);f,g=v-i,u-j;h=X.H;return (h[i,j]*(1-g)+h[i,j+1]*g)*(1-f)+(h[i+1,j]*(1-g)+h[i+1,j+1]*g)*f
def coins(X,n,x,y,t,e=1,m=0):
    a,b=X.DI[n][:2];c,s=math.cos(rad(t)),math.sin(rad(t));return np.array([(x+i*c-j*s,y+i*s+j*c) for i,j in((a[0]*e-m,a[1]*e-m),(b[0]*e+m,a[1]*e-m),(b[0]*e+m,b[1]*e+m),(a[0]*e-m,b[1]*e+m))])
def objets(X):
    """tout ce qui est pose, une fois : centres et contours (None = un arbre, rond de 1,1 m), et le devant des portes"""
    c=[];P=[];O=[]
    for n,l in X.C['inst'].items():
        D=X.DI.get(n)
        if n.startswith(BATI) or n.startswith(MOU) or any(a in n for a in AIR) or D and D[1][2]-max(D[0][2],0)<.15: continue
        for q in l:
            if q[2]<-100 or max(abs(q[0]),abs(q[1]))>1270: continue
            if not D or n.startswith(('arbre','sapin')): c.append(q[:2]);P.append(None)
            elif q[2]+D[0][2]<X.sol(q[0],q[1])+2.4: c.append(q[:2]);P.append(coins(X,n,q[0],q[1],q[3],(q[4] if len(q)>4 else 1) or 1))
    for n,p in X.PL['portes_m'].items():
        for q in X.C['inst'].get(n,[])+[(b['x'],b['y'],0,b['tour']) for b in X.C['bat'] if b['n']==n]:
            g=rad(q[3])
            for a,b,o,*_ in p: w={'n':(0,1),'s':(0,-1),'e':(1,0),'w':(-1,0)}[o];a+=w[0]*1.3;b+=w[1]*1.3;O.append((q[0]+a*math.cos(g)-b*math.sin(g),q[1]+a*math.sin(g)+b*math.cos(g)))
    X._oc=np.zeros((len(c)+3000,2));X._oc[:len(c)]=c;X._on=len(c);X._op=P;X._pc=np.array(O)
class Lieu:
    def __init__(s,X,k):
        z=np.load(ICI+'cuit/%d.npz'%k);s.X,s.k=X,k;s.cx,s.cy,s.R=(float(v) for v in z['c']);s.w=len(z['mur']);s.ap=z['ap'].astype('f4');s.vo=z['vo'];ch=s.vo==1;s.loin=edt(~ch)/K if ch.any() else np.full(ch.shape,99.,'f4')
        s.G=(z['mur']*MUR|z['toit']*TOIT|((edt(~np.isin(s.vo,(1,3)))<1.4)*VOIE)).astype('u1');s.G[s.loin<2.]|=COUL
        for i in np.nonzero((np.abs(X._oc[:X._on]-[s.cx,s.cy])<s.R+20).all(1))[0]:
            p=X._op[i];s.rond(*X._oc[i],1.1,OBJ) if p is None else s.poly(p,OBJ)
        for q in X._pc[(np.abs(X._pc-[s.cx,s.cy])<s.R+3).all(1)]: s.rond(*q,1.5,PORTE)
        ex=[c for f in glob.glob(ICI+'../*/coffres.json') for c in js(f)]
        for l,r in((X.C['coffres']+ex,1.3),(X.PL['coffres_fixes'],1.3),([c for v in X.PL['butin_m'].values() for c in v.get('coffres',[])],1.),(X.PL['shops'],3.5),([v[1:3] for v in X.PL['vehicules']],2.6),([v[1:3] if isinstance(v,list) and isinstance(v[0],str) else v for v in X.PL['quads']],2.),([t[k] for t in X.PL['tyroliennes'] for k in('de','a')],3),(X.PL['helis'],9)):
            for q in l:
                q=q if isinstance(q,(list,tuple)) else q.get('p') or [q.get('x',9e5),q.get('y',9e5)]
                if isinstance(q[0],(int,float)): s.rond(q[0],q[1],r,PORTE)
        for f in('scenes','chantiers','stations'):
            if os.path.exists(ICI+'../%s/cours.json'%f): [s.poly(np.array(c['pts']),VOIE) for c in js(ICI+'../%s/cours.json'%f)]
            if os.path.exists(ICI+'../%s/acces.json'%f):
                for v in js(ICI+'../%s/acces.json'%f):
                    p=np.array(v['pts'],float)[:,:2]
                    if np.abs(p-[s.cx,s.cy]).max(1).min()<s.R+30: [s.rond(*(a+(b-a)*t),v['l']/2+.6,VOIE) for a,b in zip(p,p[1:]) for t in np.arange(0,1,1/max(1,np.hypot(*(b-a))))]
        for p in X._bp[(np.abs(X._bp-[s.cx,s.cy])<s.R).all(1)]: s.rond(*p,.45,PT)
        g=(np.arange(s.w)+.5)/K-s.R;xy=np.stack(np.meshgrid(s.cx+g[::4],s.cy-g[::4]),-1);q=xy[::2,::2];e=X.E[np.clip(np.rint(1280-q[...,1]),0,2560).astype(int),np.clip(np.rint(q[...,0]+1280),0,2560).astype(int)];h=sols(X,q);e=(e>h+.02)|(h<.5);e=np.kron(e,np.ones((8,8),bool))[:s.w,:s.w];s.G[:e.shape[0],:e.shape[1]][e]|=EAU;s.G[np.hypot(*(np.stack(np.meshgrid(s.cx+g,s.cy-g))-np.array([JX,JY])[:,None,None]))>JR-4]|=EAU
    def ij(s,p): p=np.asarray(p,float);return np.clip(((s.cy+s.R-p[...,1])*K).astype(int),0,s.w-1),np.clip(((p[...,0]-s.cx+s.R)*K).astype(int),0,s.w-1)
    def peint(s,b,f,dess):
        x0,y0,x1,y1=[int(v) for v in b];x0,y0,x1,y1=max(0,x0-1),max(0,y0-1),min(s.w,x1+2),min(s.w,y1+2)
        if x1<=x0 or y1<=y0: return
        i=Image.new('1',(x1-x0,y1-y0));dess(ImageDraw.Draw(i),x0,y0);s.G[y0:y1,x0:x1][np.array(i)]|=f
    def rond(s,x,y,r,f): u,v,q=(x-s.cx+s.R)*K,(s.cy+s.R-y)*K,r*K;s.peint((u-q,v-q,u+q,v+q),f,lambda d,x0,y0:d.ellipse((u-q-x0,v-q-y0,u+q-x0,v+q-y0),fill=1))
    def poly(s,p,f): q=np.c_[p[:,0]-s.cx+s.R,s.cy+s.R-p[:,1]]*K;s.peint((*q.min(0),*q.max(0)),f,lambda d,x0,y0:d.polygon([(a-x0,b-y0) for a,b in q],fill=1,outline=1))
    def dedans(s,x,y,m=6): return abs(x-s.cx)<s.R-m and abs(y-s.cy)<s.R-m
    def va(s,n,x,y,t,non,m=.15):
        """hauteur de pose, ou la raison du refus"""
        X=s.X;a,b=X.DI[n][:2];L=max(b[0]-a[0],b[1]-a[1])
        if not s.dedans(x,y,3): return 'bord'
        
        if (n,m) not in GR: GR[n,m]=[q.ravel() for q in np.meshgrid(*(np.linspace(a[i]-m,b[i]+m,max(3,int((b[i]-a[i]+2*m)*5)+1)) for i in(0,1)))]
        u,v=GR[n,m];c,z=math.cos(rad(t)),math.sin(rad(t));p=np.c_[x+u*c-v*z,y+u*z+v*c];i,j=s.ij(p);g=np.bitwise_or.reduce(s.G[i,j])&non
        if g: return 'x%d'%g
        h=sols(X,p)+s.ap[i,j]
        return 'pente' if h.max()-h.min()>(.5 if L>3.5 else .34 if L>1.5 else .22) else float(h.min())
    def met(s,n,x,y,t,z):
        X=s.X;X.met(n,x,y,t,0,1,True,z);p=coins(X,n,x,y,t);X._oc[X._on]=(x,y);X._on+=1;X._op.append(p);s.poly(p,OBJ);X._mis.append((n,p,X.DI[n][1][2]-max(0,X.DI[n][0][2])))
def modele(X,n,et):
    """@auto : jamais deux memes de suite ; a|b : premier present ; (nom, angle a ajouter pour que la longueur suive u)"""
    if n=='@auto': et[0]=(et[0]+1)%len(AUTOS);n=AUTOS[et[0]]
    elif n=='arbre': n=next(q for q in X.C['inst'] if q.startswith('arbre'));X.DI.setdefault(n,[[-.8,-.8,0],[.8,.8,6],True])
    else: n=next((q for q in n.split('|') if q in X.C['inst'] or q in X.DI),None)
    if n is None: return None,0
    a,b=X.DI[n][:2] if n in X.DI else ([-1]*3,[1]*3);return n,-90 if n.startswith(('rp_scooter','rp_moto','nu_vespa','rp_camion','tv_','rp_police')) and b[1]-a[1]>b[0]-a[0] else 0
def scene(s,x,y,cap,objs,et,non,gl=.9):
    """pose voulue : (liste, manques) ; un objet peut glisser de gl m ; un objet oblige absent = None"""
    L=[];B=[];c,z=math.cos(rad(cap)),math.sin(rad(cap));nt=0
    for n,u,v,a,*k in objs:
        n,t=modele(s.X,n,et);ok=None
        if n is None:
            if k: continue
            return None,'modele'
        for d,e in [(0,0)]+[(d,e) for d in((.45,gl,1.5) if gl>.8 else (gl,) if gl else ()) for e in range(0,360,45)]:
            U,V=u+d*math.cos(rad(e)),v+d*math.sin(rad(e));X_,Y_=x+U*c-V*z,y+U*z+V*c;T=(a+t+cap)%360
            if n in s.X.DI: q,h=s.X.DI[n][:2];i,j=(q[0]+h[0])/2,(q[1]+h[1])/2;X_-=i*math.cos(rad(T))-j*math.sin(rad(T));Y_-=i*math.sin(rad(T))+j*math.cos(rad(T))      # u, v = le milieu de l'objet
            r=s.va(n,X_,Y_,(a+t+cap)%360,non) if n in s.X.DI else 'pas de taille'
            if isinstance(r,str): why=r;continue
            p=sh.Polygon(coins(s.X,n,X_,Y_,(a+t+cap)%360,1,.1))
            if any(p.intersects(q) for q in B): why='entre nous';continue
            ok=(n,X_,Y_,(a+t+cap)%360,r);B.append(p);break
        if ok: L.append(ok)
        elif not k: return None,n+' '+why
    return L,None
def nappe(X,U,sol):
    """un sol neuf en matiere des rues, pose a 5 cm sur le terrain, qui s'efface au bord"""
    Q=[]
    for r in(.6,.2,0,-.9):
        for l in [q.exterior for q in sh.get_parts(U.buffer(r,join_style='mitre' if r<=0 else 'round')) if not q.is_empty]: Q+=[l.interpolate(t).coords[0] for t in np.arange(0,l.length,1.)]
    x0,y0,x1,y1=U.bounds;g=np.stack(np.meshgrid(np.arange(math.ceil(x0),x1),np.arange(math.ceil(y0),y1)),-1).reshape(-1,2);p=np.unique(np.r_[np.array(Q),g[sh.contains_xy(U.buffer(-1.3),g[:,0],g[:,1])]].round(2),axis=0);t=Delaunay(p).simplices;c=p[t].mean(1);t=t[sh.contains_xy(U.buffer(.62),c[:,0],c[:,1])];A=p[t];cw=(A[:,1,0]-A[:,0,0])*(A[:,2,1]-A[:,0,1])-(A[:,1,1]-A[:,0,1])*(A[:,2,0]-A[:,0,0]);t[cw<0]=t[cw<0][:,::-1];t=t[np.abs(cw)>1e-3]
    P=sh.points(p);d=np.where(sh.contains(U,P),1,-1)*sh.distance(U.boundary,P);b=np.stack([np.clip(d*100,-60,900 if sol[0]=='p' else 275),np.full(len(p),100.),np.full(len(p),9900.),p[:,0]*0+(0 if sol[0]=='p' else 25)],1);n,m,e={'asphalte':('chaussee route','sol_asphalte',1),'gravier':('chaussee chemin','sol_gravier',1),'paves_place':('dalle paves_place','sol_paves_place',.62)}[sol]
    return dict(n=n,m=m,P=np.c_[p[:,0],sols(X,p)+.05,-p[:,1]],N=np.tile([0,1.,0],(len(p),1)),U=np.c_[p[:,0],-p[:,1]]*e,B=b.astype('<i2'),X=t)
def cases(X,x,y,cap,w,d,rang):
    """traits blancs des places (image des marquages des rues)"""
    L=[];c,z=math.cos(rad(cap)),math.sin(rad(cap))
    for u,v in rang:
        q=np.array([(x+a*c-b*z,y+a*z+b*c) for a,b in((u-.055,v-2.5),(u+.055,v-2.5),(u+.055,v+2.5),(u-.055,v+2.5))]);L.append((np.c_[q[:,0],sols(X,q)+.062,-q[:,1]],np.array([[300,1000],[724,1000],[724,925],[300,925]])/[2048,1024]))
    return dict(n='marquage',m='rt_marques',P=np.concatenate([q[0] for q in L]),N=np.tile([0,1.,0],(4*len(L),1)),U=np.concatenate([q[1] for q in L]),B=np.tile(np.array([255,128,60,230],'u1'),(4*len(L),1)),X=np.concatenate([np.array([[0,1,2],[0,2,3]])+4*i for i in range(len(L))]))
def ecrit(P,F):
    """comme stations/pose_stations.ecrit, avec notre nom de lieu"""
    import importlib.util;q=importlib.util.spec_from_file_location('st_',ICI+'../stations/pose_stations.py');m=importlib.util.module_from_spec(q);q.loader.exec_module(m);m.ME=ME;m.ecrit(P,F)
def shops(X,et):
    X.why={}
    J=X.PL['shops'];T=[];B=len(X.PL['quartiers'])
    for I in(X.C['inst'],X.PL['inst']):
        for q in I.get('shop_etal',[]): q[2]=-500.
    X.C['vie']['drapeaux']=[q for q in X.C['vie']['drapeaux']]
    for i,h in enumerate(J):
        J[i]=[9e5,9e5,0,0];s=Lieu(X,B+i);non=MUR|TOIT|VOIE|OBJ|PORTE|EAU;lib=edt(s.G&(MUR|OBJ|EAU)==0)/K>.4
        from scipy.ndimage import label
        lab=label(lib)[0];va=lab[(s.vo==1)&lib];gr=np.bincount(va).argmax() if len(va) else np.bincount(lab[lab>0]).argmax();best=None;eu,ev=(q.ravel() for q in np.meshgrid(np.linspace(-3.6,3.6,13),np.linspace(-3.4,2.6,11)));P=sorted((math.hypot(a,b),a,b) for a in np.arange(-40,40.1,2.5) for b in np.arange(-40,40.1,2.5) if math.hypot(a,b)<=40)
        for d,a,b in P:
            if best and best[0]<=d: break
            x,y=h[0]+a,h[1]+b
            if s.G[s.ij((x,y))]&non: continue
            for k,cap in enumerate([h[3]]+[(h[3]+q)%360 for q in(180,90,270)]):
                if best and best[0]<=d+k*1.5: break
                c,z=math.cos(rad(cap)),math.sin(rad(cap));cl=(x+2.4*z,y-2.4*c);e=np.c_[x+eu*c-ev*z,y+eu*z+ev*c]
                if (s.G[s.ij(e)]&non>0).mean()>.06: continue
                if lab[s.ij(cl)]!=gr or s.G[s.ij(cl)]&(TOIT|PORTE): continue
                L,w=scene(s,x,y,cap,SHOP,[0],non,0)
                if not L: X.why[w]=X.why.get(w,0)+1
                if not L or abs(L[0][4]-X.sol(*cl))>.5: continue
                r=np.arange(1,30,.5);A=np.radians(cap-90+np.arange(-80,81,10));vu=np.mean([(s.G[s.ij(np.c_[cl[0]+r*math.cos(q),cl[1]+r*math.sin(q)])]&MUR==0).all() for q in A])
                if vu<.3: continue
                cout=d+k*1.5+(len(SHOP)-len(L))*1.2+(1-vu)*4
                if best is None or cout<best[0]: best=(cout,x,y,cap,L,vu,d)
        if not best: J[i]=h;X.refus.append(('SHOP',i,'aucune place',sorted(X.why.items(),key=lambda q:-q[1])[:4]));continue
        _,x,y,cap,L,vu,d=best;L=scene(s,x,y,cap,SHOP,[0],non,.5)[0];[s.met(*o) for o in L];z=X.sol(x+2.*math.sin(rad(cap)),y-2.*math.cos(rad(cap)));J[i]=[round(x,2),round(y,2),round(z,3),round(cap%360,1)];c,q=math.cos(rad(cap)),math.sin(rad(cap));fx,fy=x-1.4*c-2.3*q,y-1.4*q+2.3*c;X.C['vie']['drapeaux'].append([round(fx,2),round(fy,2),round(X.sol(fx,fy),2),6,3]);T.append((i,round(d,1),len(L),round(float(vu),2),[round(v,1) for v in J[i]]))
    f=X.P+'m2_jeu.json'
    if os.path.exists(f):
        g=js(f);g['shops']=J;t=f+'.tmp';json.dump(g,open(t,'w',encoding='utf8'),ensure_ascii=False,separators=(',',':'));os.replace(t,f)
    return T
def cedez(X):
    """un panneau a droite, au bout de chaque route secondaire qui bute sur une autre sans stop ni feu a moins de 16 m"""
    if 'ru_cedez' not in X.DI: return []
    from scipy.spatial import cKDTree
    R=[w for w in X.W if w['genre']!='rail'];Q=[np.array(w['P'])*[1,-1] for w in R];T=[cKDTree(p) for p in Q];S_=np.array([q[:2] for n in('mo_stop','mo_feu','mo_potence','feu_passage') for q in X.C['inst'].get(n,[]) if q[2]>-100]);O=[]
    for a,(w,p) in enumerate(zip(R,Q)):
        for b in(0,-1):
            m=min(((T[c].query(p[b]),c) for c in range(len(R)) if c!=a),key=lambda e:e[0][0]);(d,i),c=m
            if len(p)<14 or d>R[c]['l']/2+3: continue
            r=p if b==0 else p[::-1];t=r[0]-r[min(8,len(r)-1)];t/=np.hypot(*t)+1e-9;q=Q[c];v=q[min(i+4,len(q)-1)]-q[max(i-4,0)];v=v/(np.hypot(*v)+1e-9)
            if abs(t@v)>.8: continue      # les deux routes se suivent : pas un carrefour
            for e in(R[c]['l']/2+2.5,R[c]['l']/2+4,R[c]['l']/2+6):
                x,y=r[min(int(e),len(r)-1)]+np.array([t[1],-t[0]])*(w['l']/2+1.)
                if np.hypot(*(S_-[x,y]).T).min()>16 and all(math.dist(o[1:3],(x,y))>12 for o in O) and X.libre(x,y,.3,.3,.5): O.append(('ru_cedez',x,y,(math.degrees(math.atan2(t[1],t[0]))-90)%360));break
    return O      # devant du modele = -y : il regarde celui qui arrive
def rue(X,s,nom,voulu,et,rng):
    """le mobilier : au bord de la chaussee, ou dos au mur ; 1,2 m libres toujours"""
    N=[];non=MUR|TOIT|VOIE|OBJ|PORTE|PT|EAU;P=[]
    for w in X.W:
        if w['genre']=='rail': continue
        p=np.array(w['P'])*[1,-1];t=np.gradient(p,axis=0) if len(p)>1 else p*0
        for i in range(6,len(p)-6,2):
            if s.dedans(*p[i],14) and math.dist(p[i],(s.cx,s.cy))<s.R-12: [P.append((p[i],t[i]/(np.hypot(*t[i])+1e-9),w['l']/2,k)) for k in(-1,1)]
    P=[P[i] for i in rng.permutation(len(P))];F_=list(RUE);T=[]
    for p,t,l,k in P:
        if len(N)>=voulu: break
        n=np.array([-t[1],t[0]])*k
        if N and min(math.dist(p+n*l,o) for o in N)<6.5: continue
        r=np.arange(0,12,.2);q=p+n*(l+r[:,None]);g=s.G[s.ij(q)];ch=s.vo[s.ij(q)];bl=(g&(MUR|OBJ))>0;cap=math.degrees(math.atan2(n[1],n[0]))-90;h=np.nonzero((g&VOIE)==0)[0]
        if not len(h) or r[h[0]]>1.2: continue
        r0=r[h[0]]+.15;mu=np.nonzero(g&MUR)[0];ob=np.nonzero(bl)[0]
        for i_,(n0,ou) in enumerate(F_[:16]):      # la file avance : ce qui ne tient pas ici ira ailleurs
            O=[('nu_table_ext|cl_table',0,0,0),('nu_chaise_plast|cl_chaise',.85,0,-90),('nu_chaise_plast|cl_chaise',-.85,0,90)] if n0=='+terrasse' else [(n0,0,0,0)]
            e0=list(et);n1,tr=modele(X,O[0][0],et);et[0]=e0[0]
            if n1 is None or n1 not in X.DI: continue
            a,b=X.DI[n1][:2];lo,pr=sorted((b[0]-a[0],b[1]-a[1]),reverse=True) if ou=='auto' or tr else (b[0]-a[0],b[1]-a[1])
            if ou=='mur':
                if not len(mu) or r[mu[0]]<pr+1.6+r0: continue
                d=r[mu[0]]-pr/2-.25;li_=d-pr/2-r0
            else:
                d=r0+.05+pr/2;li_=(r[ob[0]] if len(ob) else 12)-d-pr/2
                if ou=='auto' and (ch[:int((d+1)*5)]==2).any(): continue
                if ou=='bord' and not (ch[:12]==2).any() and not len(ob): continue      # un trottoir ou un mur en face, pas un champ
            if li_<1.2: continue
            L,why=scene(s,*(p+n*(l+d)),cap,O,et,non,.3)
            if not L: et[0]=e0[0];continue
            [s.met(*o) for o in L];N.append(p+n*(l+d));T.append(n1);F_.append(F_.pop(i_));break
    return len(N),sum(n in AUTOS for n in T)
def zones(X,s,nom,F,et,Z):
    non=MUR|TOIT|VOIE|OBJ|PORTE|PT|EAU|COUL;r=[];V=np.array([v[:2] for v in X.V if s.dedans(*v[:2],2)]);C=np.array([v[3] for v in X.V if s.dedans(*v[:2],2)]);l=np.array([v[2] for v in X.V if s.dedans(*v[:2],2)])
    for t in VEUT[nom].split():
        w,d,sol,objs=SC[t];vide=(s.G&(MUR|TOIT|VOIE|OBJ|PORTE|EAU|COUL))==0;D=edt(vide)/K;A=[]
        g=np.stack(np.meshgrid(np.arange(s.cx-s.R+10,s.cx+s.R-10,2.),np.arange(s.cy-s.R+10,s.cy+s.R-10,2.)),-1).reshape(-1,2);e=D[s.ij(g)];g=g[e>min(w,d)/2-1.5];q=[]
        if not len(g) or not len(V): continue
        dv=np.hypot(g[:,None,0]-V[None,:,0],g[:,None,1]-V[None,:,1])-l[None];i=dv.argmin(1);dv=dv[np.arange(len(g)),i];u_,v_=(m.ravel() for m in np.meshgrid(np.linspace(-w/2,w/2,int(w)+1),np.linspace(-d/2,d/2,int(d)+1)))
        for (x,y),a,f in zip(g,i,dv):
            if f<d/2+2 or f>d/2+14 or any(math.dist((x,y),z)<(w+zw)/2+7 for *z,zw in Z): continue
            c=rad(C[a]);n=np.array([-math.sin(c),math.cos(c)]);n=n if n@(np.array([x,y])-V[a])>0 else -n;cap=math.degrees(math.atan2(n[1],n[0]))-90;c,z=math.cos(rad(cap)),math.sin(rad(cap));p=np.c_[x+u_*c-v_*z,y+u_*z+v_*c];o=vide[s.ij(p)].mean()
            if o<.88: continue
            h=sols(X,p);k=np.linalg.lstsq(np.c_[p-[x,y],np.ones(len(p))],h,rcond=None)[0];pen=math.hypot(k[0],k[1])
            if pen>.09: continue
            A.append((f*.25+math.dist((x,y),(s.cx,s.cy))*.04+(1-o)*30+pen*40,x,y,cap,f))
        A.sort();best=None;why='pas de vide a sa taille' if not A else ''
        for sc,x,y,cap,f in A[:18 if t[:4]=='plac' else 9]:
            e=list(et);L,w_=scene(s,x,y,cap,objs,e,non)
            if not L: why=w_;continue
            if best is None or len(L)-sc*.12>best[0]: best=(len(L)-sc*.12,L,x,y,cap,f,e)
        if not best: X.refus.append((nom,t,why));continue
        _,L,x,y,cap,f,e=best;et[0]=e[0];[s.met(*o) for o in L];Z.append((x,y,w));r.append((t,round(x),round(y),len(L)));c,z=math.cos(rad(cap)),math.sin(rad(cap));at=lambda u,v:(x+u*c-v*z,y+u*z+v*c)
        if sol and (s.vo[s.ij(np.array([at(a,b) for a in np.linspace(-w/2,w/2,9) for b in np.linspace(-d/2,d/2,9)]))]>0).mean()<.3:
            la=3.6 if 'parking' in t or t in('garage','depot','food','marche','poubelles') else 1.8;U=sh.Polygon([at(*q) for q in((-w/2,-d/2),(w/2,-d/2),(w/2,d/2),(-w/2,d/2))]);ac=sh.Polygon([at(*q) for q in((-la/2,-f-.0),(la/2,-f-.0),(la/2,-d/2+.5),(-la/2,-d/2+.5))]);j=np.array([at(a,b) for a in np.linspace(-la/2,la/2,5) for b in np.linspace(-f+.6,-d/2,12)])
            if (s.G[s.ij(j)]&(MUR|OBJ|EAU)==0).all(): U=U.union(ac)
            F.append(nappe(X,U,sol));t=='parking' and F.append(cases(X,x,y,cap,w,d,[(-8.1+2.7*i,3.6) for i in range(7)]));t=='parking_long' and F.append(cases(X,x,y,cap,w,d,[(-8.75+2.5*i,1.6) for i in range(8)]))
    return r
def pose(X):
    import time;t0=time.time();tt=lambda q:0;objets(X)
    X._mis=[];X._bp=np.array([p[:2] for p in X.PL['bots']['points']]);et=[0];F=[];X.rap={};Z=[];X.DI.setdefault('caisse_armee',[[-.75,-.3,0],[.75,.3,.5],True])
    X.DI.update({k:v for k,v in js(ICI+'kit/dims_ru.json').items() if k not in X.DI})
    X.rap['shops']=shops(X,et);tt('shops');ce=cedez(X);tt('cedez')
    if os.environ.get('SHOPS'): return
    for n,x,y,a in ce: X.met(n,x,y,a,0,1,True);X._mis.append((n,coins(X,n,x,y,a),2.6))
    X.rap['cedez']=len(ce)
    for k,q in enumerate(X.PL['quartiers']):
        s=Lieu(X,k);nom=q['nom'];rng=np.random.default_rng(100+k);tt(nom[:4]+' lu');a=zones(X,s,nom,F,et,Z);tt(nom[:4]+' zones');X.rap[nom]=(a,rue(X,s,nom,8 if q.get('petit') else 22,et,rng))
    T=sh.STRtree([sh.Polygon(p).buffer(.1) for n,p,h in X._mis if h>.42]);li=X.PL['bots']['liens'];l=np.array(li);b=X._bp;c=np.unique(T.query(sh.linestrings(np.stack([b[l[:,0]],b[l[:,1]]],1)),'intersects')[0]);pt=np.unique(T.query(sh.points(b),'intersects')[0]);json.dump(dict(liens=[[int(v) for v in l[i]] for i in c],points=[int(i) for i in pt]),open(ICI+'liens_coupes.json','w'));X.rap['liens coupes']=(len(c),len(pt))
    if F and os.path.exists(X.P+'m2_voies.bin.gz'): ecrit(X.P,F)
    X.rap['nappes']=(len(F),sum(len(f['X']) for f in F))
