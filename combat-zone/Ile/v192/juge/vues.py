# vues.py <id> [n]: twelve places spread over the walkable squares of the map → liste.json
import json,sys,numpy as np
from collections import deque
i=sys.argv[1];N=int(sys.argv[2]) if len(sys.argv)>2 else 12;S='/tmp/claude-0/s/676820219990/scratchpad/v192/';D=S+f'cartes/{i}/sortie/plus_esc_{i}'
J=json.load(open(D+'.json'));K=J['carte'];n=K['nav'];b=open(D+'.bin','rb').read();h=np.frombuffer(b,np.int16,n['n']**2,n['p']).reshape(n['n'],-1);CS=n['pas']
ca=lambda p:(int((56-p[1])/CS),int((p[0]+56)/CS));xy=lambda r,c:(-56+(c+.5)*CS,56-(r+.5)*CS)
s=ca(K['A'])
if h[s]==-32768: s=min(((abs(r-s[0])+abs(c-s[1]),(r,c)) for r,c in zip(*np.where(h!=-32768))))[1]
d={s:0};q=deque([s])
while q:
    r,c=q.popleft()
    for a in(-1,0,1):
        for e in(-1,0,1):
            m=(r+a,c+e)
            if (a or e) and m not in d and h[m]!=-32768 and abs(int(h[m])-int(h[r,c]))<50: d[m]=1;q.append(m)
P=[(*xy(*m),h[m]/100) for m in d];
# keep squares with free neighbours (not glued to a wall)
ok=[(*xy(*m),h[m]/100) for m in d if sum((m[0]+a,m[1]+e) in d for a in(-1,0,1) for e in(-1,0,1))>=8] or P
A=np.array(ok);p0=np.array([K['A'][0],K['A'][1],K['A'][2] if len(K['A'])>3 else 0.]);ch=[int(np.argmin(((A-p0)**2).sum(1)))];w=np.array([1,1,3.2]);dist=np.full(len(A),1e9)
while len(ch)<N:
    dist=np.minimum(dist,np.sqrt((((A-A[ch[-1]])*w)**2).sum(1)));ch.append(int(np.argmax(dist)))
sol=[[round(float(v),2) for v in p] for p in P]
L=[{'n':f'v{k+1:02d}','p':[float(A[c][0]),float(A[c][1]),float(A[c][2])+1.62],'v':None,'f':68,'sol':sol} for k,c in enumerate(ch)]
json.dump(L,open(S+f'juge/f/{i}.json','w'));print(i,'niveaux',sorted(set(round(p[2],1) for p in P))[:12],'A',K['A'],'cases',len(P))
