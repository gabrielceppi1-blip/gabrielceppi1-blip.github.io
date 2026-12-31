"""pose.py <pret> <data> : le remplissage, apres voies/pose_neuf.py. Chaque equipe a remplit/<nom>/pose_<nom>.py avec def pose(X)."""
import sys,importlib.util,os,time;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)));from outil import *
t=time.time();X=Map(*sys.argv[1:3]);seuls=os.environ.get('SEULS','montagnes,routes,foret,scenes,lieux,lieux2,idees,chantiers,stations,rues,foret2,metro,batiments,bords').split(',')
for n in seuls:
    f=os.path.join(os.path.dirname(os.path.abspath(__file__)),n,'pose_%s.py'%n)
    if not os.path.exists(f): continue
    a=len(X.neufs);b=len(X.refus);sp=importlib.util.spec_from_file_location(n,f);m=importlib.util.module_from_spec(sp);sys.path.insert(0,os.path.dirname(f));sp.loader.exec_module(m);m.pose(X);print('==',n,len(X.neufs)-a,'objets poses,',len(X.refus)-b,'refuses',round(time.time()-t,1),'s')
ICI=os.path.dirname(os.path.abspath(__file__))+'/'
for n in seuls:      # coffres : [x,y,z,angle,lieu], au sol ; coffres_fixes.py les met dos au mur ensuite
    f=ICI+n+'/coffres.json'
    if os.path.exists(f): q=json.load(open(f));X.C['coffres']+=[[*c[:4],'CAMPAGNE'] for c in q];print('coffres',n,len(q))
    f=ICI+n+'/a_oter.json'      # [modele, rang, x, y] : enterre, pas efface (les rangs servent ailleurs)
    if os.path.exists(f):
        ote=0
        for m,_,x,y in json.load(open(f)):
            for I in(X.C['inst'],X.PL['inst']):
                for q in I.get(m,[]):
                    if math.hypot(q[0]-x,q[1]-y)<.7 and q[2]>-100: q[2]=-500.;ote+=1
        print('otes',n,ote)
# feux tricolores : tous s'allument (meme regle que vie/donnees/pose.py ; vivant30.js en prend 24 au plus)
S_=[(q[0],q[1],q[3]) for n in('mo_feu','mo_potence') for q in X.C['inst'].get(n,[]) if q[2]>-100];G=list(range(len(S_)))
for a in range(len(S_)):
    for b in range(a):
        if math.dist(S_[a][:2],S_[b][:2])<34: o,n_=G[a],G[b];G=[n_ if g==o else g for g in G]
X.C['vie']['feux']=[[x,y,int(abs((a-S_[G.index(G[i])][2]+90)%180-90)>45),round((sorted(set(G)).index(G[i])*.37)%1,2)] for i,(x,y,a) in enumerate(S_)];print('feux qui marchent',len(S_),'carrefours',len(set(G)));len(S_)>24 and print('ATTENTION : vivant30.js n en allume que 24')
X.ecris()
