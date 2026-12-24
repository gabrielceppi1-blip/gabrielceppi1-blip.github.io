"""python assemble.py [name]: puts the woman together (femme.py), gives her bones, brings her to the rest of the menus, writes sortie/homme_<n>.npz, f/heros_<n>.json, f/perso_heros_<n>.bin and src/carte.npz (what the painter needs)."""
import sys; sys.path.insert(0,'/tmp/claude-0/s/676820219990/scratchpad/v191/femme/outils')
from femme import *
NOM=sys.argv[1] if len(sys.argv)>1 else 'femme'; os.makedirs(O+'sortie',exist_ok=True)
_s=json.load(open('/tmp/claude-0/s/676820219990/scratchpad/v15/heros/f/heros_soldat.json')); NB_=_s['os']; PB=_s['par']; H0=np.array(_s['tete']); I={n:i for i,n in enumerate(NB_)}; NW=len(NB_)
# Where each picture lies in the two pages (4096): x, y, side.
CASES={2:('b',2048,2048,2048),18:('b',2048,0,2048),'Head':('b',0,0,2048),'cheveux':('b',0,2048,1024),'Eye':('b',1024,2048,512),'cils':('b',1536,2048,64),'chignon':('b',1024,2560,512),
 22:('a',2040,1270,1200),5:('a',1720,2480,1000),6:('a',2730,2480,520),4:('a',2730,3010,520),7:('a',1720,3490,590),16:('a',2320,3490,590)}
def place(U,k): p,x,y,s=CASES[k]; u=np.clip(U,0,1); return (np.array([x,y])+1.5+u*(s-3))/4096,p
def lisse(P,F):
    fn=np.cross(P[F[:,1]]-P[F[:,0]],P[F[:,2]]-P[F[:,0]]); k=np.unique(np.round(P*1e5).astype(int),axis=0,return_inverse=True)[1].reshape(-1); M=np.zeros((k.max()+1,3)); [np.add.at(M,k[F[:,j]],fn) for j in range(3)]; return unit(M[k])
def coupe(P,F,m):
    """Only the faces whose three points are kept."""
    f=F[m[F].all(1)]; u,i=np.unique(f,return_inverse=True); return u,np.asarray(i).reshape(-1,3)
MO=[]  # P,N,UV,page,F,W(52),part
def met(P,N,U,p,F,W,part): MO.append((P,N,U,p,F,W,np.full(len(P),part) if np.isscalar(part) else part))
P,N,U,F,W5,pt,ao,B,nm,PAR=corps(); hd=np.zeros((NW,3)); mp=np.array([I[n] for n in nm]); hd[mp]=B; hd[I['Spine2']]=hd[I['Spine1']]*.45+hd[I['Neck']]*.55; W=np.zeros((len(P),NW)); W[:,mp]=W5
C=np.array([hd[I['Hips']][1]-.03,hd[I['Spine']][1]+.045,hd[I['Spine1']][1]+.055,hd[I['Spine2']][1]+.02]); TR=[I[x] for x in('Hips','Spine','Spine1','Spine2')]; dis('corps',len(F),'vertebres',C.round(3))
def haut(y):
    """The share of each vertebra at a height: the same for the cloth, the vest and the pouches."""
    S=np.zeros((len(y),4)); j=np.clip(np.searchsorted(C,y)-1,0,2); u=np.clip((y-C[j])/(C[j+1]-C[j]),0,1); u=u*u*(3-2*u); S[np.arange(len(y)),j]=1-u; S[np.arange(len(y)),j+1]+=u; return S
tr=W[:,TR].sum(1); W[:,TR]=haut(P[:,1])*tr[:,None]; cu=np.where(pt==0)[0]
for s in('Left','Right'): h=[i for i,x in enumerate(NB_) if x.startswith(s+'Hand')]; w=W[np.ix_(cu,h)].sum(1); W[np.ix_(cu,h)]=0; W[cu,I[s+'ForeArm']]+=w
for s in('Left','Right'):  # what lies between the neck and the joint of the arm does not turn with the arm: no wings on the shoulders
    a,b,c=I[s+'Arm'],I[s+'ForeArm'],I[s+'Shoulder']; d=hd[b]-hd[a]; L_=np.linalg.norm(d); t=(P-hd[a])@d/L_**2; k=ss(t,-.16,.20); w=W[:,a]*(1-k); W[:,a]-=w; W[:,c]+=w
W/=W.sum(1,keepdims=True)
# ---------- the vest ----------
bras=W[:,[i for i,n in enumerate(NB_) if 'Arm' in n or 'Hand' in n]].sum(1); torse=(pt==0)&(bras<.6); f=F[torse[F].all(1)]; G_,s=gilet(P,f); ep=W[:,[I['LeftShoulder'],I['RightShoulder'],I['LeftArm'],I['RightArm']]]; arb=cKDTree(P[torse]); et=ep[torse]
gros=[]
for Q,n_,u,f_,mt,k,rig in G_:
    if n_ is None: n_=lisse(Q,f_)
    y=np.full(len(Q),Q[:,1].mean()) if rig else Q[:,1]; w=np.zeros((len(Q),NW)); w[:,TR]=haut(y)
    if not rig and k==2: dd,i=arb.query(Q,k=6); e=et[i].mean(1); q=(e.sum(1)*.45)*ss(Q[:,1],1.36,1.46); g=(Q[:,0]<CX); w*=(1-q)[:,None]; w[g,I['LeftShoulder']]+=q[g]; w[~g,I['RightShoulder']]+=q[~g]
    uv,p=place(u,k); met(Q,n_,uv,p,f_,w,1); gros.append((Q,f_))
# The cloth goes in a little under what covers it.
vt=Surface(np.vstack([q for q,_ in gros[:2]]),np.vstack([gros[0][1],gros[1][1]+len(gros[0][0])])); c0=np.where(torse)[0]; d_=np.zeros(len(P))
for i in c0:
    h=vt.t.ray_cast(Vector(P[i]-N[i]*.012),Vector(N[i]),.045)
    if h[0] is not None: d_[i]=1
d2=nd.gaussian_filter1d(d_,0) if False else d_; t_=cKDTree(P[c0]); dd,ii=t_.query(P[c0],k=9); d_[c0]=d_[c0][ii].mean(1); P=P-N*((.007+.008*np.exp(-((P[:,1]-.985)/.05)**2))*d_)[:,None]
# ---------- the head ----------
H=tete(); p,n,u,f_=H['Head']; NK=np.array([CX,0,.040]); r=np.hypot(p[:,0]-NK[0],p[:,2]-NK[2]); m=(p[:,1]>1.556)|((r<.078)&(p[:,1]>1.488+.086*ss(p[:,2],-.005,.066))&(abs(p[:,0]-CX)<.064)); ix,f2=coupe(p,f_,m); p,n,u=p[ix],n[ix],u[ix]
# The collar stands round her neck, it does not cut it.
col=np.where((pt==0)&(P[:,1]>1.500)&(np.hypot(P[:,0]-CX,P[:,2]-.045)<.082))[0]; sn=Surface(p,f2); q=colle(P[col],sn,.0045,k=10,rayon=.014)-P[col]; q*=np.minimum(1,.012/np.maximum(1e-9,np.linalg.norm(q,axis=1)))[:,None]; P[col]+=q; N=normales(P,F,N); dis('col',len(col))
uv,_=place(U,'Head') if False else (U,'a'); met(P,N,U,'a',F,W,pt)
def tete_poids(p):
    w=np.zeros((len(p),NW)); t=p[:,1]-.5*(p[:,2]); h=ss(t,1.535,1.605); b=ss(p[:,1],1.462,1.535); w[:,I['Head']]=h; w[:,I['Neck']]=(1-h)*b; w[:,TR]+=haut(p[:,1])*((1-h)*(1-b))[:,None]; return w
uv,g=place(u,'Head'); met(p,n,uv,g,f2,tete_poids(p),8); WH=lambda k:np.eye(NW)[np.full(k,I['Head'])]
p,n,u,f_=H['Eye']; uv,g=place(u,'Eye'); met(p,n,uv,g,f_,WH(len(p)),9)
# Lashes: half as long, the lower ones nearly nothing.
p,n,u,f_=H['Eyelashes']; k,l=composantes(f_,len(p),p); q=p.copy()
for g in(-1,1):
    oe=OG+[g*16.747*EH,0,0]
    for i in np.unique(l[(p[:,0]-CX)*g>0]):
        a=l==i; e=np.linalg.norm(p[a]-oe,axis=1); ro=p[a][e.argmin()]; z=.62 if ro[1]>oe[1]-.0005 else .30; q[a]=ro+(p[a]-ro)*z
met(q,n,place(np.full((len(p),2),.5),'cils')[0],'b',f_,WH(len(p)),11)
# ---------- the helmet ----------
p,n,u,f_,mt=casque(); sg=np.where((p[:,1]<1.70)&(p[:,2]<.02)&(abs(p[:,0]-CX)<.088))[0]; p[:,1]-=.008*ss(1.668-p[:,1],0,.045)*ss(-p[:,2],.0,.04); p[sg]=colle(p[sg],Surface(H['Head'][0],H['Head'][3]),.0016,k=14,tour=3,rayon=.006); x,y,z=p[:,0]-CX,p[:,1],p[:,2]; co=(y>1.727)|((z>.055)&(y>1.668)&~((abs(x)>.106)&(y<1.712))); fc=co[f_].sum(1)>=2; uv,g=place(u,18)
for m,k in((fc,4),(~fc,7)): a,i=np.unique(f_[m],return_inverse=True); met(p[a],n[a],uv[a],g,np.asarray(i).reshape(-1,3),WH(len(a)),k)
# ---------- the hair: a low bun, turned on itself ----------
def chignon(c=(CX,1.631,.070),ax=(0,-.22,1.),tours=2.25,R0=.0235,r0=.0145,nl=150,nr=14):
    a=unit(np.array(ax,float)); e1=np.array([1.,0,0]); e2=np.cross(a,e1); t=np.linspace(0,1,nl+1); th=t*2*np.pi*tours+.6; R=R0*(1-t)**.85+.0035; h=.006+.026*t**.9; L=np.array(c)+np.outer(h,a)+(R*np.cos(th))[:,None]*e1+(R*np.sin(th))[:,None]*e2; T=unit(np.gradient(L,axis=0)); r=r0*(1-.30*t)*np.minimum(1,np.minimum(t*14+.35,(1-t)*10+.2)); Pp=[];Uu=[]; s=np.r_[0,np.cumsum(np.linalg.norm(np.diff(L,axis=0),axis=1))]
    for i in range(nl+1):
        n1=unit(a-T[i]*(a@T[i])); n2=np.cross(T[i],n1)
        for j in range(nr+1): f=2*np.pi*j/nr; tw=f+s[i]*42; k=r[i]*(1+.075*np.sin(3*tw)+.03*np.sin(7*tw+1)); Pp.append(L[i]+n1*np.cos(f)*k+n2*np.sin(f)*k*1.1); Uu.append([.02+.96*abs(2*((j/nr*1.0+s[i]*3.0)%1)-1),.02+.96*abs(2*((s[i]*4.6)%1)-1)])
    m=nr+1; f=[[i*m+j,i*m+j+1,(i+1)*m+j+1] for i in range(nl) for j in range(nr)]+[[i*m+j,(i+1)*m+j+1,(i+1)*m+j] for i in range(nl) for j in range(nr)]; Pp=np.array(Pp); f=np.array(f); fn=np.cross(Pp[f[:,1]]-Pp[f[:,0]],Pp[f[:,2]]-Pp[f[:,0]]); o=Pp[f].mean(1)-L[(f[:,0]//m)]
    if (fn*o).sum()<0: f=f[:,::-1]
    return Pp,lisse(Pp,f),np.array(Uu),f
p,n,u,f_=chignon(); uv,g=place(u,'chignon'); met(p,n,uv,g,f_,WH(len(p)),10)
q=np.load(O+'src/meches.npz'); uv,g=place(q['U'],'cheveux'); met(q['P'],q['N'],uv,g,q['F'],WH(len(q['P'])),11)
# ---------- all together ----------
at=0; A=[[] for _ in range(7)]
for p,n,uv,g,f_,w,k in MO: [a.append(b) for a,b in zip(A,(p,n,uv,np.full(len(p),g=='b'),f_+at,w,k))]; at+=len(p)
P,N,UV,PG,F,W,PT=(np.concatenate(a) for a in A); dis('tout',len(P),'points',len(F),'triangles',{NOMS[k]:int((PT[F[:,0]]==k).sum()) for k in np.unique(PT)})
bp=np.linalg.norm(np.cross(P[F[:,1]]-P[F[:,0]],P[F[:,2]]-P[F[:,0]]),axis=1)>1e-12; F=F[bp]
sys.path.insert(0,'/tmp/claude-0/s/676820219990/scratchpad/v16/persos/outils'); import base6
AO=base6.plis(P,N,F,n=13,far=.22); q=np.where(PT==1)[0]; dd,i=cKDTree(P[q]).query(P[q],k=90); AO[q]=np.clip(np.maximum(AO[q],np.percentile(AO[q][i],65,axis=1)),.66,1); dis('creux'); np.savez(O+'src/carte0.npz',P=P,N=N,UV=UV,PG=PG,F=F,PT=PT,AO=AO)
# ---------- the rest pose of the menus (as homme.py) ----------
NEXT={'Hips':'Spine','Spine':'Spine1','Spine1':'Spine2','Spine2':'Neck','Neck':'Head'}
for s in('Left','Right'):
    NEXT.update({s+'Shoulder':s+'Arm',s+'Arm':s+'ForeArm',s+'ForeArm':s+'Hand',s+'Hand':s+'HandMiddle1',s+'UpLeg':s+'Leg',s+'Leg':s+'Foot',s+'Foot':s+'ToeBase'})
    for f in('Thumb','Index','Middle','Ring','Pinky'): NEXT.update({f'{s}Hand{f}1':f'{s}Hand{f}2',f'{s}Hand{f}2':f'{s}Hand{f}3'})
rot=base6.rot; R=np.tile(np.eye(3),(NW,1,1)); X=hd.copy(); ST=np.tile(np.eye(3),(NW,1,1))
for x,l in(('Arm',.264),('ForeArm',.232)):
    for s in('Left','Right'): i=I[s+x]; e=hd[I[NEXT[s+x]]]-hd[i]; q=np.linalg.norm(e); e/=q; ST[i]=np.eye(3)+(l/q-1)*np.outer(e,e)
for i,x in enumerate(NB_):
    p=PB[i]
    if p>=0: X[i]=X[p]+R[p]@ST[p]@(hd[i]-hd[p])
    if x in NEXT and x not in('Hips','Spine','Spine1','Spine2','Neck'):
        j=I[NEXT[x]]; a=hd[j]-hd[i]; b=H0[j]-H0[i]
        if x.endswith('Hand'):
            def fr(h): f=unit(h[j]-h[i]); t=h[I[x+'Index1']]-h[I[x+'Pinky1']]; t=unit(t-f*(t@f)); return np.stack([f,t,np.cross(f,t)],1)
            R[i]=fr(H0)@fr(hd).T
        elif x.endswith('Foot'): R[i]=rot(a*[1,0,1],b*[1,0,1])
        else: R[i]=rot(R[p]@a,b)@R[p]
    elif p>=0: R[i]=R[p]
MA=R@ST; Q=np.einsum('nb,bij,nj->ni',W,MA,P)+W@(X-np.einsum('bij,bj->bi',MA,hd)); M=unit(np.einsum('nb,bij,nj->ni',W,np.linalg.inv(MA).transpose(0,2,1),N)); Q*=ECH; X=X*ECH; low=Q[:,1].min(); Q[:,1]-=low; X[:,1]-=low; mid=X[0,[0,2]].copy(); Q[:,[0,2]]-=mid; X[:,[0,2]]-=mid
ton=np.array([1,.86,.55,.45,.80,.30,.55,.45,0,0,0,0])[PT]; o=np.argsort(-W,axis=1,kind='stable')[:,:4]; w=np.take_along_axis(W,o,1); w/=w.sum(1,keepdims=True); G=[]; blob=bytearray()
for f in(F[~PG[F[:,0]]],F[PG[F[:,0]]]):
    u,inv=np.unique(f,return_inverse=True); a=np.zeros(len(u),dtype=[('p','<i2',3),('t','<u2',2),('n','i1',3),('o','u1'),('b','u1',4),('w','u1',4),('c','u1'),('q','u1')]); a['p']=np.round(Q[u]/2.5*32767); a['n']=np.round(M[u]*127); a['t']=np.round(np.clip(UV[u],0,1)*65535); a['o']=np.round(AO[u]*255); a['b']=o[u]; z=np.floor(w[u]*255).astype(int); z[:,0]+=255-z.sum(1); a['w']=z; a['c']=np.round(ton[u]*255); a['q']=np.minimum(PT[u],8+(PT[u]==9))
    while len(blob)%4: blob+=b'\0'
    g_={'v':len(blob),'nv':len(u)}; blob+=a.tobytes()
    while len(blob)%4: blob+=b'\0'
    big=len(u)>65535; g_.update(i=len(blob),ni=int(f.size),big=int(big)); blob+=np.asarray(inv).reshape(-1).astype('<u4' if big else '<u2').tobytes(); G.append(g_)
d={'pas':24,'g':G,'os':NB_,'par':PB,'tete':[[round(float(c),5) for c in p] for p in X],'relief':NOM,'trou':1,'base':'femme'}
for n,b in((f'perso_heros_{NOM}.bin',bytes(blob)),(f'heros_{NOM}.json',json.dumps(d).encode())): open(O+'f/'+n+'.x','wb').write(b); os.replace(O+'f/'+n+'.x',O+'f/'+n)
for q in('banquise','eclipse'): open(O+f'f/heros_{q}.json.x','w').write(json.dumps({**d,'de':NOM})); os.replace(O+f'f/heros_{q}.json.x',O+f'f/heros_{q}.json')
np.savez(O+f'sortie/homme_{NOM}.npz',P=Q,N=M,T=UV*[.5,1]+np.stack([PG*.5,0*PG],1),W=W,part=PT,F=F,tete=X,AO=AO); dis('ECRIT',NOM,'haut %.3f'%Q[:,1].max(),'%.1f Mo'%(len(blob)/1e6),{NB_[i]:X[i].round(3).tolist() for i in(0,3,4,5,8,9,10)})
