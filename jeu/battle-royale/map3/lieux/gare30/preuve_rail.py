"""preuve_rail.py <pret> : aucun sommet ni triangle pose a moins de 3 m de l'axe du vrai rail, de 0,05 a 5,5 m au-dessus. S/blender/env/bin/python preuve_rail.py ../essai/pret"""
import sys,json,math,numpy as np
D='/tmp/claude-0/s/676820219990/scratchpad/equipes/gare30/';sys.path.insert(0,D+'donnees');A=sys.argv[:];sys.argv=['v',A[1]]
import verifie_gm as VG
from scipy.spatial import cKDTree
LB,PB,G=VG.LB,VG.PB,VG.G;H,S=VG.ouvre_sol();VG.ZL=ZL=LB.refait(H,S,G)
R=np.array(G['rail']['voie'],float);u,v=PB.L(R[:,0],R[:,1]);w=np.hypot(u,v)<185;R=np.stack([u,v,R[:,2]-ZL],1)[w];T=cKDTree(R[:,:2]);print('ZL',ZL,'points du rail',len(R),'z du rail au droit de la gare %.2f a %.2f'%(R[abs(R[:,0])<100][:,2].min(),R[abs(R[:,0])<100][:,2].max()))
_V={}
def tout(n):
    """dense points of the drawn triangles, finest level, and of the collisions"""
    if n in _V: return _V[n]
    if n not in VG.KITS: return VG.nuage(n)
    a,b=VG.KITS[n];O=[VG.nuage(n)]
    for l in('near','meuble'):
        for p in a['parts'].get(l,[]):
            q=np.frombuffer(b,'<u2',p['n']*4,p['p']).reshape(-1,4)[:,:3]/65535*np.array(p['sz'])+np.array(p['mn']);x=np.frombuffer(b,'<u4' if p['w'] else '<u2',p['i'],p['x']).astype(int).reshape(-1,3);t=q[x]
            for t_ in t:
                m=min(60,int(max(np.linalg.norm(t_[1]-t_[0]),np.linalg.norm(t_[2]-t_[0]),np.linalg.norm(t_[2]-t_[1]))/.4)+1);i,j=np.meshgrid(np.arange(m+1),np.arange(m+1));k=(i+j)<=m;i,j=i[k]/m,j[k]/m;O.append(t_[0]+i[:,None]*(t_[1]-t_[0])+j[:,None]*(t_[2]-t_[0]))
    _V[n]=np.concatenate(O);return _V[n]
B=json.load(open(D+'donnees/bots_gm.json'));aj=json.load(open(D+'donnees/ajouts_gm.json'));pb=0;mi={}
for n,uu,vv,z,a in [q[:5] for q in LB.BATS+B['garde']+B['cloture']+aj]+[['arbre',u,v,None,a] for n,u,v,a in LB.ARB]:
    if abs(vv+28)>60 or n=='entrepot_gm_pontrail' and 0: continue
    if n=='arbre': d=T.query([uu,vv])[0];mi[n]=min(mi.get(n,99),d);continue
    if n not in VG.KITS: d=T.query([uu,vv])[0]-1.2;mi[n]=min(mi.get(n,99),d);continue
    z=VG.sol(uu,vv,H) if z is None else z;g=math.radians(a);c,s=math.cos(g),math.sin(g);Q=tout(n);P=np.stack([Q[:,0]*c-Q[:,1]*s+uu,Q[:,0]*s+Q[:,1]*c+vv,Q[:,2]+z],1);d,i=T.query(P[:,:2],distance_upper_bound=9.);w=d<9;P,d,i=P[w],d[w],i[w];e=P[:,2]-R[i,2];lat=(e>.05)&(e<5.5)
    if lat.any(): mi[n]=min(mi.get(n,99),float(d[lat].min()))
    k=(d<3.)&(e>.05)&(e<5.5)
    if k.any(): pb+=1;print('  GENE',n,round(uu,1),round(vv,1),'a %.2f m, hauteur %.2f a %.2f'%(d[k].min(),e[k].min(),e[k].max()))
    if n.startswith(('entrepot_gm_passerelle','entrepot_gm_pignon','entrepot_gm_travee')): k=d<3.;k.any() and print('  dessus',n,round(uu),'plus bas a %.2f m au-dessus du rail'%e[k].min())
gx=PB.W(R[:,0],R[:,1]);gz=LB.nd.map_coordinates(H,[LB.R_-gx[1],gx[0]+LB.R_],order=1)-ZL;print('terrain sous le rail : %.2f a %.2f sous le point de voie'%((R[:,2]-gz).min(),(R[:,2]-gz).max()))
print('OBJETS QUI GENENT LE TRAIN :',pb,'; les plus proches',sorted((round(float(d),2),n) for n,d in mi.items())[:9])
