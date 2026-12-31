"""pose_chantiers.py : les cours de tables_ch.py. Chaque objet glisse de 1,5 m au plus vers une place ou RIEN ne le gene (boites des objets, murs cuits, portes, coffres, voies, acces, eau, pente, points de bots) ; sinon il est saute et note dans X.refus."""
import os,sys,json,math,numpy as np;sys.path.append('/tmp/claude-0/s/676820219990/scratchpad/equipes/port29/pylib')
import shapely as sh
from shapely.geometry import Polygon,Point,LineString
from tables_ch import COURS,PIECES
D=os.path.dirname(os.path.abspath(__file__))+'/';VEG=('arbre','sapin','buisson','rocher','souche','ca_buisson','fleur');MOU=('dt_feuilles','dt_tapis','dt_herbe','dt_lierre','herbe');DEV=('rp_','nu_','ch_','ba_','gf_camion_pizza')
def boite(X,n,x,y,t,e=1,m=0):
    a,b=X.DI[n][:2];g=math.radians(t);c,s=math.cos(g),math.sin(g);return Polygon([(x+i*c-j*s,y+i*s+j*c) for i,j in((a[0]*e-m,a[1]*e-m),(b[0]*e+m,a[1]*e-m),(b[0]*e+m,b[1]*e+m),(a[0]*e-m,b[1]*e+m))])
def gene(X,pres=lambda x,y:True):
    """ce qu'un objet ne doit pas gener et qui n'est pas un objet : portes, coffres, magasins, vehicules, helicos, tyroliennes"""
    G=[]
    for n,P in X.PL['portes_m'].items():
        for q in X.C['inst'].get(n,[]):
            g=math.radians(q[3])
            for a,b,o,*_ in P:
                w={'n':(0,1),'s':(0,-1),'e':(1,0),'w':(-1,0)}[o];a+=w[0]*1.4;b+=w[1]*1.4;x,y=q[0]+a*math.cos(g)-b*math.sin(g),q[1]+a*math.sin(g)+b*math.cos(g)
                if pres(x,y): G.append((Point(x,y).buffer(1.6),'porte'))
    for L,r in((X.C['coffres'],1.3),(X.PL['coffres_fixes'],1.3),(X.PL['shops'],3.5),([v[1:3] for v in X.PL['vehicules']],2.6),(X.PL['helis'],9),([t[k] for t in X.PL['tyroliennes'] for k in('de','a')],3)):
        for q in L:
            q=q if isinstance(q,(list,tuple)) else q.get('p') or [q.get('x',9e5),q.get('y',9e5)]
            if pres(q[0],q[1]): G.append((Point(q[:2]).buffer(r),'coffre ou vehicule'))
    return G
def pose(X):
    for f in('../modeles2/dims_nu.json','kit/dims_ch.json'):
        if os.path.exists(D+f): X.DI.update({n:v for n,v in json.load(open(D+f)).items() if n not in X.DI})
    bo=lambda *a:boite(X,*a)
    CC=[(c,boite_c(c)) for c in COURS];tout=sh.union_all([p.buffer(8) for _,p in CC]);sh.prepare(tout);pres=lambda x,y:tout.contains(Point(x,y));cour=sh.union_all([p.buffer(5.5) for _,p in CC])
    AC=[LineString(a['pts']).buffer(a['l']/2+.5) for a in json.load(open(D+'acces.json'))];vert=sh.union_all([cour]+AC);sh.prepare(vert);ote=0
    for I in(X.C['inst'],X.PL['inst']):      # arbres, buissons et rochers des cours et des acces : enterres, jamais effaces
        for n,l in I.items():
            if n.startswith(VEG):
                for q,k in zip(l,sh.contains_xy(vert,np.array([q[:2] for q in l],float).reshape(-1,2))):
                    if k and q[2]>-100: q[2]=-500.;ote+=1
    G=list(AC);NG=['acces']*len(AC);bat={}
    for n,l in list(X.C['inst'].items())+[(b['n'],[(b['x'],b['y'],X.sol(b['x'],b['y']),b['tour'])]) for b in X.C['bat']]:
        if n.startswith(MOU+VEG) or 'fils' in n or 'guirlande' in n or n not in X.DI: continue
        r=X.rayon(n)
        for q in l:
            if q[2]<-100 or n.endswith('_sol') or not n.startswith('entrepot') and q[2]+X.DI[n][0][2]>X.sol(q[0],q[1])+2.4: continue
            p=bo(n,q[0],q[1],q[3],(q[4] if len(q)>4 else 1) or 1)
            if p.intersects(tout): G.append(p);NG.append(n)
    for g,n in gene(X,pres): G.append(g);NG.append(n)
    A=sh.STRtree(G);bp=np.array([p[:2] for p in X.PL['bots']['points']]);PT=sh.STRtree(sh.points(bp));li=np.array(X.PL['bots']['liens'])[:,:2].astype(int);w=sh.contains_xy(tout,bp);K=li[w[li[:,0]]|w[li[:,1]]];LI=sh.STRtree(sh.linestrings(np.stack([bp[K[:,0]],bp[K[:,1]]],1)));mis=[];coupes=set();X.bilan={}
    def choix(m):
        for o in m.split('|'):
            i=max(o.find('@'),o.find('~'));n=o[:i] if i>0 else o
            if n in X.DI: return n,(o[i] if i>0 else '@'),float(o[i+1:]) if i>0 else 0.
        return None,'',0
    def va(n,x,y,t,e,dessus):
        p=bo(n,x,y,t,e,.12);k=A.query(p,'intersects')
        if len(k): return 'contre '+NG[k[0]]
        if not dessus and mis and sh.intersects(np.array(mis),bo(n,x,y,t,e,.03)).any(): return 'contre les notres'
        if not dessus and len(PT.query(p.buffer(.4),'intersects')): return 'point de bot'
        Q=[(p.centroid.x,p.centroid.y)]+list(p.exterior.coords)[:4]
        if any(X.route(*q)[0]<.4 or X.eau(*q) for q in Q): return 'voie ou eau'
        Z=[X.sol(*q) for q in Q]
        return 'pente' if max(Z)-min(Z)>.6 else (p,min(Z))
    GL=sorted(((math.hypot(i,j),i,j) for i in np.arange(-1.5,1.6,.3) for j in np.arange(-.9,1,.3)))
    for c,_ in CC:
        nom,cx,cy,cap=c[:4];g=math.radians(cap);ok=0
        for m,u,v,*o in PIECES[nom]:
            o=o[0] if o else {};n,s,a=choix(m)
            if not n: X.refus.append((nom,m,'modele absent'));continue
            e=o.get('s',1);d0,d1=X.DI[n][:2];t=(a+cap+(90 if s=='@' and n.startswith(DEV) or s=='~' and d1[1]-d0[1]>d1[0]-d0[0] else 0))%360;r=''
            haut=(d1[2]-d0[2])*e>.42 and not o.get('dessus');best=None
            for d,i,j in GL:      # la place la plus proche qui coupe le moins de chemins de bots
                if best and best[0]<=d: break
                x,y=cx+(u+i)*math.cos(g)-(v+j)*math.sin(g),cy+(u+i)*math.sin(g)+(v+j)*math.cos(g);r=va(n,x,y,t,e,o.get('dessus'))
                if isinstance(r,str): continue
                k=d+.5*len(set(LI.query(r[0],'intersects').tolist())-coupes)*haut
                if best is None or k<best[0]: best=(k,x,y,r)
            if not best: X.refus.append((nom,n,r));continue
            _,x,y,r=best
            p,z=r;z-=max(0,d0[2])*e;X.met(n,x,y,t,0,e,True,z);mis.append(bo(n,x,y,t,e));ok+=1;coupes|=set(LI.query(p,'intersects').tolist()) if haut else set()
            for h in o.get('pile',[]):
                q,s2,a2=choix(h);z+=X.DI[n][1][2]*e;t2=t if s2=='@' and a2==0 else (a2+cap+(90 if s2=='@' and q.startswith(DEV) else 0))%360;z-=X.DI[q][0][2];X.met(q,x,y,t2,0,1,True,z);n,e=q,1;ok+=1
        X.bilan[nom]=ok
    reste=np.setdiff1d(np.arange(len(K)),list(coupes));t=np.bincount(K.ravel(),minlength=len(bp))-np.bincount(K[reste].ravel(),minlength=len(bp));deg=np.bincount(li.ravel(),minlength=len(bp));X.bots=(len(coupes),int(((deg-t<=0)&(t>0)).sum()));print('CHANTIERS',X.bilan,'verts enterres',ote//2,'liens de bots coupes',X.bots[0],'points isoles',X.bots[1])
    X.liens_cours=K[sorted(coupes)].tolist();import suite_ch;suite_ch.pose(X)
def boite_c(c):
    g=math.radians(c[3]);a,b=math.cos(g),math.sin(g);return Polygon([(c[1]+u*a-v*b,c[2]+u*b+v*a) for u,v in((-c[4]/2,-c[5]/2),(c[4]/2,-c[5]/2),(c[4]/2,c[5]/2),(-c[4]/2,c[5]/2))])
