"""bords.py : les bords des routes, sur une map deja mise en formes (m2_voies.*). Appele par pose_neuf.py (5 bis) ; memo : nuit/bords/MEMO.md
trottoirs(P)      : un trottoir ou une bordure qui mord sur une chaussee descend sous elle (bateau) ; raccorde aussi les chaussees d'un lieu a la voie neuve (RACCORDS)
murs(P,HF,W)      : murs de soutenement (MURS) : terre derriere, bande de trottoir au bord de la route ; rend l'objet a finir
pied(M,BM)        : dit a percees.py ou sont ces murs
fini(M,HF,C)      : apres percees.corrige : C['soutiens'] (dessin et collisions : soutiens29.js), C['dessous'], garde-corps dans nuit/bords/garde.json"""
import json,gzip,math,numpy as np
from scipy.ndimage import distance_transform_edt as edt
import percees as PC
S0='/tmp/claude-0/s/676820219990/scratchpad/equipes/';N,R_=2561,1280;e_=.1
MURS=[('rue_15',(77,-315),11,'aval'),('p9',(-307,458),18,'aval'),('rue_15',(130,-319),11,'aval'),('nord',(743,188),12,'amont')]      # voie, point du vide, demi-longueur, vide en contrebas ou talus au-dessus
RACCORDS=[('TÔLE-FROIDE','tole',4.),('COUP-FRANC','acces_stade_parking_est_1',3.),('COUP-FRANC','acces_stade_parking_est_2',3.),('PORT-ROUILLE','acces_port_terminal_1',3.)]      # lieu, voie, largeur de la pente
def lis(P): return json.load(open(P+'m2_voies.json')),bytearray(gzip.open(P+'m2_voies.bin.gz').read())
def ecris(P,J,B):
    L=[];o=0      # seuls les morceaux encore utilises
    for f in J:
        w=4 if f['nv']>65535 else 2
        for k,n in dict(p=f['nv']*6,q=f['nv']*4,u=f['nv']*8,b=f['nv']*(8 if f['m'].startswith('sol_') else 4),x=f['ni']*w).items(): m=bytes(B[f[k]:f[k]+n]);m+=b'\0'*((4-len(m)%4)%4);L.append(m);f[k]=o;o+=len(m)
    B=b''.join(L);open(P+'m2_voies.bin.gz','wb').write(gzip.compress(bytes(B),7,mtime=0));json.dump(J,open(P+'m2_voies.json','w',encoding='utf8'),ensure_ascii=False,separators=(',',':'))
def ouvre(f,B):
    n=f['nv'];g=lambda t,k,c:np.frombuffer(bytes(B[f[k]:f[k]+n*c*np.dtype(t).itemsize]),t).reshape(-1,c)
    w='<u4' if n>65535 else '<u2';V=g('<u2','p',3)/65535*np.array(f['sz'])+np.array(f['mn']);return np.stack([V[:,0],-V[:,2],V[:,1]],1),np.frombuffer(bytes(B[f['x']:f['x']+f['ni']*int(w[2])]),w).reshape(-1,3).astype(int),np.c_[g('i1','q',4),g('<f4','u',2),g('<i2','b',4)].astype('f8')
def ferme(f,B,P,I,A):
    """remet une forme changee a la fin du fichier"""
    def met(b):
        r=len(B);B.extend(b);B.extend(b'\0'*((4-len(B)%4)%4));return r
    V=np.stack([P[:,0],P[:,2],-P[:,1]],1);mn=V.min(0);sz=np.maximum(V.max(0)-mn,1e-3);f.update(nv=len(P),ni=int(I.size),mn=[round(float(v),3) for v in mn],sz=[round(float(v),4) for v in sz]);f['p']=met(np.round(np.clip((V-np.array(f['mn']))/np.array(f['sz']),0,1)*65535).astype('<u2').tobytes());f['q']=met(np.round(A[:,:4]).astype('i1').tobytes());f['u']=met(A[:,4:6].astype('<f4').tobytes());f['b']=met(np.round(A[:,6:10]).astype('<i2').tobytes());f['x']=met(I.astype('<u4' if len(P)>65535 else '<u2').tobytes());return f
def coupe(P,I,A,pres,pas):
    """coupe en deux les cotes plus longs que `pas` dont un point est `pres` d'une chaussee ; meme choix des deux cotes d'une arete : aucune fente"""
    for _ in range(8):
        K=np.concatenate([I[:,[0,1]],I[:,[1,2]],I[:,[2,0]]]);pt=np.round(P*200).astype(int);lo=np.linalg.norm(P[K[:,0]]-P[K[:,1]],axis=1);L=np.flatnonzero(lo>pas)
        if not len(L): break
        t=np.linspace(0,1,25)[:,None,None];q=(P[K[L,0]][None]*(1-t)+P[K[L,1]][None]*t);L=L[pres(q.reshape(-1,3)).reshape(25,-1).any(0)]
        if not len(L): break
        k=np.sort(K[L],1);u,inv=np.unique(k,axis=0,return_inverse=True);m=len(P)+np.arange(len(u));P=np.r_[P,(P[u[:,0]]+P[u[:,1]])/2];A=np.r_[A,(A[u[:,0]]+A[u[:,1]])/2];M=np.full(len(K),-1);M[L]=m[inv.ravel()];M=M.reshape(3,-1).T;o=[]
        for (a,b,c),(x,y,z) in zip(I[(M>=0).any(1)],M[(M>=0).any(1)]):
            v=[a]+([x] if x>=0 else [])+[b]+([y] if y>=0 else [])+[c]+([z] if z>=0 else [])
            if x>=0 and y>=0 and z>=0: o+=[(a,x,z),(x,b,y),(z,y,c),(x,y,z)]
            else:
                s=next(i for i,w in enumerate(v) if w in(x,y,z) and w>=0);v=v[s:]+v[:s];o+=[(v[0],v[i],v[i+1]) for i in range(1,len(v)-1)]
        I=np.r_[I[~(M>=0).any(1)],np.array(o)]
    return P,I,A
def trottoirs(P):
    J,B=lis(P);W=json.load(open(P+'m2_reseau.json'))['W'];n0=0;bas=0;R={k:ouvre(f,B) for k,f in enumerate(J) if f['n'].startswith('chaussee')}
    for lieu,voie,la in RACCORDS:      # une vieille chaussee qui touche une voie neuve plus haute ou plus basse la rejoint en pente
        w=next(w for w in W if w['nom']==voie);p=np.array(w['P'],float)*[1,-1];h=np.array(w['h']);n=0
        from scipy.spatial import cKDTree
        t=cKDTree(p)
        for k in [k for k in R if J[k].get('lieu')==lieu]:
            V,I,A=R[k];pr=lambda q:np.abs(t.query(q[:,:2])[0]-w['l']/2)<la+1;V,I,A=coupe(V,I,A,pr,1.);d,i=t.query(V[:,:2]);x=d-w['l']/2;f=np.clip(1-x/la,0,1)*(np.abs(h[i]-V[:,2])<1.8);dz=(h[i]-.05-V[:,2])*f;V=V.copy();V[:,2]+=dz;n+=int((np.abs(dz)>.05).sum());ferme(J[k],B,V,I,A);R[k]=(V,I,A)
        print('   raccord',lieu,voie,n,'points')
    bb={k:(*V[:,:2].min(0),*V[:,:2].max(0)) for k,(V,_,_) in R.items()}
    for f in J:
        if not f['n'].startswith(('dalle','bordure')): continue
        V,I,A=ouvre(f,B);x0,y0=np.floor(V[:,:2].min(0))-3;x1,y1=np.ceil(V[:,:2].max(0))+3;Q=[k for k,b in bb.items() if b[0]<x1 and b[2]>x0 and b[1]<y1 and b[3]>y0]
        if not Q: continue
        n=int(round((y1-y0)/e_))+1;m=int(round((x1-x0)/e_))+1;HA=np.full((n,m),-999.,'f4');LO=HA.copy();KI=np.zeros((n,m),'u1')
        for k in Q: v,i,a=R[k];PC._pose(v,i.astype('i4'),a[:,6]/100.-.05,1,HA,LO,KI,0,x0,y1,e_)
        D=edt(HA>-900)*e_
        def ou(q): i=np.clip(np.round((y1-q[:,1])/e_).astype(int),0,n-1);j=np.clip(np.round((q[:,0]-x0)/e_).astype(int),0,m-1);return D[i,j],HA[i,j]
        def pres(q): d,h=ou(q);return (d>.05)&(np.abs(h-q[:,2])<.6)&(q[:,2]>h-.03)
        mord=lambda q:(ou(q)[0]>.12)&pres(q)
        c=V[I];t=np.array([[1,0,0],[0,1,0],[0,0,1],[.5,.5,0],[0,.5,.5],[.5,0,.5],[1/3,1/3,1/3]]);q=np.einsum('ab,nbc->nac',t,c).reshape(-1,3);lo=np.linalg.norm(c-np.roll(c,1,1),axis=2).max()
        if not mord(q).any() and lo<1.2: continue
        V2,I2,A2=coupe(V,I,A,mord,.25);b=mord(V2)
        if not b.any(): continue
        n0+=1;bas+=int(b.sum());V2[b,2]=np.minimum(V2[b,2],ou(V2[b])[1]-.04);ferme(f,B,V2,I2,A2)
    ecris(P,J,B);print('   trottoirs :',n0,'formes reprises,',bas,'points descendus sous la chaussee')
def murs(P,HF,W):
    J,B=lis(P);M=[];Y,X=np.mgrid[0:N,0:N].astype('f4');tenu=np.load(PC.TENU)['pieds'];garde=np.zeros((N,N),bool)
    for nom,(px,py),L,genre in MURS:
        w=next(w for w in W if w['nom']==nom);p=np.array(w['P'],float)*[1,-1];h=np.array(w['h'],float);i=int(np.hypot(*(p-[px,py]).T).argmin());ds=w['ds'];a,b=max(0,i-int(L/ds)),min(len(p)-1,i+int(L/ds));s=np.arange(0,(b-a)*ds+.01,.5);k=a+s/ds;ax=np.stack([np.interp(k,np.arange(len(p)),p[:,c]) for c in(0,1)],1);hz=np.interp(k,np.arange(len(p)),h);t=np.gradient(ax,axis=0);t/=np.hypot(*t.T)[:,None];n=np.stack([t[:,1],-t[:,0]],1);co=1 if ((np.array([px,py])-ax[len(ax)//2])*n[len(ax)//2]).sum()>0 else -1;n=n*co
        e=w['l']/2;dm=e+1.35;li=ax+n*dm;i0,i1,j0,j1=int(R_-ax[:,1].max())-16,int(R_-ax[:,1].min())+17,int(ax[:,0].min()+R_)-16,int(ax[:,0].max()+R_)+17;s_=(slice(i0,i1),slice(j0,j1));gx,gy=X[s_]-R_,R_-Y[s_];q=np.stack([gx.ravel(),gy.ravel()],1)
        from scipy.spatial import cKDTree
        d_,k_=cKDTree(ax).query(q);d=((q-ax[k_])*n[k_]).sum(1);dans=(k_>0)&(k_<len(ax)-1)&(np.abs(((q-ax[k_])*t[k_]).sum(1))<.6);fen=np.clip(np.minimum(s[k_],s[-1]-s[k_])/4,0,1);H=HF[s_].ravel().copy();av=H.copy();te=tenu[s_].ravel();r=hz[k_]
        if genre=='aval':
            f=dans&(d>e-.4)&(d<=dm+.05);H[f]=np.minimum(np.maximum(H[f],r[f]-.05),r[f]-.03)
            loin=np.array([PC.sol(HF.astype('f4'),*(ax[c]+n[c]*(dm+4.5)),1) for c in range(len(ax))]);g=dans&~te&(d>dm+.05)&(d<dm+4.5);cible=np.minimum(loin[k_],r-.3)+.42*(dm+4.5-d);H[g]=np.minimum(H[g],H[g]*(1-fen[g])+np.minimum(H[g],cible[g])*fen[g]);front=np.minimum(np.array([min(PC.sol(HF.astype('f4'),*(ax[c]+n[c]*(dm+1.2)),1),1e9) for c in range(len(ax))]),hz)
            bas=dans&(d>e+0.)&(d<=dm+.05)
        else:
            f=dans&(d>e-.4)&(d<=dm+.15);H[f]=np.minimum(H[f],r[f]-.06);g=dans&~te&(d>dm+.9)&(d<dm+13);c=H*(1-fen)+np.minimum(H,r+1.25+.74*(d-dm-.6))*fen;H[g]=c[g];bas=np.zeros(len(H),bool)
        HF[s_]=H.reshape(gx.shape);gm=garde[s_];gm|=(dans&(d>e-.4)&(d<dm+(3 if genre=='aval' else 1.5))).reshape(gx.shape)
        # la bande de trottoir : du bord de la route jusqu'au mur
        z=hz+.02;o=[(e+.35,-.14),(e+.35,0.),(dm-(.08 if genre=='aval' else -.02),0.)];V=np.concatenate([np.c_[ax+n*u,z+v] for u,v in o]);m=len(ax);I=[]
        for r_ in(0,1):
            for c in range(m-1): u,v,x,y=r_*m+c,r_*m+c+1,(r_+1)*m+c+1,(r_+1)*m+c;I+=[(u,v,x),(u,x,y)] if co<0 else [(u,x,v),(u,y,x)]
        A=np.zeros((len(V),10));A[:,1]=127;A[:,4]=V[:,0]*.5;A[:,5]=V[:,1]*.5;A[:,6:9]=[900,100,9900];f_={'n':'dalle paves','m':'sol_trottoir','lieu':'BORDS'};f_['k']=int(math.floor((V[:,0].mean()+R_)/128)*100+math.floor((-V[:,1].mean()+R_)/128));genre=='aval' and J.append(ferme(f_,B,V,np.array(I),A))      # en amont l'accotement va deja jusqu'au mur
        M.append(dict(nom=nom,genre=genre,ax=ax,n=n,t=t,hz=hz,li=li,dm=dm,bas=(s_,bas),co=co,av=av));print('   mur',nom,genre,'%.0f m, terre changee %d m2, de %.1f a %.1f m'%(s[-1],(abs(H-av)>.05).sum(),(H-av).min(),(H-av).max()))
    ecris(P,J,B);return M,garde
def pied(M,BM):
    "trame de percees.py : contre un mur neuf, le bord de la bande n'est pas « en l'air » (sinon la terre remonte devant le mur)"
    for m in M:
        for x,y in m['li']: i,j=int(round((PC.Y0-y)/PC.E)),int(round((x-PC.X0)/PC.E));BM[max(0,i-3):max(0,i+4),max(0,j-3):max(0,j+4)]=-99.
    return BM
def fini(M,HF,C):
    H=HF.astype('f4');S=C.setdefault('soutiens',[]);D=[];G=[]
    for m in M:
        ax,n,li,hz,dm=m['ax'],m['n'],m['li'],m['hz'],m['dm'];av=m['genre']=='aval';K=len(ax);pied=np.array([PC.sol(H,*(ax[c]+n[c]*(dm+1.05)),1) if av else hz[c]-.05 for c in range(K)]);pied=np.minimum(pied,hz)
        haut=np.concatenate([np.full(len(q),(hz[q].max() if av else hz[q].mean()+1.3)+.06) for q in np.array_split(np.arange(K-1),max(1,round((K-1)/7)))]);sens=1 if (m['co']>0)==av else -1      # la face regarde a droite du sens de marche : le vide, ou la route
        o=[]
        for c in range(K-1):
            if av and hz[c]-pied[c]<.35 and hz[c+1]-pied[c+1]<.35: continue
            a,b=(c,c+1) if sens>0 else (c+1,c);o.append([*li[a].round(3).tolist(),*li[b].round(3).tolist(),round(float(haut[c]),2),round(float(pied[a]-.35),2),round(float(pied[b]-.35),2)])
        S+=o if sens>0 else o[::-1]
        if av:
            s_,bas=m['bas'];i,j=np.nonzero(bas.reshape(s_[0].stop-s_[0].start,-1))
            from scipy.spatial import cKDTree
            T=cKDTree(ax)
            for a,b in zip(i+s_[0].start,j+s_[1].start):
                z=float(pied[T.query((b-R_,R_-a))[1]])-.25
                if z<HF[a,b]-.02: D+=[int(a*N+b),round(z,2)]
            c=4
            while c+4<K: x,y=ax[c]+n[c]*(dm-.55);G.append(['rp_glissiere',round(float(x),2),round(float(y),2),round(float(min(hz[c-4],hz[c+4]))-.03,2),round(math.degrees(math.atan2(*m['t'][c][::-1])),1)]);c+=9
        print('   mur',m['nom'],len(o)/2,'m, hauteur au plus %.1f m'%float((haut-pied[:-1]).max()))
    C['dessous']=[*(C.get('dessous') or []),*D];C['tranchees']=[*(C.get('tranchees') or []),*D];json.dump(G,open(S0+'nuit/bords/garde.json','w'));print('   bords : soutiens',len(S),'; dessous',len(D)//2,'; garde-corps',len(G))
