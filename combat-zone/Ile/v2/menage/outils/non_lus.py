import sys; sys.argv=['x']
exec(open('/tmp/claude-0/s/676820219990/scratchpad/v2/menage/outils/juge.py').read().split("if __name__")[0])
N=[n for n in T if n not in V['L']]; print('lus',len(V['L']&set(T)),'jamais lus',len(N),round(sum(T[n][0] for n in N)/1e6,1))
G=collections.defaultdict(list)
for n in N: G[re.split(r'[_.]',n)[0] if not n.endswith('.mp3') else 'mp3'].append(n)
for k,l in sorted(G.items(),key=lambda x:-sum(T[n][0] for n in x[1])): print(k,len(l),round(sum(T[n][0] for n in l)/1e6,2),' '.join(f'{n}:{T[n][0]//1000}' for n in sorted(l,key=lambda n:-T[n][0]))[:700])
