"""pose.py <pret> <data> : le remplissage, apres voies/pose_neuf.py. Chaque equipe a remplit/<nom>/pose_<nom>.py avec def pose(X)."""
import sys,importlib.util,os,time;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)));from outil import *
t=time.time();X=Map(*sys.argv[1:3]);seuls=os.environ.get('SEULS','montagnes,routes,foret,lieux').split(',')
for n in seuls:
    f=os.path.join(os.path.dirname(os.path.abspath(__file__)),n,'pose_%s.py'%n)
    if not os.path.exists(f): continue
    a=len(X.neufs);b=len(X.refus);sp=importlib.util.spec_from_file_location(n,f);m=importlib.util.module_from_spec(sp);sys.path.insert(0,os.path.dirname(f));sp.loader.exec_module(m);m.pose(X);print('==',n,len(X.neufs)-a,'objets poses,',len(X.refus)-b,'refuses',round(time.time()-t,1),'s')
X.ecris()
