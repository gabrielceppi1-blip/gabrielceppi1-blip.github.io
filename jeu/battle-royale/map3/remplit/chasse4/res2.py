from marche import *;from voies_t import voies;import collections
S=np.array(json.load(open(PR+'m2_reseau.json'))['solides']);N_=('mur','couronne','taille','maconnerie','acier','passerelle','platelage','socle','pylone','bordure','dalle','chaussee','ballast')
TT={m:cKDTree(seme(voies(PR,(m,))[0].astype(float),.25)[0]) for m in N_ if len(voies(PR,(m,))[0])}
M=[seme(voies(PR,(m,))[0].astype(float),.25)[0] for m in N_[:9] if len(voies(PR,(m,))[0])];H=np.load(E+'serre/sol_neuf.npz')['H']
OUV=cKDTree(np.concatenate(M))
for s in (-1,1):
    d=[]
    for a,b,c,e,z0,z1 in S:
        L=max(2,int(math.hypot(c-a,e-b)/.4)+1);P=np.array([[a+(c-a)*t,s*(b+(e-b)*t),z] for t in np.linspace(0,1,L) for z in np.arange(z0,z1+.01,.4)]);d.append(OUV.query(P)[0].min())
    d=np.array(d);print('signe',s,np.histogram(d,[0,.3,.6,1,2,5,20,999])[0])
    if s==-1: D=d
mx,my=(S[:,0]+S[:,2])/2,-(S[:,1]+S[:,3])/2;h=H[(1280-my).astype(int),(mx+1280).astype(int)]
hh=np.round(S[:,5]-S[:,4],0);print('hauteurs loin',collections.Counter(hh[D>1]).most_common(8),'pres',collections.Counter(hh[D<=1]).most_common(8))
K=np.where(D>1)[0];g=[];
for k in K:
    if g and k==g[-1][-1]+1: g[-1].append(k)
    else: g.append([k])
print(len(g),'groupes loin');[print(x[0],x[-1],len(x),np.round([mx[x].min(),mx[x].max(),my[x].min(),my[x].max()],0),'z',S[x[0],4:],'sol',round(float(h[x[0]]),1),'pres de',sorted((round(float(np.median(T.query(np.c_[mx[x],my[x],S[x,4]+1])[0])),1),m) for m,T in TT.items())[:3]) for x in g[:40]]
np.save('res_D.npy',D)
