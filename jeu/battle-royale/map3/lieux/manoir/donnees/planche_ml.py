"""planche_ml.py [out] [vues…] : le lieu assemble tel que pose.py l'a pose dans essai/pret, sur son vrai relief"""
import sys,json,math
A=sys.argv[1:];sys.argv=['x','/tmp/claude-0/s/676820219990/scratchpad/equipes/manoir/essai/pret'];sys.path.insert(0,'/tmp/claude-0/s/676820219990/scratchpad/equipes/manoir/donnees')
from lib_ml import *
from lib_ml import _n
import plan_ml as PB,lieu_ml as LB
from scipy import ndimage as nd
PR=D+'essai/pret/';C=json.load(open(PR+'m2_carte.json'));H,_=LB.lis_sol(PR+'m2_sol.bin.gz',C);ZL=next(b_['z'] for b_ in C['bat'] if b_['n']=='entrepot_ml_manoir');LB.G_[0]=json.load(open(PR+'m2_jeu.json'));pl=LB.formes()['place'];LB.sh.prepare(pl)
P_=1.5;us,vs=np.arange(-84,99,P_),np.arange(-78,81,P_);uu,vv=np.meshgrid(us,vs,indexing='ij');x,y=PB.W(uu,vv);Z=nd.map_coordinates(H,[LB.R_-y,x+LB.R_],order=1)-ZL
HE='ind_ml_herbe_rendu';_n(HE,'herbe_rendu',4.)
from PIL import Image
import numpy as _np
_g=_np.random.default_rng(3).normal(0,1,(256,256));_g=nd.gaussian_filter(_g,1.2,mode='wrap')*2+nd.gaussian_filter(_g,14,mode='wrap')*16;Image.fromarray(_np.clip(_np.array([112,146,74])*(1+.09*_g[...,None]),0,255).astype('u1')).save(D+'essai/ml_herbe_rendu_col.webp')
def sol_(B):      # herbe et dallage, coupes au vrai contour (l'image d'herbe ne sert qu'au rendu)
    zf=lambda x,y:float(nd.map_coordinates(Z,[[(x-us[0])/P_],[(y-vs[0])/P_]],order=1,mode='nearest')[0]);PL=LB.sh.Polygon if 0 else None;loc=LB.sh.transform(pl,lambda a:_np.stack(PB.L(a[:,0],a[:,1]),1));LB.sh.prepare(loc)
    for i in range(len(us)-1):
        for j in range(len(vs)-1):
            c=LB.sh.box(us[i],vs[j],us[i+1],vs[j+1]);q=[(us[a],vs[c_],float(Z[a,c_])) for a,c_ in((i,j),(i+1,j),(i+1,j+1),(i,j+1))]
            if loc.contains(c): quad(B,q,(0,0,1),DL)
            elif not loc.intersects(c): quad(B,q,(0,0,1),HE)
            else:
                for g,m in((c.intersection(loc),DL),(c.difference(loc),HE)):
                    for t in LB.sh.get_parts(LB.sh.constrained_delaunay_triangles(g)):
                        k=[(x,y,zf(x,y)) for x,y in list(t.exterior.coords)[:3]];t.area>1e-4 and quad(B,k,(0,0,1),m)
Q=Paquet();fab(Q,'ml_solrendu',sol_,3);Q.ecrit(D+'essai/ml_solrendu',{**b.MATS,**kit31.MATS31,**MATB,**V_.MATV,**MATM})
DZ=8.;out=['ml_solrendu@0,0,8,0']   # tout est monte de 8 m : le sol plat du rendu ne cache plus les coins bas
for n,L_ in C['inst'].items():
    if n.startswith(('ml_','entrepot_ml')):
        for q in L_: u,v=PB.L(q[0],q[1]);abs(u)<95 and out.append('%s@%.3f,%.3f,%.3f,%.2f'%(n,u,v,q[2]-ZL+DZ,q[3]-PB.TOUR))
print(len(out),'pieces');
def vue(t):      # 'batiment:x,y,z>x,y,z,champ' dans le repere d'un batiment, ou les memes nombres dans le plan du lieu
    n,t=t.split(':') if ':' in t else (None,t);a,b_=[list(map(float,k.split(','))) for k in t.split('>')]
    for k in(a,b_):
        z=0.
        if n: B_=PB.BAT[n];k[0],k[1]=PB.tourne([(k[0],k[1])],*[B_[i] for i in 'uva'])[0];z=next(q['z'] for q in C['bat'] if q['n']=='entrepot_ml_'+n)-ZL
        k[2]+=z+DZ
    return ','.join('%.3f'%k for k in a)+'>'+','.join('%.3f'%k for k in b_)
V=[vue(t) for t in A[1:]];OUT=D+(A[0] if A else 'planche.jpg');src=open(D+'donnees/rendu_ml.py').read();sys.argv=['x','scene',OUT,*(__import__('os').environ.get('GRILLE','3 640 420').split()),*out,'spp=12','--',*V];exec(compile(src,'rendu_ml','exec'),{'__name__':'__main__','__file__':D+'donnees/rendu_ml.py'})
