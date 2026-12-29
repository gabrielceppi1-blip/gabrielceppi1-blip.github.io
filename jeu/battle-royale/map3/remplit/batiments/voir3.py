exec(open('voir2.py').read().split("ks=Counter()")[0])
print('D',[k for k in D][12:], )
import re
A=lambda n:KIT[n][1]['assets'][n]
for k in('battants','meubles','vie','dedans'):
    l=[n for n in C['inst'] if n.startswith('entrepot') and k in A(n) and A(n)[k]];print(k,len(l),l[:6],str(A(l[0])[k])[:300] if l else '')
s=sorted(((A(n)['taille'][3]-A(n)['taille'][0])*(A(n)['taille'][4]-A(n)['taille'][1]),n,[round(v) for v in A(n)['taille']],A(n)['col']['n']) for n in C['inst'] if n.startswith('entrepot'));print(s[-12:])
DI=json.load(open(S+'plein/dims.json'));DR=json.load(open(S+'remplit/modeles/dims_rp.json'))
import collections
def tri(n):
    if n not in KIT: return -1
    P=A(n)['parts'];P=P.get('near') or P.get('pres') or next(iter(P.values()));return sum(k['i'] for k in P)//3
if __name__=='__main__':
    noms=[n for n in DI if not n.startswith(('entrepot','arbre','sapin','auto','immeuble','maison'))]
    g=collections.defaultdict(list)
    for n in noms: g[n.split('_')[0]].append(n)
    print({k:len(v) for k,v in g.items()})
    pos={n:len(v) for n,v in C['inst'].items()}
    json.dump({n:[tri(n),pos.get(n,0),[round(b-a,2) for a,b in zip(*DI[n][:2])] if n in DI else None] for n in list(DI)+list(DR) },open('info.json','w'))
