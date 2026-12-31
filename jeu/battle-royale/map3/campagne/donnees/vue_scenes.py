"""vue_scenes.py SORTIE "n° de scene:u,v,z>u,v,z,champ;…" : les scenes a pied, sur leur vrai terrain, avec les arbres d'autour (essai/etat)"""
import sys,os;A_=sys.argv[:];sys.argv=['x'];sys.path.insert(0,'/tmp/claude-0/s/676820219990/scratchpad/equipes/campagne/donnees')
if A_[1]=='SOL':
    from fab_ca import *
    from sol_ca import lis_sol,haut,R_;import shapely as sh
    P=D+'essai/etat/pret/';C=json.load(open(P+'m2_carte.json'));H,K=lis_sol(P+'m2_sol.bin.gz',C);G=json.load(open(P+'m2_jeu.json'));PL_=json.load(open(D+'donnees/places.json'));PK=Paquet();P3=json.load(open(Q+'terrain3/donnees/plan3.json'))['routes'];RT=[(sh.LineString(np.array(r)[:,:2]),q['largeur'],q['genre']) for r,q in zip(G['routes'],P3) if len(r)>1]
    for n in map(int,A_[2].split(',')):
        p=PL_[n];x0,y0=p['x'],p['y'];z0=haut(H,x0,y0);m=26;gx=np.arange(-m,m+1);xx,yy=np.meshgrid(x0+gx,y0+gx,indexing='ij');hh=haut(H,xx.ravel(),yy.ravel()).reshape(xx.shape)-z0;xc,yc=xx[:-1,:-1]+.5,yy[:-1,:-1]+.5;k0=K[0][np.clip(np.round(R_-yc).astype(int),0,2560),np.clip(np.round(xc+R_).astype(int),0,2560)];d=np.full(xc.shape,99.);ge=np.zeros(xc.shape,int)
        for r,l,g in RT:
            if r.distance(sh.Point(x0,y0))>45: continue
            e=sh.distance(r,sh.points(xc,yc))-l/2;ge=np.where(e<d,g!='chemin',ge);d=np.minimum(d,e)
        def f(B):
            for i in range(2*m):
                for j in range(2*m): I_=((i,j),(i+1,j),(i+1,j+1),(i,j+1));quad(B,[(gx[a],gx[b_],hh[a,b_]) for a,b_ in I_],Z3,(BIT if ge[i,j] else TER) if d[i,j]<0 else TER if k0[i,j]>150 else 'ind_herbe2')
        fab(PK,'ca_herbe_%d'%n,f,2)
    [q.pop('vieux',None) for q in PK.assets.values()];MT={**b.MATS,**kit31.MATS31,**kit_bf.MATB,**MATV,**FA.MATN,**MATL};PK.ecrit(D+'essai/ca_herbe',MT);sys.exit()
from planche import *;from sol_ca import lis_sol,haut
import math,subprocess
P=D+'essai/etat/pret/';C=json.load(open(P+'m2_carte.json'));PQ=json.load(open(P+'m2_paquets.json'));TV=json.load(open(S+'transport/pret/tv_kit.json'))['assets'];PQ.update({n:['tv_kit'] for n in TV});H,_=lis_sol(P+'m2_sol.bin.gz',C);PL=json.load(open(D+'donnees/places.json'));MU=json.load(open(D+'donnees/murs.json'));PL+=[dict(x=q['x'],y=q['y'],a=q['tour'],nom='mur%d.'%i,bat=q['batiment'],zs=q['z']-1.) for i,q in enumerate(MU)];NM=[p['nom'] for p in PL];V=[q.split(':') for q in A_[2].split(';')];V=[(str(next(i for i,m in enumerate(NM) if q[0] in m)),q[1]) for q in V];NU=[];[NU.append(int(q[0])) for q in V if int(q[0]) not in NU];M=[];VU=[];abs_=set();dd=[d if d.startswith('/') else S+d for d in DOS.split(',')]
print(subprocess.run(['bash',D+'donnees/py.sh',D+'donnees/vue_scenes.py','SOL',','.join(str(n) for n in NU if 'bat' not in PL[n])],capture_output=True,text=True).stdout[-200:] if 'garde' not in A_ else '')
for i,n in enumerate(NU):
    p=PL[n];x0,y0=p['x'],p['y'];z0=haut(H,x0,y0);'bat' in p or M.append('ca_herbe:ca_herbe_%d:near:%d,0,0,0'%(n,i*400))
    for a,L in C['inst'].items():
        for q in L:
            r=math.hypot(q[0]-x0,q[1]-y0)
            if a!=p.get('bat') and r>(9 if 'bat' in p else 34 if a.startswith(('arbre','sapin')) else 25): continue
            f=next((k for k in PQ.get(a,[]) if any(os.path.exists(d+'/'+k+'.bin') for d in dd)),None)
            if not f: abs_.add(a);continue
            if len(q)>4 and abs(q[4]-1)>.02 and not a.startswith(('arbre','ca_','rocher')) : pass
            M.append('%s:%s:%s:%s,%s,%s,%s,%s'%(f,a,'near,in' if r<25 else 'moyen',round(q[0]-x0+i*400,3),round(q[1]-y0,3),round(q[2]-z0,3),q[3],q[4] if len(q)>4 else 1))
for n,v in V:
    p=PL[int(n)];i=NU.index(int(n));a,t=v.split('>');u0,v0,h0=map(float,a.split(','));u1,v1,h1,fo=map(float,t.split(','));g=math.radians(p['a']);W=lambda u,v:(u*math.cos(g)-v*math.sin(g),u*math.sin(g)+v*math.cos(g));zc=haut(H,p['x'],p['y']);q=lambda u,v,h:(lambda w:'%.2f,%.2f,%.2f'%(w[0]+i*400,w[1],haut(H,p['x']+w[0],p['y']+w[1])-zc+h))(W(u,v));VU.append(q(u0,v0,h0)+'>'+q(u1,v1,h1)+',%g'%fo)
print(len(M),'objets ; sans modele ici :',sorted(abs_)[:12]);photos(A_[1],M,VU,w=1000,h=600,col=2 if len(VU)<9 else 3,sol='-0.75,-0.62,0.52',ww=1000 if len(VU)<9 else 740)
