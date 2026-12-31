"""vues_objets.py <pret> nom[:i[:recul]] … : points de vue libres devant des objets poses (format VUES)"""
import sys,json,math,numpy as np
P=sys.argv[1].rstrip('/')+'/';C=json.load(open(P+'m2_carte.json'));K=json.load(open(P+'m2_paquets.json'));T={};O=[]
def taille(n):
    if n in T: return T[n]
    f=(K.get(n) or [None])[0];t=None
    try: t=json.load(open(P+f+'.json'))['assets'][n].get('taille')
    except Exception: pass
    T[n]=t;return t
for n,L in C['inst'].items():
    t=taille(n) if not n.startswith(('buisson','souche')) else None
    r=(1.2 if n.startswith(('arbre','sapin')) else 1. if t is None else None)
    for q in L: O.append((q[0],q[1],r if r else max(.6,.5*min(t[3]-t[0],t[4]-t[1])),0 if r else .5*max(t[3]-t[0],t[4]-t[1]),math.radians(q[3]) if not r else 0,(t or [0,0,0,1,1,1])[5] if not r else 5,(t or [0]*6)[3]-(t or [0]*6)[0] if t else 1,n))
o=[]
for a in sys.argv[2:]:
    p=a.split(':');n=p[0];i=int(p[1]) if len(p)>1 else 0;q=C['inst'][n][i];t=taille(n);S=max(t[3]-t[0],t[4]-t[1]);rec=float(p[2]) if len(p)>2 else S*.75+4.5;best=None
    for k in range(24):
        g=math.radians(q[3]+(35 if k%2 else -35)+(k//2)*15*(1 if k%4<2 else -1));cx,cy=q[0]+rec*math.cos(g),q[1]+rec*math.sin(g);c=0
        for x,y,r,l,w,h,_,m in O:
            if abs(x-cx)>40 or abs(y-cy)>40 or (x==q[0] and y==q[1]) or h<.8: continue
            for f in(0,.25,.5,.75):
                X,Y=cx+(q[0]-cx)*f,cy+(q[1]-cy)*f;u=(X-x)*math.cos(w)+(Y-y)*math.sin(w);v=-(X-x)*math.sin(w)+(Y-y)*math.cos(w);e=math.hypot(max(abs(u)-max(l,r),0),max(abs(v)-r,0)) if l else max(math.hypot(u,v)-r,0);c+=(e<.6)*(3 if f==0 else 1)
        c+=k*.05
        if best is None or c<best[0]: best=(c,cx,cy)
    o.append('%s_%d|11|clair|%.1f,%.1f|%.1f,%.1f,%.1f'%(n.replace('entrepot_',''),i,best[1],best[2],q[0],q[1],max(1.2,min(t[5]*.45,5))));print(a,round(best[0],2),file=sys.stderr)
print(';'.join(o))
