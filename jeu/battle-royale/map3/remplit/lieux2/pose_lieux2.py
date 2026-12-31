"""pose_lieux2.py : six lieux pauvres (tables.py) et un petit moteur : chaque scene cherche, au plus pres de sa place voulue, l'endroit ou RIEN ne la gene (murs cuits dans murs.npz, objets, voies, eau, coffres, portes, bots). Tout passe ou rien."""
import os,sys,math,numpy as np;sys.path.append('/tmp/claude-0/s/676820219990/scratchpad/equipes/port29/pylib')  # shapely, comme les autres equipes
import shapely as sh
from shapely.geometry import Polygon,Point,LineString
from tables_lieux2 import T
from plan_lieux2 import LX
D=os.path.dirname(os.path.abspath(__file__))+'/';MOU=('dt_feuilles','dt_tapis','dt_herbe','dt_lierre','herbe','fleur');AIR=('fils','guirlande');DEV=('rp_','ba_','cl_chaise','gf_camion_pizza')
def pose(X):
    M=np.load(D+'murs.npz');bp=np.array([p[:2] for p in X.PL['bots']['points']]);li=np.array(X.PL['bots']['liens']);X.sort2=[]
    def boite(n,x,y,t,e=1,m=0):
        a,b=X.DI[n][:2];g=math.radians(t);c,s=math.cos(g),math.sin(g);return Polygon([(x+(i*e)*c-(j*e)*s,y+(i*e)*s+(j*e)*c) for i,j in((a[0]-m,a[1]-m),(b[0]+m,a[1]-m),(b[0]+m,b[1]+m),(a[0]-m,b[1]+m))])
    for m,(nom,(cx,cy,cap,R)) in enumerate(LX.items()):
        mur,ap=M['m%d'%m],M['a%d'%m].astype(float);c0,s0=math.cos(math.radians(cap)),math.sin(math.radians(cap));G=[];NG=[]
        for n,l in X.C['inst'].items():
            if n.startswith('entrepot') or n.startswith(MOU) or any(k in n for k in AIR): continue
            for q in l:
                if q[2]<-100 or math.hypot(q[0]-cx,q[1]-cy)>R*1.45+15 or n in X.DI and q[2]+X.DI[n][0][2]>X.sol(q[0],q[1])+2.4: continue
                G.append(Point(q[:2]).buffer(1.1 if n not in X.DI or n.startswith(('arbre','sapin')) else .5) if n not in X.DI or n.startswith(('arbre','sapin')) else boite(n,q[0],q[1],q[3],(q[4] if len(q)>4 else 1) or 1));NG.append(n)
        for n,P in X.PL['portes_m'].items():
            for q in X.C['inst'].get(n,[])+[(b['x'],b['y'],0,b['tour']) for b in X.C['bat'] if b['n']==n]:
                if math.hypot(q[0]-cx,q[1]-cy)<R*1.5:
                    g=math.radians(q[3]);G+=[Point(q[0]+a*math.cos(g)-b*math.sin(g),q[1]+a*math.sin(g)+b*math.cos(g)).buffer(1.6) for a,b,o,*_ in P for w in[{'n':(0,1),'s':(0,-1),'e':(1,0),'w':(-1,0)}[o]] for a,b in[(a+w[0]*1.4,b+w[1]*1.4)]]
        for L,r in((X.C['coffres'],1.3),(X.PL['coffres_fixes'],1.3),(X.PL['butin_m'].get(nom,{}).get('coffres',[]),1.),(X.PL['shops'],3.5),([v[1:3] for v in X.PL['vehicules']],2.6),([t[k] for t in X.PL['tyroliennes'] for k in('de','a')],3),(X.PL['helis'],9)):
            for q in L:
                q=q if isinstance(q,(list,tuple)) else q.get('p') or [q.get('x',9e5),q.get('y',9e5)]
                if math.hypot(q[0]-cx,q[1]-cy)<R*1.5 and not(len(q)>2 and r<2 and q[2]>X.sol(*q[:2])+2.2): G.append(Point(q[:2]).buffer(r))
        A=sh.STRtree(G);w=np.hypot(bp[:,0]-cx,bp[:,1]-cy)<R*1.6;PT=sh.STRtree(sh.points(bp[w]));K=li[w[li[:,0]]&w[li[:,1]]];LI=sh.STRtree(sh.linestrings(np.stack([bp[K[:,0]],bp[K[:,1]]],1)));mis=[]
        def case(I,x,y,vide):
            u,v=(x-cx)*c0+(y-cy)*s0,-(x-cx)*s0+(y-cy)*c0;i,j=int((R-v)*5),int((u+R)*5);return I[i,j] if 0<=i<len(I) and 0<=j<len(I) else vide
        def va(n,x,y,t,e,o):
            """(boite, z, liens coupes) ou la raison du refus"""
            p=boite(n,x,y,t,e,.2)
            k=A.query(p,'intersects')
            if len(k): return 'contre '+(NG[k[0]] if k[0]<len(NG) else 'porte ou coffre')
            if any(p.intersects(q) for q in mis): return 'contre les notres'
            a,b=X.DI[n][:2];g=math.radians(t);nu,nv=max(3,int((b[0]-a[0])*e/.35)+2),max(3,int((b[1]-a[1])*e/.35)+2);H=[]
            for i in np.linspace(a[0]*e-.2,b[0]*e+.2,nu):
                for j in np.linspace(a[1]*e-.2,b[1]*e+.2,nv):
                    X_,Y_=x+i*math.cos(g)-j*math.sin(g),y+i*math.sin(g)+j*math.cos(g)
                    if case(mur,X_,Y_,False): return 'mur'
                    H.append((X_,Y_))
            if not o.get('n') and len(PT.query(p.buffer(.45),'intersects')): return 'point de bot'
            if any(X.route(*q)[0]<.4 or X.eau(*q) for q in H[::max(1,len(H)//9)]): return 'voie ou eau'
            Z=[X.sol(*q)+case(ap,*q,0.) for q in H[::max(1,len(H)//25)]+[H[0],H[-1],H[nv-1],H[-nv]]];haut=(b[2]-a[2])*e;L=max(b[0]-a[0],b[1]-a[1])*e
            if max(Z)-min(Z)>(.55 if L>4 else .4 if L>2.4 else .3): return 'pente'
            return p,min(Z),len(LI.query(p.buffer(.1),'intersects')) if haut>.42 else 0
        for nm,u,v,cs,items,*o in T[nom]:
            o=o[0] if o else {};g=o.get('g',4);P=sorted((math.hypot(i,j),i,j) for i in np.arange(-g,g+.1,.75) for j in np.arange(-g,g+.1,.75) if math.hypot(i,j)<=g);P=[(d+k,i,j,w) for d,i,j in P for k,w in enumerate([cs]+o.get('ou',[]))];P.sort();best=None;pq={}
            for d,i,j,cs in P:
                if best and best[0]<=d: break
                L=[];cu=0;c,s=math.cos(math.radians(cs)),math.sin(math.radians(cs))
                for n,du,dv,a,*k in sorted(items,key=lambda q:-X.rayon(q[0])):
                    U,W=u+i+du*c-dv*s,v+j+du*s+dv*c;x,y=cx+U*c0-W*s0,cy+U*s0+W*c0;t=(a+cs+cap+(90 if n.startswith(DEV) else 0))%360;e=k[0].get('s',1) if k else 1;r=va(n,x,y,t,e,o)
                    if isinstance(r,str): pq[n+' '+r]=pq.get(n+' '+r,0)+1;break
                    L.append((n,x,y,t,r,e));cu+=r[2]
                else:
                    if cu<=o.get('c',0) and(best is None or d+1.5*cu<best[0]): best=(d+1.5*cu,L,cu,d)
                    elif cu>o.get('c',0): pq['liens']=pq.get('liens',0)+1
            if not best: X.refus.append((nom,nm,sorted(pq.items(),key=lambda q:-q[1])[:3]));continue
            for n,x,y,t,r,e in best[1]: X.met(n,x,y,t,0,e,True,r[1]);mis.append(r[0])
            X.sort2.append((nom,nm,len(best[1]),best[2],round(best[3],1)))
