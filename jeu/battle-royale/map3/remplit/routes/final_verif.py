import sys;sys.path.insert(0,'..')
from outil import *
import collections
A=json.load(open('base/m2_carte.json'))['inst'];X=Map('essai/pret','essai/data');e=lambda a,b:abs((a-b+180)%360-180);ang=lambda x,y:math.degrees(math.atan2(y,x))
Q=json.load(open('compte.json'))['carrefours'];mi=[]
for n,l in X.C['inst'].items():
    N=l[len(A.get(n,[])):]
    for q in N:
        if n not in X.DI: continue
        a,b=X.DI[n][:2]
        if n.startswith(('mo_','arbre')): P=[(0,0)]
        else: P=[(u,v) for u in np.linspace(a[0],b[0],5) for v in np.linspace(a[1],b[1],5)]
        c,s_=math.cos(math.radians(q[3])),math.sin(math.radians(q[3]));k=q[4]
        mi.append((min(X.route(q[0]+u*k*c-v*k*s_,q[1]+u*k*s_+v*k*c)[0] for u,v in P),n,round(q[0]),round(q[1])))
mi.sort();print('bord de route le plus proche',[(round(a,2),*b) for a,*b in mi[:6]],'sous 0,8 m :',sum(m[0]<.8 for m in mi),collections.Counter(m[1] for m in mi if m[0]<.8).most_common(6))
for n in('mo_stop','mo_feu'):
    for nom,L in(('chef',A.get(n,[])),('nous',X.C['inst'].get(n,[])[len(A.get(n,[])):])):
        o=[]
        for q in L:
            if q[2]<-100: continue
            d,c=min((math.hypot(q[0]-c[0],q[1]-c[1]),c) for c in Q)
            if d<16: o.append(round(e(q[3]-90,ang(q[0]-c[0],q[1]-c[1]))))
        print(n,nom,len(L),'ecart avec le cote exterieur (deg)',sorted(o)[:60])
tr=[(q[0],q[1]) for q in X.C['inst'].get('rp_tri_rang',[])+X.C['inst'].get('rp_tri_vert',[])];print('tri',[(round(a),round(b)) for a,b in tr])
print({n:[(round(q[0]),round(q[1])) for q in X.C['inst'].get(n,[])] for n in('rp_moissonneuse','rp_tracteur')})
print({k:len(v)-len([q for q in A.get(k,[])]) for k,v in X.C['inst'].items() if k in('mo_borne','mo_borne_j','mo_poubelle','mo_corbeille','mo_s_vitesse','mo_s_enfants','ca_abribus','ca_banc','ca_panneau')})
