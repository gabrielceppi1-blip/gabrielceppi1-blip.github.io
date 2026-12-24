"""fin2.py <id> [lift=g,s,f] [q=80]: last touches on a cooked map (train, rotonde): lighter pictures, cameras, the bots' steps, dark places lifted, true weight. Reads sortie_brute (copy of what faire2.py wrote), writes sortie."""
import sys,os,json,shutil,zlib,glob,math,numpy as np
from PIL import Image
ID=sys.argv[1];S='/tmp/claude-0/s/676820219990/scratchpad/v192/';D=f'{S}cartes/{ID}/';BR=D+'sortie_brute/';SO=D+'sortie/';IM=S+'outils/images/'
val=lambda k,d=None:next((a[len(k)+1:] for a in sys.argv if a.startswith(k+'=')),d)
J=json.load(open(BR+f'plus_esc_{ID}.json'));b=bytearray(open(BR+f'plus_esc_{ID}.bin','rb').read());K=J['carte'];rap=open(BR+'controle.txt',encoding='utf8').read().split('\n')
REDUIT=dict(rotonde={'esct_factory_brick_n':768,'esct_painted_worn_brick_n':640,'esct_painted_worn_brick_d':768,'esct_castle_brick_07_n':768,'esct_castle_brick_07_d':768},train={'esct_rock_pitted_mossy_n':512,'esct_rock_pitted_mossy_d':512,'esct_dark_paneled_wood_n':640,'esct_castle_brick_07_n':768,'esct_castle_brick_07_d':768,'esct_old_stone_wall_02_n':512,'esct_old_stone_wall_02_d':512})[ID]
nom={}
for n,t in REDUIT.items():
    s=IM+n+'.webp'
    if not os.path.exists(s):continue
    o=f'{n}_{t}q.webp';f=IM+o
    if not os.path.exists(f):i=Image.open(s).convert('RGB').resize((t,t),Image.LANCZOS);i.save(f+'.tmp','WEBP',quality=80 if n.endswith('_n') else 76,method=6);os.replace(f+'.tmp',f)
    if os.path.getsize(f)<os.path.getsize(s)*.9:nom[n+'.webp']=o
for m in J['mats'].values():
    for k in 'dna':
        if m.get(k) in nom:m[k]=nom[m[k]]
RET=dict(rotonde={'noir_loco':dict(teinte=[.094,.095,.102]),'margelle':dict(teinte=[.445,.375,.32]),'paves':dict(teinte=[.45,.375,.32]),'ballast':dict(teinte=[.255,.195,.155]),'fosse':dict(teinte=[.60,.52,.46]),'huile':dict(teinte=[.31,.255,.215]),'rail':dict(teinte=[.17,.15,.14],rug=.42),'marche':dict(teinte=[.44,.39,.35]),'acier_poli':dict(teinte=[.2,.19,.18]),'vert_sombre':dict(teinte=[1.026, 1.242, 1.08]),'vert_bas':dict(teinte=[0.867, 1.098, 0.983]),'rouille':dict(teinte=[0.709, 0.574, 0.506]),'traverse':dict(teinte=[1.01, 0.849, 0.734]),'planches':dict(teinte=[1.19, 0.998, 0.845])},train={'velours_e':dict(teinte=[.56,.042,.034]),'bois_e':dict(teinte=[1.68,2.73,6.3]),'bois':dict(teinte=[1.485,3.172,6.75]),'bois_f':dict(teinte=[.96,1.8,4.08]),'caoutchouc':dict(teinte=[3.,3.,3.6]),'cuir_n':dict(teinte=[2.5,2.3,2.15]),'rouge_mat':dict(teinte=[.30,.022,.016]),'lambris_n':dict(teinte=[6.75,10.75,8.75]),'laiton':dict(teinte=[.60,.36,.11]),'laiton_t':dict(teinte=[.42,.26,.09])})[ID]
for m,o in RET.items():J['mats'][m].update(o)
def tri_(p):
    P=np.frombuffer(bytes(b[p['p']:p['p']+p['n']*8]),np.uint16).reshape(-1,4)[:,:3]/65535*np.array(p['sz'])+np.array(p['mn']);X=np.frombuffer(bytes(b[p['x']:p['x']+p['i']*(4 if p['w'] else 2)]),np.uint32 if p['w'] else np.uint16).reshape(-1,3).copy();return P,X
def ajoute(a):
    while len(b)%4:b.append(0)
    p=len(b);b.extend(a.tobytes());return p
def piece(m,T,lum,U=None):
    "A new small thing (c 'menu'): triangles, one light for all (linear)."
    T=np.asarray(T,np.float64);q=T.reshape(-1,3);n=len(q);nn=np.cross(T[:,1]-T[:,0],T[:,2]-T[:,0]);nn/=np.linalg.norm(nn,axis=1,keepdims=True);N=np.zeros((n,4),np.int8);N[:,:3]=np.round(np.repeat(nn,3,0)*127);mn,mx=q.min(0),q.max(0);sz=np.maximum(mx-mn,1e-5);ps=np.zeros((n,4),np.uint16);ps[:,:3]=np.round((q-mn)/sz*65535);u=np.zeros((n,2),np.uint16);k=np.zeros((n,4),np.uint8);k[:,:3]=np.round(np.sqrt(np.clip(np.array(lum)/K['lum']['max'],0,1))*255)
    J['parts'].append(dict(c='menu',m=m,n=n,i=n,w=0,p=ajoute(ps),r=ajoute(N),u=ajoute(u),x=ajoute(np.arange(n,dtype=np.uint16)),mn=[round(float(v),5) for v in mn],sz=[round(float(v),5) for v in sz],uo=[0,0],us=[1,1],k=ajoute(k)))
if ID=='train':
    k=0                                                  # the cut of the partitions behind the door frames: two faces in one plane flicker, the hidden one goes
    for p in J['parts']:
        if p['c']!='gros' or p['m']!='bois_f':continue
        P,X=tri_(p);T=P[X];ax=np.abs(T[...,0]);y=T[...,1];z=T[...,2];mx,my,mz=ax.mean(1),y.mean(1),z.mean(1);fx,fy,fz=np.ptp(ax,axis=1)<.004,np.ptp(y,axis=1)<.004,np.ptp(z,axis=1)<.004;bas=mz<2.06;w=np.zeros(len(T),bool)
        for d in(13.65,10.85,8.75):w|=(np.abs(my-.25)<.06)&bas&((fx&(np.abs(np.abs(mx-d)-.6)<.02))|(fz&(np.abs(mx-d)<.62)&(mz>2.0)))
        for d in(12.3,9.9,7.5):w|=(np.abs(mx-d)<.06)&bas&((fy&(np.abs(np.abs(my+.35)-.55)<.02))|(fz&(np.abs(my+.35)<.57)&(mz>2.0)))
        for d in(5.85,16.15,17.25):w|=(np.abs(mx-d)<.07)&bas&((fy&(np.abs(np.abs(my)-.7)<.02))|(fz&(np.abs(my)<.72)&(mz>2.0)))
        X[w]=X[w][:,:1];b[p['x']:p['x']+p['i']*(4 if p['w'] else 2)]=X.tobytes();k+=int(w.sum())
    print('tranches cachées ôtées',k);RA=5.55;zy=lambda y:2.85-RA+math.sqrt(RA*RA-y*y);KY=np.linspace(-1.8,1.8,17)
    for s_ in(-1,1):                                     # a strip above each joint of the ceilings: no thread of day
        for m,x,ys in(('creme',10.9,(-1.8,1.8)),('creme',9.9,(-1.8,1.8)),('creme' if s_>0 else 'planches_v',19.72,(-1.8,.72)),('creme' if s_>0 else 'planches_v',17.86,(-1.8,.72))):
            T=[]
            for y0,y1 in zip(KY,KY[1:]):
                y1=min(y1,ys[1])
                if y1-y0<.01 or(9<x<11.5 and -1.52<(y0+y1)/2<-.48):continue
                a,c=s_*x-.09,s_*x+.09;p_=[(a,y0,zy(y0)+.012),(c,y0,zy(y0)+.012),(c,y1,zy(y1)+.012),(a,y1,zy(y1)+.012)];T+=[[p_[0],p_[2],p_[1]],[p_[0],p_[3],p_[2]]]
            piece(m,T,[1.6,1.25,.85] if m=='creme' else [1.2,.95,.65])
lm=BR+f'esc_{ID}_lum.webp';im=np.asarray(Image.open(lm).convert('RGBA')).copy();LM=K['lum']['max']
if 'coins' in sys.argv:                # small things whose points were all buried in others: the light of the nearest free points that look the same way
    from scipy.spatial import cKDTree
    L_=[p for p in J['parts'] if 'k' in p and not p['m'].startswith(('def_','tun_','cimes','herbe_loin'))];PP=[];NN=[];EE=[]
    for p in L_:PP.append(tri_(p)[0]);NN.append(np.frombuffer(bytes(b[p['r']:p['r']+p['n']*4]),np.int8).reshape(-1,4)[:,:3]/127);EE.append((np.frombuffer(bytes(b[p['k']:p['k']+p['n']*4]),np.uint8).reshape(-1,4)[:,:3]/255.)**2*LM)
    P,N,E=map(np.concatenate,(PP,NN,EE));lv=E.mean(1);md=np.median(lv);so=lv<.13*md;cl=np.flatnonzero(~so);t=cKDTree(np.concatenate([P[cl],N[cl]*.8],1));z=np.flatnonzero(so);d,q=t.query(np.concatenate([P[z],N[z]*.8],1),k=8,distance_upper_bound=1.5);ok=np.isfinite(d);w=np.where(ok,1/(d+.08),0);S_=w.sum(1);q=np.where(ok,q,0);v=(E[cl][q]*w[...,None]).sum(1)/np.maximum(S_,1e-9)[:,None]*.62;v=np.where((S_>0)[:,None],np.maximum(v,E[z]),E[z]);E[z]=v;i0=0;print('coins repris',int((S_>0).sum()),'sur',len(z),'de',len(P))
    for p in L_:k=np.zeros((p['n'],4),np.uint8);k[:,:3]=np.round(np.sqrt(np.clip(E[i0:i0+p['n']]/LM,0,1))*255);i0+=p['n'];b[p['k']:p['k']+p['n']*4]=k.tobytes()
if val('doux'):                      # narrow pieces: the light softened between points that are near in the world and look the same way
    H,W=im.shape[:2];PO=np.zeros((H,W,3),np.float32);NO=np.zeros((H,W,3),np.float32);CO=np.zeros((H,W),bool)
    for p in J['parts']:
        if p['c']!='gros':continue
        P,X=tri_(p);N=np.frombuffer(bytes(b[p['r']:p['r']+p['n']*4]),np.int8).reshape(-1,4)[:,:3]/127;L=np.frombuffer(bytes(b[p['l']:p['l']+p['n']*4]),np.uint16).reshape(-1,2)/65535*[W,H]
        for t in X:
            if t[0]==t[1]:continue
            l=L[t];x0,y0=np.maximum(np.floor(l.min(0)-1).astype(int),0);x1,y1=np.minimum(np.ceil(l.max(0)+1).astype(int),[W,H])
            if x1<=x0 or y1<=y0:continue
            XX,YY=np.meshgrid(np.arange(x0,x1)+.5,np.arange(y0,y1)+.5);(ax,ay),(bx,by),(cx,cy)=l;de=(by-cy)*(ax-cx)+(cx-bx)*(ay-cy)
            if abs(de)<1e-9:continue
            u=((by-cy)*(XX-cx)+(cx-bx)*(YY-cy))/de;v=((cy-ay)*(XX-cx)+(ax-cx)*(YY-cy))/de;w=1-u-v;e=.75/max(1e-3,math.sqrt(abs(de)));m=(u>-e)&(v>-e)&(w>-e);de_=(u>=0)&(v>=0)&(w>=0);m&=de_|~CO[y0:y1,x0:x1]
            if m.any():k=np.stack([u,v,w],-1)[m];PO[y0:y1,x0:x1][m]=k@P[t];NO[y0:y1,x0:x1][m]=k@N[t];CO[y0:y1,x0:x1]|=m
    A=(im[...,:3].astype(np.float32)/255)**2;sp=float(val('doux'))
    for t in(1,2,3,5,2,1):
        s_=A*.3;w_=np.full((H,W),.3,np.float32)
        for dy in(-1,0,1):
            for dx in(-1,0,1):
                if not dx and not dy:continue
                R_=lambda Q:np.roll(Q,(dy*t,dx*t),(0,1));d=((R_(PO)-PO)**2).sum(2);w=np.exp(-d/sp**2)*np.clip((R_(NO)*NO).sum(2),0,1)**10*R_(CO)*(.14 if dx and dy else .2);s_=s_+R_(A)*w[...,None];w_=w_+w
        A=np.where(CO[...,None],s_/w_[...,None],A)
    im[...,:3]=np.clip(np.sqrt(A)*255+.5,0,255);print('lumière adoucie',round(float(CO.mean()),2))
if val('lift'):
    g,s_,f_=map(float,val('lift').split(','));sol=np.array([1.,.96,.90])
    def monte(v):L=(v.astype(np.float32)/255)**2*LM;l=L.mean(-1,keepdims=True);L=L*(1+g*np.exp(-l/s_))+f_*sol;return np.clip(np.sqrt(np.clip(L/LM,0,1))*255+.5,0,255).astype(np.uint8)
    im[...,:3]=monte(im[...,:3])
    for p in J['parts']:
        if 'k' in p and not p['m'].startswith(('def_','cimes')):v=np.frombuffer(bytes(b[p['k']:p['k']+p['n']*4]),np.uint8).reshape(-1,4).copy();v[:,:3]=monte(v[:,:3]);b[p['k']:p['k']+p['n']*4]=v.tobytes()
Image.fromarray(im,'RGBA').save(SO+f'esc_{ID}_lum.webp','WEBP',quality=int(val('q','82')),method=6,alpha_quality=70,exact=True)
if ID=='rotonde':                      # the two flights of the pit: the bots take the steps, not the ground beside them
    N=K['nav'];n,CS=N['n'],N['pas'];h=np.frombuffer(bytes(b[N['p']:N['p']+n*n*2]),np.int16).reshape(n,n).copy();k=0
    for y in range(n):
        for x in range(n):
            X,Y=-56+(x+.5)*CS,56-(y+.5)*CS;u=abs(X)*math.cos(math.radians(20))+(-Y)*math.sin(math.radians(20));w=abs(X)*math.sin(math.radians(20))+Y*math.cos(math.radians(20))
            if 3.7<u<7.9 and abs(w)<.80:h[y,x]=round(min(0,max(-2.1,-2.1+(u-4.0)*.175/.30))*100);k+=1
    b[N['p']:N['p']+n*n*2]=h.tobytes();print('marches de la fosse',k)
CAM=dict(train={'couloir':[-14.3,1.35,1.6,-6,.75,1.35,66],'plateau':[-4.4,2.3,1.7,1,-1.2,1.2,66],'toits':[-11.0,-1.55,5.0,3,1.4,2.6,64]},rotonde={'fosse':[-1.6,-7.4,1.6,.4,1,2.1,68]})[ID];CAM.update(json.loads(val('cam','{}')))
for c in K['cam']:
    if c['n'] in CAM:c['p'],c['v'],c['f']=CAM[c['n']][:3],CAM[c['n']][3:6],CAM[c['n']][6]
json.dump(J,open(SO+f'plus_esc_{ID}.json','w'),separators=(',',':'),ensure_ascii=False);open(SO+f'plus_esc_{ID}.bin','wb').write(b)
im_={m.get(k) for m in J['mats'].values() for k in 'dna' if m.get(k)};neuves=sorted(n for n in im_ if os.path.exists(IM+n));open(SO+'images.txt','w').write('\n'.join(neuves));z=len(zlib.compress(bytes(b),9));l=os.path.getsize(SO+f'esc_{ID}_lum.webp');p=sum(os.path.getsize(IM+n) for n in neuves);j=len(zlib.compress(open(SO+f'plus_esc_{ID}.json','rb').read(),9))
rap=[r for r in rap if not r.startswith('poids')]+[f'poids dans la page (compressé) : formes {z/1e6:.2f} Mo (brut {len(b)/1e6:.2f}), lumière {l/1e6:.2f} Mo, images neuves {p/1e6:.2f} Mo ({len(neuves)}, plusieurs partagées) ; total {(z+l+p+j)/1e6:.2f} Mo (limite 6)'];open(SO+'controle.txt','w',encoding='utf8').write('\n'.join(rap));print(rap[-1])
