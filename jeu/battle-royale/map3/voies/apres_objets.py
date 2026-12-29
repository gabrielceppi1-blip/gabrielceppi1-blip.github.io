"""apres_objets.py <dossier pret> <dossier data> : apres la pose, remet en ordre les OBJETS autour des voies neuves (m2_carte.json, et les memes objets dans m2_jeu.json et data).
Pousse au bord, remet au sol, sinon retire (z=-500). Ne change jamais le nombre ni l'ordre d'une liste. Relançable. Lit essai_objets/lib.py et essai_objets/lieux.npz."""
import sys;sys.path.insert(0,'/tmp/claude-0/s/676820219990/scratchpad/equipes/voies/essai_objets')
from lib import *
t0=time.time();A,DA=[a.rstrip('/')+'/' for a in sys.argv[1:3]];assert 'final/etat' not in os.path.realpath(A) or os.environ.get('OUI'),'final/etat : mettre OUI=1';M=Map(A);formes(A);C,I,D=M.C,M.I,M.D;NATA=('arbre','sapin');sc=lambda q:q[4] if len(q)>4 else 1;rd=lambda v:round(float(v),3)
MV={};FAIT=collections.Counter();RESTE=[];PA0=json.loads(json.dumps(C['panneaux']));VIE0=json.dumps(C['vie']);DIT=[]
for n in I:
    if I[n] and n not in D: p=pts(n);D[n]=[[*map(float,p.min(0))],[*map(float,p.max(0))],True]
def change(n,i,x,y,z,a=None):
    q=I[n][i];v=(n,*q[:4]);w=list(q);w[0],w[1],w[2]=rd(x),rd(y),rd(z)
    if a is not None: w[3]=round(float(a),1)
    I[n][i]=w;MV[v]=w[:4]
    if not n.startswith(NATA+('rocher','buisson','souche','ca_buisson')) and z>-400 and math.hypot(x-q[0],y-q[1])>.05:      # sa lampe, sa fumee le suivent
        for c in('lampes','fumees'):
            for o in C['vie'][c]:
                if math.hypot(o[0]-q[0],o[1]-q[1])<.9: o[0],o[1],o[2]=round(o[0]+x-q[0],2),round(o[1]+y-q[1],2),round(o[2]+z-q[2],2);c=='lampes' and o.__setitem__(3,round(o[3]+z-q[2],2));FAIT['lampe ou fumee suivie']+=1
def retire(n,i,quoi): q=I[n][i];DIT.append((quoi,n,i,[round(v) for v in q[:2]]));change(n,i,q[0],q[1],-500.);FAIT[quoi]+=1
dans=lambda q:q[2]>-400 and math.hypot(q[0]-JX,q[1]-JY)<JR+20
try: EAU=np.load(S+'voies/base.npz')['eau'].astype('f4')
except Exception: EAU=np.full((N,N),-99,'f4')
sec=lambda x,y:(M.sol(x,y)>.5)&(M.at(EAU,x,y)<M.sol(x,y)+.02)
# ---------------------------------------------------------------- morsure sur une voie neuve (vraie forme si l'objet est grand)
def mord(n,q):
    d=D[n];e=sc(q);p=boite(d,q);z0=np.full(len(p),q[2]+d[0][2]*e);z1=np.full(len(p),q[2]+d[1][2]*e)
    def test(p,z0,z1):
        dd,k=M.K.query(p,distance_upper_bound=12);ok=np.isfinite(dd);k=np.where(ok,k,0);ra=M.RA[M.Q[k]];m=ok&(dd<M.L[k]+np.where(ra,.25,0))&(z1>M.Z[k]+np.where(ra,.35,.15))&(z0<M.Z[k]+np.where(ra,4.6,4.3));return m,M.L[k]-dd
    m,pr=test(p,z0,z1)
    if m.any() and (max(d[1][0]-d[0][0],d[1][1]-d[0][1])*e>2.4 or d[1][2]-d[0][2]>3): v=pose(pts(n),q);m,pr=test(v[:,:2],v[:,2],v[:,2]);m=m if m.sum()>1 else m&False
    return float(pr[m].max()) if m.any() else 0.
VOULU=('gu_frise','gu_sacs','gu_levante','gu_auto','barriere_levante','feu_passage','mo_egout','mo_grille','mo_stop')+NATA
def morsures():
    o=[]
    for n,L in I.items():
        if not L or n.startswith(VOULU): continue
        d=D[n];P=np.array([q[:3] for q in L]);r=np.hypot(max(abs(d[0][0]),abs(d[1][0])),max(abs(d[0][1]),abs(d[1][1])))*max(sc(q) for q in L)
        for i in np.flatnonzero(M.K.query(P[:,:2])[0]<r+6):
            if dans(L[i]):
                m=mord(n,L[i])
                if m: o.append((n,int(i),m))
    return o
# ---------------------------------------------------------------- place libre
bo=[(n,i) for n,L in I.items() for i,q in enumerate(L) if q[2]>-400 and not n.startswith(('buisson','ca_buisson','dt_herbe','dt_feuilles')+NATA) and '_sol' not in n and '_dalle' not in n];BK=cKDTree(np.array([I[n][i][:2] for n,i in bo]))
ar=[(n,i) for n in I if n.startswith(NATA) for i,q in enumerate(I[n]) if q[2]>-400];AK=cKDTree(np.array([I[n][i][:2] for n,i in ar]))
def pris(p,z,g,gros=26.,mg=.25):    # p : points du dessous, z : hauteur ; g : objets qui bougent ensemble
    c=p.mean(0);R=np.hypot(*(p-c).T).max()
    if any(ar[j] not in g and np.hypot(*(p-I[ar[j][0]][ar[j][1]][:2]).T).min()<.7 for j in AK.query_ball_point(c,R+1)): return True
    for j in BK.query_ball_point(c,gros):
        n,i=bo[j];w=I[n][i]
        if (n,i) in g or w[2]<-400: continue
        d=D[n];e=sc(w)
        if w[2]+d[1][2]*e<z+.15 or w[2]+d[0][2]*e>z+3: continue
        a=math.radians(w[3]);co,s=math.cos(a),math.sin(a);u=p-np.array(w[:2]);X_,Y_=(u[:,0]*co+u[:,1]*s)/e,(-u[:,0]*s+u[:,1]*co)/e
        if ((X_>d[0][0]-mg)&(X_<d[1][0]+mg)&(Y_>d[0][1]-mg)&(Y_<d[1][1]+mg)).any(): return True
    return False
def bords(p): dd,k=M.K.query(p);dv,kv=M.vK.query(p);return float((dd-M.L[k]-np.where(M.RA[M.Q[k]],.9,0)).min()),float((dv-M.vL[kv]).min())
def glisse(g,rmax=14.,marge=.5,quoi='pousse au bord'):   # g : [(modele,rang)…] deplaces d'un bloc
    p=np.concatenate([boite(D[n],I[n][i]) for n,i in g]);c=np.mean([I[n][i][:2] for n,i in g],0);s0=float(M.sol(*c));z=min(I[n][i][2] for n,i in g);G=set(g)
    for r in np.arange(.3,rmax+.1,.3):
        for a in np.arange(0,2*math.pi,math.pi/12):
            v=np.array([r*math.cos(a),r*math.sin(a)]);q=p+v
            if min(bords(q))<marge: continue
            s1=M.sol(q[:,0],q[:,1])
            if abs(float(M.sol(*(c+v)))-s0)>1.6 or np.ptp(s1)>max(.9,.45*np.ptp(q,axis=0).max()) or not sec(q[:,0],q[:,1]).all() or pris(q,z+float(M.sol(*(c+v)))-s0,G): continue
            for n,i in g:
                w=I[n][i];x,y=w[0]+v[0],w[1]+v[1];h=float(M.sol(x,y));o=min(max(w[2]-float(M.sol(w[0],w[1])),-.3),.0) if len(g)==1 or not n.startswith('ca_affiche') else w[2]-float(M.sol(w[0],w[1]));change(n,i,x,y,h+o)
            FAIT[quoi+' '+g[0][0]]+=1;return round(float(r),1)
    return None
def zaffiche(n,i,j):      # l'affiche garde sa hauteur sur son panneau
    pass
# ---------------------------------------------------------------- 1. panneaux de ville
def avant(d): g=math.radians(d);return np.array([math.sin(g),-math.cos(g)])
def pan_pts(x,y,d): g=math.radians(d);return np.array([x,y])+np.array([math.cos(g),math.sin(g)])*np.linspace(-1.17,1.17,9)[:,None]
def pan_mal(x,y,z,d,marge=.3,moi=None):
    p=pan_pts(x,y,d);dd,k=M.K.query(p);dv,kv=M.vK.query(p);k0=k[4]
    if (dd-M.L[k]).min()<marge or (dv-M.vL[kv]).min()<marge: return 'sur la voie'
    if M.F[k0] or z-M.Z[k0]<-1.6: return 'sous un pont'
    if not sec(p[:,0],p[:,1]).all(): return 'dans l eau'
    if any(np.hypot(*(p-np.array(q[:2])).T).min()<1.2 for q in I['mo_stop'] if q[2]>-400): return 'contre un stop'
    return ''
for i,P in enumerate(C['panneaux']):
    n,x,y,z,d=P;m=pan_mal(x,y,z,d)
    if not m: continue
    f=avant(d);best=None
    for wi,w in enumerate(M.NW):
        if w['rail'] or w['genre']=='chemin': continue
        p=np.array(w['P'],float)*[1,-1];dd=np.hypot(*(p-[x,y]).T);k=int(dd.argmin())
        if dd[k]<w['l']/2+6:
            a,b=max(k-3,0),min(k+3,len(p)-1);t=p[b]-p[a];t/=np.hypot(*t)
            if abs(t@f)>.8 and (best is None or dd[k]<best[0]): best=(dd[k],w,p,k,1 if t@f>0 else -1)
    ok=False
    if best:
        _,w,p,k,s=best
        for j in sorted(range(-40,46),key=lambda j:abs(j)+(6 if j<0 else 0)):
            c=k+s*j
            if not 3<=c<len(p)-3: continue
            t=(p[c+2]-p[c-2])*s;t/=np.hypot(*t);m_=np.array([-t[1],t[0]]);a=p[c]+m_*(w['l']/2+1.6);d2=(math.degrees(math.atan2(t[1],t[0]))+90)%360;h=float(M.sol(*a))
            if pan_mal(*a,h,d2) or abs(h-w['h'][c])>1.3 or pris(pan_pts(*a,d2),h,set()): continue
            C['panneaux'][i]=[n,rd(a[0]),rd(a[1]),rd(h),round(d2,1)];FAIT['panneau de ville replace']+=1;DIT.append(('panneau '+m,n,i,[round(x),round(y)],[round(float(v)) for v in a]));ok=True;break
    if not ok: RESTE.append(('panneau',n,[round(x),round(y)],m))
# ---------------------------------------------------------------- 2. stops et panneaux orphelins
SOLS=[cKDTree(pose(pts(n),q)[:,:2]) for n in I if n.startswith('entrepot') and '_sol' in n for q in I[n]]
VUS=(('mo_stop',765,348),('mo_stop',50,-479),('mo_stop',474,-374),('mo_dir_42',61,-471))     # vus seuls dans l'herbe ; sans cette liste la regle ote aussi des arrets de bus et un feu de ville
for n in I:         # panneau routier dont la vieille route n'existe plus : ni voie, ni batiment, ni dalle autour
    if not n.startswith(('mo_stop','mo_dir','mo_s_','mo_feu','mo_potence')): continue
    for i,q in enumerate(I[n]):
        if dans(q) and any(n==a and math.hypot(q[0]-b,q[1]-c)<3 for a,b,c in VUS) and min(bords(boite(D[n],q)))>6.5 and not any(bo[j][0].startswith('entrepot') for j in BK.query_ball_point(q[:2],16)) and not any(K_.query(q[:2])[0]<2.5 for K_ in SOLS): retire(n,i,'panneau routier orphelin retire')
L=I['mo_stop']
for i,q in enumerate(L):
    if not dans(q): continue
    e,ev=bords(boite(D['mo_stop'],q));f=avant(q[3])
    if min(e,ev)>6.5: continue
    if e>=.2 and ev>=.2: continue
    best=None
    for w in M.NW:
        if w['rail']: continue
        p=np.array(w['P'],float)*[1,-1]
        for s in(1,-1):
            r=p[::s];k=int(np.hypot(*(r[:30]-q[:2]).T).argmin());t=r[min(k+4,len(r)-1)]-r[k];t/=np.hypot(*t)+1e-9;dk=float(np.hypot(*(r[k]-q[:2])))
            if dk<w['l']/2+3 and t@f>.75 and (best is None or dk<best[0]): best=(dk,w,r,k,s)
    ok=False
    if best:
        _,w,r,k,s=best
        for j in range(k,min(k+26,len(r)-3)):
            t=r[j+2]-r[max(j-2,0)];t/=np.hypot(*t);m_=np.array([-t[1],t[0]]);a=r[j]+m_*(w['l']/2+1.1);d2=(math.degrees(math.atan2(t[1],t[0]))+90)%360;h=float(M.sol(*a));Q=[a[0],a[1],h,d2,sc(q)];b=boite(D['mo_stop'],Q)
            if min(bords(b))<.45 or pris(b,h,{('mo_stop',i)}) or abs(h-w['h'][j if s==1 else len(r)-1-j])>1.2: continue
            change('mo_stop',i,*a,h,d2);FAIT['stop recule au bord']+=1;ok=True;break
    if not ok: RESTE.append(('stop',i,[round(v) for v in q[:2]]))
# ---------------------------------------------------------------- 3. ce qui mord : un groupe reste groupe
def groupe(n,i):
    q=I[n][i]
    if n.startswith(('gu_','bf_projecteur')): return [(m,j) for m in I if m.startswith(('gu_','bf_projecteur')) and not m.startswith(VOULU+('gu_panneau',)) for j,w in enumerate(I[m]) if w[2]>-400 and math.hypot(w[0]-q[0],w[1]-q[1])<6]
    if n.startswith('ca_') and not n.startswith('ca_buisson'): return [(m,j) for m in I if m.startswith('ca_') for j,w in enumerate(I[m]) if w[2]>-400 and math.hypot(w[0]-q[0],w[1]-q[1])<(3 if m.startswith('ca_affiche') else 1.2)]
    return [(n,i)]
MB=morsures();MB.sort(key=lambda o:o[0].startswith(('buisson','ca_buisson','souche')));avant_n=collections.Counter(o[0] for o in MB)
for n,i,m in MB:
    if I[n][i][2]<-400 or not mord(n,I[n][i]): continue
    q=I[n][i]
    if n.startswith('entrepot'): RESTE.append((n,i,[round(v) for v in q[:2]],'mord de %.1f m'%m));continue
    if 'mur' in n and D[n][1][0]-D[n][0][0]>4:
        g=math.radians(q[3]);u=np.array([math.cos(g),math.sin(g)])
        for r in np.arange(.2,3,.2):
            c=[[q[0]+u[0]*r*s-u[1]*.02,q[1]+u[1]*r*s+u[0]*.02,q[2],q[3],sc(q)] for s in(1,-1)];c=[w for w in c if not mord(n,w) and bords(boite(D[n],w))[0]>.25]
            if c: change(n,i,*c[0][:3]);FAIT['mur glisse le long de sa ligne']+=1;break
        else: retire(n,i,'mur retire')
        continue
    g=groupe(n,i);r=glisse(g,16. if len(g)>1 else 7.)
    if r is None and len(g)>1: r=glisse(g,24.,.3)
    if r is None:
        if n.startswith(('buisson','ca_buisson','souche','rocher')): retire(n,i,'vegetal retire de la voie')
        else: RESTE.append((n,i,[round(v) for v in q[:2]],'pas de place'))
# ---------------------------------------------------------------- 4. arbres : branches dans la voie, pylones, cables, panneau cache
J=json.load(open(A+'m2_voies.json'));B=gzip.open(A+'m2_voies.bin.gz').read();O=[];CA=[]
for f in J:
    t=f['n'].split()[0]
    if t not in('pylone','cable','acier','passerelle','platelage','maconnerie'): continue
    w=4 if f['nv']>65535 else 2;v=np.frombuffer(B,'<u2',f['nv']*3,f['p']).reshape(-1,3)/65535*np.array(f['sz'])+np.array(f['mn']);T=v[np.frombuffer(B,'<u%d'%w,f['ni'],f['x']).reshape(-1,3)]
    for s in(0,.25,.5,.75): c=T[:,0]*(1-s)+T[:,1]*s;(CA if t=='cable' else O).append(np.stack([c[:,0],-c[:,2],c[:,1]],1).astype('f4'))
del B;pt=np.flatnonzero(M.F==1)
for u in np.linspace(-1,1,7):
    m=np.stack([-M.T[pt,1],M.T[pt,0]],1)*(M.L[pt]+.5)[:,None]*u
    for h in(1.,.2,-.6): O.append(np.c_[M.X[pt]+m,M.Z[pt]+h])
O=np.concatenate(O);O=O[np.unique(np.round(O/.4).astype(np.int32),axis=0,return_index=True)[1]];CA=np.concatenate(CA);OK_,CK=cKDTree(O[:,:2]),cKDTree(CA[:,:2]);PRO={};BAS={}
for n in I:
    if n.startswith(NATA) and I[n]: p=pts(n);r=np.hypot(p[:,0],p[:,1]);PRO[n]=np.array([np.percentile(r[(p[:,2]>=z)&(p[:,2]<z+1)],85) if ((p[:,2]>=z)&(p[:,2]<z+1)).any() else 0 for z in range(int(p[:,2].max())+1)]);BAS[n]=p[p[:,2]<7]
PP=np.array([p[1:5] for p in C['panneaux']]);PK=cKDTree(PP[:,:2])
def arbre_mal(n,q,dur=0.):
    e=q[4];d,k=M.K.query(q[:2])
    if d<M.L[k]+.6+dur*.6: return 'tronc au bord'
    if d<M.L[k]+7.5:
        v=pose(BAS[n],q);a,j=M.K.query(v[:,:2]);h=v[:,2]-M.Z[j];ra=M.RA[M.Q[j]]
        if ((a<M.L[j]-np.where(ra,-.2,.4)+dur*.2)&(h>.3)&(h<np.where(ra,3.9,3.))).sum()>3: return 'branches dans la voie'
    R=PRO[n].max()*e;j=np.array(OK_.query_ball_point(q[:2],R),int)
    if len(j):
        h=O[j,2]-q[2];r=np.hypot(*(O[j,:2]-q[:2]).T);z=np.clip(h/e,0,len(PRO[n])-1).astype(int)
        if ((h>0)&(h<D[n][1][2]*e)&(r<PRO[n][z]*e*(.8+dur*.15))).sum()>2: return 'dans un pylone ou un pont'
    j=CK.query_ball_point(q[:2],(1.6+dur*.5)*e)
    if j and (CA[j,2]<q[2]+D[n][1][2]*e*(.92+dur*.06)).any(): return 'dans un cable'
    for j in PK.query_ball_point(q[:2],9):
        x,y,z,g=PP[j];g=math.radians(g);v=pose(BAS[n],q)-[x,y,z];u=v[:,0]*math.cos(g)+v[:,1]*math.sin(g);f=v[:,0]*math.sin(g)-v[:,1]*math.cos(g)
        if ((abs(u)<1.2)&(f>-.15)&(f<2.5+dur)&(v[:,2]>1.2)&(v[:,2]<2.1)).sum()>4: return 'cache un panneau'
    return ''
for n,i in ar:
    q=I[n][i]
    if not dans(q): continue
    m=arbre_mal(n,q)
    if not m: continue
    ok=False;s0=float(M.sol(*q[:2]))
    for r in np.arange(.5,11,.5):
        for a in np.arange(0,2*math.pi,math.pi/8):
            x,y=q[0]+r*math.cos(a),q[1]+r*math.sin(a);h=float(M.sol(x,y))
            if abs(h-s0)>2 or not sec(x,y) or M.at(M.LIEU,x,y)!=M.at(M.LIEU,*q[:2]): continue
            if any(ar[j]!=(n,i) and I[ar[j][0]][ar[j][1]][2]>-400 and math.hypot(I[ar[j][0]][ar[j][1]][0]-x,I[ar[j][0]][ar[j][1]][1]-y)<2.1 for j in AK.query_ball_point((x,y),14)): continue
            w=[x,y,q[2]+h-s0,*q[3:]]
            if arbre_mal(n,w,1.) or M.vK.query((x,y))[0]<3.6 or pris(np.array([[x,y]]),w[2],{(n,i)},mg=.9): continue
            change(n,i,*w[:3]);FAIT['arbre decale : '+m]+=1;ok=True;break
        if ok: break
    if not ok: retire(n,i,'arbre retire : '+m)
# ---------------------------------------------------------------- 5. au sol (hors des villes) : buissons au coin en l'air, rochers trop enterres, passages a niveau, chevaux de frise
for n,L in I.items():
    d=D.get(n)
    if not L or d is None: continue
    if n.startswith(('buisson','souche','ca_buisson','rocher','ca_cloture')):
        for i,q in enumerate(L):
            if not dans(q) or M.at(M.LIEU,q[0],q[1]): continue
            e=q[4] if len(q)>4 else 1;p=boite([[v*.8 for v in d[0]],[v*.8 for v in d[1]]],q,1.);s_=M.sol(p[:,0],p[:,1]);h0=float(M.sol(q[0],q[1]));H_=d[1][2]*e;z=q[2]
            if n.startswith('rocher'):
                if .02<(z+H_-h0)/H_<.5:
                    z1=min(h0-.45*H_,float(s_.min())-d[0][2]*e+.05)
                    if z1>z+.04 and not mord(n,[*q[:2],z1,*q[3:]]): change(n,i,q[0],q[1],z1);FAIT['rocher trop enterre remonte']+=1
            else:
                mx=float((z+d[0][2]*e-s_).max())
                if mx>.35:
                    z1=max(z-(mx-.25),h0-.4*H_)
                    if z1<z-.04: change(n,i,q[0],q[1],z1);FAIT['buisson ou souche descendu au sol']+=1
for n in('barriere_levante','feu_passage'):
    for i,q in enumerate(I.get(n,[])):
        if dans(q):
            h=float(M.sol(*q[:2]))
            if abs(q[2]-h)>.3: change(n,i,q[0],q[1],h);FAIT['passage a niveau remis au sol']+=1
for i,q in enumerate(I.get('gu_frise',[])):
    d,k=M.K.query(q[:2])
    if d<M.L[k] and not M.F[k] and q[2]<M.Z[k]-.12: change('gu_frise',i,q[0],q[1],float(M.Z[k]));FAIT['cheval de frise remis sur la route']+=1
for i,q in enumerate(I.get('ca_panneau',[])):      # panneau de campagne sur une pente : lui et son affiche descendent
    if dans(q):
        p=boite([[v*.8 for v in D['ca_panneau'][0]],[v*.8 for v in D['ca_panneau'][1]]],q,1.);mx=float((q[2]+D['ca_panneau'][0][2]-M.sol(p[:,0],p[:,1])).max())
        if mx>.4:
            b=max(-min(mx-.25,1.),float(M.sol(*q[:2]))-1.-q[2])
            if b<-.04:
                for m in[m for m in I if m.startswith('ca_affiche')]:
                    for j,w in enumerate(I[m]):
                        if w[2]>-400 and math.hypot(w[0]-q[0],w[1]-q[1])<3: change(m,j,w[0],w[1],w[2]+b)
                change('ca_panneau',i,q[0],q[1],q[2]+b);FAIT['panneau de campagne descendu au sol']+=1
# ---------------------------------------------------------------- 6. ce qui reste, et ecriture partout pareil
RM=morsures();print('mordaient',dict(avant_n),'-> mordent encore',[(n,i,round(m,1),[round(v) for v in I[n][i][:2]]) for n,i,m in RM]);par=lambda Q:0
def suite(n,q):
    v=tuple(q[:4]);vu=0
    while (n,*v) in MV and vu<6: v=tuple(MV[(n,*v)]);vu+=1
    return [*v,*q[4:]] if vu else q
for n,Lq in C['details31'].items(): C['details31'][n]=[suite(n,q) for q in Lq]
ec=lambda f,o:json.dump(o,open(f,'w',encoding='utf8'),ensure_ascii=False,separators=(',',':'))
ec(A+'m2_carte.json',C);G=json.load(open(A+'m2_jeu.json'))
if G.get('panneaux')==PA0 and C['panneaux']!=PA0: G['panneaux']=C['panneaux'];ec(A+'m2_jeu.json',G)
f=DA+'m2_placements.json'
if os.path.exists(f):
    P=json.load(open(f));c=0
    for n,Lq in P['inst'].items():
        o=[suite(n,q) for q in Lq];c+=sum(a is not b for a,b in zip(o,Lq));P['inst'][n]=o
    if P.get('panneaux')==PA0: P['panneaux']=C['panneaux']
    ec(f,P);FAIT['objets recopies dans data']=c
f=DA+'m2_carte.json'
if os.path.exists(f):
    P=json.load(open(f))
    if P.get('panneaux')==PA0: P['panneaux']=C['panneaux']
    if json.dumps(P.get('vie'))==VIE0: P['vie']=C['vie']
    if 'details31' in P: P['details31']={n:[suite(n,q) for q in Lq] for n,Lq in P['details31'].items()}
    if 'inst' in P: P['inst']={n:[suite(n,q) for q in Lq] for n,Lq in P['inst'].items()}
    ec(f,P)
import resource
print('\n'.join('%5d %s'%(b,a) for a,b in sorted(FAIT.items(),key=lambda a:-a[1])));print('FAIT',DIT);print('RESTE',RESTE);print(len(MV),'objets touches',round(time.time()-t0,1),'s',resource.getrusage(resource.RUSAGE_SELF).ru_maxrss//1024,'Mo')
