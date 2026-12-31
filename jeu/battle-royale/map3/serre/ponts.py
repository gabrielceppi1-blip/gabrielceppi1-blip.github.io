# ponts et tunnels : la route est-elle bien portee, passe-t-elle sous terre ? hauteur de la voie contre le sol, tous les metres
import json,numpy as np,sys
P=sys.argv[1]+'/';W=json.load(open(P+'m2_reseau.json'))['W'];OLD=len(sys.argv)>2;H=np.load('avant.npz' if OLD else 'sol_neuf.npz')['H'];CC,RR=([120,50],1000) if OLD else ([165,70],822)
def sol(x,y): i=1280-y;j=x+1280;a=np.clip(i.astype(int),0,2559);b=np.clip(j.astype(int),0,2559);s,t=i-a,j-b;return H[a,b]*(1-s)*(1-t)+H[a+1,b]*s*(1-t)+H[a,b+1]*(1-s)*t+H[a+1,b+1]*s*t
o=[]
for w in W:
    p=np.array(w['P'])*[1,-1];h=np.array(w['h']);f=np.array([int(c) if c.isdigit() else 9 for c in w['f']]);d=h-sol(p[:,0],p[:,1]);g=(np.hypot(*(p-CC).T)<RR)&(f==0)
    for s in(d[g]<-.35,d[g]>.9):
        k=np.flatnonzero(g)[s]
        if len(k): j=k[np.abs(d[k]).argmax()];o.append((round(float(d[j]),1),w['nom'],len(k),p[j].round().tolist()))
o.sort();print('voie sous terre',o[:12]);print('voie en l air',o[::-1][:12])
