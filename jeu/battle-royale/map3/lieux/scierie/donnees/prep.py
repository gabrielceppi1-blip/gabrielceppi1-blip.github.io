import re
p='/tmp/claude-0/s/676820219990/scratchpad/equipes/scierie/donnees/'
t=open(p+'plan_bd29.py').read();t=t[:t.index("GR=P9.GRILLE")]
t=re.sub(r"KITS_=dict\([^)]*\)","KITS_=dict(bd_kit='scierie',ml_kit_meubles='manoir',tv_kit='transport')",t);t=re.sub(r"FERMES=\([^)]*\)","FERMES=()",t)
t+='''CL=[]
import shapely as _sh
from shapely import affinity as _af
_Z=P9.surfaces(_sh,_af);_R=_sh.union_all([_Z['ru'],_Z['da'],_Z['bat']]).buffer(2.6);_sh.prepare(_R)
def clos(u,v): return bool(_R.contains(_sh.Point(float(u),float(v))))
'''
open(p+'plan_bd29.py','w').write(t)
E='/tmp/claude-0/s/676820219990/scratchpad/equipes/ecole/donnees/lieu_er.py';t=open(E).read()
for a,b in(('equipes/ecole','equipes/scierie'),('plan_er29','plan_bd29'),('entrepot_er_','entrepot_bd_'),('DERNIER-RANG','BOIS-DEBOUT'),("SHOP=[-14.,12.,None,0]","SHOP=[-6.5,2.,None,0]"),
 ("dCL=np.minimum.reduce([PB.dseg(U,V,a,b) for a,b in PB.CL])","dCL=np.full_like(U,1e3)"),("clo=np.array([[PB.clos(a,b) for a,b in zip(x,y)] for x,y in zip(U,V)])","clo=sh.contains(PB._R,_p)"),("np.where(clo&(U<17),0.,1.)","np.where(clo,0.,1.)"),
 ("lim=np.maximum(pe,np.where(U<-60,-.55,-.25))","lim=np.maximum(pe,-.70)"),("for n in('sol','grille_sud','grille_nord','grille_est','grille_ouest')]","for n in('sol',)]"),("s01((d-2.)/14.)","s01((d-2.)/13.)")):
    n=t.count(a);t=t.replace(a,b);print(n,end=' ')
open(p+'lieu_bd.py','w').write(t)
t=open(p+'verifie_bd.py').read()
for a,b in(("s0=(-26.,-20.)","s0=(-34.,-4.)"),("NB={'principal':5,'gymnase':2,'cantine':2,'internat':0,'gardien':0}","NB={'halle':4,'maison':3,'sechoir':1,'bureau':1}"),(",'sol','grille_sud','grille_nord','grille_est','grille_ouest']",",'sol']")):
    n=t.count(a);t=t.replace(a,b);print(n,end=' ')
open(p+'verifie_bd.py','w').write(t)
t=open(p+'vue_bd.py').read()
for a,b in(("+[f('grille_'+c,'near','0,0,.08,0') for c in('sud','nord','est','ouest')]",""),("'-0.233,-0.818,0.52'","'-0.087,-0.85,0.52'"),("S+'hopital/pret'","S+'ecole/essai/img',S+'hopital/pret'")):
    n=t.count(a);t=t.replace(a,b);print(n,end=' ')
open(p+'vue_bd.py','w').write(t)
t=open(p+'pose.py').read();a="for k in('bd_kit','ml_kit_meubles','sf_meubles')";print(t.count(a));t=t.replace(a,"for k in('bd_kit','ml_kit_meubles')");open(p+'pose.py','w').write(t)
