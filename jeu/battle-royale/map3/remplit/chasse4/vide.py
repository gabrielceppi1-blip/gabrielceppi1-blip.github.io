from marche import *
H=np.load(E+'serre/sol_neuf.npz')['H'];J=json.load(open('marche_avant.json'));tr=set(C.get('trous') or [])
Z=[np.load(g) for g in sorted(glob.glob('tmp_avant/tour_*.npz'))];V=np.concatenate([z['ch'].reshape(-1,4) for z in Z]);V=V[V[:,0]>90][:,1:];_,k=np.unique(np.round(V[:,:2]*2),axis=0,return_index=True);V=V[k];MT=[(n,q) for n in INST if n.startswith('mt_') and n in KIT for q in INST[n]];VI={n:vis(n)[0] for n,_ in MT};CO={n:col(n) for n,_ in MT}
def dessus(T,x,y,z):
    o=[]
    d=(T[:,1,1]-T[:,2,1])*(T[:,0,0]-T[:,2,0])+(T[:,2,0]-T[:,1,0])*(T[:,0,1]-T[:,2,1]);b=abs(d)>1e-7;T=T[b];d=d[b]
    l1=((T[:,1,1]-T[:,2,1])*(x-T[:,2,0])+(T[:,2,0]-T[:,1,0])*(y-T[:,2,1]))/d;l2=((T[:,2,1]-T[:,0,1])*(x-T[:,2,0])+(T[:,0,0]-T[:,2,0])*(y-T[:,2,1]))/d;l3=1-l1-l2;k=(l1>=-.01)&(l2>=-.01)&(l3>=-.01);return sorted({round(float(v),2) for v in (l1*T[:,0,2]+l2*T[:,1,2]+l3*T[:,2,2])[k]})
from voies_t import voies;SV=voies(PR,('chaussee','bordure','dalle'))[0]
for x,y,z in V[::max(1,len(V)//26)]:
    u,v=x+1280,1280-y;a,b=int(v),int(u);s=[];c=[]
    for n,q in MT:
        if math.dist(q[:2],(x,y))<rayon(n)+1:
            for D,O in((VI,s),(CO,c)):
                h=dessus(tourne(D[n],q),x,y,z)
                if h: O.append((n[3:],h[-3:]))
    print(round(float(x),1),round(float(y),1),'pied',round(float(z),2),'terre',round(float(H[a,b]),2),'trou',(a*2561+b) in tr,'voie',dessus(SV,x,y,z)[-2:],'dessin',s[:3],'solide',c[:3])
