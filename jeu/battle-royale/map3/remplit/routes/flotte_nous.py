"""flotte.py <dossier pret> LIEU|x,y [rayon] [seuil] : tout ce qui flotte, penche dans le vide ou s'enfonce dans un lieu.
Pour chaque objet pose : ses points bas VISIBLES (modele de pres) contre ce qu'il y a dessous (sol + collisions des autres objets). A lancer avec le python de Blender (numba).
 FLOTTE = aucun point bas ne touche ; VIDE = une partie du dessous est en l'air (bord, coin) ; ENFONCE = l'objet entre dans le sol de plus de 45 cm sur la moitie de son dessous. Sortie : liste + <pret>/../flotte_LIEU.json"""
import sys,os,json,math,glob,gzip,collections,numpy as np
from scipy import ndimage as nd
from numba import njit
S='/tmp/claude-0/s/676820219990/scratchpad/equipes/'
PR=sys.argv[1].rstrip('/')+'/';C=json.load(open(PR+'m2_carte.json'));q=sys.argv[2];RA=float(sys.argv[3]) if len(sys.argv)>3 else 190.;SE=float(sys.argv[4]) if len(sys.argv)>4 else .06;MX=int(os.environ.get('MAX',12))
_t=open(S+'beton/donnees/lieu_bf.py',encoding='utf8').read();N,R_=2561,1280;exec('def lis_sol'+_t.split('def lis_sol')[1].split('\ndef ')[0]);H,_=lis_sol(PR+'m2_sol.bin.gz',C)
b=[k for k in C['bat'] if k.get('lieu')==q]
if ',' in q: X0,Y0=map(float,q.split(','))
else: X0,Y0=np.mean([(k['x'],k['y']) for k in b],0)
KIT={}
for f in sorted(glob.glob(S+'*/pret/*.json')+glob.glob(PR+'*.json')):
    try: j=json.load(open(f))
    except Exception: continue
    if isinstance(j,dict) and 'assets' in j and os.path.exists(f[:-5]+'.bin'):
        for n in j['assets']: KIT[n]=(f,j)
_B={}
def oct_(f):
    if f not in _B: _B[f]=np.fromfile(f[:-5]+'.bin',np.uint8)
    return _B[f]
def col(n):
    f,j=KIT[n];c=j['assets'][n].get('col')
    return np.frombuffer(oct_(f).tobytes()[c['p']:c['p']+c['n']*36],'<f4').reshape(-1,3,3).astype(float) if c and c['n'] else np.zeros((0,3,3))
def vis(n):
    f,j=KIT[n];B=oct_(f);O=[]
    P=j['assets'][n]['parts'];P=P.get('near') or P.get('pres') or next(iter(P.values()))
    for k in P:
        N=k['n'];q=np.frombuffer(B[k['p']:k['p']+N*8].tobytes(),'<u2').reshape(-1,4)[:,:3] if LG==8 else np.frombuffer(B[k['p']:k['p']+N*LG].tobytes(),'<u2' if LG==6 else '<f4').reshape(-1,3)
        v=(q/65535.*np.array(k['sz'])+np.array(k['mn'])) if LG!=12 else q
        i=np.frombuffer(B[k['x']:k['x']+k['i']*(4 if k['w'] else 2)].tobytes(),'<u4' if k['w'] else '<u2');O.append(v[i].reshape(-1,3,3))
    return np.concatenate(O) if O else np.zeros((0,3,3))
_a=next(k for f,j in KIT.values() for a in j['assets'].values() for P in[a['parts']] for k in(P.get('near') or next(iter(P.values()))));LG=(_a['r']-_a['p'])//_a['n']
def tourne(T,q):
    g=math.radians(q[3]);c,s=math.cos(g),math.sin(g);return np.stack([T[...,0]*c-T[...,1]*s+q[0],T[...,0]*s+T[...,1]*c+q[1],T[...,2]+q[2]],-1)
NAT=('m2_nature','plus_nature')
IN=[(n,q) for n,O in C['inst'].items() if n in KIT for q in O if abs(q[0]-X0)<RA and abs(q[1]-Y0)<RA and not os.path.basename(KIT[n][0]).startswith(NAT)]
manque=collections.Counter(n for n,O in C['inst'].items() if n not in KIT for q in O if abs(q[0]-X0)<RA and abs(q[1]-Y0)<RA)
CO={n:col(n) for n in{n for n,_ in IN}};T=[];K=[]
for i,(n,q) in enumerate(IN):
    t=tourne(CO[n],q);T.append(t);K.append(np.full(len(t),i))
T=np.concatenate(T);K=np.concatenate(K)
# les triangles presque verticaux ne portent rien
no=np.cross(T[:,1]-T[:,0],T[:,2]-T[:,0]);l=np.linalg.norm(no,axis=1);w=(l>1e-9)&(np.abs(no[:,2])>.2*l);T,K=T[w],K[w]
G=2.;n_=int(2*(RA+60)/G);ox,oy=X0-RA-60,Y0-RA-60
@njit(cache=True)
def compte(T,ox,oy,G,n_):
    c=np.zeros(n_*n_+1,np.int64)
    for t in range(len(T)):
        a,b=int((T[t,:,0].min()-ox)/G),int((T[t,:,0].max()-ox)/G);d,e=int((T[t,:,1].min()-oy)/G),int((T[t,:,1].max()-oy)/G)
        for i in range(max(a,0),min(b,n_-1)+1):
            for j in range(max(d,0),min(e,n_-1)+1): c[i*n_+j+1]+=1
    c=np.cumsum(c);p=c.copy();L=np.zeros(c[-1],np.int32)
    for t in range(len(T)):
        a,b=int((T[t,:,0].min()-ox)/G),int((T[t,:,0].max()-ox)/G);d,e=int((T[t,:,1].min()-oy)/G),int((T[t,:,1].max()-oy)/G)
        for i in range(max(a,0),min(b,n_-1)+1):
            for j in range(max(d,0),min(e,n_-1)+1): L[p[i*n_+j]]=t;p[i*n_+j]+=1
    return c,L
@njit(cache=True)
def dessous(P,moi,T,K,c,L,ox,oy,G,n_,tol):
    """the highest support under each point (not above it by more than tol), all objects but itself"""
    o=np.full(len(P),-1e9)
    for q in range(len(P)):
        x,y,z=P[q];i,j=int((x-ox)/G),int((y-oy)/G)
        if i<0 or j<0 or i>=n_ or j>=n_: continue
        for u in range(c[i*n_+j],c[i*n_+j+1]):
            t=L[u]
            if K[t]==moi: continue
            ax,ay,az=T[t,0];bx,by,bz=T[t,1];cx,cy,cz=T[t,2];d=(by-cy)*(ax-cx)+(cx-bx)*(ay-cy)
            if abs(d)<1e-12: continue
            l1=((by-cy)*(x-cx)+(cx-bx)*(y-cy))/d;l2=((cy-ay)*(x-cx)+(ax-cx)*(y-cy))/d;l3=1-l1-l2
            if l1<-.01 or l2<-.01 or l3<-.01: continue
            h=l1*az+l2*bz+l3*cz
            if h<=z+tol and h>o[q]: o[q]=h
    return o
c,L=compte(T,ox,oy,G,n_);_P={}
def bas(n):
    """visible low points of a model, one per 20 cm cell, those within 12 cm of the lowest of all"""
    if n not in _P:
        t=vis(n)
        if not len(t): _P[n]=np.zeros((0,3));return _P[n]
        a=[t.reshape(-1,3)]
        for t_ in t:
            m=int(max(np.ptp(t_[:,0]),np.ptp(t_[:,1]))/.25)
            if m>1 and t_[:,2].min()<t[...,2].min()+.6: m=min(m,60);i,j=np.meshgrid(np.arange(m+1),np.arange(m+1));w=(i+j)<=m;i,j=i[w]/m,j[w]/m;a.append(t_[0]+i[:,None]*(t_[1]-t_[0])+j[:,None]*(t_[2]-t_[0]))
        P=np.concatenate(a);P=P[np.argsort(P[:,2])];_,k=np.unique(np.round(P[:,:2]/.2).astype(int),axis=0,return_index=True);P=P[k];z=P[:,2].min()
        # le dessous « utile » : le plus bas de l'objet ; une semelle enterree sous z=0 compte a z=0
        z=max(z,0.) if z>-.9 else z;_P[n]=P[P[:,2]<z+.12]
    return _P[n]
out=[];BATEAU=('pr_barque','entrepot_pr_cargo','entrepot_pr_chalutier')
_A=json.load(open('/tmp/claude-0/s/676820219990/scratchpad/equipes/remplit/routes/base/m2_carte.json'))['inst'];_V={(n,round(q[0],2),round(q[1],2)) for n,l in _A.items() for q in l};nb_=0
for i,(n,q) in enumerate(IN):
    if (n,round(q[0],2),round(q[1],2)) in _V: continue
    nb_+=1
    P=bas(n)
    if not len(P): continue
    l_=np.hypot(P[:,0],P[:,1]);P=P.copy();P[:,:2]*=(1-np.minimum(.18,l_*.5)/np.maximum(l_,1e-6))[:,None]      # 18 cm vers le milieu : le bord d'un objet pose deborde toujours un peu
    P=tourne(P,q);hs=nd.map_coordinates(H,[R_-P[:,1],P[:,0]+R_],order=1);su=dessous(P,i,T,K,c,L,ox,oy,G,n_,.35);hs=np.maximum(hs,-.4) if n.startswith(BATEAU) else hs;sup=np.maximum(np.where(hs<P[:,2]+3.,hs,-1e9),su);e=P[:,2]-sup
    e=np.minimum(e,99.);mi,p90=float(e.min()),float(np.quantile(e,.9))
    if mi>SE: out.append(('FLOTTE',n,q,mi,p90))
    elif p90>max(.25,SE*3): out.append(('VIDE',n,q,mi,p90,round(float((e>.12).mean()),2)))
    elif float(np.median(hs-P[:,2]))>.45 and not n.startswith(('entrepot','grue')): out.append(('ENFONCE',n,q,float(np.median(hs-P[:,2])),p90))
print('A NOUS',nb_);print(q if not isinstance(q,list) else sys.argv[2],'centre %.0f,%.0f'%(X0,Y0),len(IN),'objets regardes ; modeles introuvables',dict(manque.most_common(6)))
for g in('FLOTTE','VIDE','ENFONCE'):
    k=collections.Counter(o[1] for o in out if o[0]==g);print(g,sum(k.values()),dict(k.most_common(14)))
    for o in sorted([o for o in out if o[0]==g],key=lambda o:-o[4])[:MX]: print('   %-24s %.1f,%.1f z %.2f tour %.0f : au moins %.2f, au pire %.2f m%s'%(o[1],*o[2][:4],o[3],o[4],' ; %d %% du dessous en l air'%(o[5]*100) if len(o)>5 else ''))
json.dump(out,open(os.path.dirname(PR.rstrip('/'))+'/flotte_%s.json'%sys.argv[2].split(',')[0],'w'))

if os.environ.get('ASSEOIR'):      # descend ce qui flotte de peu, et les petites choses dont un bout est en l'air ; ce qui reste est a corriger par l'equipe du lieu
    PET=('auto2_','fourgon','break','bf_tubes','bf_dalles','bf_gravats','bf_tas','bf_tole','bf_panneau','bf_cabine','tf_muret','tf_planches','tf_bidons','tf_palette','pr_filets');k=0
    for o in out:
        g,n,q=o[:3]
        if n.startswith(('entrepot','grue','mo_affiche')) or n.startswith(BATEAU): continue
        d=o[3] if g=='FLOTTE' and o[3]<.45 else min(o[4],.6)*.8 if g=='VIDE' and o[4]<1. and n.startswith(PET) else 0
        if d: q[2]=round(q[2]-d,3);k+=1
    json.dump(C,open(PR+'m2_carte.json','w',encoding='utf8'),ensure_ascii=False,separators=(',',':'));print('assis',k)
