"""sol_brun.py : la terre brune de petits3 et son bord effiloche. python3 sol_brun.py images ; bash py.sh sol_brun.py terrain (avec PT= ou PU= pour les petits lieux) -> essai/terr_*.npz, hauteur du terrain autour, lue par frange()"""
import os,sys,math,json,shutil,numpy as np
D=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))+'/';S=os.path.dirname(D[:-1])+'/';K,VQ=dict(scierie=('bd',''),ferme=('bo',''),petits1=('pt','PT'),petits2=('pu','PU'))[os.path.basename(D[:-1])]
npz=lambda qui='':D+'essai/terr_%s.npz'%(qui or K)
def images():
    from PIL import Image
    shutil.copyfile(S+'petits3/pret/pv_cour_col.webp',D+'pret/%s_cour_col.webp'%K);shutil.copyfile(S+'petits3/pret/pv_frange_col.webp',D+'pret/%s_frange_col.webp'%K)
    if os.path.exists(D+'pret/%s_trace_col.webp'%K): Image.fromarray((np.asarray(Image.open(S+'petits3/pret/pv_cour_col.webp').convert('RGB'),'f4')*.86).astype('u1')).save(D+'pret/%s_trace_col.webp'%K,quality=80,method=5)
def terrain():
    sys.path.insert(0,D+'donnees');import importlib;LB=importlib.import_module('lieu_'+K);from scipy.interpolate import RegularGridInterpolator as RG
    P=S+'final/avant_lieux/pret3/';C=json.load(open(P+'m2_carte.json'));G=json.load(open(P+'m2_jeu.json'));H,M=LB.lis_sol(P+'m2_sol.bin.gz',C);H=np.array(H,float);M=np.array(M);ZL=LB.refait(H,M,G);h=H[LB.I0:LB.I1,LB.J0:LB.J1]-ZL;x,y=LB._x,LB._y
    if abs(x[1,0]-x[0,0])<1e-6: x,y,h=x.T,y.T,h.T
    xs,ys=x[:,0],y[0]
    if xs[1]<xs[0]: xs,h=xs[::-1],h[::-1]
    if ys[1]<ys[0]: ys,h=ys[::-1],h[:,::-1]
    a,b,c,d=LB.PAV.bounds;u=np.arange(a-4,c+4,.25);v=np.arange(b-4,d+4,.25);U,V=np.meshgrid(u,v,indexing='ij');X,Y=LB.PB.W(U,V);Z=RG((xs,ys),h,bounds_error=False,fill_value=None)(np.stack([X,Y],-1));q=getattr(LB.PB,'QUI','') or '';np.savez_compressed(npz(q),u=u,v=v,z=Z.astype('f4'));print('terrain',q or K,Z.shape,'pas',round(float(xs[1]-xs[0]),2),'min %.2f max %.2f'%(Z.min(),Z.max()))
def frange(B,sh,G,zs,m,qui='',murs=None,autre=None,fin=None,LF=10.4,l=1.25):
    """the earth frays into the grass over 1.25 m ; it starts on the yard and follows the real ground outside"""
    if B.loin: return
    z_=np.load(npz(qui));u0,v0,T=z_['u'][0],z_['v'][0],z_['z']
    def zt(u,v): i,j=np.clip((u-u0)/.25,0,T.shape[0]-1.001),np.clip((v-v0)/.25,0,T.shape[1]-1.001);a,b=int(i),int(j);f,g=i-a,j-b;return float(T[a,b]*(1-f)*(1-g)+T[a+1,b]*f*(1-g)+T[a,b+1]*(1-f)*g+T[a+1,b+1]*f*g)
    Z3=np.array((0.,0.,1.));vide=sh.Polygon();autre=autre if autre is not None else vide;murs=murs if murs is not None else vide;n_=0
    for g in sh.get_parts(G):
        g=sh.geometry.polygon.orient(g.simplify(.03))
        for e in[g.exterior,*g.interiors]:
            if e.length<4: continue
            P=np.array(sh.LineString(e.coords).segmentize(1. if B.pres else 2.).coords)[:-1,:2];n=len(P);t=np.roll(P,-1,0)-P;L=np.linalg.norm(t,axis=1);t/=L[:,None]+1e-9;t=t+np.roll(t,1,0);t/=np.linalg.norm(t,axis=1)[:,None]+1e-9;N=np.stack([t[:,1],-t[:,0]],1);s=np.r_[0,np.cumsum(L)];s=s/s[-1]*max(1,round(s[-1]/LF));R=[P-N*.10,P+N*l*.5,P+N*l]
            za=[zs(*p)+.006 for p in P];zb=[zt(*p)+.03 for p in R[1]];zc=[zt(*p)+.03 for p in R[2]]
            for i in range(n):
                j=(i+1)%n;m0=sh.Point((P[i]+P[j])/2);m1=sh.Point((R[2][i]+R[2][j])/2)
                if murs.distance(m1)<.25 or autre.distance(m0)<.06 or autre.distance(m1)<.02 or G.buffer(-.02).distance(m1)<.02 or fin is not None and fin.distance(m0)<.1: continue
                for (A,z0,v_0),(C_,z1,v_1) in(((R[0],za,.004),(R[1],zb,.5)),((R[1],zb,.5),(R[2],zc,.99))):
                    B.tri(m,np.array([(*A[i],z0[i]),(*C_[i],z1[i]),(*C_[j],z1[j]),(*A[j],z0[j])]),Z3,np.array([(s[i],v_0),(s[i],v_1),(s[i+1],v_1),(s[i+1],v_0)]),0);n_+=1
    print('frange',n_,'morceaux',flush=True)
if __name__=='__main__': dict(images=images,terrain=terrain)[sys.argv[1]]()
