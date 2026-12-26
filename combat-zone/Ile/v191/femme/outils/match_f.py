"""The bodies of the matches from the ones of the menus (sortie/homme_<n>.npz): python match4.py <n> [homme|femme] [images]. Fingers closed on the weapon, common rest, four levels, 33 bones. Also base_<homme|femme>.npz: the skin of the base and its weights, for poids_base()."""
import sys,time; sys.path.insert(0,'/tmp/claude-0/s/676820219990/scratchpad/v191/corps/outils')
from corps4 import *
from parts import NOMS; NOMS=NOMS+['cheveux','cils']
from scipy.spatial import cKDTree
ARG=[a for a in sys.argv[1:] if a!='--']; NOM=ARG[0]; BASE=ARG[1] if len(ARG)>1 else 'homme'; t0=time.time(); d=np.load(CO+f'sortie/homme_{NOM}.npz'); P,N,T,W5,part,F,HD=(d[k] for k in('P','N','T','W','part','F','tete')); NM=json.load(open(CO+f'f/heros_{NOM}.json'))['os']; PAR=json.load(open(CO+f'f/heros_{NOM}.json'))['par']; K={n:i for i,n in enumerate(NM)}
import inspect; exec(inspect.getsource(loin).replace('(160,160)','(512,256)').replace('min(159,max(0,int(u[1]*160)))','min(255,max(0,int(u[1]*256)))').replace('min(159,max(0,int(u[0]*160)))','min(511,max(0,int(u[0]*512)))'))
dis=lambda *a:print('%3.0f s'%(time.time()-t0),*a,flush=True)
# How many triangles each part keeps, near and at middle distance.
BUD={'tissu':(5200,2300),'gilet':(7200,2300),'gants':(5800,1600),'bottes':(2600,800),'casque':(1700,500),'jumelles':(2400,440),'cagoule':(973,330),'micro':(1600,280),'peau':(1500,300),'yeux':(360,60)}
BUD.update({'tissu':(4518,2200),'gilet':(7000,2300),'gants':(4600,1400),'bottes':(2300,700),'casque':(2700,700),'micro':(2300,420),'peau':(7600,1500),'yeux':(520,80),'cheveux':(800,200),'cils':(0,0)})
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
P=np.einsum('nb,bij,nj->ni',W5,R,P)+W5@(X-np.einsum('bij,bj->bi',R,HD)); N=unit(np.einsum('nb,bij,nj->ni',W5,R,N))
# ---------- To the common rest ----------
MIX={'Pelvis':'Hips','Spine':'Spine','Spine1':'Spine1','Spine2':'Spine2','Neck':'Neck','Head':'Head'}
for s,S in(('L','Left'),('R','Right')): MIX.update({f'{s} Clavicle':S+'Shoulder',f'{s} UpperArm':S+'Arm',f'{s} Forearm':S+'ForeArm',f'{s} Hand':S+'Hand',f'{s} Thigh':S+'UpLeg',f'{s} Calf':S+'Leg',f'{s} Foot':S+'Foot',f'{s} Toe0':S+'ToeBase'})
inv={v:I[k] for k,v in MIX.items()}; mp=np.array([inv[n] if n in inv else I[('L' if n.startswith('Left') else 'R')+' Hand'] for n in NM]); W=np.zeros((len(P),NB)); [np.add.at(W,(slice(None),mp[k]),W5[:,k]) for k in range(len(NM))]
XX=np.array([HD[K[MIX[n]]] for n in B]); main={s:(HD[K[S+'HandMiddle1']]-HD[K[S+'Hand']],HD[K[S+'HandIndex1']]-HD[K[S+'HandPinky1']]) for s,S in(('L','Left'),('R','Right'))}
# A witness at the head joint (corps): repos() lifts the whole body so that the soles touch the ground, and all the joints would then be too low. Only the lower legs make up for it.
_T=np.zeros((1,NB)); _T[0,I['Head']]=1; P,N3=repos(np.vstack([P,XX[I['Head']][None]]),N[F],F,np.vstack([W,_T]),XX,main,st=(.8,1.35)); leve=P[-1,1]-RP[I['Head']][1]; P=P[:-1]; P[:,1]-=leve; yg,yc=RP[I['L Calf']][1],.145; P[:,1]+=leve*np.clip((yg-P[:,1])/(yg-yc),0,1); dis('levé de %.3f, repris par les jambes ; bas %.3f haut %.3f'%(leve,P[:,1].min(),P[:,1].max())); mat=np.where(part==8,1.,np.where(part==9,.98,part*2/254.))  # which part each point is of: raw 0..7, the skin 127
np.savez(CO+f'sortie/base_{BASE}.npz',P=P,W=W,part=part)
# ---------- Levels, part by part ----------
PK=Paquet4(); L=[]; sol=plis
def niveau(k):
    A=[[] for _ in range(6)]; at=0
    for p,nm in enumerate(NOMS):
        f=F[part[F[:,0]]==p]
        if not len(f) or not BUD[nm][k]: continue
        u,i=np.unique(f,return_inverse=True); f=i.reshape(-1,3); n=BUD[nm][k]
        q,nn,uv,w,ff=reduit(P[u],f,T[u][f],W[u],n,angle=1.05 if nm in('tissu','cagoule','peau') else .85,soude=3e-5); print('    ',nm,len(f),'->',len(ff),len(q))
        for a,b in zip(A,(q,nn,uv,w,ff+at,np.full(len(q),p))): a.append(b)
        at+=len(q)
    return [np.concatenate(a) for a in A]
for k in(0,1): q,nn,uv,w,f,pt=niveau(k); L.append(PK.met(q,nn,uv,torsion(q,w),f,plis(q,nn,f),np.where((pt==8)|(pt>9),1.,np.where(pt==9,.98,pt*1./127)))); dis(len(f),'triangles',len(q),'points')
col=Image.fromarray(np.hstack([np.asarray(Image.open(CO+f'sortie/match_{NOM}_{p}.png').convert('RGB')) for p in 'ab'])) if os.path.exists(CO+f'sortie/match_{NOM}_a.png') else Image.new('RGB',(64,32),(90,90,70))
# The thin things (wires, buckles) do not go into the far bodies.
gros=np.isin(part[F[:,0]],[0,1,2,3,4,6,7,8,10]+([5] if (part==5).any() else [])); 
AUT={}
def lointains(img): return [PK.met(q,nn,c,torsion(q,w),f,plis(q,nn,f),mm,couleur=True) for n,h in((2500,.0098),(700,.016)) for q,nn,c,w,f,mm in(loin(P,F,T[F],W,np.where((part==8)|(part>9),1.,0.),img,n,h,vol=(P,F[gros])),)]
L+=lointains(col); dis('loin',[r['ni']//3 for r in L])
# The other outfits have the same shapes; from afar the colour is in the points, so each has its own.
for o_ in('banquise','eclipse'):
    if all(os.path.exists(CO+f'sortie/match_{o_}_{p}.png') for p in 'ab'): AUT[o_]=lointains(Image.fromarray(np.hstack([np.asarray(Image.open(CO+f'sortie/match_{o_}_{p}.png').convert('RGB')) for p in 'ab']))); dis('loin',o_)
ecrit(NOM,BASE,L,PK,relief=(lambda r:r['b'] if isinstance(r,dict) else r)(json.load(open(CO+f'f/heros_{NOM}.json')).get('relief')))
if len(ARG)>2:
    col.save(CO+f'f/p_{NOM}.x.webp',quality=86,method=4); os.replace(CO+f'f/p_{NOM}.x.webp',CO+f'f/p_{NOM}.webp'); dis('image %.2f Mo'%(os.path.getsize(CO+f'f/p_{NOM}.webp')/1e6))
p_=CO+f'sortie/corps_{NOM}.json'; d_=json.load(open(p_)); d_['autres']=AUT; open(p_+'.x','w').write(json.dumps(d_,separators=(',',':'))); os.replace(p_+'.x',p_)
print('FINI',NOM)
