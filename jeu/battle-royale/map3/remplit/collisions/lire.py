"""lire.py : charge une map posee (PRET, DATA par l'environnement, sinon final/etat). kit(n), vis(n)->(tris, matiere), col(n)->tris, INST {modele:[[x,y,z,tour,ech]]} (sans les objets enterres)."""
import os,json,glob,math,numpy as np
E='/tmp/claude-0/s/676820219990/scratchpad/equipes/';ICI=E+'nuit/collisions/'
PR=os.environ.get('PRET',E+'final/etat/pret').rstrip('/')+'/';DA=os.environ.get('DATA',ICI+'photo/data').rstrip('/')+'/'
KIT={};PQ=json.load(open(PR+'m2_paquets.json'))      # le kit que le jeu prend vraiment
for f in sorted(glob.glob(PR+'*.json')):
    if os.path.exists(f[:-5]+'.bin'):
        try: j=json.load(open(f))
        except Exception: continue
        if isinstance(j,dict) and 'assets' in j:
            for n in j['assets']:
                if n not in KIT or PQ.get(n,[''])[0]==os.path.basename(f)[:-5]: KIT[n]=(f,j)
_B={}
def oct_(f):
    if f not in _B: _B[f]=np.memmap(f[:-5]+'.bin',np.uint8,'r')
    return _B[f]
def taille_sommet(f,j,k): return LGS.setdefault(f,next((p['r']-p['p'])//p['n'] for a in j['assets'].values() for P in a['parts'].values() for p in P if p.get('n')))
LGS={}
MURS=json.load(open(DA+'m2_murs.json')) if os.path.exists(DA+'m2_murs.json') else {}
TOURNES=('fourgon','break_bleu','auto2_berline_epave','auto2_citadine_epave','barriere_levante')      # murs du 28 en travers du modele d'aujourd'hui (90 degres)
if not os.environ.get('AVANT'): [MURS.pop(n,None) for n in TOURNES]
def murs(n):      # les vieux modeles gardent dans le jeu leurs murs mesures le 28 (m2_murs), pas ceux du fichier
    e=MURS[n];O=[]
    for p in (e.get('o'),e.get('x')):
        if p: q=np.memmap(DA+'m2_murs.bin',np.uint8,'r')[p[0]:p[0]+p[1]*2];v=np.frombuffer(q.tobytes(),'<u2').reshape(-1,3)/65535.*np.array(e['s'])+np.array(e['m']);O.append(np.stack([v[:,0],-v[:,2],v[:,1]],-1).reshape(-1,3,3))
    return np.concatenate(O)
def col(n):
    if MURS.get(n): return murs(n)
    f,j=KIT[n];c=j['assets'][n].get('col')
    return np.frombuffer(oct_(f)[c['p']:c['p']+c['n']*36].tobytes(),'<f4').reshape(-1,3,3).astype(float) if c and c.get('n') else np.zeros((0,3,3))
def vis(n,couches=('near','pres','abri','in','meuble')):
    f,j=KIT[n];B=oct_(f);P=j['assets'][n]['parts'];L=[p for c in couches for p in P.get(c,[])] or next(iter(P.values()),[]);O=[];M=[]
    for k in L:
        N=k['n'];LG=taille_sommet(f,j,k);b=B[k['p']:k['p']+N*LG].tobytes()
        q=np.frombuffer(b,'<f4').reshape(-1,3).astype(float) if LG==12 else np.frombuffer(b,'<u2').reshape(-1,LG//2)[:,:3]/65535.*np.array(k['sz'])+np.array(k['mn'])
        i=np.frombuffer(B[k['x']:k['x']+k['i']*(4 if k['w'] else 2)].tobytes(),'<u4' if k['w'] else '<u2');t=q[i].reshape(-1,3,3);O.append(t);M+=[k['m']]*len(t)
    return (np.concatenate(O),np.array(M)) if O else (np.zeros((0,3,3)),np.array([],str))
C=json.load(open(os.environ.get('CARTE',ICI+'photo/pret')+'/m2_carte.json'));PL=json.load(open(DA+'m2_placements.json'))
INST={n:[q for q in O if q[2]>-100] for n,O in PL['inst'].items() if isinstance(O,list) and O and isinstance(O[0],list)}
def tourne(T,q):
    g=math.radians(q[3] if len(q)>3 else 0);s=q[4] if len(q)>4 and q[4] else 1;c,d=math.cos(g)*s,math.sin(g)*s
    return np.stack([T[...,0]*c-T[...,1]*d+q[0],T[...,0]*d+T[...,1]*c+q[1],T[...,2]*s+q[2]],-1)
def seme(T,pas,rng=np.random.default_rng(1)):
    """points regulierement semes sur les triangles : (points, rang du triangle, aire portee)"""
    if not len(T): return np.zeros((0,3)),np.zeros(0,int),np.zeros(0)
    ar=np.linalg.norm(np.cross(T[:,1]-T[:,0],T[:,2]-T[:,0]),axis=1)/2;k=np.maximum(1,np.ceil(ar/pas**2)).astype(int);i=np.repeat(np.arange(len(T)),k)
    u=rng.random((len(i),2));w=u.sum(1)>1;u[w]=1-u[w];return T[i,0]+(T[i,1]-T[i,0])*u[:,:1]+(T[i,2]-T[i,0])*u[:,1:],i,(ar/k)[i]
