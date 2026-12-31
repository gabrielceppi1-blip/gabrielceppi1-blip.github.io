"""pose_train.py : apres le metro et toutes les equipes sauf gares4. Ouvre les tetes de tunnel (trous), enterre ce qui gene la ligne, recule la grue de LA CASSE, raccourcit la tyrolienne qui coupe la voie, pose les garde-corps des murs."""
import json,math,os,numpy as np
from scipy.spatial import cKDTree
T='/tmp/claude-0/s/676820219990/scratchpad/equipes/train/'
GARDE=('g4_','gm_','entrepot_gm_','mt_','feu_passage','barriere_levante','entrepot_g4')
def pose(X):
    w=[w for w in X.W if w['nom']=='RAIL'][0];P=np.array(w['P'])*[1,-1];h=np.array(w['h']);f=np.array(list(w['f']));K=cKDTree(P);pieds=np.load(T+'../voies/tenu_exact.npz')['pieds'];bati=lambda x,y:pieds[int(round(1280-y))-2:int(round(1280-y))+3,int(round(x+1280))-2:int(round(x+1280))+3].any()
    X.C['trous']=sorted(set(X.C.get('trous') or [])|set(json.load(open(T+'trous.json'))))
    def bute(n,x,y,z,a,e=1.):
        """distance de l'objet a l'axe (sa boite tournee), metre, et s'il est a la hauteur du train"""
        d,k=K.query((x,y))
        if n not in X.DI: return d-.4,k,abs(z-h[k])<5.5
        A,B=np.array(X.DI[n][0])*e,np.array(X.DI[n][1])*e;c,s=math.cos(math.radians(a)),math.sin(math.radians(a))
        if d<70 and max(B[:2]-A[:2])>1.5: u=np.linspace(A[0],B[0],max(2,int(B[0]-A[0])+1));v=np.linspace(A[1],B[1],max(2,int(B[1]-A[1])+1));g=np.stack(np.meshgrid(u,v),-1).reshape(-1,2);q=np.c_[x+g[:,0]*c-g[:,1]*s,y+g[:,0]*s+g[:,1]*c];dd,kk=K.query(q);i=int(dd.argmin());d,k=dd[i],kk[i]
        return d,k,z+A[2]<h[k]+5.5 and z+B[2]>h[k]+.1
    ote={};reste=[];vu=set()
    # la grue de LA CASSE et sa montee : 3 m plus loin de la voie, d'un bloc
    g=next(q for q in [[b['x'],b['y']] for b in X.C['bat'] if b['n']=='entrepot_pk_grue']+[q[:2] for q in X.C['inst'].get('entrepot_pk_grue',[])]);v=np.array(g)-P[K.query(g)[1]];v=v/np.hypot(*v)*3.
    for b in X.C['bat']:
        if b['n']=='entrepot_pk_grue': b['x']=round(b['x']+v[0],3);b['y']=round(b['y']+v[1],3);vu.add(b['n'])
    for q in {id(q):q for I in(X.C['inst'],X.PL['inst'],X.C.get('details31') or {}) for n in('entrepot_pk_grue','gu_montee_grue') for q in I.get(n,[])}.values(): q[0]=round(q[0]+v[0],3);q[1]=round(q[1]+v[1],3);vu.add('grue')
    cle=lambda n,q:(n,round(q[0],1),round(q[1],1));mort=set()      # m2_placements garde des places perimees (map large) : on n'y touche qu'aux objets deja enterres dans la carte
    for I in(X.C['inst'],X.C.get('details31') or {},X.PL['inst']):
        for n,L in I.items():
            if n.startswith(GARDE): continue
            if I is X.PL['inst']:
                for q in L:
                    if cle(n,q) in mort: q[2]=-500.
                continue
            for q in L:
                if len(q)<4 or q[2]<-100 or K.query(q[:2])[0]>45: continue
                d,k,haut=bute(n,q[0],q[1],q[2],q[3],(q[4] or 1.) if len(q)>4 and isinstance(q[4],(int,float)) else 1.);r=X.rayon(n);pente=r>1.2 and not n.startswith(('arbre','sapin','rocher','buisson','rp_glissiere','entrepot')) and f[k]=='0' and d<14 and not bati(*q[:2]) and X.pente(q[0],q[1],1.2)>.45
                if not(haut and d<2.7 or pente): continue
                if n.startswith('entrepot'): reste.append((n,int(k),round(float(d),1)));continue
                mort.add(cle(n,q));q[2]=-500.;ote[n]=ote.get(n,0)+1
    for b in X.C['bat']:
        d,k=K.query((b['x'],b['y']))
        if d<45:
            d,k,haut=bute(b['n'],b['x'],b['y'],b['z'],b['tour'])
            if haut and d<2.7:
                if not b['n'].startswith(GARDE): reste.append((b['n'],int(k),round(float(d),1)))
    for t in X.PL['tyroliennes']:
        a,b=np.array(t['de'][:3],float),np.array(t['a'][:3],float);s=np.linspace(0,1,400)[:,None];p=a+(b-a)*s;d,k=K.query(p[:,:2]);i=int(d.argmin())
        if d[i]<2 and f[k[i]]!='2' and p[i,2]-h[k[i]]<6.2:      # elle s'arrete 9 m avant la voie, avec ce qui etait a son arrivee
            j=int(np.flatnonzero(d<9)[0]);g=b[2]-X.sol(*b[:2]);n_=[round(float(p[j,0]),2),round(float(p[j,1]),2)];n_.append(round(X.sol(*n_)+g,2));m=0
            for I in(X.C['inst'],X.PL['inst']):
                for L in I.values():
                    for q in L:
                        if q[2]>-100 and math.hypot(q[0]-b[0],q[1]-b[1])<1.6: dz=q[2]-X.sol(*q[:2]);q[0]+=n_[0]-b[0];q[1]+=n_[1]-b[1];q[2]=round(X.sol(*q[:2])+dz,3);m+=1
            t['a']=n_;t['long']=round(math.dist(t['de'][:3],n_),1)
            if 'sol_a' in t: t['sol_a']=round(X.sol(*n_[:2]),2)
            e=a+(np.array(n_)-a)*s;print('   tyrolienne',t['n'],'raccourcie a',t['long'],'m, objets suivis',m,', au plus bas a',round(min(q[2]-X.sol(*q[:2]) for q in e[20:380]),1),'m du sol')
    for n,x,y,z,a in json.load(open(T+'garde.json')): X.met(n,x,y,a,force=True,z=z)
    print('   ligne du train : enterres',sum(ote.values()),dict(sorted(ote.items(),key=lambda t:-t[1])[:12]),'; deplaces',sorted(vu),'; BATIMENTS ENCORE A MOINS DE 2,7 m :',reste)
    json.dump(dict(enterres=ote,deplaces=sorted(vu),reste=reste),open(T+'pose_train.json','w'),default=str)
