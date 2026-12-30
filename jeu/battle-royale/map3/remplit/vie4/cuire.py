"""cuire.py i n : cuit les batiments de rang i modulo n -> tirage_i.json : [batiment,[bx,by,bz],genre,[[modele,x,y,z,tour],...]]. Tout est controle ici contre les vraies collisions (batiment, objets, sol, bots, coffres, portes, escaliers)."""
from grille import *;from lots import *
import zlib,time
NI=json.load(open(ICI+'dims_moi.json')) if os.path.exists(ICI+'dims_moi.json') else {};DI.update(NI)
BP=np.array([p[:3] for p in D['bots']['points']]);BL=np.array(D['bots']['liens'],int)[:,:2];TB=cKDTree(BP[:,:2]);LM=(BP[BL[:,0]]+BP[BL[:,1]])/2;TL=cKDTree(LM[:,:2]);LL=np.hypot(*(BP[BL[:,0]]-BP[BL[:,1]])[:,:2].T).max()/2
PTS=[(c[0],c[1],c[2],1.1) for c in C['coffres']]+[(c[0],c[1],c[2],1.1) for c in D['coffres_fixes']]
for b in D['butin_m'].values(): PTS+=[(c[0],c[1],c[2],1.1) for c in b['coffres']]+[(c[0],c[1],c[2],.7) for c in b['butin']]
for t in D['tyroliennes']: PTS+=[(*t['de'],3.2),(t['de'][0],t['de'][1],t['de'][2]-3,3.2),(*t['a'],3.2),(t['a'][0],t['a'][1],t['a'][2]-3,3.2)]
for h in D['helis']: PTS.append((h[0],h[1],float(sol([h[0]],[h[1]])[0]),7.))
PTS=np.array(PTS,float);PETIT=[k for k in range(len(INST)) if RA[k]<4 and not INST[k][0].startswith('entrepot')];TP=cKDTree(XY[PETIT])
@njit(cache=True)
def rayon_mur(T,p,d,R):
    """distance exacte du premier triangle devant p dans la direction d"""
    m=R
    for t in range(len(T)):
        a=T[t,0];e=T[t,1]-a;f=T[t,2]-a;hx=d[1]*f[2]-d[2]*f[1];hy=d[2]*f[0]-d[0]*f[2];hz=d[0]*f[1]-d[1]*f[0];w=e[0]*hx+e[1]*hy+e[2]*hz
        if abs(w)<1e-10: continue
        s=p-a;u=(s[0]*hx+s[1]*hy+s[2]*hz)/w
        if u<0 or u>1: continue
        qx=s[1]*e[2]-s[2]*e[1];qy=s[2]*e[0]-s[0]*e[2];qz=s[0]*e[1]-s[1]*e[0];v=(d[0]*qx+d[1]*qy+d[2]*qz)/w
        if v<0 or u+v>1: continue
        r=(f[0]*qx+f[1]*qy+f[2]*qz)/w
        if 1e-6<r<m: m=r
    return m
def existe(l):
    """'a|b' -> le premier lot ou modele qui existe"""
    for a in l.split('|'):
        if a.startswith('nu_'): a=next((n for n in sorted(DI) if n.startswith(a) and max(DI[n][1][0]-DI[n][0][0],DI[n][1][1]-DI[n][0][1])<3.2),a)      # debut de nom : les modeles de la nuit arrivent au fil de l'eau
        L=LOTS.get(a) or ([(a,0,.03,0,0)] if a in DI else None)
        if L and all(m[0] in DI for m in L): return a,L
    return None,None
_g={}
def gab(a,L):
    """gabarit du lot : chaque objet (modele,u,v du centre,tour,dz,milieu) + largeur, profondeur, hauteur, hauteur contre le mur"""
    if a not in _g:
        P=[]
        for n,u,v0,t,dz in L:
            dz=DI[dz][1][2]-.004 if isinstance(dz,str) else dz
            lo,hi=np.array(DI[n][:2]);r=math.radians(t-DOS.get(n,90)+90);c,s=math.cos(r),math.sin(r);k=np.array([[x,y] for x in(lo[0],hi[0]) for y in(lo[1],hi[1])]);k=np.c_[k[:,0]*c-k[:,1]*s,k[:,0]*s+k[:,1]*c]     # repere : mur vers +y
            a0,a1=k.min(0),k.max(0);P.append((n,u-(a0[0]+a1[0])/2,-v0-a1[1],math.degrees(r),dz-max(lo[2],-.02) if lo[2]>-.06 else dz,u-(a1-a0)[0]/2,u+(a1-a0)[0]/2,v0,v0+(a1-a0)[1],hi[2]+dz))
        A=np.array([p[5:] for p in P]);_g[a]=(P,A[:,0].min(),A[:,1].max(),A[:,3].max(),A[:,4].max(),max((p[9] for p in P if p[7]<.3),default=1.))
    return _g[a]
def som(a): return np.pad(a.astype('i4').cumsum(0).cumsum(1),((1,0),(1,0)))
def boite(S,w,d): return S[w:,d:]-S[:-w,d:]-S[w:,:-d]+S[:-w,:-d]
TOUR={90:lambda a:a,270:lambda a:a[:,::-1],0:lambda a:a.T,180:lambda a:a[::-1].T}
ETAGE=26;RP=[1.2,1.2]      # RP : metres libres autour des portes, des escaliers
class Niveau:
    """un etage : libre (cases ou l'on peut poser), ob (hauteur du premier obstacle), murs, interdits"""
    def __init__(s,B,L,M,F,portes):
        s.B,s.L,s.M,s.F=B,L,M.copy(),F;s.ob=B.obstacle(L);s.W=[B.mur(L,h) for h in(.35,.95,1.45)];s.X=np.zeros(M.shape,bool);q=B.q;cx,cy=monde((B.t[0]+B.t[3])/2,(B.t[1]+B.t[4])/2,q);r=math.hypot(*B.dim[:2])*CEL/2;g=s.X;n,m=M.shape
        def met(P,ray):
            i,j=((P[:,:2]-B.o[:2])/CEL).astype(int).T;w=(i>=0)&(j>=0)&(i<n)&(j<m);z=np.zeros((n,m),bool);z[i[w],j[w]]=True;return dilate(z,ray)
        k=TL.query_ball_point((cx,cy),r+LL)
        if k:
            a,b=loc(BP[BL[k,0]],q),loc(BP[BL[k,1]],q);w=(np.minimum(a[:,2],b[:,2])<L+1.3)&(np.maximum(a[:,2],b[:,2])>L-.7);a,b=a[w],b[w]
            if len(a): t=np.linspace(0,1,120)[:,None,None];p=(a*(1-t)+b*t).reshape(-1,3);p=p[np.abs(p[:,2]-L)<1.3];g|=met(p,.5)
        p=loc(PTS[:,:3],q);p[:,2]-=L;w=np.abs(p[:,2])<1.2
        for ray in np.unique(PTS[w,3]): g|=met(p[w&(PTS[:,3]==ray)],ray)
        w=(B.R[:,2]>L-.5)&(B.R[:,2]<L+.7);z=np.zeros((n,m),bool);z[B.R[w,0].astype(int),B.R[w,1].astype(int)]=True;z&=~M|(s.ob<.8);z=nd.binary_opening(z,np.ones((3,3)));s.ESC=z.copy();g|=dilate(z,RP[1])
        k0=int((L-.34-B.o[2])/DZ);Z=B.Z[:,:,max(k0,0):k0+4];z=((np.abs(Z-L)>.1)&(np.abs(Z-L)<.33)).any(2)&~M;z=nd.binary_opening(z,np.ones((3,3)));z&=~dilate(nd.distance_transform_edt(z)*CEL>.45,.6);s.pas=z;g|=dilate(z,.3 if (F[M]>=20).mean()>.6 else 1.)          # sur un toit, un rebord de 20 cm n'est pas un escalier
        for b in KIT[B.n][1].get('battants') or []:
            if abs(b['z']-L)<.6: g|=met(np.array([[*b.get('d',(b['x'],b['y'])),0.]]),1.35)
        for k in TP.query_ball_point((cx,cy),r+4):
            nn,p,_=INST[PETIT[k]];z=p[2]-q[2]-L
            if -.4<z<1.9 and nn in DI:
                lo,hi=np.array(DI[nn][:2]);e=ec(p);gx,gy=np.meshgrid(np.arange(lo[0]*e-.05,hi[0]*e+.1,.08),np.arange(lo[1]*e-.05,hi[1]*e+.1,.08));t=loc(tourne(np.c_[gx.ravel()/e,gy.ravel()/e,0*gx.ravel()],p),q);i,j=((t[:,:2]-B.o[:2])/CEL).astype(int).T;w=(i>=0)&(j>=0)&(i<n)&(j<m);g[i[w],j[w]]=True
        # portes : sol libre sous un linteau, petit morceau
        s.portes=[];med=float(np.median(F[M&(F<9)])) if (M&(F<9)).any() else 9.;d=M&(F>1.8)&(F<min(2.85,med-.2));l,c=nd.label(d)
        for k,sl in enumerate(nd.find_objects(l)):
            h=sorted((x.stop-x.start)*CEL for x in sl);a=int((l[sl]==k+1).sum())*CEL*CEL
            if h[1]<=4.6 and h[0]<=1.1 and .08<a and s.passage(sl,l[sl]==k+1): s.portes.append((sl,l[sl]==k+1))
        s.D=np.zeros(M.shape,bool)
        for sl,z in s.portes: s.D[sl]|=z
        g|=dilate(s.D,RP[0])
    def passage(s,sl,z):
        """vraie porte : on passe a travers le mur ; faux linteau (corniche, appui, barre) : un mur juste derriere"""
        c=np.argwhere(z)+[x.start for x in sl];d=[x.stop-x.start for x in sl];W=s.W[2]|s.W[1];ok=[]
        for ax in(0,1):
            if d[ax]>1.3*d[1-ax]: ok.append(False);continue
            f=[]
            for g in(-1,1):
                p=c[c[:,ax]==(sl[ax].start if g<0 else sl[ax].stop-1)].copy();r=[]
                for e in(1,2,3): q=p.copy();q[:,ax]+=g*e;q=q[((q>=0)&(q<W.shape)).all(1)];r.append(W[tuple(q.T)].mean() if len(q) else 0.)
                f.append(max(r)<.5)
            ok.append(all(f))
        return any(ok)
    def pose(s,a,L,zone,rng,mur=None,devant=1.2,taux=.85):
        """cherche dans la zone (masque) une place dos a un mur ; mur : masque a la place du vrai mur (bord de toit, rambarde). -> objets poses ou None"""
        P,u0,u1,dep,haut,hm=gab(a,L);w,d=int(math.ceil((u1-u0)/CEL-.2)),int(math.ceil(dep/CEL-.2));w,d=max(w,1),max(d,1);ij=np.argwhere(zone)
        if not len(ij): return None
        (i0,j0),(i1,j1)=np.maximum(ij.min(0)-16,0),np.minimum(ij.max(0)+17,zone.shape);f=(slice(i0,i1),slice(j0,j1));lib=(zone&(s.ob>haut+.04)&~s.X)[f];pas=(s.ob>1.75)[f];best=None
        Ws=[mur[f]] if mur is not None else [x[f] for x,h in zip(s.W,(0,1.05,1.5)) if hm>h]
        for th in(0,90,180,270):
            T=TOUR[th];l=T(lib)
            if l.shape[0]<w+2 or l.shape[1]<d+16: continue
            V=boite(som(l),w,d)==w*d
            if not V.any(): continue
            for x in Ws: x=T(x);y=x.copy();y[:,:-1]|=x[:,1:];q=boite(som(y),w,1);t=np.zeros(V.shape,bool);k=min(V.shape[1],q.shape[1]-d);t[:,:k]=q[:V.shape[0],d:d+k]>=taux*w;V&=t
            if not V.any(): continue
            e=int(devant/CEL);q=boite(som(T(pas)),w,e);t=np.zeros(V.shape,bool);t[:,e:]=q[:V.shape[0],:V.shape[1]-e]>=.97*w*e;V&=t;c=np.argwhere(V)
            if not len(c): continue
            coin=np.zeros(len(c));o=T(~pas);co=boite(som(o),1,d);g=c[:,0];coin+=(co[np.maximum(g-2,0),c[:,1]]>d*.6);k=np.minimum(g+w+1,co.shape[0]-1);coin+=(co[k,c[:,1]]>d*.6);sc=rng.random(len(c))+.5*coin;m=sc.argmax()
            if best is None or sc[m]>best[0]:
                I,J=np.meshgrid(np.arange(i0,i1),np.arange(j0,j1),indexing='ij');r=(slice(c[m,0],c[m,0]+w),slice(c[m,1],c[m,1]+d));best=(sc[m],th,T(I)[r],T(J)[r])
        if best is None: return None
        _,th,I,J=best;ro=s.ob.copy();ro[I,J]=0;
        if not s.passe(ro,I,J): s.X[I,J]=True;return None
        g=math.radians(th);dx,dy=math.cos(g),math.sin(g);cu,cv=(I.mean()+.5)*CEL+s.B.o[0],(J.mean()+.5)*CEL+s.B.o[1]      # centre de l'emprise
        bu,bv=cu+dx*d*CEL/2,cv+dy*d*CEL/2;lo=np.array([bu,bv,s.L])-2.6;w_=((s.T_().max(1)>lo)&(s.T_().min(1)<lo+5.2)).all(1) if mur is None else None
        r=0.
        if mur is None and w_.any(): r=min(rayon_mur(s.T_()[w_],np.array([bu-dx*.15+k*-dy,bv-dy*.15+k*dx,s.L+min(.35,hm*.6)]),np.array([dx,dy,0.]),.6) for k in(-(u1-u0)*.35,0.,(u1-u0)*.35))-.15;r=r-.02 if r<.4 else 0.
        r=min(max(r,-.1),.14);bu+=dx*r;bv+=dy*r;um=(u0+u1)/2;out=[]
        for n,u,v,t,dz,a0,a1,v0,*_ in P:
            u-=um;e=0.
            if n.startswith(MURAL):
                c=(a0+a1)/2-um;e=rayon_mur(s.T_()[w_],np.array([bu+dy*c-dx*(v0+.2),bv-dx*c-dy*(v0+.2),s.L+dz+.25]),np.array([dx,dy,0.]),.6)-.205 if mur is None and w_.any() else 9.
                if not -.15<e<.25: continue          # pas de mur derriere : pas de cadre
            out.append([n,bu+dy*u+dx*(v+e),bv-dx*u+dy*(v+e),s.L+dz,t+th-90])       # repere du lot : u=(dy,-dx) (a droite face au mur), mur = +v
        s.ob[I,J]=0;s.X[I,J]=True;s.M[I,J]=False;return out or None
    def T_(s):
        if not hasattr(s.B,'moi_T'): s.B.moi_T=loc(tourne(col(s.B.n),s.B.q),s.B.q)
        return s.B.moi_T
    def passe(s,ro,I,J):
        """le passage (90 cm) reste d'un seul tenant autour de l'objet"""
        f=(slice(max(I.min()-22,0),I.max()+23),slice(max(J.min()-22,0),J.max()+23));e=disque(.45);a=nd.binary_erosion((s.ob[f]>1.75),e,border_value=1);b=nd.binary_erosion(ro[f]>1.75,e,border_value=1);la,na=nd.label(a)
        for k in range(1,na+1):
            lb,nb=nd.label(b&(la==k));t=np.bincount(lb.ravel())[1:]
            if (t>12).sum()>1 or (nb==0 and (la==k).sum()>60): return False
        return True
def batiment(n,q,lieu):
    rng=np.random.default_rng(zlib.crc32(('%s %.1f %.1f'%(n,q[0],q[1])).encode()));B=Bat(n,q);fam=famille(n);R=[];fo=1. if lieu in GRANDES else .8;st=dict(pieces=0,meublees=0,toits=0,balcons=0,portes=0,vides=0);hab=rng.random()<.36;nb=0;vus={};et=[]
    fait=lambda g,o:R.append([n,[round(v,2) for v in q[:3]],g,[[m,*[round(float(v),3) for v in (*monde(u,v_,q),z+q[2])],round((t+q[3])%360,2)] for m,u,v_,z,t in o]])
    for L,M,F in B.niveaux():
        N=Niveau(B,L,M,F,None);ici=sum(c for l,c in et if abs(l-L)<1.5);hs=L-B.TE;lib=M&(N.ob>1.75);clos=None;W15=B.mur(L,1.5)
        # --- toits et balcons
        ext=lib&(hs>2.3);l,k=nd.label(ext&~N.D)
        for i,sl in enumerate(nd.find_objects(l)):
            z=l==i+1;a=z.sum()*CEL*CEL
            if a<1.1: continue
            ij=np.argwhere(z)[::max(1,int(z.sum())//40)];ciel=float((F[z]>=20).mean());cl=float(rayons(W15,ij[:,0].astype('i8'),ij[:,1].astype('i8'),16,CEL,25.).mean());large=2*nd.distance_transform_edt(np.pad(z[sl],1)).max()*CEL;pr=dilate(z,.35);bas=N.W[0]&pr;ram=(B.mur(L,.8)&~W15)&pr;hau=W15&pr
            if large<=2.9 and a<60 and cl<.66 and ram.sum()*CEL*CEL>.12 and hau.sum()*CEL*CEL>.12 and large>=.75:
                st['balcons']+=1;c=[x for x in BALCON];rng.shuffle(c);c=[c_ for c_ in ('bacs|bac',)]+[x for x in c if x!='bacs|bac'];m=1+int(a>2.2)+int(a>5)+int(a>14);p=0
                for x in c[:m+3]:
                    if p>=m: break
                    nom,lo=existe(x.split('|')[0]) if rng.random()<.6 else existe(x.split('|')[-1])
                    if not lo: nom,lo=existe(x)
                    if not lo: continue
                    r=N.pose(nom,lo,z,rng,None,.45 if large<1.6 else .8,.7)
                    if r: fait('balcon',r);p+=1
            elif ciel>.75 and cl<.62 and a>=6 and large>=2.4:
                st['toits']+=1;vide=~M&(N.ob>1.);zz=z&~dilate(vide&dilate(z,.3),.35);bord=~zz&~(z&~zz&False);c=list(TOIT);m=int(np.interp(a,[6,20,60,200,600],[1,2,4,6,9])*fo+rng.random()*.8);p=0;acces=len(TB.query_ball_point(monde(*(np.argwhere(z).mean(0)*CEL+B.o[:2]),q),max(6,math.sqrt(a)*.7)))>0;rng.shuffle(c)
                if hab and a>30: c=[*rng.permutation(HABITE)[:3],*c];m+=2
                dern=None
                for x in c*2:
                    if p>=m: break
                    nom,lo=existe(x)
                    if not lo or nom==dern: continue
                    r=N.pose(nom,lo,zz,rng,bord,.9,.8)
                    if r: fait('toit',r);p+=1;dern=nom
        # --- pieces
        ins=lib&(F<9)&~N.D;l,k=nd.label(nd.binary_opening(ins,np.ones((5,5))))
        for i,sl in enumerate(nd.find_objects(l)):
            z=l==i+1;a=z.sum()*CEL*CEL
            if a<3: continue
            ij=np.argwhere(z)[::max(1,int(z.sum())//40)];cl=float(rayons(W15,ij[:,0].astype('i8'),ij[:,1].astype('i8'),16,CEL,25.).mean())
            if cl<.68: continue
            st['pieces']+=1;sl2=tuple(slice(max(x.start-6,0),x.stop+6) for x in sl);plein=nd.binary_fill_holes(nd.binary_closing(np.pad(z[sl2],8),disque(.7)))[8:-8,8:-8]&~z[sl2];enc=float(((N.ob[sl2]<1.75)&~W15[sl2]&plein&(N.ob[sl2]>.05)).sum()*CEL*CEL)/a;deja=0
            for k_ in TP.query_ball_point(monde(*(np.argwhere(z).mean(0)*CEL+B.o[:2]),q),12):
                nn,p,_=INST[PETIT[k_]];u=loc(np.array(p[:3],float),q);ii=((u[:2]-B.o[:2])/CEL).astype(int)
                if -.4<u[2]-L<1.8 and 0<=ii[0]-sl[0].start+5<sl[0].stop-sl[0].start+10 and 0<=ii[1]-sl[1].start+5<sl[1].stop-sl[1].start+10: deja+=1
            m=np.interp(a,[3,6,12,25,60,200],[1,2,2.6,3.6,5,8])*fo-deja*.7-min(enc,.4)*12
            if m<.6: st['meublees']+=1;continue
            m=int(m+rng.random()*.6);ch=MOTS[fam];ty=ch[(nb+(L>2)*1)%len(ch)];nb+=1;large=2*nd.distance_transform_edt(np.pad(z[sl],1)).max()*CEL
            if fam in('logement','hotel') and a<6: ty='sdb'
            if large<1.75: ty='couloir';m=min(m,1)
            c=PIECES[ty];c=c[:2]+list(rng.permutation(c[2:]));p=0;nob=0;cap=min(np.interp(a,[3,6,12,25,60,200],[2,4,8,12,17,26]),ETAGE-ici);la=set()
            for x in c+c[2:]:
                if p>=m or nob>=cap: break
                noms=x.lstrip('>').split('|');noms=noms if x[0]=='>' else list(rng.permutation(noms));noms.sort(key=lambda k:(k in la,vus.get(k,0) if x[0]=='>' else 0))      # pas deux fois le meme ensemble dans une piece, ni de suite dans un batiment
                for k in noms:
                    nom,lo=existe(k)
                    if not lo or nob+len(lo)>cap+1 or ici+nob+len(lo)>ETAGE or (k in la and a<40): continue
                    r=N.pose(nom,lo,z,rng,None,1.2 if a>7 else .8)
                    if r: fait('piece %s %d'%(ty,p),r);p+=1;nob+=len(r);la.add(k);vus[k]=vus.get(k,0)+1;break
            ici+=nob;et.append((L,nob))
            if not p: st['vides']+=1
        # --- seuils
        if abs(float(np.median(hs[M])))<1.6 and len(N.portes)<60:
            for sl,z in N.portes: seuil(B,N,sl,z,rng,fait,st,W15,fam)
    return R,st
def appui(B,u,v,w,d,z,h):
    """le sol sous un rectangle (repere du batiment) entre z-.6 et z+.25 : hauteur, ou None s'il penche ou si quelque chose gene"""
    i0,i1,j0,j1=[int((x-B.o[k])/CEL) for x,k in((u-w/2,0),(u+w/2,0),(v-d/2,1),(v+d/2,1))]
    if i0<0 or j0<0 or i1>=B.dim[0] or j1>=B.dim[1]: return None
    k0=int((z-.6-B.o[2])/DZ);k1=int((z+.25-B.o[2])/DZ)+1;Z=B.Z[i0:i1+1,j0:j1+1,max(k0,0):k1].max(2)
    if Z.size==0 or Z.min()<z-.6 or np.ptp(Z)>.07: return None
    t=float(np.median(Z));k=int((t+.05-B.o[2])/DZ)+1
    return None if B.A[i0:i1+1,j0:j1+1,k:k+int(h/DZ)+1].any() else float(Z.min())+.01
def seuil(B,N,sl,z,rng,fait,st,W15,fam):
    di,dj=[(x.stop-x.start)*CEL for x in sl]
    if max(di,dj)<.7 or max(di,dj)>3.2 or abs(di-dj)<.25: return
    c=np.argwhere(z).mean(0)+np.array([sl[0].start,sl[1].start])+.5;cu,cv=c*CEL+B.o[:2];t=np.array([1.,0]) if di>dj else np.array([0,1.]);n=t[::-1].copy();lar,ep=max(di,dj),min(di,dj)
    for s in(1,-1):
        p=np.array([cu,cv])+n*s*(ep/2+1.3);i,j=((p-B.o[:2])/CEL).astype(int)
        if not(0<=i<B.dim[0] and 0<=j<B.dim[1]): continue
        if rayons(W15,np.array([i]),np.array([j]),16,CEL,25.)[0]>.55 or N.F[i,j]<20 and N.M[i,j]: continue
        st['portes']+=1;q=B.q
        def libre(u,v,r):
            x,y=monde(u,v,q);k=TP.query_ball_point((x,y),r+1.2);z_=N.L+q[2]
            if any(math.hypot(XY[PETIT[a]][0]-x,XY[PETIT[a]][1]-y)<r+min(RA[PETIT[a]],1.) and abs(INST[PETIT[a]][1][2]-z_)<1.5 for a in k): return False
            return not ((np.hypot(PTS[:,0]-x,PTS[:,1]-y)<PTS[:,3]+.2)&(np.abs(PTS[:,2]-z_)<1.5)).any()
        g=math.degrees(math.atan2(n[1]*s,n[0]*s))                     # vers dehors
        if fam not in('atelier','ferme','garage','gare') and lar<2.2:
            u,v=np.array([cu,cv])+n*s*(ep/2+.5);zz=appui(B,u,v,*((1.,.6) if t[0] else (.6,1.)),N.L,1.7)
            if zz is not None and libre(u,v,.3): fait('seuil',[['dt_tapis_b@.48',u,v,zz,g+90]])
        ch=[('dt_urne','dt_urne'),('nu_plante_d','nu_plante_d'),('nu_pot_fleurs','nu_pot_fleurs'),('dt_bac','dt_bac'),('dt_urne','mo_poubelle'),('dt_bac','rp_bac_vert')][int(rng.integers(6))]
        for m,cote in zip(ch if fam not in('atelier','ferme','garage') else ('mo_poubelle','dt_fut_a'),(1,-1)):
            if m not in DI: continue
            lo,hi=np.array(DI[m][:2]);w,d,h=hi-lo;ok=False
            for e in np.arange(lar/2+w/2+.15,lar/2+w/2+1.3,.15):
                for r in np.arange(-.3,1.,.1):
                    u,v=np.array([cu,cv])+t*cote*e+n*s*(ep/2+r+d/2);dm=np.array([cu,cv])+t*cote*e+n*s*(ep/2+r-.12);i,j=((dm-B.o[:2])/CEL).astype(int);k=int((N.L+.5-B.o[2])/DZ)
                    if not(0<=i<B.dim[0] and 0<=j<B.dim[1]) or not B.A[i,j,k]: continue
                    zz=appui(B,u,v,*((w,d) if t[0] else (d,w)),N.L,h)
                    if zz is None or not libre(u,v,max(w,d)/2): continue
                    if (lambda a:a is not None and bots(a,N.L+q[2]))(monde(u,v,q)): continue
                    mi=(lo+hi)[:2]/2;a=g+180-90;ca,sa=math.cos(math.radians(a)),math.sin(math.radians(a));fait('seuil',[[m,u-(mi[0]*ca-mi[1]*sa),v-(mi[0]*sa+mi[1]*ca),zz-max(min(lo[2],0),-.02),a]]);ok=True;break
                if ok: break
def bots(p,z,r=.75):
    """un lien de bot passe-t-il a moins de r ?"""
    k=TL.query_ball_point(p,LL+r)
    if not k: return False
    a,b=BP[BL[k,0]],BP[BL[k,1]];d=b-a;l=np.maximum((d[:,:2]**2).sum(1),1e-9);t=np.clip(((np.array(p)-a[:,:2])*d[:,:2]).sum(1)/l,0,1);c=a+d*t[:,None];return bool(((np.hypot(c[:,0]-p[0],c[:,1]-p[1])<r)&(np.abs(c[:,2]-z)<1.4)).any())
def choix():
    lieu={(round(b['x'],1),round(b['y'],1)):b.get('lieu') for b in C['bat']};return [(n,q,lieu.get((round(q[0],1),round(q[1],1)),'')) for n in sorted(C['inst']) if n.startswith('entrepot_') and not SAUTE.search(n) and 'taille' in KIT[n][1] for q in C['inst'][n] if q[2]>-100 and math.hypot(q[0]-165,q[1]-70)<840]
if __name__=='__main__':
    a,n=int(sys.argv[1]),int(sys.argv[2]);L=choix();L=[b for b in L if re.search(sys.argv[3],b[0])] if len(sys.argv)>3 else L;R=[];t=time.time();T={}
    for b in L[a::n]:
        try: r,s=batiment(*b)
        except Exception as e:
            import traceback;print('RATE',b[0],repr(e)[:150],traceback.format_exc().split('\n')[-4][:150]);continue
        R+=r
        for k in s: T[k]=T.get(k,0)+s[k]
        if len(sys.argv)>3: print(b[0],famille(b[0]),s,{g:sum(len(o[3]) for o in r if o[2].split()[0]==g) for g in('toit','balcon','piece','seuil')})
    json.dump(R,open(ICI+'essai/tirage_%d.json'%a,'w'));print(a,len(L[a::n]),'batiments',round(time.time()-t,1),'s',T,'objets',{g:sum(len(o[3]) for o in R if o[2].split()[0]==g) for g in('toit','balcon','piece','seuil')})
