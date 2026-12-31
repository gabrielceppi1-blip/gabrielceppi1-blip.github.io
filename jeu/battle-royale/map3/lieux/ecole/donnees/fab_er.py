"""fab_er.py : les vrais modeles gratuits de l'ecole -> pret/er_kit.json|bin + pret/er_m_<n>_col|arm.webp. Avant vers +x, z = 0 au sol. bash py.sh fab_er.py"""
import sys,os,json;D='/tmp/claude-0/s/676820219990/scratchpad/equipes/ecole/';sys.path.insert(0,D+'donnees');import numpy as np
from PIL import Image
from bat_er import *
TV={};_cl=base.couleurs
def doux(B,*a):
    K,C=_cl(B,*a)
    for k,c in C.items():
        if k[1].startswith('ind_tv_'): A=c[0] if isinstance(c,(tuple,list)) else c;A[...,0]=0;A[...,1]=0;A[...,2]=np.minimum(A[...,2]*.7,.42)
    return K,C
base.couleurs=doux;FIL_='ind_grille_tf_wire';MATL[FIL_]=dict(couleur='tf_grille_col.webp',rugosite=.7,metal=0.,verre=False);COTE[FIL_]=1.;base.SANS=tuple(base.SANS)+(FIL_,)
class Mod:
    """a converted model at its true size: height (haut) or length along x (long); aligne: square to the axes; garde: keep triangles above z"""
    def __init__(s,src,haut=None,long=None,aligne=False,garde=None,teinte=None):
        z=np.load(D+'mod/%s.npz'%src);s.N=[z['n%d'%i].astype(float) for i in range(3)];P=s.N[0][...,:3].reshape(-1,3)
        if aligne:
            f=lambda g:np.ptp(P[:,0]*math.cos(g)-P[:,1]*math.sin(g))*np.ptp(P[:,0]*math.sin(g)+P[:,1]*math.cos(g));g=min(np.radians(np.arange(-12,12.1,.25)),key=f);c,q=math.cos(g),math.sin(g);print(src,'redresse de',round(math.degrees(g),2))
            for A in s.N:
                for i in(0,3): x,y=A[...,i].copy(),A[...,i+1].copy();A[...,i]=x*c-y*q;A[...,i+1]=x*q+y*c
        P=s.N[0][...,:3].reshape(-1,3);m,M=P.min(0),P.max(0);k=haut/(M[2]-m[2]) if haut else long/(M[0]-m[0]);o=np.array([(m[0]+M[0])/2,(m[1]+M[1])/2,m[2]])
        for A in s.N: A[...,:3]=(A[...,:3]-o)*k
        if garde: s.N=[A[A[...,2].min(1)>garde] for A in s.N]
        P=s.N[0][...,:3].reshape(-1,3);s.P=P;s.m,s.M=P.min(0),P.max(0);z=np.load(D+'mod/%s_img.npz'%src);C,A=z['co'].astype('f4')/255,z['ar'].astype('f4')/255
        if teinte: C=C*np.array(teinte)
        for X,e,q,k in((C,'col',86,1),(A,'arm',80,2)): Image.fromarray((np.clip(X,0,1)*255).astype('u1')).resize((X.shape[0]//k,)*2,Image.LANCZOS).save(D+'pret/er_m_%s_%s.webp'%(src,e),quality=q,method=5)
        s.mat='ind_tv_er_'+src;TV[s.mat]=dict(couleur='er_m_%s_col.webp'%src,rugosite_metal='er_m_%s_arm.webp'%src,rugosite=.5,metal=0.,verre=False);print(src,'taille',(s.M-s.m).round(2),[len(A) for A in s.N])
    def __call__(s,B,dx=0,dy=0,dz=0): A=s.N[0 if B.pres else 1 if B.moyen else 2].copy();A[...,:3]+=(dx,dy,dz);B.tri(s.mat,A[...,:3].reshape(-1,3),A[...,3:6].reshape(-1,3),A[...,6:8].reshape(-1,2),0,np.arange(len(A)*3).reshape(-1,3))
    def bte(s,w): P=s.P[w];return P.min(0),P.max(0)
def simple(m,h=None):
    def g(B): m(B);B.pres and B.bloc(SOL,m.m[0]+.02,m.M[0]-.02,m.m[1]+.02,m.M[1]-.02,0,h or m.M[2])
    return g
pu=Mod('pupitre',haut=.90,aligne=True);pa=Mod('panier',haut=4.0);pm=Mod('panier_mur',haut=4.0,garde=2.1);ta=Mod('tapis',long=2.0);br=Mod('barre',haut=1.05);bu=Mod('but',haut=2.05);rk=Mod('velos',long=2.6);ve=Mod('velo',long=1.75);fo=Mod('four',haut=1.2);tc=Mod('tablecantine',long=3.4);bn=Mod('banc',long=1.7)
def rangee(B):
    for y in(-1.9,0.,1.9):
        pu(B,0,y)
        if B.pres: B.bloc(SOL,.02,pu.M[0]-.02,y+pu.m[1]+.03,y+pu.M[1]-.03,0,.74);B.bloc(SOL,pu.m[0]+.04,-.05,y-.2,y+.2,0,.46)
def panier(B):
    pa(B)
    if B.pres: a,b_=pa.bte(pa.P[:,2]<1.6);B.bloc(SOL,a[0],b_[0],a[1],b_[1],0,3.6);a,b_=pa.bte(pa.P[:,2]>3.6);B.bloc(SOL,b_[0]-.14,b_[0],a[1],b_[1],2.95,b_[2])
def panier_mur(B):
    dx=.25-pm.m[0];pm(B,dx,0,.38);z=(pm.m[2]+pm.M[2])/2+.38
    [bx(B,SOL,0,.08,s_*1.55-.05,s_*1.55+.05,0,z+.36,PE,'XyYZ',ACI,B.pres) for s_ in(-1,1)]      # two steel posts against the wall, each side of the door
    if B.loin: return
    [bx(B,SOL,0,.07,-1.55,1.55,q-.05,q+.05,PE,'XzZ',ACI) for q in(z-.30,z+.30)];bx(B,SOL,0,.05,-.55,.55,z-.35,z+.35,PE,'xXyYzZ',ACI);a,b_=pm.bte(pm.P[:,2]>3.5);x1=max(.3,dx+b_[0]-.10)
    for s_ in(-1,1): [B.barre((.03,s_*.45,z+q),(x1,s_*.40,z+q*.7),Z3,.05,.05,PE,ACI,True) for q in(-.28,.28)]
    B.pres and B.bloc(SOL,x1-.05,x1+.1,a[1],b_[1],a[2]+.2,b_[2]+.38)
def but(B):
    bu(B);t=bu.P[bu.P[:,2]>1.9];xt=float(np.median(t[:,0]));x0,y0,y1,h=bu.m[0]+.04,bu.m[1]+.04,bu.M[1]-.04,1.98;w=y1-y0;l=math.hypot(xt-x0,h);uv=lambda *P:np.array(P,float)*1.4
    B.face(SOL,[(x0,y0,.03),(x0,y1,.03),(xt,y1,h),(xt,y0,h)],FIL_,0,uv=uv((0,l),(w,l),(w,0),(0,0)))
    if B.loin: return
    for y in(y0,y1): B.face(SOL,[(x0,y,.03),(bu.M[0]-.04,y,.03),(xt,y,h)],FIL_,0,uv=uv((0,h),(bu.M[0]-x0,h),(xt-x0,0)))
    if B.pres: [B.bloc(SOL,xt-.06,xt+.06,y-.06,y+.06,0,2.05) for y in(y0,y1)];B.bloc(SOL,xt-.06,xt+.06,y0,y1,1.95,2.05);B.bloc(SOL,x0-.03,x0+.05,y0,y1,0,.10)
def tablec(B):
    tc(B)
    if B.pres: B.bloc(SOL,tc.m[0],tc.M[0],-.36,.36,.55,tc.M[2]);[B.bloc(SOL,tc.m[0],tc.M[0],*sorted((s_*(tc.M[1]-.02),s_*(tc.M[1]-.27))),.30,.45) for s_ in(-1,1)]
F=dict(er_rangee=rangee,er_panier=panier,er_panier_mur=panier_mur,er_tapis=simple(ta),er_barre=simple(br),er_but=but,er_velos=simple(rk),er_velo=simple(ve,.95),er_four=simple(fo),er_tablecantine=tablec,er_banc=simple(bn))
if __name__=='__main__':
    import traceback;P_=Paquet()
    for n,f in F.items():
        try: fab(P_,n,f,8)
        except Exception: print('RATE',n,traceback.format_exc()[-600:])
    [q.pop('vieux',None) for q in P_.assets.values()];P_.ecrit(D+'pret/er_kit',{**b.MATS,**kit31.MATS31,**kit_bf.MATB,**MATV,**FA.MATN,**MATL,**TV});j=json.load(open(D+'pret/er_kit.json'));u={p['m'] for a in j['assets'].values() for L in a['parts'].values() for p in L};j['mats'].update({m:TV[m] for m in u if m in TV});json.dump(j,open(D+'pret/er_kit.json','w'),ensure_ascii=False,separators=(',',':'));print(len(j['assets']),'objets','manque',u-set(j['mats']),{n:[sum(p['i']//3 for p in a['parts'][l]) for l in('near',)]+[a['col']['n']] for n,a in j['assets'].items()},os.path.getsize(D+'pret/er_kit.bin')//1024,'Ko')
