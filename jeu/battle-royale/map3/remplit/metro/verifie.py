"""verifie.py : marche a pied dans la ligne (capsule .33 x 1,8), etancheite, terrain, voisins"""
import sys,json,math,numpy as np
S='/tmp/claude-0/s/676820219990/scratchpad/equipes/';import plan_mt as P,pose_metro as PM
src=open(S+'remplit/batiments/grille.py').read().split('class Bat')[0].replace("ICI=S+'remplit/batiments/'","ICI=S+'remplit/metro/'").replace('(cache=True)','');g={'__name__':'x','__file__':S+'remplit/batiments/grille.py'};exec(compile(src,'g','exec'),g)
j=json.load(open('kit/pret/mt_kit.json'))['assets'];g['KIT'].update({n:('kit/pret/mt_kit.bin',a) for n,a in j.items()});O,K=PM.places();G=[];sans=set()
for m,x,y,z,a in O:
    c=g['col'](m);c=g['tourne'](c,[x,y,z,a,1,0]) if len(c) else None
    if c is None: sans.add(m);continue
    G.append((m,c))
MT=np.concatenate([c for m,c in G if m.startswith('mt_')]);V=[]
for n in P.BOU:
    x,y=P.bouche(n)['P'](P.bouche(n)['L']-2,0)
    for k in g['voisins'](x,y,9): m,p,_=g['INST'][k];c=g['col'](m);V+=[g['tourne'](c,p)] if len(c) else []
T=np.concatenate([MT]+[c for m,c in G if not m.startswith('mt_')]+V).astype('f8');lo,hi=T.min(1),T.max(1);J,_=P.regles()
def terre(x,y,z):
    h=None
    for q in J:
        if z>=q[9]: continue
        X,Y=x-q[0],y-q[1];u,v=X*q[2]+Y*q[3],-X*q[3]+Y*q[2]
        if q[4]<u<q[6] and q[5]<v<q[7]: h=q[8] if h is None else min(h,q[8])
    return P.sol(x,y) if h is None else h
def sousp(x,y,z,Q):
    best=terre(x,y,z)
    for p in Q:
        a,b,c=p;d=(b[1]-c[1])*(a[0]-c[0])+(c[0]-b[0])*(a[1]-c[1])
        if abs(d)<1e-9: continue
        s=((b[1]-c[1])*(x-c[0])+(c[0]-b[0])*(y-c[1]))/d;t=((c[1]-a[1])*(x-c[0])+(a[0]-c[0])*(y-c[1]))/d
        if s<-1e-6 or t<-1e-6 or s+t>1+1e-6: continue
        h=s*a[2]+t*b[2]+(1-s-t)*c[2]
        if best<h<z+.62: best=h
    return best
def dist(q,Q):
    a,b,c=Q[:,0],Q[:,1],Q[:,2];n=np.cross(b-a,c-a);l=np.linalg.norm(n,axis=1);k=l>1e-9;a,b,c,n=a[k],b[k],c[k],n[k]/l[k][:,None];h=((q-a)*n).sum(1);p=q-h[:,None]*n;I=np.ones(len(a),bool);D=np.full(len(a),9e9)
    for u,v in((a,b),(b,c),(c,a)): I&=(np.cross(v-u,p-u)*n).sum(1)>=-1e-9;e=v-u;t=np.clip(((q-u)*e).sum(1)/(e*e).sum(1),0,1);D=np.minimum(D,np.linalg.norm(q-u-t[:,None]*e,axis=1))
    return np.where(I,abs(h),D).min() if len(a) else 9.
def marche(nom,pts,z):
    mx=0;bad=[]
    for (x0,y0),(x1,y1) in zip(pts,pts[1:]):
        n=max(1,int(math.hypot(x1-x0,y1-y0)/.07))
        for i in range(n+1):
            x,y=x0+(x1-x0)*i/n,y0+(y1-y0)*i/n;w=(lo[:,0]<x+.6)&(hi[:,0]>x-.6)&(lo[:,1]<y+.6)&(hi[:,1]>y-.6)&(lo[:,2]<z+2.6)&(hi[:,2]>z-1.5);Q=T[w];s=max(sousp(x+a,y+b,z,Q) for a,b in((0,0),(.18,0),(-.18,0),(0,.18),(0,-.18)));mx=max(mx,abs(s-z));
            if s-z<-1.2: bad.append(('chute',round(x,1),round(y,1),round(z-P.ZR,2),round(s-P.ZR,2)))
            z=s;d=min(dist(np.array([x,y,z+k]),Q) for k in(.62,1.,1.45))
            if d<.3: bad.append(('mur',round(x,1),round(y,1),round(z-P.ZR,2),round(float(d),2)))
    print(nom,'arrivee z',round(z-P.ZR,2),'plus haute marche',round(mx,3),'gene',len(bad),bad[:2]);return z
W=lambda c,u,v:P.monde(c,P.AX,u,v)
for n,(c,u,s,d) in P.BOU.items():
    b=P.bouche(n);z=P.sol(*b['P'](b['L']+2.2,0))
    if n=='sec': pts=[b['P'](b['L']+2.2,0),b['P'](.4,0),W(P.A,106.,-2.4)];marche(n+' descend',pts,z);marche(n+' remonte',pts[::-1],P.ZR);continue
    lp=.6 if d=='+y' else 2.45;f=-.27 if d=='+x' else .27 if d=='-x' else .23;e=1 if c is P.A else -1;v_=4.3 if n in('a2','b1') else 5.5;H=lambda x,y:P.monde(b['o'],b['cap'],x,y)
    pts=[b['P'](b['L']+2.2,0),b['P'](b['h']+.4,0),b['P'](lp+.35,f),b['P'](lp-1.5,f),H(0,1.2 if d!='+y' else 2.),H(0,-1.9),W(c,u+.1,s*v_),W(c,e*18.4,s*v_),W(c,e*19.3,s*v_),W(c,e*19.3,s*2.7),W(c,e*23,-1.2)];marche(n+' descend',pts,z);marche(n+' remonte',pts[::-1],P.ZR)
marche('tunnel A-B',[W(P.A,u,v) for u,v in((22,-1.),(138,-1.))],P.ZR)
for k,a,b in((-8.05,-14.19,-2.81),(8.27,2.13,5.93)): marche('rame, du quai au quai',[W(P.A,*q) for q in((a,5.4),(a,1.85),(b,1.85),(b,5.4))],P.ZR+P.QZ)
for u in(-10.39,9.66): marche('rame, depuis la voie',[W(P.A,*q) for q in((u,-1.2),(u,1.85))],P.ZR)
# etancheite : rayons depuis l'interieur
rng=np.random.default_rng(1);fuite=0;tot=0;ex=[];A3=[(u,v,z) for u in np.arange(-19,180,6.) for v,z in((-3.2,1.7),(3.3,2.))]
for u,v,z in A3:
    q=np.array([*W(P.A,u,v),P.ZR+z]);D=rng.normal(size=(60,3));D/=np.linalg.norm(D,axis=1)[:,None];w=(lo[:,0]<q[0]+45)&(hi[:,0]>q[0]-45)&(lo[:,1]<q[1]+45)&(hi[:,1]>q[1]-45);a,b,c=(MT[w[:len(MT)]][:,i] for i in range(3));e1,e2=b-a,c-a
    for d in D:
        p=np.cross(d,e2);de=(e1*p).sum(1);de=np.where(abs(de)<1e-9,1e-9,de);t_=q-a;s=(t_*p).sum(1)/de;r=np.cross(t_,e1);t=(r@d)/de;k=(e2*r).sum(1)/de;tot+=1
        if not((s>-1e-4)&(t>-1e-4)&(s+t<1.0001)&(k>0)).any(): fuite+=1;ex.append((round(u),round(v),[round(float(f),1) for f in d]))
print('rayons sans mur',fuite,'/',tot,ex[:4])
# terrain et voisins : tout ce qui est enterre reste sous terre ; rien des autres ne descend dedans
R=np.load('raster.npz')['B'];mi=[];vo=[]
for m,x,y,z,a in O:
    if not m.startswith('mt_') or 'bouche' in m: continue
    t=j[m]['taille']
    for u in np.arange(t[0],t[3]+.1,1.):
        for v in np.arange(t[1],t[4]+.1,1.):
            X,Y=P.monde((x,y),a,u,v);h=t[5]
            if 'hall' in m: b=P.bouche(m[8:]);l=[q for q in np.arange(b['h'],b['lo'],.3) if math.hypot(b['P'](q,0)[0]-X,b['P'](q,0)[1]-Y)<1.4];h=4.1 if not l else b['ztop']-(b['L']-max(l))/P.TR*b['r']+3.
            mi.append((round(P.sol(X,Y)-z-h,2),m));q=R[int((X+685)*2),int((Y+780)*2)]
            if P.sol(X,Y)+min(0,q)<z+h: vo.append((m,round(X),round(Y),round(float(q),1)))
print('terre au-dessus des plafonds, mini',min(mi),'; objets de la map qui descendent dedans',len(vo),vo[:4],'; sans collision',sans)
print('regles : marge terrain - haut mini',min(round(min(P.sol(*P.monde(q[:2],math.degrees(math.atan2(q[3],q[2])),u,v)) for u in np.arange(q[4],q[6],.5) for v in np.arange(q[5],q[7],.5))-q[9],2) for q in J if q[9]<1e6))
