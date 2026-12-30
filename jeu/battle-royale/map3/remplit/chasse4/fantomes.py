"""fantomes.py : murs du reseau (m2_reseau.json « solides », y du jeu = -y carte) a plus d'1 m de tout ce qui se voit (ouvrages, voies, soutiens, objets poses) -> murs_fantomes.json"""
from marche import *;from voies_t import voies
S=json.load(open(PR+'m2_reseau.json'))['solides'];D=np.load('res_D.npy');K=np.where(D>1)[0];P=[];I=[]
for k in K:
    a,b,c,e,z0,z1=S[k];L=max(2,int(math.hypot(c-a,e-b)/.4)+1)
    for t in np.linspace(0,1,L):
        for z in np.arange(z0,z1+.01,.4): P.append([a+(c-a)*t,-(b+(e-b)*t),z]);I.append(k)
P=np.array(P);I=np.array(I);d=np.full(len(P),9.);v=[voies(PR,('chaussee','ballast','bordure','dalle','rail_loin'))[0].astype(float)]
for a,b,c,e,z,f1,f2,*_ in C.get('soutiens') or []: v.append(np.array([[[a,b,f1],[c,e,f2],[c,e,z]],[[a,b,f1],[c,e,z],[a,b,z]]],float))
TP=cKDTree(P[:,:2]);par={}
d=np.minimum(d,cKDTree(seme(np.concatenate(v),.3)[0]).query(P,distance_upper_bound=3)[0])
for m in INST:
    if m not in KIT or NATUR.match(m): continue
    r=rayon(m);TR=None
    for q in INST[m]:
        k=np.array(TP.query_ball_point(q[:2],r*(q[4] if len(q)>4 and q[4] else 1)+1),int)
        if not len(k): continue
        if TR is None: TR=cKDTree(seme(vis(m)[0],.2)[0])
        p,s=local(P[k],q);x=TR.query(p)[0]*s;d[k]=np.minimum(d[k],x)
        if x.min()<1: par[m]=par.get(m,0)+1
f=[k for k in K if d[I==k].min()>1];json.dump([S[k] for k in f],open('murs_fantomes.json','w'),separators=(',',':'));l=lambda K:round(sum(math.hypot(S[k][2]-S[k][0],S[k][3]-S[k][1]) for k in K));H=np.load(E+'serre/sol_neuf.npz')['H']
g=[k for k in f if S[k][5]>H[int(1280+(S[k][1]+S[k][3])/2),int(1280+(S[k][0]+S[k][2])/2)]+.5]
print('loin des ouvrages',len(K),'fantomes',len(f),l(f),'m ; depassent du sol',len(g),l(g),'m ; gardes pres de',par)
