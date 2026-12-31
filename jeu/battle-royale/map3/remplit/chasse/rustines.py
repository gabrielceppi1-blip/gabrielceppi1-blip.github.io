"""rustines.py : une piece de bitume sous chaque trou de trous.json (3 cm sous le bitume voisin, a fleur dans le trou) -> rustines.json, posee par chasse.py"""
from trous import *;from scipy import ndimage as nd
W={w['nom']:w for w in json.load(open(DA+'m2_reseau.json'))['W']};R=[];mat={}
for nom,x,y,lg,_,hz,_ in json.load(open('trous.json')):
    w=W[nom];p=np.array(w['P'],float)*[1,-1];z=np.array(w['h'],float);s=np.r_[0,np.cumsum(np.linalg.norm(np.diff(p,axis=0),axis=1))];c0=s[np.hypot(*(p-[x,y]).T).argmin()]
    a,b=max(0,c0-lg/2-.8),min(s[-1],c0+lg/2+.8);t=np.linspace(a,b,max(3,int((b-a)/.4)+1));q=np.c_[np.interp(t,s,p[:,0]),np.interp(t,s,p[:,1])];h=np.interp(t,s,z);e_=(np.interp(t+.6,s,p[:,0])-np.interp(t-.6,s,p[:,0]),np.interp(t+.6,s,p[:,1])-np.interp(t-.6,s,p[:,1]));d=np.stack(e_,-1);d/=np.maximum(np.linalg.norm(d,axis=1),1e-9)[:,None];no=np.c_[-d[:,1],d[:,0]]
    l=w['l']/2-.04;S=np.linspace(-l,l,int(w['l']/.35)+1);P=np.array([[[*(q[i]+no[i]*u),h[i]] for u in S] for i in range(len(t))]);F_=P.reshape(-1,3);o=dessous(F_,-1,V,K,c,L,.8)[0].reshape(P.shape[:2]);co=o>P[...,2]-.8
    if co.all(): continue
    te=sol(F_[:,0],F_[:,1]).reshape(co.shape);Z=np.where(co,o-.03,0.)
    if co.any():
        G2=np.stack(np.nonzero(co),-1)*[.4,.35]
        for i,j in zip(*np.nonzero(~co)): r=1/(np.hypot(*(G2-[i*.4,j*.35]).T)**2+.02);Z[i,j]=(r*o[co]).sum()/r.sum()-.008
    else: Z=P[...,2]+.05
    Z=np.where(co,Z,np.maximum(Z,te+.03));P[...,2]=Z;gd=nd.binary_dilation(~co,iterations=2);nl=len(S);I=[]
    for i in range(len(t)-1):
        for j in range(nl-1):
            if gd[i:i+2,j:j+2].any(): u=i*nl+j;I+=[u,u+1,u+nl,u+1,u+nl+1,u+nl]
    vu=sorted(set(I));N_={k:n for n,k in enumerate(vu)};A=P.reshape(-1,3)[vu];I=[N_[k] for k in I];T0=A[I[:3]]
    if np.cross(T0[1]-T0[0],T0[2]-T0[0])[2]<0: I=[k for i in range(0,len(I),3) for k in(I[i],I[i+2],I[i+1])]
    ge='chaussee '+({'chemin':'chemin','rue':'rue'}.get(w['genre'],'route'));R.append({'n':ge,'m':'sol_gravier' if ge.endswith('chemin') else 'sol_asphalte','nom':nom,'v':[[round(float(v),3) for v in A[k]]+[round(100*(w['l']/2-abs(S[vu[k]%nl]))),round(25*t[vu[k]//nl])%30000] for k in range(len(A))],'i':I,'pique':round(float((te-Z)[~co].max()),2)})
json.dump(R,open('rustines.json','w'),separators=(',',':'));print(len(R),'rustines',sum(len(r['i'])//3 for r in R),'triangles ; terre au-dessus au pire',max(r['pique'] for r in R),os.path.getsize('rustines.json')//1024,'Ko')
