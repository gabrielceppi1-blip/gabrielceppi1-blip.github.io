"""filtre4.py : avant -> p1, modele par modele : un solide qui n'est pas mieux ou qui gene revient a celui d'avant (nuit/collisions). -> livre/{cols,retailles}.json, ecarte.json"""
import json,math,os,collections as c
from marche import KIT,INST,rayon
NU=os.path.realpath('../../nuit/collisions')+'/';A,B=[json.load(open(f'marche_{n}.json')) for n in('avant','p1')];g=lambda f:json.load(open(f));C1,C0,R1,R0=g('col/cols.json'),g(NU+'cols.json'),g('col/retailles.json'),g(NU+'retailles.json')
L={n for n in C1 if C1[n]!=C0.get(n)};T={n for n in R1 if R1[n]!=R0.get(n) and n not in L};N=L|T
def tab(J): i,t=c.Counter(),c.Counter();[i.update({r[1]:r[0]}) for r in J['invisibles']+J['mouvants']];[t.update({r[1]:r[0]}) for r in J['traverses']];return i,t
(i0,t0),(i1,t1)=tab(A),tab(B);l0={l[5] for l in A['liens_barres']};mal={l[0]:'barre un chemin de bot' for l in B['liens_barres'] if l[5] not in l0}
def neufs(k,d): return [p for p in B[k] if not any(math.dist(p[:2],q[:2])<d and (len(q)<3 or abs(p[2]-q[2])<1.5) for q in A[k])]
co=neufs('sans_sortie',1.2);vi=neufs('vide',3)
for p in co+vi:
    w=[(rayon(n),n) for n in N for q in INST[n] if math.hypot(q[0]-p[0],q[1]-p[1])<rayon(n)*(q[4] if len(q)>4 and q[4] else 1)+.6]
    if w: mal[min(w)[1]]='nouveau point sans sortie %s'%[round(v,1) for v in p[:3]]
mal.update({n:'on ne sort plus a pied' for n,v in json.load(open('scelles.json')).items() if any(g[3]==0 for g in v[3])})
for n in N:
    if n in mal or n.startswith('mt_bouche'): continue
    if i1[n]+5*t1[n]>i0[n]+5*t0[n]+1.5 or i1[n]>i0[n]+1: mal[n]=f'pire : contacts {i0[n]} -> {i1[n]}, faces {t0[n]:.1f} -> {t1[n]:.1f}'
    elif n in T and i1[n]==i0[n] and t1[n]>=t0[n]-.1: mal[n]='rien de gagne'
bon=N-set(mal)
for n in N-bon:
    for a,b in((C1,C0),(R1,R0)):
        a.pop(n,None)
        if n in b: a[n]=b[n]
os.makedirs('livre',exist_ok=True)
for f,o in(('cols',C1),('retailles',R1)): json.dump(o,open(f'livre/{f}.json','w'),separators=(',',':'))
json.dump({n:mal[n] for n in N-bon},open('ecarte.json','w'),indent=0);s=lambda C,K:round(sum(C[k] for k in K),1)
print('simples gardes',len(L&bon),'sur',len(L),'; retailles gardees',len(T&bon),'sur',len(T),c.Counter(mal[n].split(' :')[0].split(' [')[0] for n in N-bon))
print('gardes : contacts',s(i0,bon),'->',s(i1,bon),'; faces m2',s(t0,bon),'->',s(t1,bon),'| ecartes : contacts',s(i0,N-bon),'->',s(i1,N-bon),'; faces',s(t0,N-bon),'->',s(t1,N-bon))
print('RESEAU',i0['RESEAU'],'->',i1['RESEAU'],'| carte essayee : contacts',sum(i0.values()),'->',sum(i1.values()),'endroits',len(A['invisibles']),'->',len(B['invisibles']),'; faces m2',round(sum(t0.values())),'->',round(sum(t1.values())))
print('sans sortie',len(A['sans_sortie']),'->',len(B['sans_sortie']),'neufs',[[round(v,1) for v in p[:4]] for p in co[:6]],'; vide',len(A['vide']),'->',len(B['vide']),vi[:4],'; chemins',len(A['liens_barres']),'->',len(B['liens_barres']),c.Counter(l[0] for l in B['liens_barres'] if l[5] not in l0).most_common(6))
X=N-bon;mv=sum(r[0] for r in A['mouvants']);nb=sum(l[0] in X for l in B['liens_barres'] if l[5] not in l0);print('ESTIME livre : contacts hors manege',sum(i0.values())-mv,'->',sum((i0 if n in X else i1)[n] for n in {*i0,*i1})-sum(r[0] for r in B['mouvants']),'; faces m2',round(sum(t0.values())),'->',round(sum((t0 if n in X else t1)[n] for n in {*t0,*t1})),'; chemins neufs barres par des ecartes',nb,'autres',sum(l[5] not in l0 for l in B['liens_barres'])-nb,'repares',sum(l not in {m[5] for m in B['liens_barres']} for l in l0));print('reste contacts',[(k,v) for k,v in i1.most_common(22)]);print('reste faces',[(k,round(v,1)) for k,v in t1.most_common(26)]);print('ecartes',list({n:mal[n] for n in N-bon}.items())[:12])
