import sys; sys.path.insert(0,'/tmp/claude-0/s/676820219990/scratchpad/v25/corps/outils')
import mh,sq,perso,cands,pickle,numpy as np
p=cands.fais(sys.argv[1]);J=[]
R=[perso.fige(p,sq.POSES[k])[0] for k in('debout','plie','accroupi','genou','leves')]
J.append(dict(out=mh.C+'rendus/e1.png',w=1500,h=720,sujets=[(r,x,0,0) for r,x in zip(R,(-2.2,-1.1,0,1.0,2.05))]+[(R[1],3.1,0,2.5),(R[2],-3.2,0,1.2)],de=(0,-14,1.4),vise=(0,0,1.08),champ=9.6,samples=10))
J.append(dict(out=mh.C+'rendus/e2.png',w=560,h=640,sujets=[(R[0],0,0,-.35)],de=(0,-1.6,p['J']['yeux'][1]),vise=(0,0,p['J']['yeux'][1]-.01),champ=14,samples=10))
R,o=perso.fige(p,sq.POSES['mains']);a,b=o('middle_01_l'),o('middle_01_r')
for n,q in(('e3',a),('e4',b)): J.append(dict(out=mh.C+f'rendus/{n}.png',w=470,h=320,sujets=[(R,0,0,0)],de=q+[.0,-.95,.35],vise=q,champ=15,samples=10))
pickle.dump(J,open(mh.C+'sortie/e2.pkl','wb'))
