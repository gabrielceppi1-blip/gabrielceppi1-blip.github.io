# nav2.py <id>: does the bots' own grid (0.7 m, 8 neighbours, less than 0.5 m) join A, B, the flag? text plan of the heights
import json,numpy as np,sys
i=sys.argv[1];D=f'/tmp/claude-0/s/676820219990/scratchpad/v192/cartes/{i}/sortie/plus_esc_{i}'
J=json.load(open(D+'.json'));K=J['carte'];n=K['nav'];b=open(D+'.bin','rb').read();h=np.frombuffer(b,np.int16,n['n']**2,n['p']).reshape(n['n'],-1);CS=n['pas']
ca=lambda p:(int((56-p[1])/CS),int((p[0]+56)/CS));A,B,F=ca(K['A']),ca(K['B']),ca(K['drapeau']);from collections import deque
def flot(s):
    d={s:0};q=deque([s])
    while q:
        r,c=q.popleft()
        for a in(-1,0,1):
            for e in(-1,0,1):
                m=(r+a,c+e)
                if (a or e) and m not in d and h[m]!=-32768 and abs(int(h[m])-int(h[r,c]))<50: d[m]=d[r,c]+1;q.append(m)
    return d
print('A',h[A],'B',h[B],'F',h[F]);
if h[A]==-32768: A=min(((abs(r-A[0])+abs(c-A[1]),(r,c)) for r,c in zip(*np.where(h!=-32768))))[1];print('départ A décalé')
if h[F]==-32768: F=min(((abs(r-F[0])+abs(c-F[1]),(r,c)) for r,c in zip(*np.where(h!=-32768))))[1];print('drapeau décalé')
d=flot(A);print('cases',int((h!=-32768).sum()),'jointes',len(d),'B',d.get(B),'drapeau',d.get(F))
r,c=np.where(h!=-32768)
for y in range(r.min(),r.max()+1): print('%6.1f '%(56-(y+.5)*CS)+''.join(' ' if h[y,x]==-32768 else ('?' if (y,x) not in d else '-' if h[y,x]<-60 else 'o' if h[y,x]<60 else '1' if h[y,x]<170 else '2' if h[y,x]<290 else '3') for x in range(c.min(),c.max()+1)))
if len(sys.argv)>2:
    x0,x1,y0,y1=map(float,sys.argv[2:6]);a,b0=ca((x0,y1)),ca((x1,y0));print('      '+' '.join('%5.1f'%(-56+(x+.5)*CS) for x in range(a[1],b0[1]+1)))
    for y in range(a[0],b0[0]+1): print('%5.1f '%(56-(y+.5)*CS)+' '.join('%5s'%('' if h[y,x]==-32768 else h[y,x]) for x in range(a[1],b0[1]+1)))
