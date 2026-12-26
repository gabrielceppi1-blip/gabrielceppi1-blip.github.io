"""One of the dead: corps6.py -- <name>. Reads a free model, puts it on the common skeleton, paints it, makes four levels. -> sortie/<name>.npz-free pack (bin/json) + two pictures."""
import sys; sys.path.insert(0,'/tmp/claude-0/s/676820219990/scratchpad/v16/persos/outils')
from base6 import *
import time; t0=time.time(); NOM=sys.argv[sys.argv.index('--')+1]; RNG=np.random.default_rng(sum(map(ord,NOM)))
def nuage(n,k):
    a=np.asarray(Image.fromarray((RNG.random((k,k))*255).astype('u1')).resize((n,n),Image.BICUBIC)).astype(float); b=np.asarray(Image.fromarray((RNG.random((k*4,k*4))*255).astype('u1')).resize((n,n),Image.BICUBIC)).astype(float); return (a*.62+b*.38)/255
# Joints of a T pose made from its slices.
def t_pose(P,h=None):
    lo,hi=P.min(0),P.max(0); H=hi[1]-lo[1]; X=np.zeros((NB,3)); y=lambda k:lo[1]+k*H
    def sl(ax,v,w,m=None): q=abs(P[:,ax]-v)<w; q=q if m is None else q&m; return P[q]
    mid=lambda q:(q.min(0)+q.max(0))/2
    haut=P[:,1]>y(.66)
    for s,k in(('L',-1),('R',1)):
        b=hi[0] if k>0 else -lo[0]; w=b-.105*H; el=w-.137*H; ep=el-.150*H
        # wrist: the thinnest place near there
        c=[(np.ptp(sl(0,k*v,.006*H,haut)[:,1:],axis=0).prod(),v) for v in np.linspace(b-.125*H,b-.085*H,9) if len(sl(0,k*v,.006*H,haut))>3]; w=min(c)[1] if c else w; el=w-.140*H; ep=el-.150*H
        for n,v in(('Hand',w),('Forearm',el),('UpperArm',ep)): q=mid(sl(0,k*v,.010*H,haut)); X[I[f'{s} {n}']]=[k*v,q[1] if n!='UpperArm' else 0,q[2]]
        X[I[s+' UpperArm'],1]=X[I[s+' Forearm'],1]+.004*H; X[I[s+' Clavicle']]=[k*.038*H,X[I[s+' UpperArm'],1]+.014*H,X[I[s+' UpperArm'],2]+.0*H]
        j=(P[:,0]*k>0)&(abs(P[:,0])<.25*H)
        for n,v in(('Foot',.052),('Calf',.285),('Thigh',.505)):
            q=mid(sl(1,y(v),.010*H,j&(abs(P[:,0])<.16*H))) ; X[I[f'{s} {n}']]=[q[0],y(v),q[2]]
        a=X[I[s+' Thigh']]; g=mid(sl(1,y(.44),.010*H,j&(abs(P[:,0])<.16*H))); a[0]=g[0]*.92; q=P[(P[:,1]<y(.03))&j]; X[I[s+' Toe0']]=[mid(q)[0]*1.02,y(.012),q[:,2].min()*.45+q[:,2].max()*.0-.0]
    z=lambda v,w=.12:mid(sl(1,y(v),.012*H,abs(P[:,0])<w*H))[2]
    X[0]=[0,y(.520),z(.52)]
    for n,v in(('Spine',.575),('Spine1',.655),('Spine2',.735)): X[I[n]]=[0,y(v),z(v)*.6+z(.52)*.4+.012]
    X[I['Neck']]=[0,y(.842),z(.846,.03)+.004]; X[I['Head']]=[0,y(.882),z(.875,.03)-.004]; return X
def par_os(J,M,k=1):
    X=np.zeros((NB,3)); f=lambda n:next(v for q,v in J.items() if __import__('re').sub(r'_\d+$','',q.split(':')[-1])==n)
    for n in B: X[I[n]]=f(M[n])
    for s in 'LR':
        if np.linalg.norm(X[I[s+' Toe0']])<1e-3: a=X[I[s+' Foot']]; X[I[s+' Toe0']]=[a[0]*1.12,a[1]*.15,a[2]-.075*(X[I['Head'],1]-a[1])]
    return X
MIX={'Pelvis':'Hips','Spine':'Spine','Spine1':'Spine1','Spine2':'Spine2','Neck':'Neck','Head':'Head'}; CC={'Pelvis':'CC_Base_Pelvis','Spine':'CC_Base_Waist','Spine1':'CC_Base_Spine01','Spine2':'CC_Base_Spine02','Neck':'CC_Base_NeckTwist01','Head':'CC_Base_Head'}
for s,S in(('L','Left'),('R','Right')):
    MIX.update({f'{s} Clavicle':S+'Shoulder',f'{s} UpperArm':S+'Arm',f'{s} Forearm':S+'ForeArm',f'{s} Hand':S+'Hand',f'{s} Thigh':S+'UpLeg',f'{s} Calf':S+'Leg',f'{s} Foot':S+'Foot',f'{s} Toe0':S+'ToeBase'})
    CC.update({f'{s} Clavicle':f'CC_Base_{s}_Clavicle',f'{s} UpperArm':f'CC_Base_{s}_UpperarmTwist01',f'{s} Forearm':f'CC_Base_{s}_ForearmTwist01',f'{s} Hand':f'CC_Base_{s}_Hand',f'{s} Thigh':f'CC_Base_{s}_ThighTwist01',f'{s} Calf':f'CC_Base_{s}_CalfTwist01',f'{s} Foot':f'CC_Base_{s}_Foot',f'{s} Toe0':f'CC_Base_{s}_ToeBase'})
# size: side of the square of each material in the picture; peau: materials where there is skin; ton: grade (cloth, skin); sang: blood added; terre: dirt added
C={
 'zombie1':dict(f='f40dda49',size={'Body':512,'material':512,'Bottom':512,'Hair':256},peau=('Body',),cloth=(.92,.95,.98),sang=.35,terre=.35),
 'zombie2':dict(f='ce037bf3',size={'Body':512,'material':512,'Bottom':512,'Hair':256},peau=('Body',),cloth=(.86,.90,.92),sang=.25,terre=.45),
 'zombie3':dict(f='d0f13665',size={'Body':512,'material':512,'Bottom':512,'Hair':256,'Shoes':256},peau=('Body',),cloth=(.60,.62,.62),sature=.72,sang=.3,terre=.75),
 'zombie4':dict(clair=100,f='176e930e',size={'':1024},peau=('',),rig='mix',cloth=(.95,1,.92),sang=.30,terre=.30),
 'zombie5':dict(clair=104,f='cb2c8555',size={'PackedMaterial0':1024,'PackedMaterial1':512},peau=('PackedMaterial0',),cloth=(.85,.9,.9),sang=.45,terre=.45,pale=.85),
 'zombie6':dict(clair=128,pale=.72,f='8293bad9',rig='cc',drop=('Tongue','Skin_Body','Skin_Leg','Eyelash','Moisture','Mouth','White_gloves','lambert'),size={'Skin_Head':512,'Open_collar':512,'Scrub':512,'Skin_Arm':256,'Shoe':128,'Sole':128,'Laces':64,'Eye':128,'Teeth':128,'Nails':64},peau=('Skin_Head','Skin_Arm'),cloth=(.40,.41,.40),sang=.42,terre=1.25),
 'toxique':dict(clair=168,pale=.35,f='49b3b430',rig='mix',size={'HazMatSuit':1024,'ZombieHead':512},peau=('ZombieHead',),cloth=(.82,.86,.62),sang=.35,terre=.55),
 'mutant':dict(sature=.42,clair=74,f='72e56e2f',size={'':1024},peau=('',),cloth=(.9,.95,.9),sang=.35,terre=.45,pale=.7,joints='a'),
}[NOM]
P,N3,UV,F,M,names,J=lis(D+f'dl/{C["f"]}/m.glb',drop=C.get('drop',())); X=par_os(J,MIX if C['rig']=='mix' else CC) if C.get('rig') else None
if NOM=='mutant': X=None
if X is not None:  # some lie on their back at rest
    u=unit(X[I['Head']]-X[0]); r=X[I['R UpperArm']]-X[I['L UpperArm']]; r=unit(r-u*(r@u)); Q=np.stack([r,u,np.cross(r,u)]); P=P@Q.T; N3=N3@Q.T; X=X@Q.T; J={k:Q@v for k,v in J.items()}
H=np.ptp(P[:,1])
if X is None and NOM!='mutant': X=t_pose(P)
if NOM=='mutant':  # arms half down: read on the front picture, in heads of the body
    y=lambda v:P[:,1].min()+v*H; X=np.zeros((NB,3)); zc=lambda yy,x=0,w=.05:(lambda q:(q[:,2].min()+q[:,2].max())/2)(P[(abs(P[:,1]-yy)<.02*H)&(abs(P[:,0]-x)<w*H)])
    for n,v in(('Pelvis',.55),('Spine',.60),('Spine1',.665),('Spine2',.735),('Neck',.845),('Head',.885)): X[I[n]]=[0,y(v),zc(y(v))]
    for s,k in(('L',-1),('R',1)):
        for n,x,v in(('Clavicle',.04,.815),('UpperArm',.115,.795),('Forearm',.215,.655),('Hand',.305,.545),('Thigh',.052,.525),('Calf',.066,.285),('Foot',.080,.055),('Toe0',.095,.012)): X[I[f'{s} {n}']]=[k*x*H,y(v),zc(y(v),k*x*H,.03)]
        X[I[s+' Toe0'],2]-=.05*H
print('  articulations',{b:X[I[b]].round(2).tolist() for b in('Pelvis','Head','L UpperArm','L Hand','R Hand','L Thigh','L Foot','L Toe0')})
W=poids(P,F,X,h=.0098*H,ferme=2); print('  poids %.0f s'%(time.time()-t0)); main=None
if C.get('rig'):
    g=lambda n:next((v for q,v in J.items() if __import__('re').sub(r'_\d+$','',q.split(':')[-1])==n),None); main={}
    for s,S in(('L','Left'),('R','Right')): a,b,c=(g(f'{S}Hand{f}1') for f in('Middle','Index','Pinky')) if C['rig']=='mix' else (g(f'CC_Base_{s}_{f}1') for f in('Mid','Index','Pinky')); main[s]=(a-X[I[s+' Hand']],b-c)
elif NOM!='mutant': main={s:(np.array([k,-.04,0.]),np.array([0,0,-1.])) for s,k in(('L',-1),('R',1))}
else: main={s:(X[I[s+' Hand']]-X[I[s+' Forearm']],np.array([0,0,-1.])) for s in 'LR'}
P,N3=repos(P,N3,F,W,X,main); P=griffes(P,W) if NOM!='mutant' else P
# ---------- Pictures: one for the colours, one for the relief and the shine ----------
T=1024; G=glb(D+f'dl/{C["f"]}/m.glb'); sz=lambda m:next((v for q,v in C['size'].items() if q in m),128); full=np.zeros((T//64,T//64),bool); place={}; col=np.zeros((T,T,3)); col[:]=60; al=np.full((T,T),255.); nor=np.zeros((T,T,3)); nor[:]=(128,128,200); pm=np.zeros((T,T)); trou=False
if sum(sz(m)**2 for m in names)>T*T: C['size']={k:v//2 for k,v in C['size'].items()}
for i in sorted(range(len(names)),key=lambda i:-sz(names[i])):
    m=names[i]; s=sz(m); g=max(1,s//64); r=next(((y,x) for y in range(0,T//64-g+1,g) for x in range(0,T//64-g+1,g) if not full[y:y+g,x:x+g].any()),None)
    if r is None: print('  PLUS DE PLACE',m); place[i]=(0,0,8); continue
    y,x=r; full[y:y+g,x:x+g]=True; x*=64;y*=64; place[i]=(x,y,s); q=G[m]; z=(slice(y,y+s),slice(x,x+s)); fc=np.array(q['fc'][:3])**(1/2.2)
    if q['c'] is not None:
        im=q['c']; a=np.asarray(im.convert('RGBA').resize((s,s),Image.LANCZOS)).astype(float); col[z]=a[...,:3]*fc
        if q['alpha']!='OPAQUE' and im.mode in('RGBA','LA','P') and a[...,3].min()<120 and 'Eye' not in m and 'Open' not in m and 'Teeth' not in m: al[z]=a[...,3]; trou=True
    else: col[z]=fc*255
    if q['n'] is not None: nor[z][...,:2]=0; n_=np.asarray(q['n'].convert('RGB').resize((s,s),Image.LANCZOS)).astype(float); nor[y:y+s,x:x+s,:2]=n_[...,:2]
    ru=np.asarray(q['r'].convert('RGB').resize((s,s),Image.LANCZOS)).astype(float)[...,1]*q['fr'] if q['r'] is not None else 255-np.asarray(q['g'].convert('RGBA').resize((s,s),Image.LANCZOS)).astype(float)[...,3] if q['g'] is not None and q['g'].mode=='RGBA' else np.full((s,s),215.)
    nor[y:y+s,x:x+s,2]=ru
    if NOM=='zombie6' and 'Skin' in m: col[z]=255*(col[z]/255)**(.58 if 'Arm' in m else .72)
    if any(k in m for k in C['peau']): a=col[z]; mx,mn=a.max(-1),a.min(-1); sk=np.clip((a[...,0]-a[...,2]-6)/16,0,1)*np.clip((a[...,0]-a[...,1]*.98)/10,0,1)*np.clip((mx-46)/26,0,1); pm[z]=np.asarray(Image.fromarray((sk*255).astype('u1')).filter(ImageFilter.GaussianBlur(2.2))).astype(float)/255 if NOM!='toxique' and 'Skin_Arm' not in m else 1
if NOM=='zombie4':  # its cloth is brown green: only what is really pink is skin
    sk=np.clip((col[...,0]-col[...,1]-14)/14,0,1)*np.clip((col.max(-1)-70)/30,0,1); pm=np.asarray(Image.fromarray((sk*255).astype('u1')).filter(ImageFilter.GaussianBlur(2.5))).astype(float)/255
if NOM=='mutant': a=col; pm=np.clip((a[...,0]-a[...,1]-12)/18,0,1); col[(a.min(-1)>150)&(a.max(-1)-a.min(-1)<40)]*=.55
g=(col@np.array([.3,.59,.11]))[...,None]; p=pm[...,None]; c1,c2,c3,c4=(nuage(T,k)[...,None] for k in(6,17,40,110)); sang0=np.clip((col[...,0]-col[...,1]*1.9-10)/26,0,1)[...,None]  # blood already there
# Dead skin: grey green and violet blotches, veins, the old blood stays.
pale=C.get('pale',.60); m_=pm>.5; g=g*np.where(p>.02,(C.get('clair',122)/max(60,g[m_].mean()) if m_.any() else 1)*p+(1-p),1)
sat=C.get('sature',1); col=col*sat+(col@np.array([.3,.59,.11]))[...,None]*(1-sat); col=col*(1-sang0*.8)+np.stack([col[...,0]*.62,col[...,1]*.55,np.minimum(col[...,2],col[...,1])*.50],-1)*sang0*.8; mort=g*np.array([.98,1.0,.90])*(.80+.36*c1)+np.array([-6,-1,3]); mort=mort*(1-np.clip((c2-.56)*4,0,1)*.30)+np.array([78,62,84])*np.clip((c2-.56)*4,0,1)*.30
vein=np.clip(1-abs(c2-.5)*26,0,1)*np.clip((c3-.42)*4,0,1)*np.clip((c1-.38)*3,0,1); mort=mort*(1-.42*vein)+np.array([58,60,92])*.42*vein; k=p*pale*(1-sang0*.9); col=col*(1-k)+mort*k
col=np.where(p<.5,col*np.array(C['cloth']),col)
# Dirt at the bottom and in the folds, then fresh and dry blood.
te=np.clip((c1*.6+c3*.4-.50)*5,0,1)*C['terre']*(1-p*.6); col=col*(1-te*.55)+np.array([54,44,32])*te*.55
q_=C['sang']; s1=np.clip((nuage(T,8)[...,None]-.60-.09*(1-q_))*9,0,1)*np.clip((c4-.30)*5,0,1); s2=np.clip((c4*.55+c3*.45-.66-.05*(1-q_))*16,0,1); s=np.clip((s1+s2)*1.3,0,1); sec=np.clip((c3-.5)*6,0,1)
# Blood takes light away, it never adds any: dark red on white cloth, never pink.
teinte=np.array([.36,.030,.022])*(1-sec)+np.array([.26,.075,.045])*sec; col=col*(1-s)+(np.minimum(col,150)*teinte*(.8+.5*c2)+np.array([12,1,1]))*s
import scipy.ndimage as nd2
wet=nd2.gaussian_filter(np.clip(sang0+s*(1-sec*.6),0,1)[...,0],1.6); wet=np.clip((wet-.25)*1.6,0,1); r=nd2.gaussian_filter(nor[...,2],.8); r=np.where(pm<.5,np.clip(r,206,246),np.clip(r,150,214)); r=r*(1-pm*.55*(1-wet))+(120+56*c3[...,0])*pm*.55*(1-wet); r=r*(1-wet)+(84+60*c4[...,0])*wet; nor[...,2]=np.clip(r,24,250)
col=np.clip(col,0,255); im=Image.fromarray(col.astype('u1'))
if trou: im=Image.merge('RGBA',(*im.split(),Image.fromarray(np.clip(al,0,255).astype('u1'))))
im.save(D+f'f/p_{NOM}.webp',quality=88,method=5,exact=True); Image.fromarray(np.clip(nor,0,255).astype('u1')).save(D+f'f/p_{NOM}_n.webp',quality=86,method=5)
for i in range(len(names)):
    k_=M==i; u=UV[k_]
    if len(u): b=np.floor(u.mean(1,keepdims=True)+1e-6); u=np.clip(u-b,.002,.998); x,y,s=place[i]; UV[k_]=np.stack([(x+u[...,0]*s)/T,(y+(1-u[...,1])*s)/T],-1)
print('  images %.0f s'%(time.time()-t0)); PK=Paquet(); L=[]; pmi=np.asarray(Image.fromarray((pm*255).astype('u1')).resize((256,256),Image.BOX)).astype(float)/255; peau=lambda u:pmi[np.clip((u[:,1]*256).astype(int),0,255),np.clip((u[:,0]*256).astype(int),0,255)]
for n in(14000,4600):
    p,nn,u,w,f=reduit(P,F,UV,W,n); L.append(PK.met(p,nn,u,w,f,np.maximum(plis(p,nn,f),.62*peau(u) if NOM=='toxique' else 0),peau(u))); print('  ',len(f),'triangles',len(p),'points %.0f s'%(time.time()-t0))
uu=np.zeros((len(P),2)); uu[F.reshape(-1)]=UV.reshape(-1,2); im2=Image.fromarray(col.astype('u1'))
for n,h in((1700,.0115),(620,.017)): p,nn,c,w,f,mm=loin(P,F,UV,W,peau(uu),im2,n,h); L.append(PK.met(p,nn,c,w,f,plis(p,nn,f),mm,couleur=True)); print('  ',len(f),'triangles',len(p),'points, ferme %.0f s'%(time.time()-t0))
open(D+f'sortie/{NOM}.bin','wb').write(PK.b); json.dump({'lod':L,'trou':int(trou),'octets':len(PK.b)},open(D+f'sortie/{NOM}.json','w')); print('FINI',NOM,'%.0f ko'%(len(PK.b)/1000),'%.0f s'%(time.time()-t0))
