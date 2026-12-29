"""fab_vd.py : avions, camions, cloture, portail et manche a air de VENT-DEBOUT -> pret/vd_kit.json|bin + pret/vd_<n>_col|arm.webp. Avant vers +x, z = 0 au sol. bash py.sh fab_vd.py"""
import sys,os,json,copy;D='/tmp/claude-0/s/676820219990/scratchpad/equipes/aerodrome/';sys.path.insert(0,D+'donnees');import numpy as np
from PIL import Image,ImageFilter
from bat29 import *
Q=D+'../';TV={}
_cl=base.couleurs
def doux(B,*a):
    K,C=_cl(B,*a)
    for k,c in C.items():
        if k[1].startswith('ind_tv_'): A=c[0] if isinstance(c,(tuple,list)) else c;A[...,0]=0;A[...,1]=0;A[...,2]=np.minimum(A[...,2]*.7,.42)
    return K,C
base.couleurs=doux
def image(n,src,dos,f=None,t=None):
    z=np.load(dos+'mod/%s_img.npz'%src);C,A=z['co'].astype('f4')/255,z['ar'].astype('f4')/255;p=json.load(open(dos+'mod/%s.pos.json'%src));f and f(C,A,p)
    for X,s,q,k in((C,'col',86,1),(A,'arm',80,2)): Image.fromarray((np.clip(X,0,1)*255).astype('u1')).resize(((t or X.shape[0])//k,)*2,Image.LANCZOS).save(D+'pret/vd_%s_%s.webp'%(n,s),quality=q,method=5)
    m='ind_tv_vd_'+n;TV[m]=dict(couleur='vd_%s_col.webp'%n,rugosite_metal='vd_%s_arm.webp'%n,rugosite=.45,metal=0.,verre=False);return m
_Z={}
def mod(src,dos,B): z=_Z.setdefault(src,dict(np.load(dos+'mod/%s.npz'%src)));return z['n0' if B.pres else 'n1' if B.moyen else 'n2'].astype(float).copy()
def met(B,A,m,dx=0,dy=0,dz=0): A=A.copy();A[...,:3]+=(dx,dy,dz);B.tri(m,A[...,:3].reshape(-1,3),A[...,3:6].reshape(-1,3),A[...,6:8].reshape(-1,2),0,np.arange(len(A)*3).reshape(-1,3));return A
def objet(n,src,boites=None,dos=D,f=None,col='n2'):
    m=image(n,src,dos,f)
    def g(B):
        met(B,mod(src,dos,B),m)
        if not B.pres: return
        if boites: [B.bloc(SOL,*q) for q in boites]
        else: B.col.extend(list(_Z[src][col].astype(float)[...,:3]))
    return g
def ligne():
    """the airliner one walks into: skin and cabin of the model, floor, walls and roof of the collisions follow the measured cabin"""
    m=image('ligne','n262',D,SUR.get('ligne'));J=json.load(open(D+'mod/n262_mes.json'));mn,mx=np.array(J['mn']),np.array(J['mx']);s=21.2/(mx[0]-mn[0]);X=lambda x:-(x-(mn[0]+mx[0])/2)*s;Y=lambda y:-(y-(mn[1]+mx[1])/2)*s;Z=lambda z:(z-mn[2])*s
    zf=Z(J['sol']);xa,xb=sorted((X(J['int'][0][0]),X(J['int'][1][0])));w=min(1.32,(J['int'][1][1]-J['int'][0][1])/2*s);h=Z(J['int'][1][2]);d0,d1=sorted((X(J['porte'][0]),X(J['porte'][1])));z1=Z(J['porte'][3]);sa,sb=sorted((X(J['sieges'][0][0]),X(J['sieges'][1][0])));print('ligne: sol %.2f plafond %.2f demi-largeur %.2f cabine %.2f..%.2f porte %.2f..%.2f'%(zf,h,w,xa,xb,d0,d1))
    ESC.update(x=(d0+d1)/2,z=zf,w=w)
    def g(B):
        met(B,mod('n262',D,B),m)
        if B.loin: return
        B.escalier((ESC['x'],w+2.35,0),(0,-1),2.05,zf,.95,BLA,JAUNE)
        bx(B,SOL,d0,d1,w-.35,w+.22,zf-.07,zf+.012,PE,'xXyYzZ',ACI)
        if not B.pres: return
        xc=xb-2.3;bl=lambda *q:B.bloc(SOL,*q);bl(xa,xb,-w,w+.12,zf-.35,zf);bl(xa,d0,w-.04,w+.12,zf,h);bl(d1,xb,w-.04,w+.12,zf,h);bl(d0,d1,w-.04,w+.12,z1,h);bl(xa,xb,-w-.12,-w+.04,zf,h);bl(xa,xb,-w,w,h,h+.12);bl(xa-.1,xa,-w,w,zf,h);bl(xc,xb,-w,w,zf,h);bl(sa,min(sb,xc),-w,-.18,zf,zf+.95)
        A=_Z['n262']['n2'].astype(float)[...,:3];a,b_=A.min(1),A.max(1);c=A.mean(1);g_=(b_[:,0]>xa-.1)&(a[:,0]<xb+.1)&(a[:,1]<w+.25)&(b_[:,1]>-w-.25)&(b_[:,2]>zf-.4)&(a[:,2]<h+.05)&(abs(c[:,1])<w+.6);B.col.extend(list(A[~g_]))
        [B.lampes.append((x,0,h-.25,(1.3,1.2,1.),4.5,False)) for x in(xa+1.5,(xa+xb)/2)]
    return g
def citerne(B): pass
ESC={}
def manche(B):
    B.tour((0,0,-.3),[(.09,0),(.07,3.),(.05,6.6)],PE,8,BLA);n=3 if B.loin else 10
    c=[(np.array([.05+k*.62,0,6.35-.028*k*k-.05*k]),.36-.034*k) for k in range(6)]
    for k,((p,r0),(q_,r1)) in enumerate(zip(c,c[1:])):
        e=(q_-p)/np.linalg.norm(q_-p);u=np.array([0,1.,0]);v_=np.cross(e,u);t=np.linspace(0,2*math.pi,n+1)
        for a,b_ in zip(t,t[1:]):
            f=lambda o,r,g_:tuple(o+r*(math.cos(g_)*u+math.sin(g_)*v_));m=(a+b_)/2;N=tuple(math.cos(m)*u+math.sin(m)*v_);P=[f(p,r0,a),f(q_,r1,a),f(q_,r1,b_),f(p,r0,b_)];nn=np.cross(np.subtract(P[1],P[0]),np.subtract(P[2],P[0]));P=P if nn@np.array(N)>0 else P[::-1];quad(B,P,N,PE,ROU if k%2==0 else BLA);k<5 and quad(B,P[::-1],tuple(-np.array(N)),PE,ROU if k%2==0 else BLA)
    B.pres and B.bloc(SOL,-.1,.1,-.1,.1,-.3,6.5);bx(B,SOL,-.32,.32,-.32,.32,-.4,.14,BET,'xXyYZ',0,B.pres)
FIL_='ind_grille_tf_wire';MATL[FIL_]=dict(couleur='tf_grille_col.webp',rugosite=.7,metal=0.,verre=False);COTE[FIL_]=1.;base.SANS=tuple(base.SANS)+(FIL_,)
def poteau(B,x,h=2.45): B.loin or (bx(B,SOL,x-.035,x+.035,-.035,.035,0,h,PE,'xXyYZ',VE_),B.barre((x,0,h),(x,.28,h+.30),(0,-.7,.7),.05,.05,PE,VE_,False))
def maille(B,x0,x1,z0,z1):
    e=(x1-x0)/1.;f=(z1-z0)/1.;UV=np.array([(0,f),(e,f),(e,0),(0,0)]);B.face(SOL,[(x0,0,z0),(x1,0,z0),(x1,0,z1),(x0,0,z1)],FIL_,0,uv=UV)
def grille(B):
    """4 m of mesh fence on a low concrete kerb, two barbed strands leaning out"""
    bx(B,SOL,-2,2,-.10,.10,-.28,.16,BET,'xXyYZ');maille(B,-2,2,.16,2.4)
    if B.loin: return
    for x in(-2.,0.): poteau(B,x)
    for z in(.24,1.3,2.4): B.barre((-2,0,z),(2,0,z),Z3,.035,.035,PE,VE_,False)
    for k in(.5,1.): B.barre((-2,.28*k,2.45+.30*k),(2,.28*k,2.45+.30*k),Z3,.012,.012,PE,ACI,False)
    B.pres and B.bloc(SOL,-2,2,-.10,.10,-.28,2.45)
def portail(B):
    """12 m: two brick pillars with their lantern, two leaves standing open, a red and white boom raised"""
    for s in(-1,1):
        x=s*4.6;bx(B,SOL,x-.42,x+.42,-.42,.42,-.40,.5,BET,'xXyYZ');bx(B,SOL,x-.36,x+.36,-.36,.36,.5,2.9,BRI,'xXyY');bx(B,SOL,x-.46,x+.46,-.46,.46,2.9,3.08,PIE,'xXyYzZ');B.pres and B.bloc(SOL,x-.42,x+.42,-.42,.42,-.4,3.1)
        a,b_=sorted((s*5.02,s*6.));bx(B,SOL,a,b_,-.10,.10,-.28,.16,BET,'xXyYZ');maille(B,a,b_,.16,2.4);B.pres and B.bloc(SOL,a,b_,-.1,.1,-.4,2.4)
        if B.loin: continue
        B.tour((x,0,3.08),[(.13,0),(.17,.06),(.17,.34),(.05,.46)],PE,8,VE_);bx(B,SOL,x-.11,x+.11,-.185,.185,3.18,3.38,PE,'yY',BLA)
        for z in(.06,1.2,2.3): B.barre((s*5.1,.30,z),(s*9.2,.30,z),Z3,.06,.05,PE,VE_,True)          # the sliding leaf, drawn back along the fence
        for y in np.linspace(5.12,9.18,21 if B.pres else 9): B.barre((s*y,.30,.06),(s*y,.30,2.3),(0,1,0),.028,.028,PE,VE_,False)
        B.pres and B.bloc(SOL,*sorted((s*5.1,s*9.2)),.25,.35,.03,2.3)
    if B.loin: return
    bx(B,SOL,-4.02,-3.72,-1.5,-1.2,-.4,1.05,PE,'xXyYZ',ROU,B.pres)
    for k in range(6): p,q_=[(-3.87+.42*.62*t,-1.35,1.+.62*t*1.35) for t in(k,k+1)];B.barre(p,q_,(0,1,0),.10,.07,PE,ROU if k%2 else BLA,True)
def efface(L,flou=0):
    """registration letters and roundels painted over with the colour just around: L = list of (x0,x1,y0,y1) in 0..1 of the picture"""
    def f(C,A,p):
        s=C.shape[0]
        for x0,x1,y0,y1 in L:
            a,b_,c,d=int(x0*s),int(x1*s),int(y0*s),int(y1*s);e=max(3,s//200);T=np.concatenate([C[max(0,c-e):c,a:b_].reshape(-1,3),C[d:d+e,a:b_].reshape(-1,3)]);C[c:d,a:b_]=np.median(T,0)*(1+.02*np.random.default_rng(1).standard_normal((d-c,b_-a,1)))
    return f
SUR={};T_=D+'../transport/'
exec(open(D+'donnees/marques_vd.py').read()) if os.path.exists(D+'donnees/marques_vd.py') else None

F=dict(vd_ligne=ligne(),vd_biplan=objet('biplan','stampe',f=SUR.get('biplan')),vd_ancien=objet('ancien','rapide',f=SUR.get('ancien')),vd_avion1=objet('avion1','pa28',f=SUR.get('avion1')),vd_avion2=objet('avion2','pa18',f=SUR.get('avion2')),vd_helico=objet('helico','alouette',f=SUR.get('helico')),
 vd_pompier=objet('pompier','pompier',f=SUR.get('pompier')),vd_bagages=objet('bagages','bagages',f=SUR.get('bagages')),vd_tracteur=objet('tracteur','ferme',f=SUR.get('tracteur')),vd_citerne=objet('citerne','citerne',dos=T_,f=SUR.get('citerne')),vd_manche=manche,vd_grille=grille,vd_portail=portail)
if __name__=='__main__':
    import traceback;P_=Paquet()
    for n,f in F.items():
        try: fab(P_,n,f,8)
        except Exception: print('RATE',n,traceback.format_exc()[-600:])
    P_.ecrit(D+'pret/vd_kit',{**b.MATS,**kit31.MATS31,**kit_bf.MATB,**MATV,**FA.MATN,**MATL,**TV});j=json.load(open(D+'pret/vd_kit.json'));u={p['m'] for a in j['assets'].values() for L in a['parts'].values() for p in L};j['mats'].update({m:TV[m] for m in u if m in TV});json.dump(j,open(D+'pret/vd_kit.json','w'),ensure_ascii=False,separators=(',',':'));print(len(j['assets']),'objets','manque',u-set(j['mats']),{n:sum(p['i']//3 for p in a['parts']['near']) for n,a in j['assets'].items()},ESC)
