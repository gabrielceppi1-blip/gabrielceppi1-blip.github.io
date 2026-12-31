"""fab_mo.py : le mobilier de rue -> ../pret/mo_kit.json|bin (couches near, moyen, far). L'avant de chaque objet regarde -y, z=0 au sol. Se lance par : bash ../../rue29/donnees/py.sh fab_mo.py"""
import sys,os,json,math,numpy as np
Q='/tmp/claude-0/s/676820219990/scratchpad/equipes/';D=Q+'mobilier/';sys.path[:0]=[D+'donnees',Q+'rue/donnees',Q+'rue/pylib'];ARG=sys.argv[1:];sys.argv=['x'];import batis_ru as BATIS
from lib_vt import SOL
from PIL import Image
import textes_mo as T;from table_mo import M
MATT={}
def mat(n):
    k='ind_mo_'+n;MATT[k]=dict(couleur='mo_%s_col.webp'%n,rugosite=.6,metal=0.,verre=False)
    for a,b in(('rugosite_metal','arm'),('relief','nor')):
        if os.path.exists(D+'pret/mo_%s_%s.webp'%(n,b)): MATT[k][a]='mo_%s_%s.webp'%(n,b)
    return k
def uni(n,c,r=.5,m=0.,v=False):
    """a plain colour is a tiny picture: the game and the viewer both read it; the glasses of the lights glow in the middle"""
    s=48;c=np.array(c);c=np.where(c<=.0031308,c*12.92,1.055*np.maximum(c,1e-6)**(1/2.4)-.055);y,x=np.mgrid[0:s,0:s];h=np.hypot(x-s/2+.5,y-s/2+.5)/(s/2);I=np.ones((s,s,3))*c
    if 'feu' in n: k=np.clip(1-h,0,1)[...,None];I=I*(.62+.38*k)+(1-I)*.55*k**2
    Image.fromarray((np.clip(I,0,1)*255).astype('u1')).save(D+'pret/mo_u_%s.webp'%n,quality=90);MATT['ind_'+n]=dict(couleur='mo_u_%s.webp'%n,rugosite=r,metal=m,verre=v);return 'ind_'+n
FEU=(uni('feu_rouge',[1.,.035,.02],.35),uni('feu_orange',[1.,.36,.02],.35),uni('feu_vert',[.03,.85,.32],.35));GRIS=uni('mo_galva',[.36,.37,.37],.45,.5);NOIR=uni('mo_noir',[.03,.032,.035],.5,.3);VERT=uni('mo_vert',[.035,.10,.065],.5,.2);VITRE=uni('mo_vitre',[.55,.66,.70],.08,0.,True)
Z={}
def mod(m,B):
    z=Z.setdefault(m,dict(np.load(D+'mod/%s.npz'%m)));A=z['n0' if B.pres else 'n1' if B.moyen else 'n2'].astype(float);lim=(9999 if B.pres else 950 if B.moyen else 200)
    if m in('terrasse','velo') and len(A)>lim: a=np.linalg.norm(np.cross(A[:,1,:3]-A[:,0,:3],A[:,2,:3]-A[:,0,:3]),axis=1);A=A[np.argsort(-a)[:lim]]
    return A.copy()
def met(B,A,k,dx=0,dy=0,dz=0,tour=0,cz=None):
    A=A.copy()
    if cz: w=A[...,2]>cz[0];A[...,2]-=np.where(w,cz[1],0)
    if tour: g=math.radians(tour);R=np.array([[math.cos(g),math.sin(g),0],[-math.sin(g),math.cos(g),0],[0,0,1]]);A[...,:3]=A[...,:3]@R;A[...,3:6]=A[...,3:6]@R
    A[...,:3]+=np.array([dx,dy,dz]);B.tri(k,A[...,:3].reshape(-1,3),A[...,3:6].reshape(-1,3),A[...,6:8].reshape(-1,2),0,np.arange(len(A)*3).reshape(-1,3));return A
def bl(B,L):
    if B.pres: [B.bloc(SOL,*q) for q in L]
pot=lambda B,h,r=.1,x=0.,y=0.:bl(B,[(x-r,x+r,y-r,y+r,0,h)])
def faces(B,k,F):
    """F: [(points, normal, uvs)] fans"""
    V=[]
    for p,n,u in F:
        p=np.array(p,float);n=np.array(n,float);u=np.array(u,float)
        for i in range(1,len(p)-1):
            t=[0,i,i+1]
            if np.cross(p[i]-p[0],p[i+1]-p[0])@n<0: t=[0,i+1,i]
            V.append(np.concatenate([p[t],np.tile(n,(3,1)),u[t]],1))
    met(B,np.array(V),k)
FO=dict(rond=[(math.cos(a),math.sin(a)) for a in np.linspace(0,2*math.pi,21)[:-1]],carre=[(-1,-1),(1,-1),(1,1),(-1,1)],los=[(0,-1),(1,0),(0,1),(-1,0)],tri=[(-1,-.92),(1,-.92),(0,.98)],flg=[(-1,-1),(.90,-1),(1.06,0),(.90,1),(-1,1)],flg_=[(-.90,-1),(1,-1),(1,1),(-.90,1),(-1.06,0)])
def plaque(B,k,forme,w,h,x,y,z,r,rot=0.,dos=None,ep=.02,r2=None,nu=False):
    """a flat plate seen from -y (rot: degrees about the pole), its own back; r: place in the sheet, r2: another text on the back"""
    P=FO[forme];d=dos or T.uv('dos');c,s=math.cos(math.radians(rot)),math.sin(math.radians(rot));tr=lambda px,py,pz:(px*c-py*s,px*s+py*c,pz);f=lambda q,v:x+q*w/2;U=lambda a,b,R:(R[0]+(R[1]-R[0])*min(1,max(0,(a+1)/2)),R[2]+(R[3]-R[2])*(1-(b+1)/2))
    A=[(tr(x+a*w/2,y,z+b*h/2),(a,b)) for a,b in P];K=[(tr(x+a*w/2,y+ep,z+b*h/2),(a,b)) for a,b in P];n=tr(0,-1,0);m=tr(0,1,0);E=[([p for p,_ in A],n,[U(a,b,r) for _,(a,b) in A]),([p for p,_ in K],m,[U(-a if r2 else a,b,r2 or d) for _,(a,b) in K])]
    if nu: E.pop()
    if B.pres:
        for i in range(len(P)): j=(i+1)%len(P);q=[A[i][0],A[j][0],K[j][0],K[i][0]];v=np.cross(np.array(q[1])-q[0],np.array(q[3])-q[0]);e=np.array(tr(x+(P[i][0]+P[j][0])*w/4,y+ep/2,z+(P[i][1]+P[j][1])*h/4))-np.array(tr(x,y+ep/2,z));v=v if v@e>0 else -v;E.append((q,v/(np.linalg.norm(v)+1e-9),[U(-.8,-.8,d),U(.8,-.8,d),U(.8,.8,d),U(-.8,.8,d)]))
    faces(B,k,E)
def tube(B,a,b,r=.032,k=None,n=None): B.tube([a,b],r,k or GRIS,n or (10 if B.pres else 6 if B.moyen else 3))
SG=lambda:mat('signes')
def lampes(m):
    """where the three glasses of a traffic light are: painted red, amber, green in the picture of the model"""
    A=np.load(D+'mod/%s.npz'%m)['n0'].astype(float);I=np.asarray(Image.fromarray(np.load(D+'mod/%s_img.npz'%m)['co']),float)/255;s=I.shape[0];n=np.cross(A[:,1,:3]-A[:,0,:3],A[:,2,:3]-A[:,0,:3]);a=np.linalg.norm(n,axis=1);n/=a[:,None]+1e-12;u=A[...,6:8].mean(1);c=I[(u[:,1]*s).astype(int).clip(0,s-1),(u[:,0]*s).astype(int).clip(0,s-1)];p=A[...,:3].mean(1);H=p[:,2]>A[...,2].max()*.6
    r=H&(c[:,0]>.45)&(c[:,1]<.32)&(c[:,2]<.35);v=H&(c[:,1]>.3)&(c[:,0]<.32)&(c[:,2]<.35);O=[]
    for w in(r,v):
        G=[]
        for i in np.where(w)[0]:
            g=next((g for g in G if np.linalg.norm(np.mean([p[j] for j in g],0)-p[i])<.2),None);(g.append(i) if g else G.append([i]))
        O.append([(np.average(p[g],axis=0,weights=a[g]+1e-9),(lambda q:q/np.linalg.norm(q))((n[g]*a[g][:,None]).sum(0)),np.ptp(A[g][...,:3].reshape(-1,3),0).max()/2) for g in G if a[g].sum()/2>.004])
    return O
LP={m:lampes(m) for m in('feu','potence')}
for m,(r,v) in LP.items(): print('lampes',m,'rouge',[(q.round(2).tolist(),n.round(1).tolist(),round(e,2)) for q,n,e in r],'vert',[(q.round(2).tolist(),n.round(1).tolist(),round(e,2)) for q,n,e in v])
def verres(B,m):
    R,V=LP[m]
    for q,n,e in R:
        o=min(V,key=lambda t:np.hypot(*(t[0]-q)[:2])+9*(t[1]@n<.5));rr=.095
        nn=np.array([n[0],n[1],0]);nn/=np.linalg.norm(nn);tx=np.array([-nn[1],nn[0],0])
        for k,c in zip(FEU,(q,(q+o[0])/2,o[0])): c=c+nn*.03;N=14 if B.pres else 8 if B.moyen else 5;faces(B,k,[([c+tx*rr*math.cos(t)+np.array([0,0,rr*math.sin(t)]) for t in np.linspace(0,2*math.pi,N+1)[:-1]],nn,[(.5+.5*math.cos(t),.5+.5*math.sin(t)) for t in np.linspace(0,2*math.pi,N+1)[:-1]])])
F={}
def pied(B):
    """a footing under the ground: beside a kerb the bare ground (what flotte.py reads) is lower than the pavement one sees"""
    if B.pres or B.moyen: B.boite(SOL,-.05,.05,-.05,.05,-.32,-.001,NOIR,'xXyY')
def simple(n,col,m=None,extra=None):
    m=m or n;k=mat(M[m].get('tex',m))
    def f(B): met(B,mod(m,B),k);extra and extra(B);n in('velos','benne','cone') or pied(B);bl(B,col)
    F['mo_'+n]=f
P2=lambda h,r=.1:[(-r,r,-r,r,0,h)]
simple('feu',P2(3.3),extra=lambda B:verres(B,'feu'));simple('potence',P2(5.6),extra=lambda B:verres(B,'potence'));simple('lampe',P2(4.8));simple('globes',P2(4.4));simple('reverbere',[(-.2,.2,-.2,.2,0,.5),(-.1,.1,-.1,.1,.5,4.4)]);simple('horloge',[(-.2,.2,-.2,.2,0,.8),(-.1,.1,-.1,.1,.8,4.8)]);simple('poteau',P2(6.5,.12))
F['mo_stop']=lambda B:(met(B,mod('stop',B),mat('stop1'),cz=(1.3,.75)),pied(B),pot(B,2.75))
def trou(n,w,d,h): simple(n,[(-w/2,w/2,-d/2,d/2,0,h)])
trou('corbeille',.5,.5,.9);trou('poubelle',.52,.52,.85);trou('benne',1.95,.9,1.25);trou('borne',.32,.32,.8);trou('borne_j',.32,.32,.8);trou('bois',.62,.58,1.05);trou('lettres',.55,.55,1.22);trou('journaux',.48,.48,1.1);trou('bloc',1.95,.48,.36);trou('jardiniere',.42,.42,.62);simple('cone',[]);simple('parcmetre',P2(1.4,.09))
def velos(B):
    met(B,mod('velos',B),mat('velos'));k=mat('velo');[met(B,mod('velo',B),k,dx=x,dy=y,tour=t) for x,y,t in((-.72,.10,3.),(.40,-.05,178.))];bl(B,[(-1.1,1.1,-.2,.2,0,.5),(-.85,-.6,-.75,.85,0,.95),(.28,.52,-.85,.75,0,.95)])
F['mo_velos']=velos
def cabine(B):
    met(B,mod('cabine',B),mat('cabine'));A=np.load(D+'mod/cabine_v.npz')['n0'].astype(float);bl(B,[(-.5,.5,-.52,.52,0,2.3)])
    if len(A): met(B,A,VITRE)
F['mo_cabine']=cabine
def terrasse(B): met(B,mod('terrasse',B),mat('terrasse'));bl(B,[(-.42,.42,-.42,.42,0,.75)])
F['mo_terrasse']=terrasse
# ---- panneaux : poteau galvanise et plaque
def pann(L,h=None,forme='carre'):
    """L: [(kind, number, shape, width, height, z of the middle)]"""
    top=max(z+hh/2 for *_,hh,z in L)
    def f(B):
        pied(B);tube(B,(0,0,0),(0,0,top+.04));[plaque(B,SG(),fo,w,hh,0,-.062,z,T.uv(k,i)) for k,i,fo,w,hh,z in L];pot(B,2.2,.08)
        if B.pres: [B.boite(SOL,-.09,.09,-.045,.03,z-.02,z+.02,GRIS,'xXyYZ') for *_,z in L]
    return f
sig=T.SIG.index
for n,L in dict(p=[('sig',sig('parking'),'carre',.60,.60,2.25)],passage=[('sig',sig('passage'),'carre',.60,.60,2.3)],interdit=[('sig',sig('interdit'),'rond',.62,.62,2.3)],enfants=[('sig',sig('enfants'),'tri',.72,.66,2.3)],priorite=[('sig',sig('priorite'),'los',.80,.80,2.3)],rondpoint=[('sig',sig('rondpoint'),'rond',.62,.62,2.3)],bus=[('sig',sig('bus'),'carre',.44,.60,2.3)],stat=[('sig',sig('statinterdit'),'rond',.60,.60,2.25)],vitesse=[('sig',sig('vitesse'),'rond',.62,.62,2.3)],
 danger=[('sig',sig('danger'),'tri',.76,.70,2.25)],hopital=[('sig',sig('hopital'),'carre',.64,.64,2.75),('hop',0,'carre',1.20,.30,2.20)],hopital_g=[('sig',sig('hopital'),'carre',.64,.64,2.75),('hop',1,'carre',1.20,.30,2.20)],urgences=[('sig',sig('croix'),'carre',.64,.64,2.75),('hop',2,'carre',1.20,.30,2.20)],urgences_g=[('sig',sig('croix'),'carre',.64,.64,2.75),('hop',3,'carre',1.20,.30,2.20)]).items(): F['mo_s_'+n]=pann(L)
# nom de rue : le vrai poteau du lot, une plaque emaillee qui depasse d'un cote ; deux poteaux confondus = un coin de rue
def rue(i):
    def f(B):
        pied(B);A=mod('rue',B);A=A[np.abs(A[...,:2]).max((1,2))<.14];met(B,A,mat('stop1'),cz=(1.3,.85)) if len(A)>8 else tube(B,(0,0,0),(0,0,2.7),.04,NOIR);plaque(B,SG(),'carre',1.02,.225,.56,-.012,2.42,T.uv('rue',i),r2=T.uv('rue',i),ep=.024);pot(B,2.6,.08)
    return f
for i in range(len(T.RUES)): F['mo_rue_%02d'%i]=rue(i)
# poteaux de direction de la campagne : calcules par poteaux.py (donnees/poteaux.json)
def direction(L):
    def f(B):
        n=len(L);h=2.05+.27*n;tube(B,(0,0,0),(0,0,h),.065,'ind_tf_bois',8 if B.pres else 5);pot(B,h,.1)
        for j,(i,dist,rot) in enumerate(L):      # rot: way to go, degrees, in the frame of the post
            z=h-.2-.27*j;a=math.radians(rot);ep=.035;w1,w2=1.02,.34
            for s in(0,1):                         # the same words on both sides, the point always towards the place
                g=1 if s==0 else -1;R=rot if s==0 else rot+180;fl='flg' if s==0 else 'flg_'
                x0=.10*g;c1,c2=(x0+g*w1/2,x0+g*(w1+w2/2));plaque(B,SG(),'carre',w1,.22,c1,-ep/2-.075*0,z,T.uv('dir',i),R,T.uv('bois'),ep=ep/2,nu=True);plaque(B,SG(),fl,w2,.22,c2,-ep/2,z,T.uv('dist',dist),R,T.uv('bois'),ep=ep/2,nu=True)
    return f
pj=D+'donnees/poteaux.json'
for q in(json.load(open(pj)) if os.path.exists(pj) else []): F[q['nom']]=direction(q['L'])
fj=D+'donnees/fils.json'
if os.path.exists(fj):
    J=json.load(open(fj));PO=J['poteaux']
    def fils(i,j):
        a,b=PO[i],PO[j];d=np.array([b['x']-a['x'],b['y']-a['y'],b['z']-a['z']]);l=np.hypot(*d[:2]);n=np.array([-d[1],d[0],0])/l
        def f(B):
            m=8 if B.pres else 5 if B.moyen else 3
            for k,h in((-.16,6.25),(.16,6.25),(0,5.75)): P=[tuple(d*t+n*k+np.array([0,0,h-.028*l*4*t*(1-t)])) for t in np.linspace(0,1,m+1)];B.tube(P,.012 if B.pres else .016,NOIR,3)
        return f
    for q,(i,j) in enumerate(J['fils']): F['mo_fils_%02d'%q]=fils(i,j)
# ---- affiches : cadre de metal au mur, colonne ronde
def quad(x0,x1,z0,z1,y,r): return ([(x0,y,z0),(x1,y,z0),(x1,y,z1),(x0,y,z1)],(0,-1,0),[(r[0],r[3]),(r[1],r[3]),(r[1],r[2]),(r[0],r[2])])
def affiche(i,w=1.2,h=1.82,b=.055):
    def f(B): faces(B,mat('affiches'),[quad(-w/2,w/2,-h/2,h/2,-.035,T.uva(i))]);[B.boite(SOL,x0,x1,-.06,.02,z0,z1,NOIR,'xXyYZz'[:5 if B.pres else 5]) for x0,x1,z0,z1 in((-w/2-b,-w/2,-h/2-b,h/2+b),(w/2,w/2+b,-h/2-b,h/2+b),(-w/2,w/2,h/2,h/2+b),(-w/2,w/2,-h/2-b,-h/2))] if B.pres or B.moyen else None
    return f
for i in range(10): F['mo_affiche_%02d'%i]=affiche(i)
F['mo_affiche_abri']=affiche(12,1.0,1.5,.04)
def colonne(I):
    def f(B):
        n=24 if B.pres else 12 if B.moyen else 8;r=.64;an=lambda a,q,z:(q*math.cos(a),q*math.sin(a),z);E=[];AF=[]
        pr=[(.74,0.),(.74,.28),(.66,.36),(r-.012,.42),(r-.012,2.62),(.72,2.68),(.80,2.76),(.80,2.86),(.62,2.98),(.36,3.22),(.10,3.36),(.05,3.62),(0.001,3.64)]
        for (q0,z0),(q1,z1) in zip(pr,pr[1:]):
            for i in range(n): a,b=2*math.pi*i/n,2*math.pi*(i+1)/n;c=(a+b)/2;nz=np.array([math.cos(c)*(z1-z0),math.sin(c)*(z1-z0),q0-q1]);nz=nz/(np.linalg.norm(nz)+1e-9);E.append(([an(a,q0,z0),an(b,q0,z0),an(b,q1,z1),an(a,q1,z1)],nz,[(0,0)]*4))
        faces(B,VERT,E);m=3;w=2*math.pi/m*.86;s=8 if B.pres else 4
        for k in range(m):
            a0=-math.pi/2+2*math.pi*k/m-w/2;u=T.uva(I[k])
            for i in range(s): a,b=a0+w*i/s,a0+w*(i+1)/s;c=(a+b)/2;ua,ub=u[0]+(u[1]-u[0])*i/s,u[0]+(u[1]-u[0])*(i+1)/s;AF.append(([an(a,r,.62),an(b,r,.62),an(b,r,2.42),an(a,r,2.42)],(math.cos(c),math.sin(c),0),[(ua,u[3]),(ub,u[3]),(ub,u[2]),(ua,u[2])]))
        faces(B,mat('affiches'),AF);bl(B,[(-.62,.62,-.62,.62,0,3.3)])
    return f
F['mo_colonne_a']=colonne((10,11,3));F['mo_colonne_b']=colonne((13,14,6))
# ---- plaque d'egout et grille : posees a plat, sans collision
def egout(B): n=20 if B.pres else 8;r=.35;P=[(r*math.cos(t),r*math.sin(t)) for t in np.linspace(0,2*math.pi,n+1)[:-1]];faces(B,mat('fonte'),[([(x,y,.012) for x,y in P],(0,0,1),[(.25+x/r*.242,.5-y/r*.484) for x,y in P])]);B.pres and faces(B,NOIR,[([(*P[i],-.05),(*P[(i+1)%n],-.05),(*P[(i+1)%n],.012),(*P[i],.012)],(math.cos(2*math.pi*(i+.5)/n),math.sin(2*math.pi*(i+.5)/n),0),[(0,0)]*4) for i in range(n)])
def grille(B): faces(B,mat('fonte'),[([(-.36,-.21,.012),(.36,-.21,.012),(.36,.21,.012),(-.36,.21,.012)],(0,0,1),[(.52,.75),(.98,.75),(.98,.25),(.52,.25)])]);B.pres and B.boite(SOL,-.37,.37,-.22,.22,-.05,.0118,NOIR,'xXyY')
F['mo_egout']=egout;F['mo_grille']=grille
if __name__=='__main__':
    P=BATIS.Paquet();import kit31,batir as b,kit_bf
    for n,f in F.items(): BATIS.fab(P,n,f,10)
    [q.pop('vieux',None) for q in P.assets.values()];P.ecrit(D+'pret/mo_kit',{**b.MATS,**kit31.MATS31,**kit_bf.MATB,**MATT})
    j=json.load(open(D+'pret/mo_kit.json'));u={p['m'] for x in j['assets'].values() for L in x['parts'].values() for p in L};j['mats'].update({m:MATT[m] for m in u if m in MATT});j['mats']={m:v for m,v in j['mats'].items() if m in u};assert u<=set(j['mats']),u-set(j['mats']);json.dump(j,open(D+'pret/mo_kit.json','w'),ensure_ascii=False,separators=(',',':'))
    print(len(j['assets']),'objets',len(j['mats']),'matieres',sorted(j['mats']),round(os.path.getsize(D+'pret/mo_kit.bin')/1e6,2),'Mo ; images',round(sum(os.path.getsize(D+'pret/'+f) for f in os.listdir(D+'pret') if f.endswith('.webp'))/1e6,2),'Mo')
    Pl=BATIS.Paquet()
    def sol(B): B.face(SOL,[(-9,-7,0),(9,-7,0),(9,9,0),(-9,9,0)],uni('mo_solp',[.30,.30,.29],.9),0)
    def perso(B):
        k=uni('mo_perso',[.55,.16,.10],.8)
        for x in(-.1,.1): B.tube([(x,0,0),(x,0,.85)],.075,k,8)
        B.tube([(0,0,.82),(0,0,1.45)],.17,k,10);B.tube([(0,0,1.5),(0,0,1.8)],.105,k,10);[B.tube([(x*.22,0,1.42),(x*.28,0,.8)],.05,k,6) for x in(-1,1)]
    BATIS.fab(Pl,'mo_solp',sol,4);BATIS.fab(Pl,'mo_perso',perso,4);Pl.ecrit(D+'essai/planche',{**b.MATS,**kit31.MATS31,**kit_bf.MATB,**MATT})
