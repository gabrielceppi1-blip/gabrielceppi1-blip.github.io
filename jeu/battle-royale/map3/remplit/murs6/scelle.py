"""scelle.py : batiments dont on sortait a pied (pas de 50 cm) et dont on ne sort plus avec les nouveaux solides ; et l'inverse. -> scelles.json"""
import marche;from marche import *;RS=float(os.environ.get('RAYON','.27'))
@njit
def sort(x0,y0,z0,q,t,T,K,c,L,H,tr,ro):      # 1 : arrive hors du batiment ; 0 : enferme
    W=361;vu=np.zeros((W,W,8),np.bool_);n=60000;qx=np.zeros(n,np.int32);qy=np.zeros(n,np.int32);qz=np.zeros(n);qx[0]=qy[0]=180;qz[0]=z0;a,b=0,1
    while a<b:
        i,j,z=qx[a],qy[a],qz[a];a+=1
        for u,v in((1,0),(-1,0),(0,1),(0,-1)):
            k,l=i+u,j+v
            if k<0 or l<0 or k>=W or l>=W: return 1
            x,y=x0+(k-180)*PAS,y0+(l-180)*PAS;f=appui(x,y,z+.5,T,c,L,H,tr)
            if f<-1e8 or z-f>3: continue
            e=min(7,max(0,int((f-z0)/2.5+3)))
            if vu[k,l,e]: continue
            vu[k,l,e]=True
            if touche(x,y,f+.5,f+1.65,RS,T,K,c,L,ro,-1)[0]<RS: continue
            X=x-q[0];Y=y-q[1];lx=(X*q[2]+Y*q[3])/q[4];ly=(-X*q[3]+Y*q[2])/q[4]
            if lx<t[0]-1 or lx>t[3]+1 or ly<t[1]-1 or ly>t[4]+1: return 1
            if b<n: qx[b]=k;qy[b]=l;qz[b]=f;b+=1
    return 0
@njit(parallel=True)
def tous(D,Q,B,T,K,c,L,H,tr,ro):
    o=np.zeros(len(D),np.int8)
    for s in prange(len(D)):
        f=appui(D[s,0],D[s,1],D[s,2]+.5,T,c,L,H,tr)
        if f<D[s,2]-1.3: o[s]=2;continue
        if touche(D[s,0],D[s,1],f+.5,f+1.65,RS,T,K,c,L,ro,-1)[0]<RS: o[s]=3;continue
        o[s]=sort(D[s,0],D[s,1],f,Q[s],B[s],T,K,c,L,H,tr,ro)
    return o
if __name__=='__main__':
    R1=json.load(open('col/retailles.json'));R0=json.load(open('../../nuit/collisions/retailles.json'));C1=json.load(open('col/cols.json'));C0=json.load(open('../../nuit/collisions/cols.json'));rg=np.random.default_rng(2);D=[];Q=[];B=[];NM=[]
    for n in sorted(n for n in {*R1,*C1} if (R1.get(n)!=R0.get(n) or C1.get(n)!=C0.get(n)) and n in KIT):
        a=KIT[n][1]['assets'][n];g=[(x,y,z) for x0,y0,x1,y1,z0,z1 in a.get('dedans') or [] for x in np.arange(x0+.8,x1-.4,1.5) for y in np.arange(y0+.8,y1-.4,1.5) for z in np.arange(z0+.3,max(z0+.4,z1-.8),2.5)]
        if not g: continue
        g=np.array(g);g=g[rg.permutation(len(g))[:int(os.environ.get('NB','24'))]]
        for q in INST[n][:2]:
            w=tourne(g[:,None],q)[:,0];r=math.radians(q[3] if len(q)>3 else 0);D+=[*w];Q+=[[q[0],q[1],math.cos(r),math.sin(r),q[4] if len(q)>4 and q[4] else 1]]*len(g);B+=[a['taille']]*len(g);NM+=[(n,tuple(np.round(u,1))) for u in g]
    D,Q,B=np.array(D),np.array(Q,float),np.array(B,float);o=[]
    for d in(os.environ.get('AV','tmp_avant/'),os.environ.get('AP','tmp_p1/')):
        S_=marche.S_=C3+d;A=charge();o.append(tous(D,Q,B,*A,len(json.load(open(S_+'OB.json')))-1))
    r={}
    for i,(n,g) in enumerate(NM): e=r.setdefault(n,[0,0,0,[]]);e[0]+=1;a,b=o[0][i],o[1][i];e[1]+=int(a==1 and b!=1);e[2]+=int(a!=1 and b==1);(e[3].append([float(v) for v in g]+[int(b)]) if a==1 and b!=1 else None)
    json.dump({n:v for n,v in r.items() if v[1]},open(os.environ.get('SORTIE','scelles.json'),'w'));print(len(D),'departs dedans',len(r),'batiments ; sortaient',int((o[0]==1).sum()),'->',int((o[1]==1).sum()));print('ne sortent plus',{n:(v[1],v[0],v[3][:2]) for n,v in r.items() if v[1]});print('sortent maintenant',{n:v[2] for n,v in r.items() if v[2]})
