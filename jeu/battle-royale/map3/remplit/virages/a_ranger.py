"""a_ranger.py [pret data] : ce qui se retrouve sur la chaussee des voies retracees (choix.json). Ecrit a_ranger.json."""
import json,sys,math,numpy as np
from scipy.spatial import cKDTree
import arrondi as A
S=A.D+'../../';P,Q=[a.rstrip('/')+'/' for a in (sys.argv[1:3] or (S+'final/etat/pret',S+'final/etat/data'))];C=json.load(open(P+'m2_carte.json'));PL=json.load(open(Q+'m2_placements.json'));G=json.load(open(P+'m2_jeu.json'));DI=json.load(open(S+'plein/dims.json'))
V=[(c['route'],A.pas1(np.array(c['pts'])),c.get('l',5.5)/2) for c in json.load(open(A.D+'choix.json'))];K=cKDTree(np.concatenate([p[:45] if n!='passage' else p for n,p,_ in V]));NO=[n for n,p,_ in V for _ in(p[:45] if n!='passage' else p)];R=[]
def test(src,n,x,y,z,tour=0,e=1):
    if z<-100: return
    a,b=(DI.get(n) or ([-.3,-.3,0],[.3,.3,1]))[:2];t=math.radians(tour);u,v=np.meshgrid(np.linspace(a[0],b[0],7)*e,np.linspace(a[1],b[1],7)*e)
    if n.startswith(('arbre','sapin')): u=v=np.zeros(1)
    d,k=K.query(np.c_[x+u.ravel()*math.cos(t)-v.ravel()*math.sin(t),y+u.ravel()*math.sin(t)+v.ravel()*math.cos(t)]);i=int(d.argmin())
    if d[i]<2.75+.1: R.append(dict(ou=src,modele=n,x=round(x,2),y=round(y,2),voie=NO[k[i]],axe=round(float(d[i]),2)))
for s,d in(('inst',C['inst']),('details31',C['details31'])):
    for n,l in d.items():
        for q in l: test(s,n,*q[:3],q[3],q[4] if len(q)>4 and q[4] else 1)
def liste(src,o,c=''):
    if isinstance(o,dict):
        if 'x' in o and 'y' in o and isinstance(o['x'],(int,float)): test(src+c,str(o.get('n') or o.get('nom') or c),o['x'],o['y'],o.get('z',0) if isinstance(o.get('z',0),(int,float)) else 0)
        for k,v in o.items():
            if k not in('inst','details31','riviere','lacs','noms','routes','bots'): liste(src,v,c+'/'+k)
    elif isinstance(o,list):
        if len(o)>=3 and all(isinstance(v,(int,float)) for v in o[:3]) and abs(o[2])<200: test(src+c,c,o[0],o[1],o[2]);return
        for v in o: liste(src,v,c)
for s,o in(('carte',{k:C[k] for k in('panneaux','coffres','vie','soutiens','bat')}),('jeu',{k:v for k,v in G.items() if k not in('routes','ponts','rail','bots')}),('placements',{k:v for k,v in PL.items() if k!='inst'})): liste(s,o)
json.dump(R,open(A.D+'a_ranger.json','w'),ensure_ascii=False,indent=0);print(len(R),'objets sur les nouvelles chaussees');[print(' ',*r.values()) for r in R[:40]]
