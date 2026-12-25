"""mouvement.py : free motion capture (100STYLE by Ian Mason, CC BY 4.0) carried to the skeleton of the game. Pelvis and legs come from the capture, the hold of the weapon from the clip of the game with the same foot in front, laid on the new chest; the feet are locked on the ground. -> jeu/anim25.bin (half floats, same rows as anim.bin), jeu/anim25.json {images, clips:{name:[first,count,speed,loop]}}"""
import numpy as np,json
S='/tmp/claude-0/s/676820219990/scratchpad/';C=S+'v25/corps/'
H=np.array([[float(x) for x in p.split(',')] for p in '0,.8952,0;0,1.0154,.0016;0,1.1685,.0086;0,1.3212,.0197;0,1.5208,.0122;0,1.5871,-.0081;-.0728,1.4594,.0236;-.2104,1.4281,.0254;-.4162,1.2299,.0192;-.5877,1.0456,-.0809;-.0884,.8952,0;-.1095,.497,-.0163;-.117,.1016,.0145;-.1511,.0024,-.1192;.0728,1.4594,.0236;.2104,1.4281,.0254;.4162,1.2299,.0192;.5876,1.0456,-.0809;.0884,.8952,0;.1095,.497,-.0163;.117,.1016,.0145;.1511,.0024,-.1192'.split(';')])
D=json.load(open(S+'plus21/perso.json'));OLD=np.frombuffer(open(S+'plus21/anim.bin','rb').read(),'<f2').astype(float).reshape(-1,23,3,4)
n1=lambda v:v/np.maximum(np.linalg.norm(v,axis=-1,keepdims=True),1e-12)
def axe(a,t): a=n1(np.asarray(a,float));K=np.array([[0,-a[2],a[1]],[a[2],0,-a[0]],[-a[1],a[0],0]]);return np.eye(3)+np.sin(t)*K+(1-np.cos(t))*K@K
def vers(a,b): a,b=n1(a),n1(b);x=np.cross(a,b);s=np.linalg.norm(x);return np.eye(3) if s<1e-9 else axe(x,np.arctan2(s,a@b))
def orth(M): U,_,V=np.linalg.svd(M);d=np.sign(np.linalg.det(U@V));return (U*np.stack([np.ones_like(d),np.ones_like(d),d],-1)[...,None,:])@V
def bvh(f):
    N=[];P=[];O=[];Ch=[];st=[];L=open(f).read().split('\n');i=0
    while not L[i].startswith('MOTION'):
        s=L[i].split();i+=1
        if not s: continue
        if s[0] in('ROOT','JOINT'): N.append(s[1]);P.append(st[-1] if st else -1);O.append(None);Ch.append([]);cur=len(N)-1
        elif s[0]=='End': cur=-2
        elif s[0]=='{': st.append(cur)
        elif s[0]=='}': st.pop()
        elif s[0]=='OFFSET' and st[-1]>=0 and O[st[-1]] is None: O[st[-1]]=[float(x) for x in s[1:4]]
        elif s[0]=='CHANNELS': Ch[st[-1]]=s[2:]
    dt=float(L[i+2].split()[-1]);X=np.array([[float(x) for x in l.split()] for l in L[i+3:] if l.strip()]);k=max(1,round(1/30/dt));X=X[::k];c=0;R=np.zeros((len(X),len(N),3,3));Q=np.zeros((len(X),len(N),3));O=np.array(O)
    for j in range(len(N)):
        r=np.tile(np.eye(3),(len(X),1,1));t=np.tile(O[j],(len(X),1))
        for a in Ch[j]:
            v=X[:,c];c+=1
            if a.endswith('position'): t[:,'XYZ'.index(a[0])]=v
            else:
                q=np.radians(v);C_,S_=np.cos(q),np.sin(q);m=np.zeros((len(X),3,3));u='XYZ'.index(a[0]);p,w=(u+1)%3,(u+2)%3;m[:,u,u]=1;m[:,p,p]=C_;m[:,w,w]=C_;m[:,p,w]=-S_;m[:,w,p]=S_;r=r@m
        if P[j]<0: R[:,j]=r;Q[:,j]=t
        else: R[:,j]=R[:,P[j]]@r;Q[:,j]=Q[:,P[j]]+np.einsum('nij,nj->ni',R[:,P[j]],t)
    return {n:i for i,n in enumerate(N)},R,Q/100,O/100
def cycle(f,sens,v0,nom=None):
    """the most regular cycle of a file: straight, even speed, closing on itself. sens: way he goes against the look (radians, + left)"""
    I,R,Q,O=bvh(f);n=len(Q);hp=Q[:,I['Hips']];fw=R[:,I['Hips'],:,2]*[1,0,1];fw=n1(fw);yaw=np.unwrap(np.arctan2(fw[:,0],fw[:,2]));w=9;ker=np.ones(2*w+1)/(2*w+1);sy=np.convolve(yaw,ker,'same');V=np.gradient(np.stack([np.convolve(hp[:,0],ker,'same'),np.convolve(hp[:,2],ker,'same')],1),axis=0)*30;va=np.arctan2(V[:,0],V[:,1]);sp=np.linalg.norm(V,axis=1)
    d=np.stack([np.sin(sy),np.zeros(n),np.cos(sy)],1);d2=np.stack([np.cos(sy),np.zeros(n),-np.sin(sy)],1);dr=d*np.cos(sens)+d2*np.sin(sens);rel=((Q[:,I['LeftAnkle']]-hp)*dr).sum(1)-((Q[:,I['RightAnkle']]-hp)*dr).sum(1);rel=np.convolve(rel,np.ones(3)/3,'same')
    pk=[i for i in range(20,n-20) if rel[i]==rel[i-6:i+7].max() and rel[i]>np.percentile(rel,70)];best=None
    F=np.concatenate([np.einsum('ni,nki->nk',d,(Q-hp[:,None])[:, :]),np.einsum('ni,nki->nk',d2,(Q-hp[:,None])),Q[:,:,1]],1)
    for a,b in zip(pk,pk[1:]):
        if not 10<=b-a<=60: continue
        dv=np.angle(np.exp(1j*(va[a:b]-sy[a:b]-sens)));e=np.abs(dv).mean()*2.0+np.ptp(sy[a:b])*1.2+sp[a:b].std()/max(sp[a:b].mean(),.1)*2+np.abs(F[a]-F[b]).mean()*18+abs(sp[a:b].mean()/v0-1)*1.6
        if best is None or e<best[0]: best=(e,a,b)
    e,a,b=best;y=sy[a:b].mean();Y=np.array([[np.cos(-y),0,np.sin(-y)],[0,1,0],[-np.sin(-y),0,np.cos(-y)]]);v=(hp[b]-hp[a])/((b-a)/30);v=Y@(v*[1,0,1]);R2=np.einsum('ij,nkjl->nkil',Y,R[a:b+1]);P=np.einsum('ij,nkj->nki',Y,Q[a:b+1]-hp[a]*[1,0,1]);t=np.arange(b-a+1)/30;P=P-v*t[:,None,None]  # walks on the spot
    # closes the loop: the difference between both ends spread along the cycle
    m=b-a;u=np.arange(m+1)/m;P=P-(P[-1]-P[0])*(u-.5)[:,None,None]
    for j in range(R2.shape[1]): r=orth(R2[0,j]@R2[-1,j].T);w_=np.array([r[2,1]-r[1,2],r[0,2]-r[2,0],r[1,0]-r[0,1]])/2;an=np.arcsin(np.clip(np.linalg.norm(w_),0,1));ax=n1(w_) if an>1e-6 else np.array([0,1.,0]);R2[:,j]=np.stack([axe(ax,an*(k-.5))@R2[i,j] for i,k in enumerate(u)])
    print(f.split('/')[-1],'images',a,b,'note %.2f'%e,'vitesse',v.round(2),flush=True);return I,R2[:-1],P[:-1],O,v
SG=np.diag([-1.,1,-1])
def porte(nom,cl,src,sens,v0,ancien,cote=1,bas=0.):
    """one clip. ancien: the clip of the game whose hold of the weapon is kept"""
    I,R,P,O,v=src if isinstance(src,tuple) else cycle(src,sens,v0);le=np.linalg.norm(O[I['LeftKnee']])+np.linalg.norm(O[I['LeftAnkle']]);lh=np.linalg.norm(H[11]-H[10])+np.linalg.norm(H[12]-H[11]);k=lh/le;V=v*k;n0=len(P);nv=np.linalg.norm(V);pas_=min(1.34,(v0/nv)**.62) if v0 else 1.;N=max(8,int(round(n0*nv/v0*pas_))) if v0 else n0;u=np.arange(N)*n0/N;i0=np.floor(u).astype(int);q=(u-i0)[:,None];i1=(i0+1)%n0
    G=lambda j:orth(R[i0,I[j]]*(1-q[...,None])+R[i1,I[j]]*q[...,None]);X=lambda j:P[i0,I[j]]*(1-q)+P[i1,I[j]]*q
    RG=np.zeros((N,22,3,3));XG=np.zeros((N,22,3));rb=lambda M:SG@M@SG
    RG[:,0]=rb(G('Hips'));hx=X('Hips');sol=min(P[:,I['LeftToe'],1].min(),P[:,I['RightToe'],1].min());pel=(hx-[0,sol,0])*k;pel=pel@SG;pel[:,[0,2]]-=pel[:,[0,2]].mean(0)
    # the mean height of the hips gives the same bend of the knees as the actor
    hipb=(P[:,I['LeftHip'],1]+P[:,I['RightHip'],1]).mean()/2-(P[:,I['LeftAnkle'],1].min()+P[:,I['RightAnkle'],1].min())/2;XG[:,0]=pel;XG[:,0,1]+=(hipb*k+H[12][1])-pel[:,1].mean();XG[:,0,1]=np.minimum(XG[:,0,1],H[0][1]+.02)-bas
    def suit(c,p): XG[:,c]=XG[:,p]+np.einsum('nij,j->ni',RG[:,p],H[c]-H[p])
    for s,(t,c,f,o) in(('Left',(10,11,12,13)),('Right',(18,19,20,21))):
        suit(t,0)
        for b,j,nx in((t,s+'Hip',c),(c,s+'Knee',f)): off=SG@O[I[{'Hip':s+'Knee','Knee':s+'Ankle'}[j[len(s):]]]];A=vers(H[nx]-H[b],off);RG[:,b]=rb(G(j))@A
        suit(c,t);suit(f,c);dh=(H[o]-H[f])*[1,0,1];A=vers(dh,SG@np.array([0,0,1.])*[1,0,1]);A=axe([0,1,0],np.arctan2(np.cross(n1(dh),SG@np.array([0,0,1.]))[1],n1(dh)@(SG@np.array([0,0,1.])))*.55);RG[:,f]=rb(G(s+'Ankle'))@A;RG[:,o]=rb(G(s+'Toe'))@A;suit(o,f)
    # ---- the feet: on the ground while they carry, and there they go back at exactly the speed of the walk
    Vg=(SG@V)*(v0/nv if v0 else 1);st=Vg/30*0
    for t,c,f,o in((10,11,12,13),(18,19,20,21)):
        tip=np.minimum(XG[:,f,1]-H[f][1],XG[:,o,1]-H[o][1]);y=XG[:,f].copy();dv_=n1((SG@V)*[1,0,1]);ec=(y-y.mean(0))@dv_;y=y+np.outer(ec*(pas_-1),dv_);dy=np.minimum(XG[:,f,1]-H[f][1],XG[:,o,1]-H[o][1]);base=np.percentile(dy,8);y[:,1]-=base;dy=dy-base;vit=(np.roll(y,-1,0)-np.roll(y,1,0))/2*30;gl=np.linalg.norm((vit+Vg)[:,[0,2]],axis=1);seuil=.032 if v0<2 else .045;co=(dy<seuil)&(gl<max(.55,.42*v0));
        for _ in range(1): co=co|(np.roll(co,1)&np.roll(co,-1))
        if not v0: co[:]=True
        W=np.convolve(np.r_[co[-3:],co,co[:3]].astype(float),[.25,.5,.25],'same')[3:-3];cib=y.copy();vu=np.zeros(N,bool)
        for a in range(N):
            if co[a] and not co[a-1] or (co.all() and a==0):
                L=[a];
                while co[(L[-1]+1)%N] and len(L)<N: L.append((L[-1]+1)%N)
                j=np.arange(len(L));p=y[L]+Vg*(j/30)[:,None];m=p.mean(0);cib[L]=m-Vg*(j/30)[:,None];cib[L,1]=np.maximum(y[L,1],XG[L,f,1]*0+H[f][1]*.985)
        y=y*(1-W[:,None])+cib*W[:,None];l1,l2=np.linalg.norm(H[c]-H[t]),np.linalg.norm(H[f]-H[c])
        for i in range(N):
            h=XG[i,t];g=y[i]-h;L=np.clip(np.linalg.norm(g),.12,(l1+l2)*.9985);g=n1(g);pole=XG[i,c]-h;pole=n1(pole-g*(pole@g));a=(l1*l1-l2*l2+L*L)/(2*L);kn=h+g*a+pole*np.sqrt(max(0,l1*l1-a*a));an=h+g*L;RG[i,t]=vers(RG[i,t]@(H[c]-H[t]),kn-h)@RG[i,t];RG[i,c]=vers(RG[i,c]@(H[f]-H[c]),an-kn)@RG[i,c];XG[i,c]=kn;XG[i,f]=an;XG[i,o]=an+RG[i,f]@(H[o]-H[f])
            if XG[i,o,1]<H[o][1]*.3: dl=np.linalg.norm(H[o]-H[f]);RG[i,f]=vers(XG[i,o]-an,(XG[i,o]-an)*[1,0,1]+[0,H[o][1]*.6-an[1],0])@RG[i,f];XG[i,o]=an+RG[i,f]@(H[o]-H[f])
        ap=XG[:,f];g=np.linalg.norm(((np.roll(ap,-1,0)-ap)*30+Vg)[:,[0,2]],axis=1)[co&np.roll(co,-1)];GL.append((nom,round(float(g.mean()*100),1) if len(g) else None))
    # ---- the trunk: towards the chest of the clip of the game, with a third of the sway of the actor
    s0,cnt,_,lp=D['clips'][ancien];oldM=OLD[s0:s0+cnt];z=np.array([(m[12,:,:3]@H[12]+m[12,:,3])[2] for m in oldM]);k0=int(z.argmin()) if v0 else 0;ch=rb(G('Chest4'));mo=orth(ch.mean(0));M=np.zeros((N,23,3,4))
    for i in range(N):
        g=(k0+i*cnt/N)%cnt;a=int(g);b=(a+1)%cnt;m=oldM[a]*(1-(g-a))+oldM[b]*(g-a);m[:,:,:3]=orth(m[:,:,:3]);dv=orth(ch[i]@mo.T);w_=np.array([dv[2,1]-dv[1,2],dv[0,2]-dv[2,0],dv[1,0]-dv[0,1]])/2;an=np.linalg.norm(w_);sw=axe(w_,np.arcsin(min(1,an))*.35) if an>1e-6 else np.eye(3);cib=sw@m[3,:,:3];p=RG[i,0];d=orth(cib@p.T);w_=np.array([d[2,1]-d[1,2],d[0,2]-d[2,0],d[1,0]-d[0,1]])/2;an=np.arctan2(np.linalg.norm(w_),(np.trace(d)-1)/2);ax=n1(w_) if an>1e-6 else np.array([0,1.,0])
        for q_,b_ in((.33,1),(.68,2),(1.,3)): RG[i,b_]=axe(ax,an*q_)@p;XG[i,b_]=XG[i,b_-1]+RG[i,b_-1]@(H[b_]-H[b_-1])
        n_=np.zeros((23,3,4));A=np.zeros((3,4));A[:,:3]=RG[i,3];A[:,3]=XG[i,3]-RG[i,3]@H[3];Ro=m[3,:,:3];To=m[3,:,3]
        for b_ in(4,5,6,7,8,9,14,15,16,17,22): r=A[:,:3]@Ro.T@m[b_,:,:3];n_[b_,:,:3]=r;n_[b_,:,3]=A[:,:3]@Ro.T@(m[b_,:,3]-To)+A[:,3]
        for b_ in(0,1,2,3,10,11,12,13,18,19,20,21): n_[b_,:,:3]=RG[i,b_];n_[b_,:,3]=XG[i,b_]-RG[i,b_]@H[b_]
        M[i]=n_
    cl[nom]=(M,float(v0) if nom!='recule' and nom!='reculec' else -float(v0),1);print('   ',nom,N,'images, pas x%.2f, les pieds glissent de (cm/s)'%pas_,GL[-2:],'bassin %.2f'%XG[:,0,1].mean(),flush=True)
def campe(nom,cl,ancien,G_,D_,baisse,yaw=(0.,0.)):
    """a planted stance: the clip of the game keeps its trunk and its weapon, the feet go where G_ and D_ say (x to the right, z backwards), the hips come down, the knees follow"""
    s0,n,_,lp=D['clips'][ancien];M=OLD[s0:s0+n].copy();M[:,:,:,:3]=orth(M[:,:,:,:3]);pos=lambda m,b:m[b,:,:3]@H[b]+m[b,:,3]
    for i in range(n):
        m=M[i];d=np.array([0,-baisse-.004*np.sin(2*np.pi*i/n),0]);m[:,:,3]+=d
        for (t,c,f_,o),w,ya,sg in(((10,11,12,13),G_,yaw[0],-1),((18,19,20,21),D_,yaw[1],1)):
            h=pos(m,t);an=np.array([w[0],H[f_][1],w[1]]);l1,l2=np.linalg.norm(H[c]-H[t]),np.linalg.norm(H[f_]-H[c]);g=an-h;L=min(np.linalg.norm(g),(l1+l2)*.997);g=n1(g);av=axe([0,1,0],ya)@np.array([sg*.10,0,-1.]);pole=n1(av-g*(av@g));a=(l1*l1-l2*l2+L*L)/(2*L);kn=h+g*a+pole*np.sqrt(max(0,l1*l1-a*a));an=h+g*L
            Rt=m[t,:,:3];Rt=vers(Rt@(H[c]-H[t]),kn-h)@Rt
            # the knee cap looks where the foot points
            fr=Rt@np.array([0,0,-1.]);ax=n1(kn-h);u=n1(fr-ax*(fr@ax));v=n1(pole-ax*(pole@ax));tw=np.arctan2(np.cross(u,v)@ax,u@v);Rt=axe(ax,tw)@Rt;Rc=vers(Rt@(H[f_]-H[c]),an-kn)@Rt;d0=(H[o]-H[f_])*[1,0,1];Rf=axe([0,1,0],ya)@axe([0,1,0],np.arctan2(np.cross(n1(d0),[0,0,-1.])[1],n1(d0)@np.array([0,0,-1.]))*.6)
            for b_,R_,x in((t,Rt,h),(c,Rc,kn),(f_,Rf,an),(o,Rf,an+Rf@(H[o]-H[f_]))): m[b_,:,:3]=R_;m[b_,:,3]=x-R_@H[b_]
    cl[nom]=(M,0.,1);print('   ',nom,n,'images, ecart des pieds %.2f m'%np.hypot(G_[0]-D_[0],G_[1]-D_[1]),flush=True)
GL=[]
if __name__=='__main__':
    B=C+'mouv/100style/';pi=np.pi;cl={}
    porte('marche',cl,B+'Neutral_FW.bvh',0,1.4,'marche');porte('recule',cl,B+'Neutral_BW.bvh',pi,1.4,'recule');porte('gauche',cl,B+'Neutral_SW.bvh',pi/2,1.4,'gauche');porte('droite',cl,B+'Neutral_SW.bvh',-pi/2,1.4,'droite')
    porte('court',cl,B+'Neutral_FR.bvh',0,2.41,'court');porte('sprint',cl,B+'Rushed_FR.bvh',0,3.07,'sprint');porte('courtg',cl,B+'Neutral_SR.bvh',pi/2,2.41,'courtg');porte('courtd',cl,B+'Neutral_SR.bvh',-pi/2,2.41,'courtd');porte('reculec',cl,B+'Neutral_BR.bvh',pi,2.41,'recule')
    porte('accmarche',cl,B+'Crouched_FW.bvh',0,1.1,'accroupi',bas=.235);porte('accrecule',cl,B+'Crouched_BW.bvh',pi,1.1,'accroupi',bas=.235);porte('accgauche',cl,B+'Crouched_SW.bvh',pi/2,1.0,'accroupi',bas=.235);porte('accdroite',cl,B+'Crouched_SW.bvh',-pi/2,1.0,'accroupi',bas=.235)
    campe('vise',cl,'vise',(-.175,-.170),(.200,.165),.050,(.10,-.42));campe('repos',cl,'repos',(-.165,-.060),(.180,.070),.022,(.16,-.24))
    o=0;J={};L=[]
    for n,(M,v,l) in cl.items(): J[n]=[o,len(M),v,l];o+=len(M);L.append(M)
    A=np.concatenate(L).astype('<f2');open(C+'jeu/anim25.bin','wb').write(A.tobytes());json.dump(dict(images=o,clips=J),open(C+'jeu/anim25.json','w'),separators=(',',':'));print(J,A.nbytes/1e3,'ko')
