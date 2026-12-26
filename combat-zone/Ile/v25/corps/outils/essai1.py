import sys; sys.path.insert(0,'/tmp/claude-0/s/676820219990/scratchpad/v25/corps/outils')
import mh,sq,perso,pickle,numpy as np
V=mh.echelle(mh.forme('male',age=.62,muscle=.9,poids=.55,prop=.9),1.82)
p=perso.mh_perso(V,'middleage_caucasian_male/middleage_lightskinned_male_diffuse.png','short04')
R,_=perso.fige(p,sq.POSES['debout']);J=[dict(out=mh.C+'rendus/e1.png',w=500,h=860,sujets=[(R,0,0,0)],de=(0,-6,1.25),vise=(0,0,.93),champ=19,samples=20),dict(out=mh.C+'rendus/e2.png',w=560,h=640,sujets=[(R,0,0,-.35)],de=(0,-1.6,1.68),vise=(0,0,1.68),champ=14,samples=20)]
pickle.dump(J,open(mh.C+'sortie/e1.pkl','wb'))
