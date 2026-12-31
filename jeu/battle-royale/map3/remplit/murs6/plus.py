"""plus.py : retouches a la main de col/retailles.json apres rep.py (relancable) :
 - gm_hall : le battant ouvert au pied de l'escalier (-6.5, 8.8) reste traversable, sinon l'escalier est ferme ;
 - ml_remise : le battant (7.6, 1.6) enfermait un coin de 5 m2 derriere la caleche ;
 - pu_poste : 2e battant de la porte est ; cf_but : tout le filet et ses poteaux."""
import sys,os;W=os.path.dirname(os.path.abspath(__file__))+'/';sys.path[:0]=[W+'../chasse3']
from marche import *
f=W+'col/retailles.json';R=json.load(open(f))
def ajoute(n,b):
    v,M=vis(n);nn=np.cross(v[:,1]-v[:,0],v[:,2]-v[:,0]);l=np.linalg.norm(nn,axis=1)+1e-12;k=(abs(nn[:,2]/l)<.5)&(l>1e-4)&((v>=[b[0],b[2],b[4]])&(v<=[b[1],b[3],b[5]])).all((1,2));r=R[n];deja={tuple(np.round(p,2)) for p in r['plus']};N=[np.round(t,3).ravel().tolist() for q in v[k] for t in(q,q[::-1])];N=[p for p in N if tuple(np.round(p,2)) not in deja];r['plus']+=N;print(n,'+',len(N))
ajoute('entrepot_pu_poste',[5.1,6.4,-1.0,-.5,-.1,2.6]);ajoute('cf_but',[-9,9,-9,9,-1,9])
def ote(n,b): r=R[n];a=len(r['plus']);r['plus']=[p for p in r['plus'] if not all(b[2*k]<np.mean(p[k::3])<b[2*k+1] for k in range(3))];print(n,a,'->',len(r['plus']))
ote('entrepot_gm_hall',[-7.3,-6,8.2,9.9,-1,3]);ote('entrepot_ml_remise',[6.8,8.3,1.2,2.,-1,3])
json.dump(R,open(f,'w'),separators=(',',':'))
