"""raccord.py : apres reseau.py, avant prep.py. (1) la boucle du rail rejoint la gare sans coude ; (2) plus de crochet au bout des routes. Part toujours de neuf_avant_raccord.json."""
import json,numpy as np
def her(a,ta,b,tb):
    L=np.hypot(*(b-a));u=np.linspace(0,1,max(4,int(L/2)))[:,None];ta=ta/np.hypot(*ta)*L;tb=tb/np.hypot(*tb)*L
    return (2*u**3-3*u**2+1)*a+(u**3-2*u**2+u)*ta+(3*u**2-2*u**3)*b+(u**3-u**2)*tb
def ang(u,v): return abs(np.degrees(np.arctan2(u[0]*v[1]-u[1]*v[0],u@v)))
def pire(p,k=3):
    t=np.diff(p,axis=0);return max([ang(t[i],t[i+k]) for i in range(len(t)-k)]+[0])
V=json.load(open('neuf_avant_raccord.json'));g=np.load('rail_gare_avant.npy');C,E=18,14                    # m ôtés dans la gare, points (2 m) ôtés dehors
for w in V:      # p27 (sud de CENT-MARCHES) arrivait sur le pont de l'autoroute : elle la rejoint 15 m avant
    if w['nom']=='p27': w['pts']=her(np.array([-81.2,-130.7]),np.array([-.45,-.9]),np.array([-107.4,-151.]),np.array([-.4,-.92])).round(2).tolist()
for w in V:
    p=np.array(w['pts'],float)
    if w['genre']=='rail':
        d=g[C:len(g)-C];a=her(d[-1],d[-1]-d[-9],p[E],p[E+4]-p[E]);b=her(p[-1-E],p[-1-E]-p[-5-E],d[0],d[8]-d[0]);print('rail avant',round(pire(p)),'apres',end=' ')
        n=np.concatenate([a[:-1],p[E:len(p)-E],b[1:]]);tout=np.concatenate([d,n[1:-1:1]]);print(round(pire(n)),'; ecart max a la gare',round(max(np.hypot(*(g-q).T).min() for q in np.concatenate([a[:C//2],b[-C//2:]])),2),'m')
        w['pts']=n.round(2).tolist();np.save('rail_gare.npy',d);continue
    def bout(q):
        k=0
        while len(q)>6 and k<4 and ang(q[-1]-q[-2],q[-3]-q[-5] if ang(q[-2]-q[-3],q[-4]-q[-5])>60 else q[-2]-q[-4])>55: q=q[:-1];k+=1
        return q,k
    q,k=bout(p);q,j=bout(q[::-1]);q=q[::-1]
    if k or j: print('%-14s fin -%d debut -%d  pire coude %3.0f -> %3.0f'%(w['nom'],k,j,pire(p),pire(q)));w['pts']=q.round(2).tolist()
if __name__=="__main__": json.dump(V,open('neuf.json','w'))
print('restent > 55 :',[(w['nom'],round(pire(np.array(w['pts'],float)))) for w in V if pire(np.array(w['pts'],float))>55])
