"""pose.py <pret> <data> : le remplissage, apres voies/pose_neuf.py. Chaque equipe a remplit/<nom>/pose_<nom>.py avec def pose(X)."""
import sys,importlib.util,os,time;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)));from outil import *
t=time.time();X=Map(*sys.argv[1:3]);seuls=os.environ.get('SEULS','montagnes,routes,foret,scenes,lieux,lieux2,idees').split(',')
for n in seuls:
    f=os.path.join(os.path.dirname(os.path.abspath(__file__)),n,'pose_%s.py'%n)
    if not os.path.exists(f): continue
    a=len(X.neufs);b=len(X.refus);sp=importlib.util.spec_from_file_location(n,f);m=importlib.util.module_from_spec(sp);sys.path.insert(0,os.path.dirname(f));sp.loader.exec_module(m);m.pose(X);print('==',n,len(X.neufs)-a,'objets poses,',len(X.refus)-b,'refuses',round(time.time()-t,1),'s')
ICI=os.path.dirname(os.path.abspath(__file__))+'/'
for n in seuls:      # coffres : [x,y,z,angle,lieu], au sol ; coffres_fixes.py les met dos au mur ensuite
    f=ICI+n+'/coffres.json'
    if os.path.exists(f): q=json.load(open(f));X.C['coffres']+=q;print('coffres',n,len(q))
    f=ICI+n+'/a_oter.json'      # [modele, rang, x, y] : enterre, pas efface (les rangs servent ailleurs)
    if os.path.exists(f):
        ote=0
        for m,_,x,y in json.load(open(f)):
            for I in(X.C['inst'],X.PL['inst']):
                for q in I.get(m,[]):
                    if math.hypot(q[0]-x,q[1]-y)<.7 and q[2]>-100: q[2]=-500.;ote+=1
        print('otes',n,ote)
X.ecris()
