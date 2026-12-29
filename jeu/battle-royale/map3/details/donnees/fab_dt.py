"""fab_dt.py : murets (4 matieres), petits objets vrais, details de facade et de sol -> ../pret/dt_kit.json|bin. L'avant regarde -y, z=0 au sol. bash ../../rue29/donnees/py.sh fab_dt.py"""
import sys,os,json,math,numpy as np
Q='/tmp/claude-0/s/676820219990/scratchpad/equipes/';D=Q+'details/';sys.path[:0]=[D+'donnees',Q+'rue/donnees',Q+'rue/pylib'];ARG=sys.argv[1:];sys.argv=['x'];import batis_ru as BATIS
from lib_vt import SOL
from PIL import Image
from table_dt import M
JM=json.load(open(D+'essai/mats.json')) if os.path.exists(D+'essai/mats.json') else json.load(open(D+'donnees/mats.json'))
MATT={}
def deja(n): MATT[n]=JM[n][1];return n
def mat(n): k='ind_dt_'+n;MATT[k]=dict(couleur='dt_%s_col.webp'%n,rugosite=.7,metal=0.,verre=False,rugosite_metal='dt_%s_arm.webp'%n);return k
def uni(n,c,r=.5,m=0.):
    c=np.array(c,float);rg=np.random.default_rng(1);I=np.ones((64,64,3))*c*(1+rg.normal(0,.03,(64,64,1)));Image.fromarray(I.clip(0,255).astype('u1')).save(D+'pret/dt_u_%s.webp'%n,quality=88);MATT['ind_dt_u_'+n]=dict(couleur='dt_u_%s.webp'%n,rugosite=r,metal=m,verre=False);return 'ind_dt_u_'+n
FER=uni('fer',(38,40,42),.5,.4);ZINC=uni('zinc',(134,140,142),.45,.4);TERRE=uni('terre',(146,84,56),.85);MATT['ind_grille_dt']=dict(couleur='dt_trou_col.webp',rugosite=.85,metal=0.,verre=False);TROU='ind_grille_dt'
def met(B,A,k,dx=0,dy=0,dz=0,tour=0):
    A=A.copy()
    if tour: g=math.radians(tour);R=np.array([[math.cos(g),math.sin(g),0],[-math.sin(g),math.cos(g),0],[0,0,1]]);A[...,:3]=A[...,:3]@R;A[...,3:6]=A[...,3:6]@R
    A[...,:3]+=np.array([dx,dy,dz]);B.tri(k,A[...,:3].reshape(-1,3),A[...,3:6].reshape(-1,3),A[...,6:8].reshape(-1,2),0,np.arange(len(A)*3).reshape(-1,3));return A
Z={}
def mod(m,B):
    z=Z.setdefault(m,dict(np.load(D+'mod/%s.npz'%m)));A=z['n0' if B.pres else 'n1' if B.moyen else 'n2'].astype(float);lim=1500 if B.pres else 520 if B.moyen else 110
    if len(A)>lim: a=np.linalg.norm(np.cross(A[:,1,:3]-A[:,0,:3],A[:,2,:3]-A[:,0,:3]),axis=1);A=A[np.argsort(-a)[:lim]]
    return A.copy()
def bl(B,L):
    if B.pres: [B.bloc(SOL,*q) for q in L]
def quads(B,k,F):
    V=[]
    for p,n,u in F:
        p=np.array(p,float);n=np.array(n,float);u=np.array(u,float);n=n/(np.linalg.norm(n)+1e-9)
        for t in((0,1,2),(0,2,3)):
            t=list(t)
            if np.cross(p[t[1]]-p[t[0]],p[t[2]]-p[t[0]])@n<0: t=t[::-1]
            V.append(np.concatenate([p[t],np.tile(n,(3,1)),u[t]],1))
    if V: met(B,np.array(V),k)
def boite(B,k,x0,x1,y0,y1,z0,z1,e=1.,f='xXyYZ',u0=0.):
    """box with its own picture scale: e = metres per picture"""
    F=[];C=dict(y=([(x0,y0,z0),(x1,y0,z0),(x1,y0,z1),(x0,y0,z1)],(0,-1,0),0,2),Y=([(x1,y1,z0),(x0,y1,z0),(x0,y1,z1),(x1,y1,z1)],(0,1,0),0,2),x=([(x0,y1,z0),(x0,y0,z0),(x0,y0,z1),(x0,y1,z1)],(-1,0,0),1,2),X=([(x1,y0,z0),(x1,y1,z0),(x1,y1,z1),(x1,y0,z1)],(1,0,0),1,2),Z=([(x0,y0,z1),(x1,y0,z1),(x1,y1,z1),(x0,y1,z1)],(0,0,1),0,1),z=([(x0,y0,z0),(x1,y0,z0),(x1,y1,z0),(x0,y1,z0)],(0,0,-1),0,1))
    for q in f: p,n,a,b=C[q];F.append((p,n,[(c[a]/e+u0,-c[b]/e) for c in p]))
    quads(B,k,F)
F={};B0=-.38
# ---- murets : une seule famille, quatre matieres ; module de 2 m, epais de 34 cm, couronnement qui deborde
PI,BR,BE,BL,CO=[deja(n) for n in('ind_fs_pierre','ind_tf_brique','ind_tf_beton','ind_ht_crepi_blanc','ind_im_pierre')]
MU=dict(p=(PI,2.4,PI,1.6),b=(BR,2.6,CO,1.5),c=(BE,3.,BE,2.2),w=(BL,3.,CO,1.5));E=.17
def chapeau(B,k,e,z,E_,x0=-1.,x1=1.,h=.085,d=.045):
    """coping: overhangs, its top slopes a little to both sides"""
    y0,y1=-E_-d,E_+d
    if not B.pres: boite(B,k,x0,x1,y0,y1,z,z+h,e);return
    boite(B,k,x0,x1,y0,y1,z,z+h*.62,e,'xXyYz');m=z+h
    for s,ya in((-1,y0),(1,y1)): quads(B,k,[([(x0,ya,z+h*.62),(x1,ya,z+h*.62),(x1,0,m),(x0,0,m)],(0,s*.2,1),[(x0/e,ya/e),(x1/e,ya/e),(x1/e,0),(x0/e,0)])])
    quads(B,k,[([(x,y0,z+h*.62),(x,y1,z+h*.62),(x,0,m),(x,0,m)],(g,0,0),[(0,0),(.2,0),(.1,.05),(.1,.05)]) for x,g in((x0,-1),(x1,1))])
def pied(B,k,e,E_):
    if B.pres: boite(B,k,-1,1,-E_-.03,E_+.03,B0,.14,e,'xXyYZ')
def mur(m,h=.90):
    k,e,c,ce=MU[m]
    def f(B): boite(B,k,-1,1,-E,E,B0,h,e,'xXyY');pied(B,c if m in'bw' else k,e,E);chapeau(B,c,ce,h,E);bl(B,[(-1,1,-E-.03,E+.03,B0,h+.085)])
    return f
def murg(m,h=.50):
    """low wall and an iron railing: 1.10 m in all"""
    k,e,c,ce=MU[m]
    def f(B):
        boite(B,k,-1,1,-E,E,B0,h,e,'xXyY');pied(B,c if m in'bw' else k,e,E);chapeau(B,c,ce,h,E);z=h+.08
        [boite(B,FER,-1,1,-.018,.018,a,a+.03,.5,'yYZz') for a in(z+.05,z+.44)]
        if B.pres or B.moyen:
            n=15 if B.pres else 8
            for i in range(n): x=-1+2*(i+.5)/n;w=.011;boite(B,FER,x-w,x+w,-w,w,z-.01,z+.50,.5,'xXyYZ' if B.pres else 'yY')
        else: boite(B,FER,-1,1,-.004,.004,z+.2,z+.26,.5,'yY')
        bl(B,[(-1,1,-E-.03,E+.03,B0,1.08)])
    return f
HA=deja('ind_im_enduit_cl_haie')
def murh(m,h=.52):
    """low wall and a clipped hedge that grows behind its coping"""
    k,e,c,ce=MU[m];E_=.26
    def f(B):
        boite(B,k,-1,1,-E_,E_,B0,h,e,'xXyY');pied(B,c if m in'bw' else k,e,E_);chapeau(B,c,ce,h,E_,h=.07);nx,ny,nz=(10,3,3) if B.pres else (4,1,1) if B.moyen else (1,1,1);y0,y1,z0,z1=-.21,.21,h+.05,1.12;g=lambda a,b,c_:.022*math.sin(9.42*a+3.1*b+7*c_)+.016*math.sin(21.99*a+5*c_+1.7*b)
        V=[]
        def nappe(fn,na,nb,n):
            for i in range(na):
                for j in range(nb): P=[fn((i+a)/na,(j+b)/nb) for a,b in((0,0),(1,0),(1,1),(0,1))];V.append((P,n,[(p[0]/1.1+.13*p[1],(p[2]+p[1])/1.1) for p in P]))
        for s in(-1,1): nappe(lambda a,b:(-1+2*a,s*(.21+(g(a*2-1,s,b) if B.pres else 0)-.03*(b>.99)),z0+(z1-z0)*b),nx,nz,(0,s,.1))
        nappe(lambda a,b:(-1+2*a,-.18+.36*b,z1+(g(a*2-1,b,2)*.6 if B.pres else 0)),nx,1,(0,0,1));nappe(lambda a,b:(-1,-.2+.4*a,z0+(z1-z0)*b),1,1,(-1,0,0));nappe(lambda a,b:(1,-.2+.4*a,z0+(z1-z0)*b),1,1,(1,0,0));quads(B,HA,V);bl(B,[(-1,1,-E_-.03,E_+.03,B0,1.1)])
    return f
def pilier(m):
    k,e,c,ce=MU[m]
    def f(B):
        r=.25;boite(B,k,-r,r,-r,r,B0,1.08,e,'xXyY');boite(B,c if m in'bw' else k,-r-.035,r+.035,-r-.035,r+.035,B0,.18,ce,'xXyYZ');q=r+.06;boite(B,c,-q,q,-q,q,1.08,1.16,ce,'xXyYz');T=[(-q,-q,1.16),(q,-q,1.16),(q,q,1.16),(-q,q,1.16)]
        quads(B,c,[([T[i],T[(i+1)%4],(0,0,1.27),(0,0,1.27)],[(0,-1,2),(1,0,2),(0,1,2),(-1,0,2)][i],[(0,0),(.4,0),(.2,.2),(.2,.2)]) for i in range(4)]);bl(B,[(-r-.03,r+.03,-r-.03,r+.03,B0,1.2)])
    return f
for m in MU: F['dt_mur_'+m]=mur(m);F['dt_pil_'+m]=pilier(m)
for m in'pb': F['dt_mur_%s_g'%m]=murg(m)
for m in'wb': F['dt_mur_%s_h'%m]=murh(m)
# ---- vrais modeles
def bb(n): A=np.load(D+'mod/%s.npz'%n)['n0'][...,:3].reshape(-1,3);return A.min(0),A.max(0)
TOUR=json.load(open(D+'donnees/tours.json')) if os.path.exists(D+'donnees/tours.json') else {}
SANS=('sac_a','sac_b','outils','arrosoir','seau','tapis_a','tapis_b','vaisselle','cadre','plante','lampadaire','clim','valise')     # one walks over or past them
def simple(n,**q):
    k=mat(n);t=TOUR.get(n,0)
    def f(B):
        A=mod(n,B);B_=met(B,A,k,tour=t)
        if B.pres and n not in SANS: p=B_[...,:3].reshape(-1,3);a,b=p.min(0),p.max(0);s=.04;bl(B,[(a[0]+s,b[0]-s,a[1]+s,b[1]-s,0,b[2]*.95)])
    F['dt_'+n]=f
DEBOUT=('pelle','fourche');PAS=('pelle','fourche')
for n in M:
    if n not in PAS and os.path.exists(D+'mod/%s.npz'%n): simple(n)
# ---- facade : le mur est a y=0, l'objet depasse vers -y ; z=0 est le bas de l'objet
def ub(x0,x1,y0,y1): return lambda a,b:((x0+(x1-x0)*a)/1024,(y1+(y0-y1)*b)/1024)
def carte(B,x0,x1,z0,z1,y,uv,n=(0,-1,0)): quads(B,TROU,[([(x0,y,z0),(x1,y,z0),(x1,y,z1),(x0,y,z1)],n,[uv(0,0),uv(1,0),uv(1,1),uv(0,1)])])
def descente(B):
    n=8 if B.pres else 5 if B.moyen else 3;B.tube([(0,-.09,.10),(0,-.09,2.95)],.048,ZINC,n)
    if B.pres: B.tube([(0,-.09,.12),(0,-.24,.03)],.048,ZINC,n);[boite(B,FER,-.065,.065,-.15,0,z,z+.03,.5,'xXyZz') for z in(.5,1.7,2.7)]
    boite(B,ZINC,-.13,.13,-.22,0,2.93,3.14,.5,'xXyZz');boite(B,ZINC,-.16,.16,-.25,0,3.14,3.18,.5,'xXyZz')
def boitier(B):
    boite(B,ZINC,-.24,.24,-.17,0,.9,1.55,.6,'xXyZz')
    if B.pres: boite(B,FER,-.20,.20,-.178,-.17,.96,1.49,.5,'xXyZz');boite(B,ZINC,-.185,.185,-.182,-.178,.975,1.475,.5,'y');boite(B,FER,.13,.155,-.195,-.18,1.18,1.27,.5,'xXyZz');boite(B,ZINC,.34,.56,-.11,0,1.12,1.42,.5,'xXyZz');B.tube([(.24,-.05,1.28),(.34,-.05,1.28)],.018,ZINC,6)
    for x in(-.13,.0) if not B.pres else(-.13,0.,.13): B.tube([(x,-.05,1.55),(x,-.05,2.75-.25*(x>0.1))],.02,ZINC,6 if B.pres else 3)
def lierre(B): u=ub(6,506,6,634);carte(B,-1.15,1.15,-.12,2.75,-.03,u);(B.pres or B.moyen) and carte(B,-.8,.85,-.12,2.05,-.075,ub(500,12,40,634));B.pres and carte(B,-1.05,.3,-.12,1.35,-.11,ub(60,440,120,634))
def bac(B):
    boite(B,TERRE,-.48,.48,-.26,-.02,0,.19,.6,'xXyzZ')
    if B.pres: boite(B,TERRE,-.50,.50,-.28,-.0,.16,.20,.6,'xXyzZ');[boite(B,FER,x-.012,x+.012,-.24,0,-.05,0,.5,'xXyz') for x in(-.34,.34)]
    u=ub(8,504,820,1020);carte(B,-.52,.52,.13,.50,-.2,u);(B.pres or B.moyen) and carte(B,-.50,.50,.14,.54,-.09,ub(504,8,820,1020))
F['dt_descente']=descente;F['dt_boitier']=boitier;F['dt_lierre']=lierre;F['dt_bac']=bac
# ---- sol : tout est a plat ; l'herbe est une bande contre le pied d'un muret (face -y)
def plat(B,x,y,u): quads(B,TROU,[([(-x,-y,.014),(x,-y,.014),(x,y,.014),(-x,y,.014)],(0,0,1),[u(0,0),u(1,0),u(1,1),u(0,1)])])
F['dt_feuilles']=lambda B:plat(B,1.05,1.05,ub(514,1022,2,510))
F['dt_marelle']=lambda B:plat(B,2.05,.50,ub(514,1020,516,638))
def herbe(B): u=ub(6,1018,646,799);carte(B,-1,1,-.03,.26,-.215,u,(0,-1,.4));B.pres and carte(B,-1,1,-.03,.17,-.27,ub(1018,6,646,799),(0,-1,.4))
F['dt_herbe']=herbe
if __name__=='__main__':
    P=BATIS.Paquet();import kit31,batir as b,kit_bf
    for n,f in F.items(): BATIS.fab(P,n,f,10)
    [q.pop('vieux',None) for q in P.assets.values()];P.ecrit(D+'pret/dt_kit',{**b.MATS,**kit31.MATS31,**kit_bf.MATB,**MATT});j=json.load(open(D+'pret/dt_kit.json'));u={p['m'] for x in j['assets'].values() for L in x['parts'].values() for p in L};j['mats'].update({m:MATT[m] for m in u if m in MATT});j['mats']={m:v for m,v in j['mats'].items() if m in u};assert u<=set(j['mats']),u-set(j['mats']);json.dump(j,open(D+'pret/dt_kit.json','w'),ensure_ascii=False,separators=(',',':'))
    json.dump({k:JM[k] for k in MATT if k in JM},open(D+'donnees/mats.json','w'));print(len(j['assets']),'objets',len(j['mats']),'matieres',round(os.path.getsize(D+'pret/dt_kit.bin')/1e6,2),'Mo ; images',round(sum(os.path.getsize(D+'pret/'+f) for f in os.listdir(D+'pret') if f.endswith('.webp'))/1e6,2),'Mo')
    Pl=BATIS.Paquet()
    def sol(B): B.face(SOL,[(-14,-9,0),(14,-9,0),(14,9,0),(-14,9,0)],uni('solp',(150,146,138),.9),0)
    def perso(B):
        k=uni('perso',(190,90,70),.8)
        for x in(-.1,.1): B.tube([(x,0,0),(x,0,.85)],.075,k,8)
        B.tube([(0,0,.82),(0,0,1.45)],.17,k,10);B.tube([(0,0,1.5),(0,0,1.8)],.105,k,10);[B.tube([(x*.22,0,1.42),(x*.28,0,.8)],.05,k,6) for x in(-1,1)]
    def fond(B): boite(B,BR,-14,14,0,.3,0,3.6,2.6,'yZ')
    for n,f in(('dt_solp',sol),('dt_perso',perso),('dt_fond',fond)): BATIS.fab(Pl,n,f,4)
    Pl.ecrit(D+'essai/planche',{**b.MATS,**kit31.MATS31,**kit_bf.MATB,**MATT});[os.replace(D+'pret/dt_u_%s.webp'%n,D+'essai/dt_u_%s.webp'%n) for n in('solp','perso')]
