"""pose.py <pret> [data] [fichiers.json] : pose les trois reperes, l'un apres l'autre (pose1.py, RP=aq, ob, ci). Se relance sans rien doubler."""
import os,sys,subprocess
D=os.path.dirname(os.path.abspath(__file__))
for s in('aq','ob','ci'):
    r=subprocess.run([sys.executable,D+'/pose1.py',*sys.argv[1:]],env=dict(os.environ,RP=s))
    if r.returncode: sys.exit('RATE '+s)
