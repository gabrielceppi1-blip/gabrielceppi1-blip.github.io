import sys; sys.argv=['x']
exec(open('/tmp/claude-0/s/676820219990/scratchpad/v2/menage/outils/juge.py').read().split("if __name__")[0])
import numpy as np
tot=collections.Counter(); R=[]
for p,j in packs.items():
    b=np.fromfile(P+p+'.bin',np.uint8)
    for n,a in j['assets'].items():
        for l,L in a['parts'].items():
            for q in L:
                if 'p' not in q: continue
                N=q['n']; cols=[b[q['p']:q['p']+N*8].reshape(N,8),b[q['r']:q['r']+N*4].reshape(N,4),b[q['u']:q['u']+N*8].reshape(N,8)]
                if 'l' in q: cols.append(b[q['l']:q['l']+N*8].reshape(N,8))
                if 'k' in q: cols.append(b[q['k']:q['k']+N*4].reshape(N,4))
                X=np.concatenate(cols,1); v=X.view([('',X.dtype)]*X.shape[1]).ravel() if False else np.ascontiguousarray(X).view(np.dtype((np.void,X.shape[1])))
                u=len(np.unique(v)); ix=b[q['x']:q['x']+q['i']*(4 if q.get('w') else 2)].view(np.uint32 if q.get('w') else np.uint16); s=len(np.unique(ix))
                tri=ix.reshape(-1,3); deg=int(((tri[:,0]==tri[:,1])|(tri[:,1]==tri[:,2])|(tri[:,0]==tri[:,2])).sum()); srt=np.sort(tri,1); dup=len(tri)-len(np.unique(srt,axis=0))
                g=(N-min(u,s))*X.shape[1]; tot[p]+=g; R.append((g,p,n,l,q['m'],N,u,s,q['i'],deg,dup))
print('à gagner brut',sum(tot.values())/1e6,tot.most_common(12)); R.sort(key=lambda r:-r[0])
for r in R[:14]: print(r)
print('triangles doubles',sum(r[10] for r in R),'plats',sum(r[9] for r in R),'sur',sum(r[8] for r in R)//3)
for q in sorted([r for r in R if r[2]=='centre'],key=lambda r:-r[5])[:12]: print(q)
c=packs['lieux']['assets']['centre']; print({l:len(v) for l,v in c['parts'].items()},c.get('col'),{k:(v if not hasattr(v,'__len__') else len(v)) for k,v in c.items()})
for n in ['centre','station','depot','halle','echafaudage']: print(n,'pose Montambre',len(inst['inst'].get(n,[])))
