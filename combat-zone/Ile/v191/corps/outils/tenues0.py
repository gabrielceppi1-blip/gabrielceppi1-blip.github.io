"""The soldiers of the lobby on the skeleton of the matches: soldats6.py -- <soldat|soldat2|raid|garde>. Fingers closed on the weapon, four levels, one picture of 2048 x 1024."""
import sys; sys.path.insert(0,'/tmp/claude-0/s/676820219990/scratchpad/v16/persos/outils')
sys.path.insert(0,'/tmp/claude-0/s/676820219990/scratchpad/v191/corps/outils')
from corps4 import *
D='/tmp/claude-0/s/676820219990/scratchpad/v191/corps/'
import time; t0=time.time(); NOM=sys.argv[sys.argv.index('--')+1]; SRC='raid' if NOM=='garde' else NOM; HF='/tmp/claude-0/s/676820219990/scratchpad/v191/corps/f/'; RNG=np.random.default_rng(7)
def nuage(n,m,k):
    r=lambda q:np.asarray(Image.fromarray((RNG.random((q,q*m//n))*255).astype('u1')).resize((m,n),Image.BICUBIC)).astype(float); return (r(k)*.62+r(k*4)*.38)/255
d=json.load(open(HF+f'heros_{SRC}.json')); b=open(HF+f'perso_heros_{SRC}.bin','rb').read(); NM=d['os']; PAR=d['par']; HD=np.array(d['tete']); K={n:i for i,n in enumerate(NM)}; DT=np.dtype([('p','<i2',3),('t','<u2',2),('n','i1',3),('o','u1'),('b','u1',4),('w','u1',4),('c','u1'),('_','u1')]); assert DT.itemsize==d['pas']
P=[];N=[];U=[];Bo=[];Wo=[];Cm=[];F=[];at=0
for pg,g in enumerate(d['g']):
    a=np.frombuffer(b,DT,g['nv'],g['v']); f=np.frombuffer(b,'<u4' if g['big'] else '<u2',g['ni'],g['i']).reshape(-1,3).astype(int); P.append(a['p']/32767*2.5);N.append(a['n']/127.); u=a['t']/65535.; U.append(np.stack([(u[:,0]+pg)/2,u[:,1]],1)); Bo.append(a['b'].astype(int));Wo.append(a['w']/255.);Cm.append(a['c']/255.);F.append(f+at);at+=len(a)
P,N,U,Bo,Wo,Cm,F=[np.concatenate(x) for x in(P,N,U,Bo,Wo,Cm,F)]; print(NOM,len(F),'triangles')
# ---------- Fingers: the shapes of the lobby ----------
FI=['Index','Middle','Ring','Pinky']; MAINS={'tir':([[14,46,70],[52,128,170],[55,132,174],[58,134,176]],[[.55,.55,.62],[.80,.12,.58],[.86,-.10,.50]]),'garde':([[34,92,128],[36,96,134],[38,98,136],[40,98,136]],[[.50,.60,.62],[.74,.22,.64],[.84,.02,.56]]),'griffe':([[16,40,62],[20,48,72],[24,52,78],[28,58,84]],[[.62,.62,.46],[.84,.36,.40],[.92,.18,.34]])}
R=np.tile(np.eye(3),(len(NM),1,1)); X=HD.copy()
for s,sh in(('Left','garde'),('Right','tir')):
    if NOM=='garde': sh='griffe'
    k=1 if s=='Left' else -1; h=K[s+'Hand']; f=unit(HD[K[s+'HandMiddle1']]-HD[h]); t=HD[K[s+'HandIndex1']]-HD[K[s+'HandPinky1']]; t=unit(t-f*(t@f)); p=np.cross(f,t)*k
    for i,nm in enumerate(FI):
        L=[K[f'{s}Hand{nm}{j}'] for j in(1,2,3)]; pr=np.eye(3)
        for j in range(3): a=math.radians(MAINS[sh][0][i][j]); q=unit(f*math.cos(a)+p*math.sin(a)+t*(1-j)*.05*(1.5-i)*(1-min(1,a))); d0=unit(HD[L[j+1]]-HD[L[j]]) if j<2 else unit(HD[L[2]]-HD[L[1]]); pr=rot(pr@d0,q)@pr; R[L[j]]=pr
    L=[K[f'{s}HandThumb{j}'] for j in(1,2,3)]; pr=np.eye(3)
    for j in range(3): c=MAINS[sh][1][j]; q=unit(f*c[0]+t*c[1]+p*c[2]); d0=unit(HD[L[j+1]]-HD[L[j]]) if j<2 else unit(HD[L[2]]-HD[L[1]]); pr=rot(pr@d0,q)@pr; R[L[j]]=pr
for i,q in enumerate(PAR):
    if q>=0: X[i]=X[q]+R[q]@(HD[i]-HD[q])
Q=np.zeros_like(P);M=np.zeros_like(N)
for k in range(4): r=R[Bo[:,k]]; w=Wo[:,k:k+1]; Q+=w*(np.einsum('nij,nj->ni',r,P-HD[Bo[:,k]])+X[Bo[:,k]]); M+=w*np.einsum('nij,nj->ni',r,N)
P,N=Q,unit(M)
MIX={'Pelvis':'Hips','Spine':'Spine','Spine1':'Spine1','Spine2':'Spine2','Neck':'Neck','Head':'Head'}
for s,S in(('L','Left'),('R','Right')): MIX.update({f'{s} Clavicle':S+'Shoulder',f'{s} UpperArm':S+'Arm',f'{s} Forearm':S+'ForeArm',f'{s} Hand':S+'Hand',f'{s} Thigh':S+'UpLeg',f'{s} Calf':S+'Leg',f'{s} Foot':S+'Foot',f'{s} Toe0':S+'ToeBase'})
inv={v:I[k] for k,v in MIX.items()}; mp=np.array([inv[n] if n in inv else I[('L' if n.startswith('Left') else 'R')+' Hand'] for n in NM]); W=np.zeros((len(P),NB))
for k in range(4): np.add.at(W,(np.arange(len(P)),mp[Bo[:,k]]),Wo[:,k])
XX=np.array([HD[K[MIX[n]]] for n in B]); main={s:(HD[K[S+'HandMiddle1']]-HD[K[S+'Hand']],HD[K[S+'HandIndex1']]-HD[K[S+'HandPinky1']]) for s,S in(('L','Left'),('R','Right'))}
P,N3=repos(P,N[F],F,W,XX,main,st=(.8,1.3)); UV=U[F]; H=P[:,1].max()
# ---------- Pictures ----------
rd=lambda t,m:np.hstack([np.asarray(Image.open(HF+f'heros_{SRC}_{q}_{t}.webp').convert('RGB').resize((1024,1024),Image.LANCZOS)).astype(float) for q in 'ab']); col,nor,ru=rd('c',0),rd('n',0),rd('r',0); AL=np.hstack([np.full((1024,1024),255,'u1'),np.asarray(Image.open(HF+f'heros_{SRC}_b_c.webp').convert('RGBA').resize((1024,1024),Image.LANCZOS))[...,3]]); nor[...,2]=ru[...,1]; mat=1-Cm; T=(1024,2048)
if NOM=='garde':  # a dead soldier: dead face, dust, dry and fresh blood
    im=Image.new('L',(2048,1024)); from PIL import ImageDraw; dr=ImageDraw.Draw(im); sk=F[(mat[F]>.9).all(1)]
    for q in U[sk]: dr.polygon([(float(x*2048),float(y*1024)) for x,y in q],fill=255)
    pm=np.asarray(im.filter(ImageFilter.MaxFilter(5)).filter(ImageFilter.GaussianBlur(1.5))).astype(float)[...,None]/255; g=(col@np.array([.3,.59,.11]))[...,None]; c1,c2,c3,c4=(nuage(1024,2048,k)[...,None] for k in(6,17,40,110)); m_=pm[...,0]>.5; gg=g*(96/max(40,g[m_].mean()))
    mort=gg*np.array([.98,1,.90])*(.75+.4*c1); v=np.clip(1-abs(c2-.5)*24,0,1)*np.clip((c3-.4)*4,0,1); mort=mort*(1-.45*v)+np.array([56,58,88])*.45*v; col=col*(1-pm*.9)+mort*pm*.9; col=np.where(pm<.4,(col*.72+g*.28)*np.array([.98,.93,.84])*1.05,col); te=np.clip((c1*.6+c3*.4-.46)*5,0,1)*.7; col=col*(1-te*.5)+np.array([70,58,42])*te*.5
    s=np.clip(np.clip((nuage(1024,2048,8)[...,None]-.63)*9,0,1)*np.clip((c4-.30)*5,0,1)*.8+np.clip((c4*.55+c3*.45-.67)*16,0,1)*.7,0,1); sec=np.clip((c3-.5)*6,0,1); col=col*(1-s*.88)+(np.array([64,7,5])*(1-sec)+np.array([38,13,9])*sec)*s*.88*(.7+.6*c2); wet=(s*(1-sec*.6))[...,0]; nor[...,2]=nor[...,2]*(1-wet)+(60+60*c4[...,0])*wet; nor[...,2]=nor[...,2]*(1-pm[...,0]*.4)+120*pm[...,0]*.4
col=np.clip(col,0,255).astype('u1'); Image.fromarray(np.dstack([col,AL])).save(D+f'sortie/p_{NOM}.webp',quality=86,method=4,exact=True); Image.fromarray(np.clip(nor,0,255).astype('u1')).save(D+f'sortie/p_{NOM}_n.webp',quality=80,method=4); print('  images %.0f s'%(time.time()-t0))
PK=Paquet4(); L=[]; from scipy.spatial import cKDTree; kd=cKDTree(P)
for n in((14600,4800)): p,nn,u,w,f=reduit(P,F,UV,W,n,angle=.85,soude=3e-5); L.append(PK.met(p,nn,u,torsion(p,w),f,plis(p,nn,f),mat[kd.query(p)[1]])); print('  ',len(f),'triangles',len(p),'points %.0f s'%(time.time()-t0))
for n,h in((1700,.0115),(620,.017)): p,nn,c,w,f,mm=loin(P,F,UV,W,mat,Image.fromarray(col),n,h); L.append(PK.met(p,nn,c,torsion(p,w),f,plis(p,nn,f),mm,couleur=True)); print('  ',len(f),'triangles',len(p),'points, ferme %.0f s'%(time.time()-t0))
ecrit(NOM,'homme',L,PK,trou=1); print('FINI',NOM,'%.0f s'%(time.time()-t0))
