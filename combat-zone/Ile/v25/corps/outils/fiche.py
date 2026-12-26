"""fiche.py 1h : the ten pictures of a candidate -> sortie/f_1h.pkl"""
import sys; sys.path.insert(0,'/tmp/claude-0/s/676820219990/scratchpad/v25/corps/outils')
import mh,sq,perso,cands,pickle,numpy as np,json
n=sys.argv[1];p=cands.fais(n);R={k:perso.fige(p,v) for k,v in sq.POSES.items()};H=1.82 if n[1]=='h' else 1.72;D=mh.C+f'rendus/{n}_';J=[]
def v(nom,pose,w,h,rz,z,haut,x=0,d=7,el=.25): J.append(dict(out=D+nom+'.png',w=w,h=h,sujets=[(R[pose][0],x,0,rz)],de=(0,-d,z+el),vise=(0,0,z),champ=float(np.degrees(2*np.arctan(haut/2/d))),samples=14))
v('face','debout',384,760,0,H*.505,H*1.10);v('profil','debout',384,760,1.35,H*.505,H*1.10);v('dos','debout',384,760,2.55,H*.505,H*1.10)
y=p['J']['yeux'][1];o=R['debout'][1]('head');J.append(dict(out=D+'visage.png',w=768,h=760,sujets=[(R['debout'][0],0,0,-.38)],de=(0,-1.7,y+.02),vise=(.0,0,y-.02),champ=12.5,samples=20))
v('accroupi','accroupi',384,620,.55,H*.37,H*.95,x=-.10);v('genou','genou',384,620,.15,H*.51,H*1.12);v('leves','leves',384,620,0,H*.62,H*1.36)
a=R['plie'][1]('lowerarm_r');J.append(dict(out=D+'plie.png',w=384,h=620,sujets=[(R['plie'][0],0,0,.15)],de=(-.16,-4,1.55*H/1.82),vise=(-.16,0,1.36*H/1.82),champ=16.5,samples=14))
for k,b in(('ouverte','middle_01_l'),('poing','middle_01_r')):
    q=R['mains'][1](b);J.append(dict(out=D+k+'.png',w=384,h=310,sujets=[(R['mains'][0],0,0,0)],de=tuple(q+np.array([.42 if k=='ouverte' else -.55,-.80,.30])),vise=tuple(q),champ=14.5,samples=14))
pickle.dump(J,open(mh.C+f'sortie/f_{n}.pkl','wb'));pickle.dump(R['debout'][0],open(mh.C+f'sortie/d_{n}.pkl','wb'))
Z=p['L'][0]['Z'];q=p['K'];json.dump(dict(tri=p['tri'],tri_habille=sum(sum(len(f)-2 for f in l['F']) for l in p['L']),os=len(q.TOUS)),open(mh.C+f'sortie/i_{n}.json','w'))
