import sys;sys.path.insert(0,'/tmp/claude-0/s/676820219990/scratchpad/v192/juge')
from formes import *
A=V+'juge/avant/'
def neuve(i):
    C=Carte.__new__(Carte);J=json.load(open(V+f'cartes/{i}/sortie/plus_esc_{i}.json'));J0=json.load(open(A+f'{i}/plus_esc_{i}.json'));J['parts']=J0['parts'];open(V+f'cartes/{i}/sortie/plus_esc_{i}.json.n','w').write(json.dumps(J,separators=(',',':')));os.rename(V+f'cartes/{i}/sortie/plus_esc_{i}.json.n',V+f'cartes/{i}/sortie/plus_esc_{i}.json');b=open(A+f'{i}/plus_esc_{i}.bin','rb').read();open(V+f'cartes/{i}/sortie/plus_esc_{i}.bin.n','wb').write(b);os.rename(V+f'cartes/{i}/sortie/plus_esc_{i}.bin.n',V+f'cartes/{i}/sortie/plus_esc_{i}.bin');return Carte(i)
if 'palace' in sys.argv:
    C=neuve('palace');m=C.J['mats']
    for k in('or','or2'): m[k]['teinte']=[.60,.37,.12]
    up=np.array([0,0,1.])
    for mat in('cuir','drap_m2','drap_m4','drap_m0'):
        T,n,a=C.faces(mat,'menu');c=T.mean(1);s=(n[:,2]>.98)&(a>.03)&(abs(abs(c[:,0])-4.7)<1.0)&(abs(c[:,1]-9.15)<.2)&(c[:,2]>1.08)&(c[:,2]<1.4);T=T[s]
        while len(T):
            z=T[0,0,2];g=(abs(T[:,:,2].mean(1)-z)<.01)&(np.linalg.norm(T.mean(1)-T[0].mean(0),axis=1)<.35);q=T[g].reshape(-1,3);T=T[~g];q=np.unique(q.round(3),axis=0);o=q.mean(0)
            if len(q)!=4: print('pas un carton',mat,len(q));continue
            an=np.arctan2(q[:,1]-o[1],q[:,0]-o[0]);q=q[np.argsort(an)];X=q[1]-q[0];lx=np.linalg.norm(X);X/=lx;Y=np.cross(up,X);ly=abs((q[2]-q[1])@Y);h=z-1.04;L=C.lumiere(o)*1.05
            for D,E,l in((X,Y,ly),(Y,X,lx)):
                w=.019;e=.004;p=o+up*e;f=E*(l/2+e)
                C.quad('blanc',p-D*w-f,p+D*w-f,p+D*w+f,p-D*w+f,L) if np.cross(D,E)[2]>0 else C.quad('blanc',p-D*w+f,p+D*w+f,p+D*w-f,p-D*w-f,L)
                for sg in(-1,1):
                    t=p+f*sg;r=np.cross(up,E*sg);C.quad('blanc',t-r*w-up*(h+e),t+r*w-up*(h+e),t+r*w,t-r*w,L*.85)
            C.boite('blanc',o[0]-.035,o[1]-.022,z+.003,o[0]+.035,o[1]+.022,z+.022,L*.95)
    C.ecrit()
if 'theatre' in sys.argv:
    C=neuve('theatre');m=C.J['mats'];m['rouge']['teinte']=[.56,.078,.088]
    # sills: planks where the wallpaper showed on the ground of the doorways and of the windows
    for s in(-1,1):
        def bo(mat,x0,y0,z0,x1,y1,z1,**k): a,b=sorted((s*x0,s*x1));C.boite(mat,a,y0,z0,b,y1,z1,**k)
        def clair(pts):            # one light for the whole frame: the brightest corner near it, in a warm white
            l=max(float(C.lumiere(np.array([s*q[0],q[1],q[2]])).mean()) for q in pts);return max(l,.55)*np.array([1.24,1.,.72])
        for y0,y1,z in((-1.45,.25,0.),(5.25,6.95,1.),(-3.9,-2.3,3.4),(7.3,8.9,-1.36)): bo('bois',9.385,y0,z-.01,9.865,y1,z+.012,sauf='b',L=clair([(9.4,y0,z),(9.8,y1,z)])*.8)
        for y0,y1 in((-9.57,-8.23),(3.02,4.38),(8.42,9.77)): bo('creme',18.44,y0-.05,.74,18.93,y1+.05,.785)
        # casings of the square doors (both faces of the wall)
        for y0,y1,z0,z1 in((-3.9,-2.3,3.4,5.65),(5.25,6.95,1.,3.2)):
            for x,o in((9.4,-1),(9.85,1)):
                LP=clair([(x+o*.05,y0-.07,(z0+z1)/2),(x+o*.05,y1+.07,(z0+z1)/2),(x+o*.05,y0,z1+.1)])
                a,b=(x+o*.002,x+o*.034);a,b=min(a,b),max(a,b)
                for u0,u1 in((y0-.13,y0),(y1,y1+.13)): bo('creme',a,u0,z0+.0,b,u1,z1+.0,L=LP)
                bo('creme',a,y0-.17,z1,b,y1+.17,z1+.16,L=LP);e=x+o*.05;bo('or_mat',min(x,e),y0-.19,z1+.16,max(x,e),y1+.19,z1+.185)
    C.ecrit()
if 'rotonde' in sys.argv:       # run leve.py rotonde first (it starts again from what was handed in)
    C=Carte('rotonde');m=C.J['mats'];m['laiton']['teinte']=[.52,.32,.10];m['cuivre']['teinte']=[.52,.22,.10]
    if len(C.J['parts'])!=len(json.load(open(A+'rotonde/plus_esc_rotonde.json'))['parts']): raise SystemExit('déjà fait : lancer rotonde.sh')
    n=32;A_=np.arange(n+1)/n*2*np.pi
    for x,z,t in((-.40,2.52,.22),(-.02,2.70,.25),(.38,2.54,.20)):      # round dials: brass ring, and the black corners of the picture hidden
        L=C.lumiere(np.array([x,4.2,z]))
        for mat,r0,r1,y,g in(('laiton',t/2-.004,t/2+.013,4.1245,1.),('noir_loco',t/2+.013,t*.725,4.1225,.9)):
            for a,b in zip(A_,A_[1:]):
                P=lambda q,r:np.array([x+np.cos(q)*r,y,z+np.sin(q)*r]);w=[P(a,r0),P(a,r1),P(b,r1),P(b,r0)]
                if np.cross(w[1]-w[0],w[2]-w[0])[1]<0: w=w[::-1]
                C.quad(mat,*w,L*g)
    # hinge straps of the round door: they follow its bulge (the straight ones went in and out of it)
    T=np.concatenate([C.faces('acier_noir','menu')[0],C.faces('noir_loco','menu')[0]]);c=T.mean(1);T=T[(abs(c[:,0])<.95)&(c[:,1]<-2.5)&(c[:,1]>-3.0)&(c[:,2]>1.2)&(c[:,2]<3.0)]
    def surf(x,z):
        A,B,D=T[:,0][:,[0,2]],T[:,1][:,[0,2]],T[:,2][:,[0,2]];P=np.array([x,z]);d=(B[:,1]-D[:,1])*(A[:,0]-D[:,0])+(D[:,0]-B[:,0])*(A[:,1]-D[:,1]);d=np.where(abs(d)<1e-9,1e9,d);u=((B[:,1]-D[:,1])*(P[0]-D[:,0])+(D[:,0]-B[:,0])*(P[1]-D[:,1]))/d;v=((D[:,1]-A[:,1])*(P[0]-D[:,0])+(A[:,0]-D[:,0])*(P[1]-D[:,1]))/d;w=1-u-v;k=(u>=-1e-6)&(v>=-1e-6)&(w>=-1e-6);y=u*T[:,0,1]+v*T[:,1,1]+w*T[:,2,1];return y[k].min() if k.any() else -2.70
    ZC=2.05
    for dz in(-.30,.30):
        zc=ZC+dz;X=np.linspace(-.76,.21,15);F=[min(surf(x,zc-.036),surf(x,zc+.036),surf(x,zc),-2.80-.07*(x+.74)/.92-.0175)-.012 for x in X];F=[np.mean(F[max(0,j-1):j+2]) if 0<j<14 else F[j] for j in range(15)];F=[min(f,surf(x,zc)-.008,-2.80-.07*(x+.74)/.92-.022) for f,x in zip(F,X)];L=C.lumiere(np.array([-.2,-2.95,zc]))*1.05;h=.037
        for j in range(14):
            x0,x1,y0,y1=X[j],X[j+1],F[j],F[j+1];C.quad('noir_loco',(x0,y0,zc-h),(x1,y1,zc-h),(x1,y1,zc+h),(x0,y0,zc+h),L);C.quad('noir_loco',(x0,y0,zc+h),(x1,y1,zc+h),(x1,y1+.09,zc+h),(x0,y0+.09,zc+h),L*1.1);C.quad('noir_loco',(x0,y0+.09,zc-h),(x1,y1+.09,zc-h),(x1,y1,zc-h),(x0,y0,zc-h),L*.6)
        for x,y,s in((X[0],F[0],-1),(X[-1],F[-1],1)):
            q=[(x,y,zc-h),(x,y+.09,zc-h),(x,y+.09,zc+h),(x,y,zc+h)];C.quad('noir_loco',*(q if s>0 else q[::-1]),L*.8)
    C.ecrit()
