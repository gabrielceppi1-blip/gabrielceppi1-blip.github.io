"""efface_camions.py : enleve les vrais noms et logos des camions, bus et camionnettes, depuis ../avant_brun/ (les anciens) vers ../pret/.
MODELE : lettres en relief (MAN, UNIMOG, V8, plaque) : leurs triangles sont retires s'il y a une tole derriere, sinon repeints comme la tole. IMAGE : lettres peintes (bus, camionnette) : bouchees avec la couleur autour."""
import sys,os,shutil,numpy as np;from scipy import ndimage as nd;from PIL import Image
S='/tmp/claude-0/s/676820219990/scratchpad/equipes/';sys.path.insert(0,S+'transport/donnees');import ortho_tv as O
T,AV=O.T,S+'transport/avant_brun/';lum=lambda c:c@np.array([.3,.59,.11]);BL=lambda c:(c.min(2)>95)&(c.max(2)-c.min(2)<70);TOUT=lambda c:np.ones(c.shape[:2],bool)
SOMBRE=lambda c:lum(c)<.76*np.percentile(lum(c),75);ROUGE=lambda c:(c[...,0]>1.3*c[...,1])&(c[...,0]>50);VERT=lambda c:(c[...,1]>c[...,0]*1.02)&(lum(c)<175);CLAIR=lambda c:lum(c)>14
LET=[(t,*q) for t in('pr_tracteur','pr_tracteur2','cf_semi') for q in(('x+',(-.32,.38,1.53,1.80),BL,'MAN et lion'),('x+',(.735,1.08,2.09,2.30),TOUT,'V8'),('x+',(-.30,.34,.44,.59),BL,'plaque'),('x-',(.55,1.20,.60,.75),BL,'MAN bavette'))]
LET+=[(t,*q) for t in('br_camion','br_camion_b','ht_camion') for q in(('x+',(-1.09,-.60,1.708,1.80),None,'UNIMOG'),('x+',(-.17,.16,1.41,1.68),TOUT,'embleme'))]
PEI=[('vt_bus2','x+',(-.2,.2,1.55,1.75),ROUGE,5,'ecusson avant'),('vt_bus2','y-',(1.7,1.93,1.,1.42),VERT,4,'ecusson cote'),('vt_bus2','y+',(-2.,-1.8,.95,1.34),VERT,4,'ecusson cote'),('vt_camionnette2','y-',(-1.95,.40,1.56,2.25),CLAIR,3,'enseigne')]
def morceaux(n,l):
    for p in O.J['assets'][n]['parts'].get(l,[]):
        c=O.J['mats'].get(p['m'],{}).get('couleur')
        if c and ('tracteur' in c or 'camion' in c):
            P=np.frombuffer(bytes(B[p['p']:p['p']+p['n']*8]),'<u2').reshape(-1,4)[:,:3]/65535*np.array(p['sz'])+np.array(p['mn']);u=np.frombuffer(bytes(B[p['u']:p['u']+p['n']*8]),'<f4').reshape(-1,2).copy();dt='<u4' if p['w'] else '<u2';t=np.frombuffer(bytes(B[p['x']:p['x']+p['i']*np.dtype(dt).itemsize]),dt).reshape(-1,3).copy();yield p,P,u,t,dt,O.img(c)
def lettres():
    for n,vue,(a0,a1,z0,z1),cr,nom in LET:
        s=1 if vue[1]=='+' else -1;O.BI=bytes(B);C,D,M,U,V,F=O.ortho(n,vue,a0,a1,z0,z1,300);xm=max(P[:,0].max() for _,P,*_ in morceaux(n,'near'))
        g=(s*D);cc=C.astype(float)
        fond=np.median(cc[~cr(cc)],0) if cr is not None and cr is not TOUT else np.percentile(cc.reshape(-1,3),70 if cr is None else 50,axis=0)
        dd=abs(cc-fond).sum(2);dd[M<0]=1e9;i,j=np.unravel_index(np.argmin(dd),dd.shape);uf=np.array([U[i,j],V[i,j]])/np.array(O.img(F[M[i,j]]).shape[1::-1])
        def marque(l):
            for p,P,u,t,dt,im in morceaux(n,l):
                Q=P[t];y=Q[:,:,1]*(1 if s>0 else -1);e=.012;w=((y>a0-e)&(y<a1+e)&(Q[:,:,2]>z0-e)&(Q[:,:,2]<z1+e)).all(1)&((Q[:,:,0].min(1)>xm-.75) if s>0 else (Q[:,:,0].max(1)<xm-3.))
                c=u[t].mean(1)%1;col=im[(c[:,1]*im.shape[0]).astype(int).clip(0,im.shape[0]-1),(c[:,0]*im.shape[1]).astype(int).clip(0,im.shape[1]-1)].astype(float);w&=cr(col[None])[0] if cr is not None else lum(col)<.8*lum(fond)
                if nom=='V8': w|=((y>a0)&(y<a1)&(Q[:,:,2]>z0)&(Q[:,:,2]<z1)).any(1)&BL(col[None])[0]&(Q[:,:,0].min(1)>xm-.75)
                if w.any(): yield p,u,t,dt,w,np.stack([y,Q[:,:,2]],-1)
        ecrit=lambda p,t,dt:B.__setitem__(slice(p['x'],p['x']+t.size*np.dtype(dt).itemsize),t.astype(dt).tobytes())
        W={l:list(marque(l)) for l in('near','in','moyen','far')}
        for l in('near','in'):
            for p,u,t,dt,w,_ in W[l]: q=t.copy();q[w]=q[w][:,:1];ecrit(p,q,dt)
        O.BI=bytes(B);C2,D2,M2,*_=O.ortho(n,vue,a0,a1,z0,z1,300);ch=(D2!=D)|(M2!=M);mal=nd.binary_dilation(ch&((M2<0)|(D2<D-.09)|(abs(C2.astype(float)-fond).sum(2)>90)),iterations=1)
        ba=np.array([(i,j,6-i-j) for i in range(7) for j in range(7-i)])/6.
        for l in W:
            for p,u,t,dt,w,yz in W[l]:
                g=np.einsum('kv,tvc->tkc',ba,yz);i_=((z1-g[...,1])*300).astype(int).clip(0,mal.shape[0]-1);j_=((g[...,0]-a0)*300).astype(int).clip(0,mal.shape[1]-1);r=w.copy() if nom=='V8' else w&False if nom in('plaque','MAN bavette') else w&mal[i_,j_].any(1);q=t.copy();x=w&~r;q[x]=q[x][:,:1];ecrit(p,q,dt)
                if r.any():
                    v=np.unique(t[r]);v=v if nom=='V8' else v[~np.isin(v,np.unique(t[~w]))];u[v]=uf;B[p['u']:p['u']+p['n']*8]=u.astype('<f4').tobytes()
                l=='near' and print(n,nom,'retires',int(x.sum()),'repeints',int(r.sum()),'fond',np.asarray(fond).astype(int),flush=True)
def peintes():
    NV={'tv_vt_bus2_col.webp':O.img(S+'petits4/pret/pk_bus_col.webp').copy(),'tv_vt_camionnette2_col.webp':np.asarray(Image.open(AV+'tv_vt_camionnette2_col.webp').convert('RGB')).copy()};O._I.update(NV)
    for n,vue,(a0,a1,z0,z1),cr,dl,nom in PEI:
        b=.06;k=500;e=int(b*k);C,D,M,U,V,F=O.ortho(n,vue,a0-b,a1+b,z0-b,z1+b,k);C=C.astype(float);R=np.zeros(M.shape,bool);R[e:-e,e:-e]=True;w=np.zeros_like(R);w[e:-e,e:-e]=cr(C[e:-e,e:-e]);w&=M>=0;w=nd.binary_dilation(w,iterations=dl)&R&(M>=0)
        if not w.any(): print(n,nom,'RIEN');continue
        m=np.bincount(M[w]).argmax();w&=M==m;ok=(M==m)&~w&~cr(C)
        if ok.sum()<50: ok=(M==m)&~w
        i,j=nd.distance_transform_edt(~ok,return_distances=False,return_indices=True);X=C[i,j];X[~w]=np.where(ok[...,None],C,X)[~w];G=X.copy()
        for _ in range(60): Y=np.stack([nd.uniform_filter(G[...,q],7) for q in range(3)],-1);G[w]=Y[w]
        im=NV[F[m]];h,l=im.shape[:2];x=U[w].astype(int).clip(0,l-1);y=V[w].astype(int).clip(0,h-1);q=y*l+x;uq,inv=np.unique(q,return_inverse=True);S_=np.stack([np.bincount(inv,G[w][:,c]) for c in range(3)],1)/np.bincount(inv)[:,None];im.reshape(-1,3)[uq]=S_.clip(0,255).astype('u1');print(n,nom,'texels',len(uq),'couleur',S_.mean(0).astype(int),flush=True)
    # l'ecusson de l'arriere du bus : juste sous la bande creme, sans toucher aux points d'image qui servent ailleurs
    f='tv_vt_bus2_col.webp';im=NV[f];h,l=im.shape[:2];C,D,M,U,V,F=O.ortho('vt_bus2','x-',-.5,.5,1.2,2.2,300);L_=lum(C.astype(float));cote=np.median(np.c_[L_[:,15:50],L_[:,250:285]],1);haut=np.where(cote>110)[0];haut=haut[haut<240];bas=int(haut.max()) if len(haut) else 0
    w=np.zeros(M.shape,bool);w[bas+5:bas+110,60:240]=L_[bas+5:bas+110,60:240]>70;w=nd.binary_dilation(w,iterations=3);w[:bas+4]=False;w&=M==0;ail=[]
    for v,a,b in(('x+',-1.5,1.5),('y-',-4.8,4.8),('y+',-4.8,4.8)): _,_,m,u,q,_=O.ortho('vt_bus2',v,a,b,.3,3.1,200);z=m==0;(v=='x+') and z.__setitem__((slice(int((3.1-1.75)*200),int((3.1-1.55)*200)),slice(260,340)),False);ail.append(np.unique(q[z].astype(int).clip(0,h-1)*l+u[z].astype(int).clip(0,l-1)))
    q=np.unique(V[w].astype(int).clip(0,h-1)*l+U[w].astype(int).clip(0,l-1));n0=len(q);q=q[~np.isin(q,np.concatenate(ail))];g=np.median(C[bas+5:bas+110][L_[bas+5:bas+110]<70],0);print('ecusson arriere, bande creme a z %.2f'%(2.2-bas/300),'texels',len(q),'sur',n0,'fond',g,flush=True)
    if 0<len(q)<4000: im.reshape(-1,3)[q]=np.clip(g+np.random.default_rng(2).normal(0,1.5,(len(q),1)),0,255).astype('u1')
    [Image.fromarray(a).save(O.T+f,quality=93,method=5) for f,a in NV.items()]
if __name__=='__main__':
    B=bytearray(open(AV+'tv_kit.bin','rb').read());T0=len(B);lettres();assert len(B)==T0;open(O.T+'tv_kit.bin','wb').write(B);O.BI=bytes(B);peintes()
