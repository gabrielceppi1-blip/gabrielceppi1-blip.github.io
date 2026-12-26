import sys; sys.argv=['x']
exec(open('/tmp/claude-0/s/676820219990/scratchpad/v2/menage/outils/juge.py').read().split("if __name__")[0])
import numpy as np, zlib
tot=0
for p,j in packs.items():
    f=P+p+'.bin'
    if not os.path.exists(f): print('pas de bin',p); continue
    b=np.fromfile(f,np.uint8); c=np.zeros(len(b)+16,bool)
    U=collections.Counter()
    for n,a in j['assets'].items():
        def r(o,l): c[o:o+l]=True; U[n]+=l
        for l in a['parts'].values():
            for q in l:
                if 'p' not in q: continue
                r(q['p'],q['n']*8); r(q['r'],q['n']*4); r(q['u'],q['n']*8); r(q['x'],q['i']*(4 if q.get('w') else 2))
                if 'l' in q: r(q['l'],q['n']*8)
                if 'k' in q: r(q['k'],q['n']*4)
        if isinstance(a.get('col'),dict) and a['col'].get('n'): r(a['col']['p'],a['col']['n']*36)
        g=a.get('garni')
        if g and g.get('k',-1)>=0:
            k=0
            for it in g['l']:
                q=last.get(it[0]); 
                if q:
                    for pp in packs[q]['assets'][it[0]]['parts']['near']: k+=pp['n']*3
            r(g['k'],k)
    c=c[:len(b)]; h=int((~c).sum()); z=len(zlib.compress(b[~c].tobytes(),9)) if h else 0; tot+=z
    print(p,'octets',len(b),'page',T[p+'.bin'][0],'trous',h,'(serrés',z,')','gros:',' '.join(f'{n}:{v//1000}' for n,v in U.most_common(9)))
print('trous serrés',tot/1e6)
