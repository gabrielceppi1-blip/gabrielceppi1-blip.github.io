import sys;sys.path.insert(0,'.')
from analyse import *
np.seterr(all='ignore')
def coups(f,a,b,n=26):
    x=lit(f'dl/{f}.mp3')[int(a*SR):int(b*SR)];t,E=tempo(x);h=512
    P=[i for i in range(3,len(E)-3) if E[i]==E[i-3:i+4].max()];P=sorted(sorted(P,key=lambda i:-E[i])[:n]);print(f,'tempo %.1f'%t,'coups',' '.join('%.2f(%d)'%(a+(i*h+512)/SR,E[i]) for i in P))
    w=SR//2;m=len(x)//w;print('  /0,5 s',' '.join('%d'%(-20*np.log10(np.sqrt((x[k*w:k*w+w]**2).mean())+1e-5)) for k in range(m)))
coups('527314',56,90,30);coups('527314',90,120);coups('527314',120,160)
coups('603711',40,103,30);coups('716385',0,34,30);coups('423499',0,40);coups('423499',40,87)
