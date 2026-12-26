import sys; sys.path.insert(0,'/tmp/claude-0/s/676820219990/scratchpad/v25/corps/outils')
import mh,sq,cands,numpy as np,json
def coupe(P,F,o,n,rmax):  # area of the cut of the mesh by the plane (o,n), near o, by sorted angle
    d=(P-o)@n;S=[]
    for f in F:
        q=[]
        for i in range(len(f)):
            a,b=f[i],f[(i+1)%len(f)]
            if d[a]*d[b]<0: t=d[a]/(d[a]-d[b]);q.append(P[a]+t*(P[b]-P[a]))
        if len(q)==2 and np.linalg.norm((q[0]+q[1])/2-o)<rmax: S.append(q)
    if len(S)<6: return 0,0
    S=np.array(S);u=np.cross(n,[.3,.9,.2]);u/=np.linalg.norm(u);v=np.cross(n,u);c=S.reshape(-1,3).mean(0);X=np.stack([(S-c)@u,(S-c)@v],-1);A=abs(X[:,0,0]*X[:,1,1]-X[:,0,1]*X[:,1,0]).sum()/2;return A,len(S)
R={}
if __name__!="__main__": sys.argv=sys.argv[:1]
for k in sys.argv[1:]:
    p=cands.fais(k);L=p['L'][0];J=p['J'];K=p['K'];P,Z=L['P'],L['Z'];F=[mh.BF[i] for i in mh.BODY] if k[0]!='4' else L['F'];r={}
    n=lambda v:v/np.linalg.norm(v)
    for nom,pose,a,b,c,s in(('coude 130','plie','upperarm','lowerarm','hand','r'),('genou 124','accroupi','thigh','calf','foot','l')):
        A,B,D=(J[f'{x}_{s}'] for x in(a,b,c));f=[g for g in F if np.linalg.norm(P[g[0]]-B)<.30];rm=.095 if a!='thigh' else .13
        z=[coupe(P,f,B,n(n(B-A)+n(D-B)),rm)[0]]
        for zz in(Z,None):
            W=Z if zz is not None else None
            if W is None:  # without the helpers: their share given back
                W=Z.copy();ix={x:i for i,x in enumerate(K.TOUS)}
                for q in 'lr':
                    for h,(u,v) in dict(coude=('upperarm','lowerarm'),genou=('thigh','calf')).items(): w=W[:,ix[f'{h}_{q}']]/2;W[:,ix[f'{u}_{q}']]+=w;W[:,ix[f'{v}_{q}']]+=w;W[:,ix[f'{h}_{q}']]=0
            M=K.pose(sq.POSES[pose]);Q=sq.peau(P,W,M);i=K.TOUS.index;T=lambda b,j:M[0][i(b)]@j+M[1][i(b)];A2,B2,D2=T(f'{a}_{s}',A),T(f'{b}_{s}',B),T(f'{b}_{s}',D);z.append(coupe(Q,f,B2,n(n(B2-A2)+n(D2-B2)),rm*1.6)[0])
        r[nom]=[round(z[0]*1e4,1),round(100*z[1]/max(z[0],1e-9)),round(100*z[2]/max(z[0],1e-9))]
    V=P;y=V[:,1];sh=2*J['upperarm_l'][0]
    def tour(b,q,t):
        o=J[b]+(J[q]-J[b])*t;d=n(J[q]-J[b]);f=[g for g in F if np.linalg.norm(P[g[0]]-o)<.25];a=coupe(P,f,o,d,.14)[0];return round(2*np.sqrt(np.pi*a)*100,1)
    r.update(epaules=round(100*sh,1),bras=tour('upperarm_l','lowerarm_l',.5),avantbras=tour('lowerarm_l','hand_l',.25),cuisse=tour('thigh_l','calf_l',.45),mollet=tour('calf_l','foot_l',.3));R[k]=r;print(k,r,flush=True)
if R: json.dump(R,open(mh.C+'sortie/volume.json','w'))
