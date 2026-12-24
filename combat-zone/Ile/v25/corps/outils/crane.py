"""crane.py : where hair and beard grow on each head -> garde/crane_<s>.json (per point of the mesh)"""
import sys; sys.path.insert(0,'/tmp/claude-0/s/676820219990/scratchpad/v25/corps/outils')
import mh,perso,numpy as np,json
for s in 'hf':
    V=np.load(mh.C+f'sortie/base_{s}.npz')['V'];J=mh.joints(V);J['yeux']=(V[mh.CUBE['joint-l-eye']].mean(0)+V[mh.CUBE['joint-r-eye']].mean(0))/2;a=perso.poils(V,J,0);b=np.clip(perso.poils(V,J,1.)-a,0,1);json.dump(dict(poil=a.round(3).tolist(),barbe=b.round(3).tolist()),open(mh.C+f'garde/crane_{s}.json','w'));print(s,a.max(),b.max())
