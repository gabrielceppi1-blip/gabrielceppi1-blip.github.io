import sys; sys.argv=['x']
exec(open('/tmp/claude-0/s/676820219990/scratchpad/v2/menage/outils/juge.py').read().split("if __name__")[0])
mats={};qui=collections.defaultdict(set);pk=collections.defaultdict(list)
for p,j in packs.items():
    for n,m in j['mats'].items(): mats[n]=m; pk[n].append(p)
    for n,a in j['assets'].items():
        for l in a['parts'].values():
            for q in l:
                if 'm' in q: qui[q['m']].add(n)
vu=V['M']|V['B']
U=[n for n in mats if n not in vu]; pics=lambda m:[m[k] for k in ('couleur','relief','rugosite_metal') if k in m]
util=collections.Counter()
for n in mats:
    if n not in U:
        for f in pics(mats[n]): util[f]+=1
lib=collections.defaultdict(list)
for n in U:
    for f in pics(mats[n]):
        if f not in util and f in T: lib[f].append(n)
print('matières',len(mats),'jamais demandées',len(U),'images seules à elles',len(lib),round(sum(T[f][0] for f in lib)/1e6,2),'Mo')
L=sorted(U,key=lambda n:-sum(T.get(f,[0])[0] for f in pics(mats[n]) if f in lib))
for n in L: print(round(sum(T.get(f,[0])[0] for f in pics(mats[n]) if f in lib)/1e3),'Ko',n,'|',pk[n],'|',' '.join(sorted(qui[n]))[:120], '| dit' if n in code else '')
# doubled names of matters in two packs
D=[(n,p) for n,p in pk.items() if len(p)>1]; print('matières en deux paquets',len(D))
# different definitions: the last wins, the pictures of the first are then dead
perdus=collections.Counter()
allu=set()
for n,m in mats.items(): allu|=set(pics(m))
for p,j in packs.items():
    for n,m in j['mats'].items():
        for f in pics(m):
            if f not in allu and f in T: perdus[f]=T[f][0]; 
print('images de matières remplacées',len(perdus),sum(perdus.values())/1e6,list(perdus)[:20])
