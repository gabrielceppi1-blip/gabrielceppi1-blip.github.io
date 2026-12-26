import sys; sys.argv=['x']
exec(open('/tmp/claude-0/s/676820219990/scratchpad/v2/menage/outils/juge.py').read().split("if __name__")[0])
allj=''.join(open(P+f,encoding='utf8').read() for f in os.listdir(P) if f.endswith('.json'))
D=[]
for n in sorted(T):
    if n in V['L'] or n.endswith('.mp3'): continue
    if n in code or n in allj: continue
    D.append(n)
print(len(D),round(sum(T[n][0] for n in D)/1e6,2),'Mo ni lus, ni écrits en entier quelque part'); G=collections.defaultdict(list)
for n in D: G[re.match(r'[a-z]+_?[a-z]*',n)[0]].append(n)
for k,l in sorted(G.items(),key=lambda x:-sum(T[n][0] for n in x[1])): print(k,len(l),round(sum(T[n][0] for n in l)/1e6,2),' '.join(l)[:900])
