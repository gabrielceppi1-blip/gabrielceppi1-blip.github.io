from marche import *
from voies_t import voies
v,M=voies(PR,('mur','couronne','taille','maconnerie','acier','passerelle','platelage','bordure','dalle'));S=np.array(json.load(open(PR+'m2_reseau.json'))['solides']);T=cKDTree(seme(v.astype(float),.2)[0]);z=S[:,4:6]
for nom,g in(('lu en y (mon erreur)',1),('lu en -y',-1)): m=(S[:,:2]+S[:,2:4])/2*[1,g];d=np.min([T.query(np.c_[m,z[:,0]+(z[:,1]-z[:,0])*u])[0] for u in(.4,.7,.95)],0);print(nom,': murs du reseau avec du visible a moins de 0,5 m',int((d<.5).sum()),'sur',len(S))
A,B=[json.load(open(f'marche_{n}.json')) for n in('avant','p1')];f=lambda J,k:round(sum(r[0] for r in J[k] if r[1]=='barriere_levante'),1);print('barriere_levante contacts',f(A,'invisibles'),'->',f(B,'invisibles'),'faces',f(A,'traverses'),'->',f(B,'traverses'))
