"""haut.py : trie fl/*.json (flotte.sh) et les faces confondues entre objets (chasse3/rapport.json) -> hauteurs.json [modele,x,y,z avant,dz,raison] ; le reste (douteux) est imprime"""
import sys,os,json,glob,math,collections,numpy as np
sys.path[:0]=['/tmp/claude-0/s/676820219990/scratchpad/equipes/remplit/chasse3'];from marche import *
from scipy.spatial import cKDTree
from voies_t import voies
ICI='/tmp/claude-0/s/676820219990/scratchpad/equipes/remplit/dessin4/';SOUT=C.get('souterrains') or []
def sous(x,y,z): return any(u0-1<(x-a)*c+(y-b)*d<u1+1 and v0-1<-(x-a)*d+(y-b)*c<v1+1 and abs(z-h)<6 for a,b,c,d,u0,v0,u1,v1,h,_ in SOUT)
V,_=voies(PR,('chaussee','bordure','ballast','dalle','platelage','maconnerie','passerelle'));VC=V.mean(1);VT=cKDTree(VC[:,:2]);_K={}
def pts(n):
    if n not in _K: _K[n]=cKDTree(seme(vis(n)[0],.12)[0])
    return _K[n]
XY=[(m,q,np.abs(np.array(KIT[m][1]['assets'][m].get('taille') or [0]*6)[[0,1,3,4]]).max()*1.42*(q[4] if len(q)>4 and q[4] else 1)) for m,I in INST.items() if m in KIT for q in I];X=np.array([[q[0],q[1],r] for _,q,r in XY])
def touche(m,q):      # quelque chose de visible a moins de 14 cm (mur, table, crochet, route)
    s=tourne(seme(vis(m)[0],.2)[0][:,None],q)[:,0];s=s[np.random.default_rng(1).permutation(len(s))[:500]];r=np.hypot(s[:,0]-q[0],s[:,1]-q[1]).max()
    k=[i for i in VT.query_ball_point(q[:2],r+12)]
    if k and cKDTree(seme(V[k].astype(float),.15)[0]).query(s,distance_upper_bound=.14)[0].min()<.14: return 'route'
    for i in np.where(np.hypot(X[:,0]-q[0],X[:,1]-q[1])<X[:,2]+r+.2)[0]:
        n,p,_=XY[i]
        if n==m and abs(p[0]-q[0])+abs(p[1]-q[1])+abs(p[2]-q[2])<.02: continue
        g=math.radians(p[3] if len(p)>3 else 0);e=p[4] if len(p)>4 and p[4] else 1;d=s-np.array(p[:3]);w=np.stack([d[:,0]*math.cos(g)+d[:,1]*math.sin(g),-d[:,0]*math.sin(g)+d[:,1]*math.cos(g),d[:,2]],-1)/e
        if pts(n).query(w,distance_upper_bound=.14/e)[0].min()<.14/e: return n
O=[];D=[];vu=set();c=collections.Counter()
for f in sorted(glob.glob(ICI+'fl/*.json')):
    for g,n,q,mi,p90,*_ in json.load(open(f)):
        k=(n,round(q[0],1),round(q[1],1),round(q[2],1))
        if k in vu or KIT[n][1]['assets'][n].get('vie'): continue
        vu.add(k)
        if sous(*q[:3]): c['metro']+=1;continue
        if g=='FLOTTE':
            t=touche(n,q)
            if t: c['flotte mais tenu']+=1;continue
            if mi<1.5 and not (re.match('gu_|nu_cadre|mo_affiche|mr_',n) or 'barque' in n and mi<.2): O.append([n,*[round(v,3) for v in q[:3]],-round(mi,3),'flotte'])
            else: D.append((g,n,[round(v,2) for v in q[:4]],round(mi,2)))      # vus un par un : trappes sur une cave, cadres au mur, barques sur l'eau : bien poses
        elif g=='ENFONCE': D.append((g,n,[round(v,2) for v in q[:4]],round(mi,2)))
        else: c['un bout en l air']+=1;D.append((g,n,[round(v,2) for v in q[:4]],round(p90,2))) if p90>.6 else 0
q=min(INST['g3_boules'],key=lambda q:math.hypot(q[0]-423.41,q[1]+60.01));O.append(['g3_boules',*[round(v,3) for v in q[:3]],.31,'enterre dans la pente']);fl=len(O)      # mesure a la main (cherche_sol.py)
for a,n,n2,ma,mb,_,e,p in json.load(open(ICI+'../chasse3/rapport.json'))['faces_superposees_non_triees']:
    if a<1 or e>.002 or ma.split(':')[-1]==mb.split(':')[-1] or n2=='=' or 'signes' in ma+mb or 'flaque' in ma+mb: continue
    s=[x for x in(n,n2) if x!='ROUTE' and x in INST]
    if not s: continue
    m=min(s,key=lambda x:float(np.prod(np.ptp(np.array(KIT[x][1]['assets'][x].get('taille') or [9e3]*6).reshape(2,3)[:,:2],axis=0)))) if len(s)>1 else s[0]
    q=min(INST[m],key=lambda q:math.hypot(q[0]-p[0],q[1]-p[1]));k=[m,*[round(v,3) for v in q[:3]]]
    if not any(o[:3]==k[:3] for o in O): O.append([*k,.01,'faces confondues avec '+(n2 if m==n else n)])
json.dump(O,open(ICI+'hauteurs.json','w'),indent=0);json.dump(D,open(ICI+'douteux.json','w'))
print(len(vu),'objets signales ;',dict(c),'; a reposer',fl,'; a lever de 1 cm',len(O)-fl,'; douteux',len(D),collections.Counter((d[0],d[1]) for d in D).most_common(25))
print([o[:5] for o in O[:fl]][:40])
