"""bouches.py : le pave dessine autour des 5 entrees de metro n'avait pas de solide au-dessus des trous du terrain (on tombait sous la map) -> ajoute a col/retailles.json"""
from marche import *
F_=C3+'col/retailles.json';RT=json.load(open(F_))
for n in sorted(n for n in INST if n.startswith('mt_bouche') and n in KIT):
    v,M=vis(n);s=col(n);no=np.cross(v[:,1]-v[:,0],v[:,2]-v[:,0]);l=np.linalg.norm(no,axis=1)+1e-12;k=(l>1e-4)&(abs(no[:,2]/l)>.7);v=v[k];no=no[k];v[no[:,2]<0]=v[no[:,2]<0][:,::-1]
    p,g,a=seme(v,.15);d=cKDTree(seme(s,.1)[0]).query(p,distance_upper_bound=.3)[0]>.25;f=np.bincount(g[d],minlength=len(v))/np.bincount(g,minlength=len(v));haut=v[...,2].mean(1)>v[...,2].max()-20;k=(f>.3)&(v[...,2].mean(1)>s[...,2].max()-4)
    r=RT.get(n) or {'taille':KIT[n][1]['assets'][n].get('taille'),'n0':len(s),'ote':[],'plus':[]};r['plus']+=[np.round(t,3).ravel().tolist() for t in v[k]];RT[n]=r
    print(n,'solide',len(s),'n0',r['n0'],'ajoute',int(k.sum()),'m2',round(float(np.linalg.norm(np.cross(v[k][:,1]-v[k][:,0],v[k][:,2]-v[k][:,0]),axis=1).sum()/2),1),'hauteurs',np.round(np.percentile(v[k][...,2],[0,50,100]),1) if k.any() else '',sorted(set(M))[:8])
json.dump(RT,open(F_,'w'),separators=(',',':'))
