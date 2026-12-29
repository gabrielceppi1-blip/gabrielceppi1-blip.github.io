"""pose.py <pret> [data] [fichiers.json] : pose LE PONT CASSE, LE POTAGER et LES TUYAUX, l'un apres l'autre (pose_un.py, variable PV). Se relance sans rien doubler."""
import subprocess,sys,os
d=os.path.dirname(os.path.abspath(__file__))
for q in('pont','potager','tuyaux'):
    r=subprocess.run([sys.executable,d+'/pose_un.py',*sys.argv[1:]],env=dict(os.environ,PV=q),cwd=d,capture_output=True,text=True);print(r.stdout[-700:].strip(),flush=True)
    if r.returncode: sys.exit('RATE '+q+' '+r.stderr[-900:])
