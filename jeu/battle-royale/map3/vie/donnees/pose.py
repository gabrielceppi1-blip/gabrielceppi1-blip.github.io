"""pose.py <dossier pret> [dossier data] : prepare CE QUI BOUGE sur les donnees du moment. Se relance sans rien doubler ; un lieu absent est passe.
 1. dans la roue, le manege, le moulin et le concasseur, les triangles qui tournent quittent near/moyen/far et vont dans parts.vie0/vie1/vie2 (le programme vivant30.js les dessine ; les collisions ne changent pas) ;
 2. m2_carte.json recoit la cle « vie » : fumees, vapeurs, oiseaux, drapeaux, linge, lampes, feux, sons, en coordonnees du monde."""
import sys,os,json,math,re,numpy as np
from scipy.sparse import coo_matrix
from scipy.sparse.csgraph import connected_components
PR=sys.argv[1].rstrip('/')+'/';C=json.load(open(PR+'m2_carte.json'));PQ=json.load(open(PR+'m2_paquets.json'))
MEM={}
def ouvre(n):
    f=PQ[n][0] if n in PQ else n
    for k in(f,n):
        if os.path.exists(PR+k+'.json'):
            if k not in MEM: MEM[k]=(json.load(open(PR+k+'.json')),open(PR+k+'.bin','rb').read())
            j,b=MEM[k]
            if n in j.get('assets',{}): return k,j,b
    return None,None,None
def sommets(p,b): q=np.frombuffer(b,'<u2',p['n']*4,p['p']).reshape(-1,4)[:,:3];return q/65535*np.array(p['sz'])+np.array(p['mn'])
def faces(p,b): return np.frombuffer(b,'<u4' if p['w'] else '<u2',p['i'],p['x']).reshape(-1,3).astype(int)
def morceaux(P,F):
    """number of the piece of each face, pieces welded by place"""
    _,u=np.unique(np.round(P/.004).astype(int),axis=0,return_inverse=True);u=u.ravel();G=u[F];n=u.max()+1;k,l=connected_components(coo_matrix((np.ones(len(G)*2),(np.r_[G[:,0],G[:,1]],np.r_[G[:,1],G[:,2]])),shape=(n,n)),directed=False);return l[G[:,0]]
# ---------------------------------------------------------------- 1. ce qui tourne
def roue(V):
    d=V[:,1]+3.3;return np.abs(d).max()<=1.26 and not(V[:,1].max()<-4.35 and V[:,2].max()<1.7) and not(np.hypot(V[:,0],V[:,2]-16.4).max()<.5)
def nacelle(V):
    c=(V.min(0)+V.max(0))/2;e=np.ptp(V,axis=0)
    if e.max()>3. or np.abs(V[:,1]+3.3).max()>1.255: return None
    if np.abs(V[:,1]+3.3).min()>.96 and e[0]>.1 or np.abs(V[:,1]+3.3).min()>1.03: return None
    for i in range(16):
        a=2*math.pi*(i+.5)/16;x,z=13.6*math.cos(a),16.4+13.6*math.sin(a)
        if abs(c[0]-x)<1.32 and z-2.95<c[2]<z+.12 and abs(V[:,0]-x).max()<1.35 and V[:,2].min()>z-2.95: return[round(x,4),round(z-16.4,4),i]
def manege(V): return V[:,2].min()>.49
def cheval(V):
    c=(V.min(0)+V.max(0))/2;e=np.ptp(V,axis=0)
    if max(e[0],e[1])>2.6: return None
    for k,(r,m) in enumerate(((5.6,10),(3.5,6))):
        for i in range(m):
            if k==0 and i in(2,7): continue
            a=2*math.pi*(i+.5*k)/m
            if math.hypot(c[0]-r*math.cos(a),c[1]-r*math.sin(a))<.85 and V[:,2].max()<3.9:
                h=lambda j:.22*((j*2+k)%3);return[round(((i*2+k)%5)*1.2566,3),round(h((i+m//2)%m)-h(i),3),i]
ZT=9.6;_a=np.array([0,1.7,ZT+.75]);_d=np.array([0,-7.7,.45]);_d/=np.linalg.norm(_d);H=_a+_d*7.35
_ex=np.array([1.,0,0]);_ey=np.cross(_ex,_d);_ey*=1 if _ey[2]>0 else -1;BRAS=[]
for _g in(45,135,225,315):
    c_,s_=math.cos(math.radians(_g)),math.sin(math.radians(_g));_u=_ex*c_+_ey*s_;_v=_ex*-s_+_ey*c_;_v2=_v*math.cos(math.radians(13))-_d*math.sin(math.radians(13));_n=np.cross(_u,_v2);BRAS.append((_u,_v2,_n/np.linalg.norm(_n)))
def ailes(V):
    """the hub, or a piece lying whole along one of the four arms (the rail of the gallery just behind stays)"""
    t=(V-H)@_d;r=np.linalg.norm(V-H-np.outer(t,_d),axis=1)
    if r.max()<.6: return .25<r.max() and -.5<t.min() and t.max()<.5
    return any(((V-H)@u).min()>-.3 and ((V-H)@u).max()<8.7 and ((V-H)@v).min()>-.62 and ((V-H)@v).max()<2. and np.abs((V-H)@n).max()<.34 for u,v,n in BRAS)
def volant(V): return np.abs(V[:,0]-4.62).max()<=.24 and np.hypot(V[:,1]+1.9,V[:,2]-4.95).max()<1.72 and np.hypot(V[:,1]+1.9,V[:,2]-4.95).max()>.3
TOURNE={'entrepot_gf_roue':(roue,nacelle,dict(c=[0,-3.3,16.4],a=[0,1,0],sorte='roue')),'entrepot_gf_manege':(manege,cheval,dict(c=[0,0,0],a=[0,0,1],sorte='manege')),
 'entrepot_pt_tour':(ailes,None,dict(c=[round(float(v),4) for v in H],a=[round(float(v),5) for v in _d],sorte='moulin')),'entrepot_pf_tour':(volant,None,dict(c=[4.62,-1.9,4.95],a=[1,0,0],sorte='volant'))}
CH=(('p',8),('r',4),('u',8),('c',4),('l',8),('k',4))
def coupe(n):
    k,j,b=ouvre(n)
    if not k: print('absent',n);return
    a=j['assets'][n]
    if a.get('vie'): print('deja coupe',n);return
    tour,porte,axe=TOURNE[n];O=bytearray(b);cpt=[]
    def met(q):
        while len(O)%4: O.append(0)
        r=len(O);O.extend(q);return r
    def tire(p,g):
        """a part with the faces g only"""
        F=faces(p,b);u,X=np.unique(F[g],return_inverse=True);X=X.reshape(-1);q=dict(p);q['n']=len(u);q['i']=len(X)
        for c,s in CH:
            if isinstance(p.get(c),int): q[c]=met(np.frombuffer(b,'u1',p['n']*s,p[c]).reshape(-1,s)[u].tobytes())
        q['w']=int(len(u)>65535);q['x']=met(X.astype('<u4' if q['w'] else '<u2').tobytes());return q,u
    for i,l in enumerate(('near','moyen','far')):
        L=a['parts'].get(l)
        if not L: continue
        reste,vie=[],[];nb=0
        for p in L:
            P,F=sommets(p,b),faces(p,b);m=morceaux(P,F);A,B={},{}
            for q in range(m.max()+1):
                g=np.flatnonzero(m==q);V=P[np.unique(F[g])]
                if not tour(V): continue
                h=porte(V) if porte else None
                if h: B.setdefault(tuple(h),[]).append(g)
                else: A.setdefault(0,[]).append(g)
            if not A and not B: reste.append(p);continue
            pris=np.concatenate([g for D in(A,B) for v in D.values() for g in v]);nb+=len(pris);R_=np.setdiff1d(np.arange(len(F)),pris)
            if len(R_): reste.append(tire(p,R_)[0])
            if A: vie.append(tire(p,np.concatenate(A[0]))[0])
            if B:
                G=[(h,np.concatenate(v)) for h,v in B.items()];q,u=tire(p,np.concatenate([g for _,g in G]));de=np.zeros((p['n'],2),'<f4')
                for h,g in G: de[np.unique(F[g])]=h[:2]
                q['b']=[[float(x),float(y),int(c)] for x,y,c in _suites(de[u])];vie.append(q)
        a['parts'][l]=reste
        if vie: a['parts']['vie%d'%i]=vie
        cpt.append(nb)
    a['vie']=axe;open(PR+k+'.bin','wb').write(O);json.dump(j,open(PR+k+'.json','w'),separators=(',',':'));MEM[k]=(j,bytes(O));print('coupe',n,'triangles mobiles (pres, milieu, loin)',cpt)
def _suites(D):
    """runs of the same pair: [x, y, how many points]"""
    o=[]
    for x,y in D:
        if o and o[-1][0]==x and o[-1][1]==y: o[-1][2]+=1
        else: o.append([x,y,1])
    return o
for n in TOURNE: coupe(n)
# ---------------------------------------------------------------- 2. les places
BAT={};[BAT.setdefault(b['n'],[]).append(b) for b in C['bat']];INST=C['inst']
def monde(b,x,y,z=0): t=math.radians(b['tour']);return[round(b['x']+x*math.cos(t)-y*math.sin(t),2),round(b['y']+x*math.sin(t)+y*math.cos(t),2),round(b['z']+z,2)]
def tris(n,sauf=r'signes|grille|filet|verre|wire|flaque'):
    k,j,b=ouvre(n)
    if not k: return None,None
    T,M=[],[]
    for p in j['assets'][n]['parts']['near']:
        if re.search(sauf,p['m']): continue
        t=sommets(p,b)[faces(p,b)];T.append(t);M+=[p['m']]*len(t)
    return(np.concatenate(T),np.array(M)) if T else(None,None)
def dessus(n,c=.15):
    """height of the top seen from the sky, a number per square of c metres, and the face seen"""
    T,M=tris(n)
    if T is None: return None
    lo=T.reshape(-1,3).min(0)-1;hi=T.reshape(-1,3).max(0)+1;w,h=(int(v) for v in np.ceil((hi-lo)[:2]/c));Z=np.full((h,w),-99.);Q=np.full((h,w),-1)
    N=np.cross(T[:,1]-T[:,0],T[:,2]-T[:,0]);ok=np.abs(N[:,2])>1e-5
    for i in np.flatnonzero(ok):
        t=T[i];x0,y0=np.floor((t[:,:2].min(0)-lo[:2])/c).astype(int);x1,y1=np.floor((t[:,:2].max(0)-lo[:2])/c).astype(int)+1;X,Y=np.meshgrid(lo[0]+(np.arange(x0,x1)+.5)*c,lo[1]+(np.arange(y0,y1)+.5)*c)
        d=N[i,2];u=((t[1,1]-t[2,1])*(X-t[2,0])+(t[2,0]-t[1,0])*(Y-t[2,1]))/d;v=((t[2,1]-t[0,1])*(X-t[2,0])+(t[0,0]-t[2,0])*(Y-t[2,1]))/d;g=(u>=-.02)&(v>=-.02)&(u+v<=1.02)
        if not g.any(): continue
        z=u*t[0,2]+v*t[1,2]+(1-u-v)*t[2,2];S=Z[y0:y1,x0:x1];q=g&(z>S);S[q]=z[q];Q[y0:y1,x0:x1][q]=i
    return Z,Q,lo,c,M
MACON=re.compile(r'bri|pie|moel|taille|crepi|enduit|rouge|roche|beton|_bb|_bc')
def souches(n,combien=2):
    """tops of the chimneys: small, steep all round, higher than the roof near them"""
    from scipy import ndimage as nd
    r=dessus(n)
    if r is None: return[]
    Z,Q,lo,c,M=r;k=int(round(.9/c));base=nd.minimum_filter(nd.median_filter(Z,size=2*k+1),3);haut=nd.maximum_filter(Z,2*k+1);S=(Z>haut-.35)&(Z-base>.75)&(Z>2.6);l,m=nd.label(S);O=[]
    for i,s in enumerate(nd.find_objects(l),1):
        g=l[s]==i;a=g.sum()*c*c;e=[(q.stop-q.start)*c for q in s]
        if not(.10<=a<=2.6) or max(e)>3.2*min(e)+.3: continue
        y,x=np.nonzero(g);z=float(np.percentile(Z[s][g],90));f=Q[s][g];m_=M[f[f>=0]];v,q=np.unique(m_,return_counts=True);mat=str(v[q.argmax()]);ok=bool(MACON.search(mat))
        if not ok:          # a clay pot on a stack of bricks
            q0,q1=max(0,s[0].start-4),max(0,s[1].start-4);w=np.s_[q0:s[0].stop+4,q1:s[1].stop+4];f2=Q[w][(Z[w]>base[w]+.55)&(Z[w]<z-.12)];ok=len(f2)>5 and any(MACON.search(M[i]) for i in f2[f2>=0]);a=max(a,.2) if ok else a
        O.append((ok,z,round(float(lo[0]+(s[1].start+x.mean()+.5)*c),2),round(float(lo[1]+(s[0].start+y.mean()+.5)*c),2),mat,round(a,2)))
    O=[o for o in O if o[0] and o[5]>=.2 and o[1]>=5 and 'ardoise' not in o[4] and not n.endswith(('mr_secours','mr_phare'))];O.sort(key=lambda o:-o[1]);return O[:combien]
FEU='bd_maison bd_sechoir bo_ferme cl_bois1 cl_bois2 cl_brique1 cl_brique2 cl_pierre1 cl_pierre2 pt_meunier pt_bergerie pt_buvette pv_baraque pv_cabane pf_bureau ml_manoir ml_gardien ml_jardinier er_cantine er_gardien er_internat fs_caserne gm_maison gm_cheminots cm_pension cm_boulangerie cm_bains cm_cafe sf_ancienne sf_centrale sf_lingerie ht_chaudiere ht_cantine br_chaufferie pp_motel mr_secours mr_phare pr_capi pr_criee ba_boucherie ba_cafe vt_r1 vt_r2 vt_r3 vt_r4 vt_r5 vt_r7 vt_r8 vt_m1 vt_m2 vt_m3 vt_m4 vt_m5 vt_m7 vt_m9 vt_hotel vt_residence cm_jaune cm_luthier cm_librairie cm_horloger cf_gymnase gf_cantine bf_mairie'.split()
fumees=[]
for n in('cheminee_tf','cheminee_br_a','cheminee_br_b','cheminee_br_c'):
    T,_=tris(n) if n in BAT else(None,None)
    if T is None: continue
    V=T.reshape(-1,3);z=V[:,2].max();h=V[V[:,2]>z-1.5];x,y=(h.min(0)+h.max(0))[:2]/2
    for b in BAT[n]: fumees.append(monde(b,float(x),float(y),float(z)+.2)+[2])
for n in FEU:
    n='entrepot_'+n
    if n not in BAT: continue
    s=souches(n,1 if '_vt_' in n else 2);print('  cheminees',n[9:],[(o[1],o[4][-14:],o[5]) for o in s] if s else 'aucune')
    for b in BAT[n]:
        for o in s: fumees.append(monde(b,o[2],o[3],o[1]+.05)+[1])
egouts=[q[:3] for q in INST.get('mo_egout',[])[::4]][:5] or [q[:3] for q in INST.get('vt_plaque',[])[::9]][:4];vapeurs=[[*(round(v,2) for v in q),0] for q in egouts]
# --- places libres : a l'ecart des murs et des objets
SOLS=re.compile(r'_sol|dalle|marches|_est$|_ouest$|pelouse|carriere|tunnel|_rails|parking|couloir|entree|jetee|_quai|_cale|chantier|_pont$');EMP=[]
for b in C['bat']:
    k,j,_=ouvre(b['n'])
    if not k or SOLS.search(b['n']): continue
    L=j['assets'][b['n']]['parts']['near'] or [q for l in j['assets'][b['n']]['parts'].values() for q in l];lo=np.min([p['mn'] for p in L],0);hi=np.max([np.add(p['mn'],p['sz']) for p in L],0);t=math.radians(b['tour']);EMP.append((b['x'],b['y'],math.cos(t),math.sin(t),lo,hi,b))
OB=np.array([q[:2] for n,L in INST.items() for q in L if not n.startswith(('buisson','rocher'))])
def mur(x,y):
    """metres to the nearest building, negative inside"""
    m=1e9
    for X,Y,c,s,lo,hi,_ in EMP:
        if abs(X-x)+abs(Y-y)>160: continue
        u,v=(x-X)*c+(y-Y)*s,-(x-X)*s+(y-Y)*c;m=min(m,max(lo[0]-u,u-hi[0],lo[1]-v,v-hi[1]))
    return m
rnd=np.random.RandomState(30)
def troupe(x,y,sorte,nb,r=6.5,ecart=1.2):
    """nb birds round x, y, on free ground; the middle slides to the freest spot within 14 m"""
    K=[(min(mur(x+a,y+b),9)-.06*math.hypot(a,b),x+a,y+b) for a in range(-14,15,3) for b in range(-14,15,3)];m,x,y=max(K)
    if m<2.: return
    P=[]
    for _ in range(400):
        a,q=rnd.rand()*6.2832,r*math.sqrt(rnd.rand());u,v=x+q*math.cos(a),y+q*math.sin(a)
        if len(P)<nb and mur(u,v)>.9 and np.hypot(*(OB-(u,v)).T).min()>ecart and all(math.hypot(u-p[0],v-p[1])>.45 for p in P): P.append([round(u,2),round(v,2)])
    if len(P)>=5: oiseaux.append(dict(s=sorte,x=round(x,1),y=round(y,1),p=P))
oiseaux=[];[troupe(q[0],q[1],'pigeon',14) for n in('vt_fontaine','ba_fontaine','ml_fontaine') for q in INST.get(n,[])]
for n,s,nb in(('cm_mairie','pigeon',16),('cm_poste','pigeon',12),('gm_hall','pigeon',14),('sf_admin','pigeon',10),('er_principal','pigeon',12),('ba_halle','pigeon',12),('gf_roue','pigeon',12),('fs_caserne','pigeon',10),('vt_marche','pigeon',14),('vt_hotel','pigeon',10),('pr_capi','mouette',12),('pr_criee','mouette',14),('pr_douane','mouette',10),('mr_phare','mouette',12),('mr_cabines','mouette',12),('mr_secours','mouette',10),('bo_ferme','corbeau',9),('pt_tour','corbeau',9),('bd_sechoir','corbeau',9)):
    for b in BAT.get('entrepot_'+n,[])[:1]: troupe(b['x'],b['y'],s,nb)
for c in C['champs'][:40]:
    c=c.get('contour') if isinstance(c,dict) else c
    try: q=np.mean([p[:2] for p in c],0);sum(o['s']=='corbeau' for o in oiseaux)<12 and troupe(float(q[0]),float(q[1]),'corbeau',9,8)
    except Exception: break
# --- drapeaux sur les toits, linge entre deux facades
drapeaux=[]
for i,(n,h) in enumerate((('cm_mairie',6.),('er_principal',5.),('sf_admin',5.),('gm_hall',5.5),('pr_capi',5.),('vd_aerogare',5.),('vd_tour',4.5),('fs_tour_est',6.),('fs_tour_nw',6.),('fs_tour_nord',6.),('ml_manoir',5.),('cf_honneur',5.),('mr_secours',4.5),('mr_jetee',4.5),('vt_hotel',6.),('pt_buvette',4.),('bf_mairie',5.),('cm_poste',4.5),('ba_halle',4.5),('pp_station',4.5))):
    if 'entrepot_'+n not in BAT or n=='mr_jetee': continue
    r=dessus('entrepot_'+n,.3)
    if r is None: continue
    from scipy import ndimage as nd
    Z,Q,lo,c,M=r;lis=nd.minimum_filter(Z,3);y,x=np.nonzero(lis>lis.max()-.12);k=np.argmin(np.hypot(x-Z.shape[1]/2,y-Z.shape[0]/2));b=BAT['entrepot_'+n][0];drapeaux.append(monde(b,float(lo[0]+(x[k]+.5)*c),float(lo[1]+(y[k]+.5)*c),float(lis[y[k],x[k]])-.05)+[h,i%5])
linge=[]
def cote(e,q,r):
    X,Y,c,s,lo,hi,_=e;t=np.linspace(q,r,60);u=(t[:,0]-X)*c+(t[:,1]-Y)*s;v=-(t[:,0]-X)*s+(t[:,1]-Y)*c;g=(u>lo[0])&(u<hi[0])&(v>lo[1])&(v<hi[1]);return g
V_=[e for e in EMP if re.search(r'_(vt_[rm]\d|vt_loft|vt_residence|vt_rangee|cm_(jaune|horloger|pension|librairie|boulangerie|luthier|banque|corail|theatre|dispensaire|biblio|garage))',e[6]['n']) and e[5][2]>7.5]
for i,e in enumerate(V_):
    for f in V_[i+1:]:
        if math.hypot(e[0]-f[0],e[1]-f[1])>34 or abs(e[6]['z']-f[6]['z'])>2.5: continue
        a,b=np.array(e[:2]),np.array(f[:2]);d=b-a;n_=np.array([-d[1],d[0]])/np.linalg.norm(d)
        for w in(0.,-3.,3.):
            q,r=a+n_*w,b+n_*w;ge,gf=cote(e,q,r),cote(f,q,r)
            if (ge&gf).any() or not ge.any() or not gf.any(): continue
            i0,i1=np.flatnonzero(ge).max(),np.flatnonzero(gf).min();L=np.linalg.norm(r-q)/59;g=(i1-i0)*L
            if 3.2<=g<=10.5: A_=q+(r-q)*(i0/59);B_=q+(r-q)*(i1/59);linge.append([round(g,2),*(round(float(v),2) for v in(*A_,*B_)),round(max(e[6]['z'],f[6]['z'])+6.3+1.4*(len(linge)%2),2)]);break
linge=[l[1:] for l in sorted(linge)[:12:2]] if len(linge)>7 else [l[1:] for l in sorted(linge)]
# --- lampes de rue (le point qui brille), feux de circulation par carrefour
lampes=[]
def tetes(V):
    """the bulbs: points less than 35 cm apart belong to the same one"""
    L=[]
    for x,y,z in V[np.argsort(V[:,0])]:
        k=[l for l in L if min(math.hypot(x-a[0],y-a[1]) for a in l[-60:])<.35]
        for l in k[1:]: k[0].extend(l);L.remove(l)
        if k: k[0].append((x,y,z))
        else: L.append([(x,y,z)])
    return [(np.min(l,0)+np.max(l,0))/2 for l in L][:3]
for n,L in INST.items():
    if not re.search(r'lampe|lampad|globes|reverbere|_cabine$',n) or n in('gm_lampes',): continue
    k,j,b=ouvre(n)
    if not k: continue
    N=j['assets'][n]['parts']['near'];p=[q for q in N if re.search(r'lampe|globe',q['m'])]
    if p and not re.search('mo_',n): V=np.concatenate([sommets(q,b) for q in p])
    else: V=np.concatenate([sommets(q,b) for q in N]);z=V[:,2].max();V=V[V[:,2]>z-.55]
    TETES=tetes(V)
    for q in L:
      for c in TETES: o=monde(dict(x=q[0],y=q[1],z=q[2],tour=q[3]),float(c[0])*(q[4] if len(q)>4 else 1),float(c[1])*(q[4] if len(q)>4 else 1),float(c[2])*(q[4] if len(q)>4 else 1));lampes.append(o+[round(q[2],2)])
S_=[(q[0],q[1],q[3]) for n in('mo_feu','mo_potence') for q in INST.get(n,[])];feux=[];G=list(range(len(S_)))
for a in range(len(S_)):
    for b in range(a):
        if math.hypot(S_[a][0]-S_[b][0],S_[a][1]-S_[b][1])<34: o,n_=G[a],G[b];G=[n_ if g==o else g for g in G]
for i,(x,y,a) in enumerate(S_): r=S_[G.index(G[i])][2];d=abs((a-r+90)%180-90);feux.append([x,y,int(d>45),round((sorted(set(G)).index(G[i])*.37)%1,2)])
ou=lambda n,z=2.:[[*monde(b,0,0,z)] for b in BAT.get('entrepot_'+n,[])[:1]]
sons=dict(manege=ou('gf_manege',4),fontaine=[[q[0],q[1],round(q[2]+1,2)] for n in('vt_fontaine','ba_fontaine','ml_fontaine') for q in INST.get(n,[])],cloche=ou('cm_mairie',14),moulin=ou('pt_tour',10),mer=[*ou('mr_cabines'),*ou('mr_phare'),*ou('pr_capi')],goutte=[*ou('fs_couloir_n'),*ou('gm_tunnel'),*ou('sf_tunnel'),*ou('ml_tunnel')])
phares=[monde(b,*q) for n,q in(('mr_phare',None),('pr_phare',None)) for b in BAT.get('entrepot_'+n,[]) for q in[(0,0,0)]]
for i,n in enumerate([n for n in('mr_phare','pr_phare') if 'entrepot_'+n in BAT]):
    k,j,b=ouvre('entrepot_'+n);p=[q for q in j['assets']['entrepot_'+n]['parts']['near'] if q['m']=='ind_lampe']
    if p:
        V=np.concatenate([sommets(q,b) for q in p]);z=V[:,2].max();h=V[V[:,2]>z-1.3];c=(h.min(0)+h.max(0))/2;phares[i]=monde(BAT['entrepot_'+n][0],*map(float,c))
C['vie']=dict(fumees=fumees,vapeurs=vapeurs,oiseaux=oiseaux,drapeaux=drapeaux,linge=linge,lampes=lampes,feux=feux,sons=sons,phares=phares);json.dump(C,open(PR+'m2_carte.json','w',encoding='utf8'),ensure_ascii=False,separators=(',',':'))
print('vie :',{k:len(v) for k,v in C['vie'].items()},'; oiseaux',{s:sum(len(o['p']) for o in oiseaux if o['s']==s) for s in('pigeon','mouette','corbeau')},'; phares',phares,'; feux',feux[:9],round(len(json.dumps(C['vie']))/1e3),'Ko')
