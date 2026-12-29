"""pose.py <pret> <data> : relais pour final/pose_lieux.py (chef, 29 dec.) : lance ../pose.py puis inscrit les images neuves des routes dans data/fichiers.json"""
import sys,subprocess,os,json,glob
H=os.path.dirname(os.path.dirname(os.path.abspath(__file__)));P,D=[a.rstrip('/')+'/' for a in sys.argv[1:3]]
r=subprocess.run([sys.executable,H+'/pose.py',P],env={**os.environ,'PLACES':H+'/places.json'});assert r.returncode==0
f=D+'fichiers.json';L=json.load(open(f));V={x[0] for x in L};n=[g for g in sorted(glob.glob(P+'sol_bitume_*')+glob.glob(P+'rt_marques_*')) if os.path.basename(g) not in V]
L+=[[os.path.basename(g),g,os.path.getsize(g)] for g in n];json.dump(L,open(f,'w'),ensure_ascii=False);print('ROUTES : images inscrites',[os.path.basename(g) for g in n])
