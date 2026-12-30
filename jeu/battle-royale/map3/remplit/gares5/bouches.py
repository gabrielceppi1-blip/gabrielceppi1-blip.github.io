"""d'ou voit-on une bouche de tunnel quand la terre l'a deja refermee (carre de 64 m a 85 m ou plus) ? ligne de vue sur le terrain seul, depuis la voie et 20 m autour"""
import sys;sys.path[:0]=['.'];from terrasses4 import *
H=np.load(S+'serre/sol_neuf.npz')['H'].astype(float);T=json.load(open(S+'train/trous.json'));N=2561
at=lambda x,y:H[np.clip(np.round(1280-y).astype(int),0,2560),np.clip(np.round(x+1280).astype(int),0,2560)]
for m,s in((780,-1),(928,1),(2140,-1),(2258,1)):
    x,y,z,_=pt(m+s*1.5);car={(k//N//64,k%N//64) for k in T if math.hypot(k%N-1280-x,1280-k//N-y)<14};n=vu=0;D=[]
    for d in range(60,300,5):
        for v in range(-30,31,3):
            a,b,c,_=pt(m+s*d,v)
            if not 0<m+s*d<len(V)-2: continue
            g=min(max(0,abs(j*64+32-1280-a)-32)**2+max(0,abs(1280-(i*64+32)-b)-32)**2 for i,j in car)**.5
            if not 85<=g<205: continue
            e=float(at(np.array(a),np.array(b)))+1.7;t=np.linspace(.02,.97,200);n+=1
            if (at(a+(x-a)*t,b+(y-b)*t)<e+(z+3-e)*t).all(): vu+=1;D.append(round(math.dist((a,b),(x,y))))
    print('bouche',m,'carres',len(car),'points',n,'bouche visible et bouchee',vu,(min(D),max(D)) if D else '')
