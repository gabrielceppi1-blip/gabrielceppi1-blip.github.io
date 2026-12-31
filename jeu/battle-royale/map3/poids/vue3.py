import pickle;from base import *;import collections,motifs,re
A,DE,M,dbl,U,JS=pickle.load(open(D+'g.pkl','rb'))
per=collections.defaultdict(list)
for n in A: per[DE[n]].append(n)
inst=set(json.loads(lire('m2_placements.json'))['inst'])
cl=collections.Counter();det=collections.defaultdict(list)
for b,L in per.items():
    if b+'.bin' not in E or b.startswith('m2p'): continue
    z=E[b+'.bin'][1]/1e6
    c={x for n in L for x in U.get(n,()) if x.startswith('carte')};br=[n for n in L if n in inst]
    k='petites maps' if c else 'BR seul' if br else 'code seul'
    if c and br: k='petites maps+BR'
    cl[k]+=z
    ev=collections.Counter(x for n in L for x in U.get(n,()) if not x.startswith('json:m2_'))
    det[k].append((round(z,2),b,len(L),len(br),[(x,v) for x,v in ev.most_common(4)]))
print({k:round(v,1) for k,v in cl.items()})
for k in('code seul','BR seul','petites maps+BR'):
    print('##',k,len(det[k]))
    d=sorted(det[k],key=lambda r:-r[0])
    g=collections.defaultdict(lambda:[0,0,None])
    for r in d:
        f=re.sub(r'(_[a-z]{3})?_\d+$','',r[1]);g[f][0]+=r[0];g[f][1]+=1;g[f][2]=g[f][2] or r
    for f,(z,n,r) in sorted(g.items(),key=lambda x:-x[1][0])[:32 if k!='petites maps+BR' else 12]: print(round(z,1),f,n,r[1:4],str(r[4])[:170])
