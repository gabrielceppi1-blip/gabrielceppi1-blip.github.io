"""butin_lieux.py <pret> <data> : pour chaque lieu fini (300 points de bots ou plus), les places des coffres (contre un mur, au sol, joignables) et du butin -> data/m2_placements.json « butin_m ».
Tout est mesure sur les collisions et le sol : appui exact, 45 cm libres autour, chemin libre depuis un point ou un bot marche. Python de Blender (numba)."""
import sys,json,math,random,numpy as np
from numba import njit
A_=sys.argv[:];DA=A_[2].rstrip('/')+'/';PL=json.load(open(DA+'m2_placements.json'));SRC=open('/tmp/claude-0/s/676820219990/scratchpad/equipes/final/flotte.py').read().split('\nout=[]')[0].replace('@njit(cache=True)','@njit')
@njit(cache=True)
def dtri(px,py,pz,a,b,c):
    """distance from a point to a triangle"""
    ab=b-a;ac=c-a;p=np.array([px,py,pz]);ap=p-a;d1=(ab*ap).sum();d2=(ac*ap).sum()
    if d1<=0 and d2<=0: return np.sqrt((ap*ap).sum())
    bp=p-b;d3=(ab*bp).sum();d4=(ac*bp).sum()
    if d3>=0 and d4<=d3: return np.sqrt((bp*bp).sum())
    vc=d1*d4-d3*d2
    if vc<=0 and d1>=0 and d3<=0: q=ap-ab*(d1/(d1-d3));return np.sqrt((q*q).sum())
    cp=p-c;d5=(ab*cp).sum();d6=(ac*cp).sum()
    if d6>=0 and d5<=d6: return np.sqrt((cp*cp).sum())
    vb=d5*d2-d1*d6
    if vb<=0 and d2>=0 and d6<=0: q=ap-ac*(d2/(d2-d6));return np.sqrt((q*q).sum())
    va=d3*d6-d5*d4
    if va<=0 and d4-d3>=0 and d5-d6>=0: w=(d4-d3)/((d4-d3)+(d5-d6));q=bp-(c-b)*w;return np.sqrt((q*q).sum())
    n=np.array([ab[1]*ac[2]-ab[2]*ac[1],ab[2]*ac[0]-ab[0]*ac[2],ab[0]*ac[1]-ab[1]*ac[0]]);l=np.sqrt((n*n).sum())
    return abs((ap*n).sum())/l if l>1e-12 else 9.
@njit(cache=True)
def libre(P,T,c,L,ox,oy,G,n_,HZ):
    """the free distance round each point (up to 1 m), at the given heights above it"""
    o=np.full(len(P),1.)
    for q in range(len(P)):
        x,y,z=P[q]
        for i in range(int((x-1-ox)/G),int((x+1-ox)/G)+1):
            for j in range(int((y-1-oy)/G),int((y+1-oy)/G)+1):
                if i<0 or j<0 or i>=n_ or j>=n_: continue
                for u in range(c[i*n_+j],c[i*n_+j+1]):
                    t=T[L[u]]
                    if t[:,2].min()>z+HZ[-1]+.9 or t[:,2].max()<z+HZ[0]-.9 or t[:,0].min()>x+1 or t[:,0].max()<x-1 or t[:,1].min()>y+1 or t[:,1].max()<y-1: continue
                    for h in HZ:
                        d=dtri(x,y,z+h,t[0],t[1],t[2])
                        if d<o[q]: o[q]=d
    return o
P_=np.array([p[:3] for p in PL['bots']['points']],float);OUT={};HC=np.array([.35,.8,1.2]);HM=np.array([.45,.9,1.4])
_B0={};import gc
_q={q['nom'] for q in PL['quartiers']}
for lieu in PL['quartiers']+[dict(q,_petit=1) for q in PL['petits'] if q['nom'] not in _q]:      # 29 dec. : les petits lieux aussi (rayon 70 m, 25 points de bots au moins)
    pt=lieu.get('_petit');X,Y=lieu['centre'][:2];w=np.hypot(P_[:,0]-X,P_[:,1]-Y)<(70 if pt else 128);P=P_[w]
    if pt and len(P)<25: print(lieu['nom'],'petit, trop peu de points',len(P));continue
    if not pt and len(P)<300 and (np.hypot(P[:,0]-X,P[:,1]-Y)<60).sum()<90: continue   # 29 dec. : un lieu bati a au moins 90 points a moins de 60 m (nu : 62 au plus)
    sys.argv=['flotte',A_[1],'%f,%f'%(X,Y),'80' if pt else '135'];g={'__name__':'x','_B0':_B0};exec(compile(SRC,'flotte','exec'),g);dessous,H,nd=g['dessous'],g['H'],g['nd'];sm=lambda Q:nd.map_coordinates(H,[1280-Q[:,1],Q[:,0]+1280],order=1)
    TV=np.concatenate([g['tourne'](g['CO'][n],q) for n,q in g['IN']]);_e=np.minimum.reduce([np.linalg.norm(TV[:,i,:3]-TV[:,(i+1)%3,:3],axis=1) for i in range(3)]);_a=np.linalg.norm(np.cross(TV[:,1,:3]-TV[:,0,:3],TV[:,2,:3]-TV[:,0,:3]),axis=1);TV=TV[(_e>1e-3)&(_a>1e-6)];cv,Lv=g['compte'](TV,g['ox'],g['oy'],2.,g['n_']);ar=(g['c'],g['L'],g['ox'],g['oy'],2.,g['n_']);lb=lambda Q,h:libre(Q,TV,cv,Lv,g['ox'],g['oy'],2.,g['n_'],h)
    pose=lambda Q,t:np.maximum(sm(Q),dessous(Q,-1,g['T'],g['K'],*ar,t))
    P[:,2]=np.where(np.abs(pose(P,.45)-P[:,2])<.6,pose(P,.45),np.nan);P=P[np.isfinite(P[:,2])];P=P[lb(P,HM)>.27]
    rng=random.Random(7);D=[(math.cos(a),math.sin(a)) for a in np.arange(16)*math.pi/8];C_=[];B_=[]
    def essai(ds,mur):
        Q=[];R=[]
        for k,p in enumerate(P):
            for a,(dx,dy) in enumerate(D):
                for d in ds: Q.append((p[0]+dx*d,p[1]+dy*d,p[2]));R.append((k,a,d))
        Q=np.array(Q);R=np.array(R);z=pose(Q,.35);ok=(np.abs(z-Q[:,2])<.28);Q,R=Q[ok],R[ok];Q[:,2]=z[ok];ok=sm(Q)<Q[:,2]+.05
        for ax in((.35,0),(-.35,0),(0,.35),(0,-.35)): q=Q+[*ax,0];ok&=np.abs(pose(q,.2)-Q[:,2])<.09
        Q,R=Q[ok],R[ok];l=lb(Q,HC);ok=l>(.45 if mur else .35)
        if mur: ok&=l<.85
        Q,R=Q[ok],R[ok];S0=P[R[:,0].astype(int)];ok=np.ones(len(Q),bool)      # le chemin depuis le point du bot
        for f in(.25,.5,.75): m=S0+(Q-S0)*f;ok&=lb(m,HM)>.24
        return Q[ok],R[ok]
    def choisit(Q,R,e,n,deja=()):
        I=list(range(len(Q)));rng.shuffle(I);zb=np.median(Q[:,2]) if len(Q) else 0;ha=[i for i in I if Q[i][2]>zb+2.2];I=ha[:40]+I;O=[]
        if n==26 and len(Q) and lieu['nom']=='LES GÉANTES':      # un coffre rare sur chacun des deux toits, toujours
            h=max(I,key=lambda i:Q[i][2]);h2=max((i for i in I if math.hypot(Q[i][0]-Q[h][0],Q[i][1]-Q[h][1])>24),key=lambda i:Q[i][2],default=h);I=[h,h2]+I
        for i in I:
            q=Q[i]
            if q[2]>zb+2.2 and sum(o[2]>zb+2.2 for o in O)>n*.3: continue
            if all(math.hypot(q[0]-o[0],q[1]-o[1])+2.2*abs(q[2]-o[2])>e for o in O) and all(math.dist(q,o[:3])>1.6 for o in deja): O.append((*q,R[i]))
            if len(O)>=n: break
        return O
    Q,R=essai((1.1,1.7,2.4,3.3,4.4,5.6) if pt else (1.1,1.7,2.4),True);CF=choisit(Q,R,7.5,26 if pt else 60);Q,R=essai((.5,1.2),False);BU=choisit(Q,R,4.2,60 if pt else 190,CF);zm=np.median([c[2] for c in CF]) if CF else 0
    cf=[[round(float(c[0]),2),round(float(c[1]),2),round(float(c[2]),2),round(math.atan2(-D[int(c[3][1])][0],D[int(c[3][1])][1])%6.2832,2),2 if c[2]>zm+5 else 1 if k%4==0 else 0] for k,c in enumerate(CF)]
    OUT[lieu['nom']]=dict(coffres=cf,butin=[[round(float(v),2) for v in c[:3]] for c in BU]);print(lieu['nom'],len(P),'points,',len(cf),'places de coffres,',len(BU),'de butin ; en hauteur',sum(c[2]>zm+2.5 for c in CF),flush=True)
PL['butin_m']=OUT;PL['coffres_m']={k:v for k,v in PL.get('coffres_m',{}).items() if not k.startswith('entrepot_')}      # les coffres a la main des batiments neufs : remplaces par ceux d'ici
json.dump(PL,open(DA+'m2_placements.json','w'),ensure_ascii=False,separators=(',',':'))
