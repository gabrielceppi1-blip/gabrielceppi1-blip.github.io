from base import *
import collections,re
pl=json.loads(lire('m2_placements.json'));MM=json.loads(lire('m2_modeles.json'))
print('ou',list(MM['ou'].items())[:3]);print('mats',list(MM['mats'].items())[:2])
A={}
for n,Q in MM['paquets'].items():
    for k,a in Q['assets'].items(): A[k]=(n,a)
inst=set(pl['inst']);print('m2 modeles',len(A),'poses',len(inst&set(A)),'poses hors m2p',len(inst-set(A)),'m2p pas poses',len(set(A)-inst))
print([k for k in inst-set(A)][:12])
def taille(a):
    from sys import path
    s=0
    for P in a['parts'].values():
        for p in P:
            n=p.get('n',0)
            for k,l in(('p',8),('r',4),('u',8),('c',4),('k',4),('l',8)):
                if isinstance(p.get(k),int): s+=n*l
            if isinstance(p.get('x'),int): s+=p.get('i',0)*(4 if p.get('w') else 2)
    return s
d=collections.defaultdict(lambda:[0,0,0,0])
for k,(n,a) in A.items():
    t=taille(a);d[n][0]+=t;d[n][2]+=1
    if k not in inst: d[n][1]+=t;d[n][3]+=1
r=sorted(d.items(),key=lambda x:-x[1][1]);print([(n,round(v[0]/1e6,1),round(v[1]/1e6,1),v[2],v[3]) for n,v in r[:14]])
print('brut mort m2p',sum(v[1] for v in d.values())/1e6,'sur',sum(v[0] for v in d.values())/1e6)
for n in('m2_jeu.json','m2_lieux.json','m2_carte.json','m2_murs.json','m2_reseau.json'):
    if n in E: x=json.loads(lire(n));print(n,E[n][1],[(k,type(v).__name__,len(v) if hasattr(v,'__len__') else v) for k,v in(x.items() if isinstance(x,dict) else [('liste',x)])][:14])
print([ (e[0],e[1]) for e in J['f'] if e[0].startswith('m2_')])
print({k:str(v)[:160] for k,v in pl.items() if k in('petits','quartiers','portes_m','coffres_m','butin_m','duel','shops')})
