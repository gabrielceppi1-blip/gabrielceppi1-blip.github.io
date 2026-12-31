"""pose.py <dossier pret> [dossier data] : pose LA CITERNE, L'ANTENNE et LE TRANSFO, l'un apres l'autre (pose_un.py). Se relance sans rien doubler ; prend tout seul le python de Blender."""
import os,subprocess,sys
I=os.path.dirname(os.path.abspath(__file__));PY='/tmp/claude-0/s/676820219990/scratchpad/blender/env/bin/python'
for q in('ci','an','tr'):
    r=subprocess.run([PY,I+'/pose_un.py',*[os.path.abspath(a) for a in sys.argv[1:]]],env={**os.environ,'PU':q},cwd=I,capture_output=True,text=True);print((r.stdout[-420:]+r.stderr[-900:]).strip(),flush=True)
    if r.returncode: sys.exit('RATE '+q)
