"""perso.py: a dressed candidate = list of parts {nom,P,Z,F,UV(per corner),mat}"""
import numpy as np,mh,sq
TS=(.055,.066,.047);PA=(.125,.105,.070);BO=(.050,.035,.024)
def coins(T,FT): return T[np.concatenate(FT)] if len(T) else np.zeros((sum(map(len,FT)),2))
_CL={}
def clo(p):
    if p not in _CL: _CL[p]=mh.mhclo(mh.A+p)
    return _CL[p]
def poils(V,J,barbe):
    from scipy.spatial import cKDTree
    c=clo('hair/short04/short04.mhclo');H,_=mh.pose_mhclo(c,V,mh.W0);P=V[:mh.NB];h=J['head'];top=P[:,1].max()
    d,_=cKDTree(H).query(P);m=np.clip(1-(d-.018)/.014,0,1)*(P[:,1]>h[1]+.02);oy=J['yeux'][1];front=P[:,2]>J['yeux'][2]-.035
    m*=~(front&(P[:,1]<oy+.045));ear=(abs(P[:,0])>.073)&(P[:,1]<oy+.03)&(P[:,1]>oy-.05);m*=~ear
    if barbe:
        z=J['yeux'][2];b=np.clip((oy-.045-P[:,1])/.012,0,1)*np.clip((P[:,1]-(oy-.125))/.02,0,1)*np.clip((P[:,2]-(z-.085))/.02,0,1);m=np.maximum(m,b*barbe*(W_tete(P)))
    # smooth on the mesh
    E=np.array([(f[i],f[(i+1)%len(f)]) for f in (mh.BF[i] for i in mh.BODY) for i in range(len(f))]);n=np.bincount(E.ravel(),minlength=mh.NB)
    for _ in range(2):
        a=np.bincount(E[:,0],m[E[:,1]],mh.NB)+np.bincount(E[:,1],m[E[:,0]],mh.NB);m=.5*m+.5*a/np.maximum(n,1)
    return m
def W_tete(P): return (mh.W0[:mh.NB,mh.OS.index('head')]>.3)
def mh_perso(V,peau,cheveux,yeux='brown',sourcil='eyebrow009',teinte_ch=(.09,.065,.05),barbe=0,ote=(),serre=0):
    J=mh.joints(V);J['yeux']=(V[mh.CUBE['joint-l-eye']].mean(0)+V[mh.CUBE['joint-r-eye']].mean(0))/2;K=sq.Corps(J,mh.OS,mh.PAR);L=[];S=mh.A+'skins/'
    fem=cheveux is not None;su='female_casualsuit01' if fem else 'male_casualsuit06';suit=clo(f'clothes/{su}/{su}.mhclo');shoe=clo('clothes/shoes04/shoes04.mhclo')
    cache=np.zeros(len(V),bool);cache[suit['dele']]=1;cache[shoe['dele']]=1
    Pt,_=mh.pose_mhclo(suit,V,mh.W0)
    for x in 'lr':
        a,b=J[f'upperarm_{x}'],J[f'lowerarm_{x}'];l=np.linalg.norm(b-a);sg=1 if x=='l' else -1;f=lambda P:(P-a)@(b-a)/l;q=Pt[(Pt[:,0]*sg>abs(a[0])*1.02)&(np.linalg.norm(Pt-a-(b-a)*np.clip(f(Pt)/l,0,1)[:,None],axis=1)<.13)];he=np.percentile(f(q),97);wa=mh.W0[:,mh.OS.index(f'upperarm_{x}')];cache|=(wa>.5)&(f(V)<he-.10)
    F=[mh.BF[i] for i in mh.BODY];FT=[mh.BFT[i] for i in mh.BODY];k=[not all(cache[v] for v in f) and not all(v in ote for v in f) for f in F]
    L.append(dict(nom='corps',P=V[:mh.NB],Z=K.poids(V,mh.W0)[:mh.NB],F=[f for f,o in zip(F,k) if o],UV=coins(mh.BT,[f for f,o in zip(FT,k) if o]),mat=dict(genre='peau',img=S+peau),att=poils(V,J,barbe) if not cheveux else np.zeros(mh.NB)))
    def met(nom,c,mat,garde=None,gonfle=None):
        P,W=mh.pose_mhclo(c,V,mh.W0);F,FT=c['F'],c['FT']
        if gonfle is not None: P=gonfle(P,F)
        if nom=='tshirt' and serre:  # the shirt turns with the skin just under it
            from scipy.spatial import cKDTree
            d,i=cKDTree(V[:mh.NB]).query(P,k=6);w=1/(d+.002)**2;w/=w.sum(1,keepdims=True);W=(mh.W0[:mh.NB][i]*w[:,:,None]).sum(1)
        if garde is not None: k=[garde(c['T'][t],P[f][:,1].mean()) for f,t in zip(F,FT)];F=[f for f,o in zip(F,k) if o];FT=[f for f,o in zip(FT,k) if o]
        L.append(dict(nom=nom,P=P,Z=K.poids(P,W),F=F,UV=coins(c['T'],FT),mat=mat))
    N=f'clothes/{su}/{su}_normal.png';mi_=J['pelvis'][1]+.22;hautt=(lambda t,y:t[:,1].mean()>.57 or (y>mi_ and t[:,1].mean()<.5)) if fem else (lambda t,y:t[:,1].mean()>.57)
    def norm(P,F):
        n=np.zeros_like(P)
        for f in F:
            x=np.cross(P[f[1]]-P[f[0]],P[f[2]]-P[f[0]])
            for v in f: n[v]+=x
        return n/np.maximum(np.linalg.norm(n,axis=1,keepdims=True),1e-12)
    from scipy.spatial import cKDTree
    jb=np.where((V[:mh.NB,1]<.45)&(V[:mh.NB,1]>.07))[0];kt=cKDTree(V[jb]);bn=norm(V[:mh.NB],[mh.BF[i] for i in mh.BODY]);top=.215;kc=cKDTree(V[:mh.NB])
    hy=J['thigh_l'][1]+.045
    def ourlet(P,F):
        P=P+norm(P,F)*(.006*np.clip((hy+.12-P[:,1])/.10,0,1))[:,None];P[:,1]=np.where(P[:,1]<hy,hy-(hy-P[:,1])*.35,P[:,1])
        for _ in range(3):  # never inside the body
            d,i=kc.query(P,k=5);w=1/(d+.003);w/=w.sum(1,keepdims=True);b=(V[i]*w[:,:,None]).sum(1);m=(bn[i]*w[:,:,None]).sum(1);m/=np.maximum(np.linalg.norm(m,axis=1,keepdims=True),1e-9);h=((P-b)*m).sum(1);P=P+m*np.clip(.009-h,0,.05)[:,None]
        return P
    met('tshirt',suit,dict(genre='tissu',col=TS,normale=mh.A+N,force=.8),hautt,ourlet)
    kn=J['calf_l'][1]
    def colle(P,e):  # on the skin of the leg, e metres above
        d,i=kt.query(P,k=6);w=1/(d+.003);w/=w.sum(1,keepdims=True);b=(V[jb][i]*w[:,:,None]).sum(1);m=(bn[jb][i]*w[:,:,None]).sum(1);m/=np.linalg.norm(m,axis=1,keepdims=True);h=((P-b)*m).sum(1);return P+m*(e-h)[:,None]
    def large(P,F):
        P=P+norm(P,F)*(np.where(P[:,1]<.30,.001,.005+.006*np.clip(1-abs(P[:,1]-kn)/.45,0,1))*np.clip((hy-.01-P[:,1])/.05,-.6,1))[:,None];t=np.clip((top+.21-P[:,1])/.20,0,1)[:,None];t=t*t*(3-2*t);return P*(1-t)+colle(P,.010)*t
    def botte(P,F):
        P=P.copy();y=P[:,1];m=y.max();k=np.clip((y-.085)/(m-.085),0,1);P[:,1]=np.where(y>.085,.085+k*(top-.085),y);t=np.clip((P[:,1]-.075)/.05,0,1)[:,None];Q=P+norm(P,F)*.004;return Q*(1-t)+colle(P,.020)*t
    met('pantalon',suit,dict(genre='tissu',col=PA,normale=mh.A+N,force=1.1),lambda t,y:not hautt(t,y) and y>.15,large)
    met('bottes',shoe,dict(genre='cuir',col=BO,normale=mh.A+'clothes/shoes04/shoes04_normal.png',force=.7),None,botte)
    met('yeux',clo('eyes/high-poly/high-poly.mhclo'),dict(genre='oeil',img=mh.A+f'eyes/materials/{yeux}_eye.png'))
    met('sourcils',clo(f'eyebrows/{sourcil}/{sourcil}.mhclo'),dict(genre='poil',img=mh.A+f'eyebrows/{sourcil}/{sourcil}.png',col=teinte_ch))
    met('cils',clo('eyelashes/eyelashes01/eyelashes01.mhclo'),dict(genre='poil',img=mh.A+'eyelashes/eyelashes01/eyelashes01.png',col=(.02,.015,.012)))
    if cheveux: met('cheveux',clo(f'hair/{cheveux}/{cheveux}.mhclo'),dict(genre='poil',img=mh.A+f'hair/{cheveux}/{cheveux}_diffuse.png',col=teinte_ch,melange=.55))
    return dict(K=K,L=L,tri=2*len(mh.BODY),J=J)
def fige(p,pose):
    """posed, feet on the ground, in Blender axes (x right of picture when seen from the front = left of the person, -y forward, z up)"""
    M=p['K'].pose(pose);O=[];bas=9
    for l in p['L']:
        Q=sq.peau(l['P'],l['Z'],M);O.append(Q)
        if l['nom'] in('bottes','corps'): bas=min(bas,Q[np.unique(np.concatenate(l['F']))][:,1].min())
    R=[]
    for l,Q in zip(p['L'],O):
        Q=Q-[0,bas,0];R.append(dict(nom=l['nom'],P=np.stack([Q[:,0],-Q[:,2],Q[:,1]],1).astype('f4'),F=l['F'],UV=l['UV'],mat=l['mat'],att=l.get('att'),**{k:l[k] for k in('mi','lisse') if k in l}))
    G=M;c=p['K'].TOUS
    def os(b,q=None):
        j=p['J'][q or b];i=c.index(b);x=M[0][i]@j+M[1][i]-[0,bas,0];return np.array([x[0],-x[2],x[1]])
    return R,os
