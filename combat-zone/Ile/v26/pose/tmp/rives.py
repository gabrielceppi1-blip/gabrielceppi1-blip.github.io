import json,math,array,numpy as np
from collections import deque
S='/tmp/claude-0/s/676820219990/scratchpad/'
D=S+'v26/pose/essai/data/';pl=json.load(open(D+'placements_2.json'));H=np.frombuffer(open(D+'hauteur_2.bin','rb').read(),'<u2').reshape(897,897)/65535*160-16;L=pl['lac'];g=math.radians(L['tour'])
def niv(x,y):
    X,Y=x-L['x'],y-L['y'];u,v=X*math.cos(g)+Y*math.sin(g),-X*math.sin(g)+Y*math.cos(g);b=L['b'];return L['z'] if b[0]<u<b[2] and b[1]<v<b[3] else 0
def flot(x,y,but,p=.95):
    a=(int(448-y),int(x+448));vu={a:0};q=deque([a])
    while q:
        i,j=q.popleft()
        if math.hypot(j-448-but[0],448-i-but[1])<3:return vu[(i,j)]
        for di,dj in((1,0),(-1,0),(0,1),(0,-1)):
            I,J=i+di,j+dj
            if (I,J) in vu or not(0<I<896 and 0<J<896):continue
            n=niv(J-448,448-I);h0=max(H[i,j],niv(j-448,448-i)-.4);h1=max(H[I,J],n-.4)
            if h1-h0>p:continue
            vu[(I,J)]=vu[(i,j)]+1;q.append((I,J))
    return None
print('lac -> Vieux-Malrive',flot(-258,262,(-290,305)),' lac -> route du barrage (bout ouest)',flot(-258,262,(-275,196)))
b=pl['inst']['barrage_malrive'][0];c,s=math.cos(g),math.sin(g);x,y=b[0]+5*c+27*s,b[1]+5*s-27*c
print('bassin du pied',round(x),round(y),'fond',round(H[int(448-y),int(x+448)],1),'-> Riveverte',flot(x,y,(-176,95)),'pente',.95)
# rivage : pente des 3 premiers metres au-dessus de l'eau
P=[]
for i in range(140,240):
    for j in range(140,240):
        x,y=j-448,448-i
        if niv(x,y) and H[i,j]<L['z'] and max(H[i+1,j],H[i-1,j],H[i,j+1],H[i,j-1])>=L['z']:
            G=np.gradient(H[i-3:i+4,j-3:j+4]);P.append(math.hypot(G[0][3,3],G[1][3,3]))
print('pente du bord : mediane %.2f, max %.2f sur %d m'%(np.median(P),max(P),len(P)))
z=[(k,round(v[0]),round(v[1]),v[2]) for k,A in pl['inst'].items() for v in A if niv(v[0],v[1]) and v[2]<L['z']+.05];print('objets sous le niveau',z)
