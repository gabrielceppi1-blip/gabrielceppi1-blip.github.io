"""filtre.py : ne garde dans col/retailles.json que les modeles dont l'essai PROUVE le progres (avant -> p1), modele par modele ; dit les nombres. Le reste va dans ecarte.json."""
import json,math,sys,collections as c
from marche import KIT,INST,rayon
A,B=[json.load(open(f'marche_{n}.json')) for n in('avant','p1')];RT=json.load(open('col/retailles.json'))
def tab(J): i,t=c.Counter(),c.Counter();[i.update({r[1]:r[0]}) for r in J['invisibles']+J['mouvants']];[t.update({r[1]:r[0]}) for r in J['traverses']];return i,t
(i0,t0),(i1,t1)=tab(A),tab(B);l0={l[5] for l in A['liens_barres']};mal={}
for l in B['liens_barres']:
    if l[5] not in l0: mal[l[0]]='barre un chemin de bot'
def neufs(k,d): return [p for p in B[k] if not any(math.dist(p[:2],q[:2])<d and (len(q)<3 or abs(p[2]-q[2])<1.5) for q in A[k])]
co=neufs('sans_sortie',1.2);vi=neufs('vide',3)
for p in co+vi:
    w=[(rayon(n),n) for n in RT for q in INST[n] if math.hypot(q[0]-p[0],q[1]-p[1])<rayon(n)*(q[4] if len(q)>4 and q[4] else 1)+.6]
    if w: mal[min(w)[1]]='nouveau point sans sortie %s'%[round(v,1) for v in p[:3]]
for n in RT:
    if n in mal: continue
    if i1[n]>i0[n] or t1[n]>t0[n]+.3: mal[n]=f'pire : contacts {i0[n]} -> {i1[n]}, faces {t0[n]:.1f} -> {t1[n]:.1f}'
    elif i1[n]==i0[n] and t1[n]>=t0[n]-.1: mal[n]='rien de gagne'
bon={n:v for n,v in RT.items() if n not in mal};json.dump({n:[mal[n],i0[n],i1[n],round(t0[n],1),round(t1[n],1)] for n in RT if n in mal},open('ecarte.json','w'));json.dump(bon,open('col/retailles.json','w'),separators=(',',':'))
s=lambda C,K:round(sum(C[k] for k in K),1)
print('gardes',len(bon),'ecartes',len(RT)-len(bon),c.Counter(v.split(' :')[0].split(' [')[0] for n,v in mal.items() if n in RT))
print('modeles gardes : contacts invisibles',s(i0,bon),'->',s(i1,bon),'; faces traversees m2',s(t0,bon),'->',s(t1,bon));print('toute la map : contacts',sum(i0.values()),'->',sum(i1.values()),'endroits',len(A['invisibles']),'->',len(B['invisibles']),'; RESEAU',i0['RESEAU'],'->',i1['RESEAU'],'; faces',len(A['traverses']),'->',len(B['traverses']),round(sum(t0.values())),'->',round(sum(t1.values())),'m2')
print('sans sortie',len(A['sans_sortie']),'->',len(B['sans_sortie']),'neufs',len(co),[[round(v,1) for v in p[:5]] for p in co[:5]],'; vide',len(A['vide']),'->',len(B['vide']),'neufs',vi[:4],'; chemins barres',len(A['liens_barres']),'->',len(B['liens_barres']),'neufs',[(l[0],l[1:4]) for l in B['liens_barres'] if l[5] not in l0][:6]);print('reste',[(k,v,round(t1[k],1)) for k,v in i1.most_common(16)])
