"""python3 garde.py : the code of the 1.9.2 (plans of the maps, tools, screens) kept in the repository. Never ref/ (the films of the player)."""
import os, shutil
N='/tmp/claude-0/s/676820219990/scratchpad/v192/';R='/home/user/gabrielceppi1-blip.github.io/combat-zone/Ile/v192/'
OK=('.py','.sh','.js','.cjs','.json','.md','.txt','.html');shutil.rmtree(R,ignore_errors=True)
for d,D,F in os.walk(N):
    r=os.path.relpath(d,N);D[:]=[x for x in D if x not in('ref','f','Ile','Essai','Plan','vues','log','tmp','__pycache__','node_modules','sortie','images','tex','modeles','Tout','fini','vrai','essai','essai2','ardoisiere','echouage') and not os.path.islink(d+'/'+x)]
    for f in F:
        p=d+'/'+f
        if os.path.islink(p) or not f.endswith(OK) or f.startswith('_') or f=='MESSAGE.txt' or os.path.getsize(p)>300000: continue
        q=R+os.path.normpath(r+'/'+f);os.makedirs(os.path.dirname(q),exist_ok=True);shutil.copy(p,q)
