"""outil.py : ce que toutes les equipes du remplissage utilisent. X=Map(pret,data) ; X.sol(x,y) ; X.libre(x,y,r) ; X.met(modele,x,y,tour,dz=0,s=1) ; X.scene(x,y,cap,[(modele,u,v,tour,opts)]) ; X.ecris(). On AJOUTE a la fin des listes, on n'enleve ni ne deplace jamais rien."""
import json,math,numpy as np
from scipy.spatial import cKDTree
S='/tmp/claude-0/s/676820219990/scratchpad/equipes/';N,R_=2561,1280;JX,JY,JR=165.,70.,822.
class Map:
    def __init__(s,P,D):
        s.P,s.D=P.rstrip('/')+'/',D.rstrip('/')+'/';L=lambda f:json.load(open(f,encoding='utf8'));s.C=L(s.P+'m2_carte.json');s.PL=L(s.D+'m2_placements.json');s.H=np.load(S+'serre/sol_neuf.npz')['H'].astype('f8');s.E=np.load(S+'voies/base.npz')['eau'];s.DI=L(S+'plein/dims.json');import os;import glob;[s.DI.update(L(f)) for f in sorted(glob.glob(S+'remplit/*/dims_*.json')+glob.glob(S+'remplit/*/kit/dims_*.json'))];s.W=L(s.P+'m2_reseau.json')['W'];s.neufs=[];s.refus=[]
        a=[];b=[]
        for w in s.W:
            p=np.array(w['P'])*[1,-1];t=np.gradient(p,axis=0) if len(p)>1 else np.zeros_like(p);a.append(np.c_[p,np.full(len(p),w['l']/2),np.degrees(np.arctan2(t[:,1],t[:,0])),np.array(w['h']),np.array([c!='0' for c in w['f']],float)]);b+=[w['nom']]*len(p)
        s.V=np.concatenate(a);s.Vn=np.array(b);s.TV=cKDTree(s.V[:,:2]);O=[]
        for n,l in s.C['inst'].items():
            r=s.rayon(n)
            for q in l:
                if q[2]>-100: O.append((q[0],q[1],r*(q[4] if len(q)>4 and q[4] else 1),n))
        for q in s.C['bat']: O.append((q['x'],q['y'],s.rayon(q['n']),q['n']))
        s.O=O;s.TO=cKDTree(np.array([o[:2] for o in O]));s.rmax=30.
    def rayon(s,n):
        if n not in s.DI: return .6
        a,b=s.DI[n][:2]
        if n.startswith(('arbre','sapin')): return 1.1
        return min(30.,math.hypot(max(abs(a[0]),abs(b[0])),max(abs(a[1]),abs(b[1]))))
    def sol(s,x,y):
        u,v=x+R_,R_-y;i,j=int(math.floor(v)),int(math.floor(u));f,g=v-i,u-j;h=s.H;return float((h[i,j]*(1-g)+h[i,j+1]*g)*(1-f)+(h[i+1,j]*(1-g)+h[i+1,j+1]*g)*f)
    def pente(s,x,y,r=2): return max(abs(s.sol(x+r,y)-s.sol(x-r,y)),abs(s.sol(x,y+r)-s.sol(x,y-r)))/(2*r)
    def eau(s,x,y): e=float(s.E[int(round(R_-y)),int(round(x+R_))]);return e>s.sol(x,y)+.02 or s.sol(x,y)<.5
    def route(s,x,y):
        """(distance au BORD de la voie la plus proche, cap de la voie en degres, nom, cote : +1 si le point est a gauche du sens de la voie)"""
        d,k=s.TV.query((x,y));v=s.V[k];c=math.radians(v[3]);return float(d-v[2]),float(v[3]),str(s.Vn[k]),1 if math.cos(c)*(y-v[1])-math.sin(c)*(x-v[0])>0 else -1
    def libre(s,x,y,r,marge=.4,bord=.8):
        """rien a moins de r+marge (objets, batiments, ceux qu'on vient d'ajouter compris), pas sur une voie, pas dans l'eau, dans le cercle de jeu"""
        if math.hypot(x-JX,y-JY)>JR-r or s.eau(x,y) or s.route(x,y)[0]<r*.6+bord: return False
        for k in s.TO.query_ball_point((x,y),r+marge+s.rmax):
            o=s.O[k]
            if math.hypot(o[0]-x,o[1]-y)<min(o[2],12)+r+marge: return False
        return all(math.hypot(o[0]-x,o[1]-y)>=o[2]+r+marge for o in s.neufs)
    def met(s,n,x,y,tour=0,dz=0.,e=1,force=False,z=None):
        """pose un objet (tour en degres, sens trigo, 0 = son x vers l'est) ; refuse s'il n'existe pas"""
        if n not in s.DI and n not in s.C['inst']: s.refus.append((n,'modele inconnu'));return False
        r=s.rayon(n)*e
        if not force and not s.libre(x,y,r): s.refus.append((n,round(x),round(y)));return False
        q=[round(x,3),round(y,3),round((s.sol(x,y) if z is None else z)+dz,3),round(tour%360,2),e,0]
        for I in (s.C['inst'],s.PL['inst']): I.setdefault(n,[]).append(list(q))
        s.neufs.append((x,y,r,n));return True
    def scene(s,x,y,cap,objets,place=True):
        """une petite scene : u le long de cap (degres), v vers la gauche ; options z='pad' (tous a la hauteur du centre), s=taille. Tout passe ou rien."""
        c,t=math.cos(math.radians(cap)),math.sin(math.radians(cap));L=[];z0=s.sol(x,y)
        for o in objets:
            n,u,v,a=o[:4];k=o[4] if len(o)>4 else {};X,Y=x+u*c-v*t,y+u*t+v*c;e=k.get('s',1)
            if n not in s.DI: s.refus.append((n,'modele inconnu'));return False
            if place and not k.get('z') and not s.libre(X,Y,min(s.rayon(n)*e,3)*.8): s.refus.append(('scene',n,round(X),round(Y)));return False
            L.append((n,X,Y,a+cap,e,z0 if k.get('z') else None))
        for n,X,Y,a,e,z in L: s.met(n,X,Y,a,0,e,True,z)
        return True
    def ecris(s):
        for f,o in((s.P+'m2_carte.json',s.C),(s.D+'m2_placements.json',s.PL)): json.dump(o,open(f,'w',encoding='utf8'),ensure_ascii=False,separators=(',',':'))
