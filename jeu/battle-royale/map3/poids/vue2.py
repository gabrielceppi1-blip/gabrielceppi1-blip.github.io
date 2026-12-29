import pickle;from base import *;import collections,motifs;from vue_t import taille
A,DE,M,dbl,U,JS=pickle.load(open(D+'g.pkl','rb'))
per=collections.defaultdict(list)
for n in A: per[DE[n]].append(n)
par_motif={n:motifs.par(n) for n in A if not U.get(n)}
viv={n for n in A if U.get(n) or par_motif.get(n)}
rows=[]
for b,L in per.items():
    if b+'.bin' not in E: continue
    T=sum(taille(A[n]) for n in L);m=[n for n in L if n not in viv];pm=[n for n in L if n in viv and not U.get(n)]
    fa=[n for n in L if U.get(n) and all(x.startswith('cle:') for x in U[n])]
    tm=sum(taille(A[n]) for n in m)/max(T,1)*E[b+'.bin'][1]/1e3
    rows.append((round(tm),b,E[b+'.bin'][1]//1000,len(L),len(m),len(pm),len(fa),m[:5]))
rows.sort(reverse=True);print('gain estimé Ko',sum(r[0] for r in rows))
for r in rows[:22]: print(*r)
print('double',len(dbl),collections.Counter((a,b) for _,a,b in dbl).most_common(20))
