"""pres5.py modele x y z r : solide et dessin de essai/ pres d'un point, en metres du modele"""
import sys,os,math
W=os.path.dirname(os.path.abspath(__file__))+'/';m,x,y,z,r=sys.argv[1],*map(float,sys.argv[2:6]);sys.path[:0]=[W+'../chasse3'];os.environ.update(SORT=W+'tmp_f',PRET=W+'essai/pret',CARTE=W+'essai/pret',DATA=W+'essai/data')
from marche import *
q=min(INST[m],key=lambda q:math.hypot(q[0]-x,q[1]-y));p,s=local(np.array([[x,y,z]]),q);p=p[0];print(m,'local',p.round(2),q,'taille',KIT[m][1]['assets'][m].get('taille'))
for nom,T in(('solide',col(m)),('dessin',vis(m)[0])):
    c=np.clip(p,T.min(1),T.max(1));d=np.linalg.norm(c-p,axis=1);k=np.where(d<r)[0];k=k[np.argsort(d[k])];print(nom,len(T),'pres',len(k));[print('  ',round(float(d[i]),2),T[i].min(0).round(2),T[i].max(0).round(2)) for i in k[:int(os.environ.get('N',12))]]
