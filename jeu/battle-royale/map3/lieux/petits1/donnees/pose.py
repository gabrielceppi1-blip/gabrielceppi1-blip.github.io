"""pose.py <pret> [data] [fichiers.json] : pose LE VIEUX MOULIN, LA BERGERIE et LE KIOSQUE, l'un apres l'autre (pose_un.py, variable PT). Se relance sans rien doubler."""
import subprocess,sys,os
d=os.path.dirname(os.path.abspath(__file__))
for q in('moulin','bergerie','kiosque'):
    r=subprocess.run([sys.executable,d+'/pose_un.py',*sys.argv[1:]],env=dict(os.environ,PT=q),cwd=d,capture_output=True,text=True);print(r.stdout[-700:].strip(),flush=True)
    if r.returncode: sys.exit('RATE '+q+' '+r.stderr[-900:])
