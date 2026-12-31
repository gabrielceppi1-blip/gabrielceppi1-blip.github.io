"""flotte_scenes.py : flotte.py du depot autour de chaque scene main, avec le sol des cours aplanies. python flotte_scenes.py [nom...]"""
import sys,os,io,json,contextlib,re,numpy as np
from pose_scenes import *
from outil import Map
F=open('/home/user/gabrielceppi1-blip.github.io/jeu/battle-royale/map3/flotte.py').read();X=Map(ICI+'essai/pret',ICI+'essai/data')
J=json.load(open(ICI+'sites.json'))
for s in J:
    if s.get('cour'): aplat(X.H,s['cour'])
F=F.replace("H,_=lis_sol(PR+'m2_sol.bin.gz',C)","H=SOL").replace('cache=True','').replace("glob.glob(S+'*/pret/*.json')","glob.glob(S+'*/pret/*.json')+glob.glob(S+'remplit/modeles/pret/*.json')").replace('T=np.concatenate(T);K','print(len(KIT),len(IN),PR,X0,Y0,RA);T=np.concatenate(T);K');assert 'H=SOL' in F and 'modeles/pret' in F
for s in J:
    if not s.get('main') or sys.argv[1:] and s['nom'] not in sys.argv[1:]: continue
    b=io.StringIO();sys_=sys.argv;sys.argv=['flotte',ICI+'essai/pret','%s,%s'%(s['x'],s['y']),'17']
    print("objets",sum(abs(q[0]-s["x"])<17 and abs(q[1]-s["y"])<17 for l in X.C["inst"].values() for q in l),end=" ") if 0 else None
    try:
        with contextlib.redirect_stdout(b): exec(compile(F,'flotte','exec'),dict(__name__='f',SOL=X.H))
    except Exception as e: print('ERREUR',repr(e)[:150])
    sys.argv=sys_;print('#',s['nom'],b.getvalue().strip()[:520].replace('\n',' / '),flush=True)
