"""The bodies of the matches from the ones of the menus (sortie/homme_<n>.npz): python match4.py <n> [homme|femme] [images]. Fingers closed on the weapon, common rest, four levels, 33 bones. Also base_<homme|femme>.npz: the skin of the base and its weights, for poids_base().de:<name>: the shapes of that outfit, only the colours are new."""
import sys,time; sys.path.insert(0,'/tmp/claude-0/s/676820219990/scratchpad/v191/corps/outils')
from corps4 import *
from parts import NOMS
import corps4,base6
# ---------- 69 columns: the 33 of the matches, then 30 finger bones (left first: thumb, index, middle, ring, little finger, three each), then half shoulder, half hip, top of the thigh (left, right). Same bones as sq.py: see OS68.json ----------
OS69=OS+[f'{s} {n}{i}' for s in 'LR' for n in('Pouce','Index','Majeur','Annulaire','Auriculaire') for i in(1,2,3)]+[f'{s} {n}' for n in('Epaule','Hanche','Cuisse') for s in 'LR'];J69={n:i for i,n in enumerate(OS69)};corps4.NO=69;NO=69
HAUT69=np.array([True]*69);HAUT69[:22]=UPPER;HAUT69[22]=False;HAUT69[[31,32,65,66,67,68]]=False
class Paquet69(Paquet4):
    def met(s,P,N,T,W,F,ao,mat,couleur=False): r_=Paquet4.met(s,P,N,T,W,F,ao,mat,couleur);a=np.frombuffer(s.b,DT4,r_['nv'],r_['v']).copy();a['u']=np.round(np.clip(W[:,HAUT69].sum(1),0,1)*255);s.b[r_['v']:r_['v']+a.nbytes]=a.tobytes();return r_
def large(q,w):
    """52 columns (22 + fingers) -> 69"""
    O=torsion(q,w[:,:22]);d=w[:,22:52];O[:,33:63]=d
    for s,h in((0,9),(1,17)): O[:,h]=np.maximum(0,O[:,h]-d[:,15*s:15*s+15].sum(1))
    def demi(hautes,basse,neuf,f=1.):
        a=O[:,hautes].sum(1);b=O[:,basse];S_=a+b;t=np.where(S_>1e-6,b/np.maximum(S_,1e-9),0);k=(1-np.abs(2*t-1))*f;na=S_*(1-t-k/2);O[:,hautes]*=np.where(a>1e-9,na/np.maximum(a,1e-9),0)[:,None];O[:,basse]=S_*(t-k/2);O[:,neuf]+=S_*k
    for s,x in(('L',0),('R',1)):
        c,u,br=J69[f'{s} Clavicle'],J69[f'{s} UpperArm'],J69[f'{s} Bras'];# the top of the arm turns with 'Bras': the half shoulder is taken from it
        demi([c,J69['Spine2']],br,63+x,.8);demi([J69['Pelvis'],J69['Spine']],J69[f'{s} Thigh'],65+x,.8);a,b=RP[I[f'{s} Thigh']],RP[I[f'{s} Calf']];t=((q-a)@(b-a))/((b-a)@(b-a));k=1-sm(t,.10,.65);v=O[:,J69[f'{s} Thigh']].copy();O[:,J69[f'{s} Thigh']]=v*(1-k);O[:,67+x]+=v*k
    return O/np.maximum(O.sum(1,keepdims=True),1e-9)
from scipy.spatial import cKDTree
ARG=[a for a in sys.argv[1:] if a!='--']; DE=next((a[3:] for a in ARG if a.startswith('de:')),None); ARG=[a for a in ARG if not a.startswith('de:')]; NOM=ARG[0]; BASE=ARG[1] if len(ARG)>1 else 'homme'; t0=time.time(); CIBLE=NOM;  NOM=DE or NOM; d=np.load(CO+f'sortie/homme_{NOM}.npz'); P,N,T,W5,part,F,HD=(d[k] for k in('P','N','T','W','part','F','tete')); NM=json.load(open(CO+f'f/heros_{NOM}.json'))['os']; PAR=json.load(open(CO+f'f/heros_{NOM}.json'))['par']; K={n:i for i,n in enumerate(NM)}
import inspect; exec(inspect.getsource(loin).replace('(160,160)','(512,256)').replace('min(159,max(0,int(u[1]*160)))','min(255,max(0,int(u[1]*256)))').replace('min(159,max(0,int(u[0]*160)))','min(511,max(0,int(u[0]*512)))'))
dis=lambda *a:print('%3.0f s'%(time.time()-t0),*a,flush=True)
# How many triangles each part keeps, near and at middle distance.
BUD={'tissu':(5200,2300),'gilet':(7200,2300),'gants':(5800,1600),'bottes':(2600,800),'casque':(1700,500),'jumelles':(2400,440),'cagoule':(973,330),'micro':(1600,280),'peau':(1500,300),'yeux':(360,60)}
if os.path.exists(CO+f'sortie/budget_{NOM}.json'): BUD.update({k:tuple(v) for k,v in json.load(open(CO+f'sortie/budget_{NOM}.json')).items()})
# ---------- Fingers: angle of each bone from the back of the hand (index, middle, ring, little finger), where the three bones of the thumb point (fingers, side of the index, palm) ----------
FI=['Index','Middle','Ring','Pinky']; MAINS={'tir':([[12,40,62],[50,126,168],[53,130,172],[56,132,174]],[[.55,.55,.62],[.80,.12,.58],[.86,-.10,.50]]),'garde':([[34,92,128],[36,96,134],[38,98,136],[40,98,136]],[[.50,.60,.62],[.74,.22,.64],[.84,.02,.56]])}
R=np.tile(np.eye(3),(len(NM),1,1)); X=HD.copy()
for s,sh in(('Left','garde'),('Right','tir')):
    k=1 if s=='Left' else -1; h=K[s+'Hand']; f=unit(HD[K[s+'HandMiddle1']]-HD[h]); t=HD[K[s+'HandIndex1']]-HD[K[s+'HandPinky1']]; t=unit(t-f*(t@f)); p=np.cross(f,t)*k
    for i,nm in enumerate(FI):
        L=[K[f'{s}Hand{nm}{j}'] for j in(1,2,3)]; pr=np.eye(3)
        for j in range(3): a=math.radians(MAINS[sh][0][i][j]); q=unit(f*math.cos(a)+p*math.sin(a)+t*(1-j)*.05*(1.5-i)*(1-min(1,a))); d0=unit(HD[L[j+1]]-HD[L[j]]) if j<2 else unit(HD[L[2]]-HD[L[1]]); pr=rot(pr@d0,q)@pr; R[L[j]]=pr
    L=[K[f'{s}HandThumb{j}'] for j in(1,2,3)]; pr=np.eye(3)
    for j in range(3): c=MAINS[sh][1][j]; q=unit(f*c[0]+t*c[1]+p*c[2]); d0=unit(HD[L[j+1]]-HD[L[j]]) if j<2 else unit(HD[L[2]]-HD[L[1]]); pr=rot(pr@d0,q)@pr; R[L[j]]=pr
for i,q in enumerate(PAR):
    if q>=0: X[i]=X[q]+R[q]@(HD[i]-HD[q])
RF=R.copy()
# ---------- To the common rest ----------
MIX={'Pelvis':'Hips','Spine':'Spine','Spine1':'Spine1','Spine2':'Spine2','Neck':'Neck','Head':'Head'}
for s,S in(('L','Left'),('R','Right')): MIX.update({f'{s} Clavicle':S+'Shoulder',f'{s} UpperArm':S+'Arm',f'{s} Forearm':S+'ForeArm',f'{s} Hand':S+'Hand',f'{s} Thigh':S+'UpLeg',f'{s} Calf':S+'Leg',f'{s} Foot':S+'Foot',f'{s} Toe0':S+'ToeBase'})
inv={v:I[k] for k,v in MIX.items()}; mp=np.array([inv[n] if n in inv else I[('L' if n.startswith('Left') else 'R')+' Hand'] for n in NM]); W=np.zeros((len(P),NB)); [np.add.at(W,(slice(None),mp[k]),W5[:,k]) for k in range(len(NM))]
DO=[K[f'{S_}Hand{n_}{j_}'] for S_ in('Left','Right') for n_ in('Thumb','Index','Middle','Ring','Pinky') for j_ in(1,2,3)];WD=W5[:,DO]
XX=np.array([HD[K[MIX[n]]] for n in B]); main={s:(HD[K[S+'HandMiddle1']]-HD[K[S+'Hand']],HD[K[S+'HandIndex1']]-HD[K[S+'HandPinky1']]) for s,S in(('L','Left'),('R','Right'))}
# A witness at the head joint: repos() lifts the whole body so that the soles touch the ground, and all the joints would then be too low (elbows, wrists, head). Only the lower legs make up for it.
_T=np.zeros((31,NB)); _T[0,I['Head']]=1; _T[1:16,I['L Hand']]=1; _T[16:,I['R Hand']]=1; P,N3=repos(np.vstack([P,XX[I['Head']][None],HD[DO]]),N[F],F,np.vstack([W,_T]),XX,main,st=(.8,1.3)); leve=P[-31,1]-RP[I['Head']][1]; DJ=P[-30:]-[0,leve,0]; P=P[:-31]; P[:,1]-=leve; yg,yc=RP[I['L Calf']][1],.145; P[:,1]+=leve*np.clip((yg-P[:,1])/(yg-yc),0,1); dis('levé de %.3f, repris par les jambes ; bas %.3f haut %.3f'%(leve,P[:,1].min(),P[:,1].max()))
# the closed hand of the far bodies, as turns of each finger bone at the common rest
CF=np.zeros((30,3,3));XF=np.zeros((30,3))
for s in(0,1):
    i=np.arange(15*s,15*s+15);a_,b_=HD[DO][i],DJ[i];U_,_,Vt=np.linalg.svd((a_-a_.mean(0)).T@(b_-b_.mean(0)));Rh=Vt.T@np.diag([1,1,np.sign(np.linalg.det(Vt.T@U_.T))])@U_.T
    for f_ in range(5):
        for j_ in range(3): q_=15*s+f_*3+j_;CF[q_]=Rh@RF[DO[q_]]@Rh.T;XF[q_]=DJ[q_] if j_==0 else XF[q_-1]+CF[q_-1]@(DJ[q_]-DJ[q_-1])
WT_=np.hstack([W,WD]);PC=P+np.einsum('nb,nbi->ni',WD,np.einsum('bij,nbj->nbi',CF,P[:,None]-DJ[None])+XF[None]-P[:,None]);dis('mains ouvertes, fermeture',np.abs(PC-P).max().round(3))
mat=np.where(part==8,1.,np.where(part==9,.98,part*2/254.))  # which part each point is of: raw 0..7, the skin 127
parent=json.load(open(CO+f'f/heros_{NOM}.json')); NOM=CIBLE
# ---------- Levels, part by part ----------
PK=Paquet69(); L=[]; sol=plis
def coupe_joints(q,n,uv,w,f,pt,tours=3,lg=.034):
    """An edge that runs across a joint is cut in its middle: the middle takes half of both bones, hence the bone of the bend, and the cloth stays round instead of tearing."""
    for _ in range(tours):
        E=np.vstack([f[:,[0,1]],f[:,[1,2]],f[:,[2,0]]]);G=np.sort(E,1);u,iv=np.unique(G,axis=0,return_inverse=True);iv=iv.reshape(-1);dw=np.abs(w[u[:,0]]-w[u[:,1]]).sum(1)/2;L=np.linalg.norm(q[u[:,0]]-q[u[:,1]],axis=1);k=(dw>.24)&(L>lg)&np.isin(pt[u[:,0]],(0,2,6,8))
        if not k.any(): break
        id_=np.full(len(u),-1);id_[k]=len(q)+np.arange(k.sum());x=u[k];mi=lambda A:(A[x[:,0]]+A[x[:,1]])/2;Nm=mi(n);Nm/=np.maximum(np.linalg.norm(Nm,axis=1,keepdims=True),1e-9);d=q[x[:,1]]-q[x[:,0]];bo=(n[x[:,0]]*d).sum(1)-(n[x[:,1]]*d).sum(1)
        q=np.vstack([q,mi(q)+Nm*(bo/8)[:,None].clip(-.012,.012)]);n=np.vstack([n,Nm]);uv=np.vstack([uv,mi(uv)]);w=np.vstack([w,mi(w)]);pt=np.r_[pt,pt[x[:,0]]];t=len(f);ab,bc,ca=id_[iv[:t]],id_[iv[t:2*t]],id_[iv[2*t:]];O=[]
        for (i,j,l),r,s,v in zip(f,ab,bc,ca):
            c=(r>=0)+(s>=0)+(v>=0)
            if c==0: O.append((i,j,l));continue
            if c==3: O+=[(i,r,v),(r,j,s),(v,s,l),(r,s,v)];continue
            while (c==1 and r<0) or (c==2 and v>=0): i,j,l,r,s,v=j,l,i,s,v,r
            if c==1: O+=[(i,r,l),(r,j,l)]
            else: O+=[(r,j,s),(i,r,s),(i,s,l)]
        f=np.array(O)
    return [q,n,uv,w,f,pt]
def niveau(k):
    A=[[] for _ in range(6)]; at=0
    for p,nm in enumerate(NOMS):
        f=F[part[F[:,0]]==p]
        if not len(f): continue
        u,i=np.unique(f,return_inverse=True); f=i.reshape(-1,3); n=BUD[nm][k]
        base6.NB=52;q,nn,uv,w,ff=reduit(P[u],f,T[u][f],WT_[u],n,angle=1.05 if nm in('tissu','cagoule','peau') else .85,soude=8e-4 if nm=='tissu' else 5e-5); base6.NB=22;print('    ',nm,len(f),'->',len(ff),len(q))
        for a,b in zip(A,(q,nn,uv,w,ff+at,np.full(len(q),p))): a.append(b)
        at+=len(q)
    return coupe_joints(*[np.concatenate(a) for a in A],tours=3 if k==0 else 1,lg=.038 if k==0 else .085)
for k in(() if DE else (0,1)): q,nn,uv,w,f,pt=niveau(k); L.append(PK.met(q,nn,uv,large(q,w),f,plis(q,nn,f),np.where(pt==8,1.,np.where(pt==9,.98,pt*1./127)))); dis(len(f),'triangles',len(q),'points')
col=Image.fromarray(np.hstack([np.asarray(Image.open(CO+f'sortie/match_{NOM}_{p}.png').convert('RGB')) for p in 'ab'])) if os.path.exists(CO+f'sortie/match_{NOM}_a.png') else Image.new('RGB',(64,32),(90,90,70))
# The thin things (wires, buckles) do not go into the far bodies.
gros=np.isin(part[F[:,0]],[0,1,2,3,4,5,6]+([8] if not (part[F[:,0]]==6).any() else [])); 
# They are closed into one skin with the legs and the arms spread, then folded back: at rest the two legs touch, and the skin would join them like a skirt.
def tourne(deg): x=np.radians(deg);return np.array([[np.cos(x),-np.sin(x),0],[np.sin(x),np.cos(x),0],[0,0,1.]])
ME=np.tile(np.eye(3),(NB,1,1));DE_=np.zeros((NB,3))
for s,sg in(('L',-1),('R',1)):
    for j,suite,deg in(('Thigh',('Thigh','Calf','Foot','Toe0'),30),('UpperArm',('UpperArm','Forearm','Hand'),24)):
        for x in suite: b=I[f'{s} {x}'];ME[b]=tourne(sg*deg);DE_[b]=RP[I[f'{s} {j}']]-ME[b]@RP[I[f'{s} {j}']]
def melange(w): w=w/np.maximum(w.sum(1,keepdims=True),1e-9);return np.einsum('nb,bij->nij',w,ME),w@DE_
A_,D_=melange(W);PE=np.einsum('nij,nj->ni',A_,PC)+D_
def replie(r): q,nn,c,w,f,mm=r;A_,D_=melange(w);i=np.linalg.inv(A_);return np.einsum('nij,nj->ni',i,q-D_),unit(np.einsum('nji,nj->ni',A_,nn)),c,w,f,mm
for n,h in((2500,.0098),(700,.016)): q,nn,c,w,f,mm=replie(loin(PE,F,T[F],W,np.where(part==8,1.,0.),col,n,h,vol=(PE,F[gros]))); L.append(PK.met(q,nn,c,torsion(q,w),f,plis(q,nn,f),mm,couleur=True)); dis(len(f),'triangles',len(q),'points, ferme')
ecrit(NOM,BASE,L,PK,tard=1 if DE else 0,relief=(lambda r:r['b'] if isinstance(r,dict) else r)(parent.get('relief')))
f_=CO+f'sortie/corps_{NOM}.json';j=json.load(open(f_));j['doigts']=DJ.round(5).tolist();j['ferme']=CF.round(5).tolist();json.dump(j,open(f_,'w'),separators=(',',':'))
if DE:
    f_=CO+f'sortie/corps_{NOM}.json'; j=json.load(open(f_)); j['de']=DE; json.dump(j,open(f_,'w')); parent['de']=DE; json.dump(parent,open(CO+f'f/heros_{NOM}.json.x','w')); os.replace(CO+f'f/heros_{NOM}.json.x',CO+f'f/heros_{NOM}.json')
if len(ARG)>2:
    col.save(CO+f'f/p_{NOM}.x.webp',quality=86,method=4); os.replace(CO+f'f/p_{NOM}.x.webp',CO+f'f/p_{NOM}.webp'); dis('image %.2f Mo'%(os.path.getsize(CO+f'f/p_{NOM}.webp')/1e6))
print('FINI',NOM)
