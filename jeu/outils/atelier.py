"""atelier.py : remet en place l'atelier de Montambre 2 (données de l'île : bâtiments, placements, murs) au chemin que ses outils attendent, à partir de fichiers/. Ensuite : python3 $S/v27/v27/outils/donnees_m2.py"""
import json,os,shutil
import fichiers as FI
S='/tmp/claude-0/s/676820219990/scratchpad/'
FI.prendre('atelier');A=FI.R+'fichiers/atelier/';J=json.load(open(A+'atelier.json'));n=0
for d in sorted({FI.OU[x] for x in J['du_jeu'].values()}): FI.prendre(d)
def pose(r,b):
    global n
    if not os.path.exists(S+r): os.makedirs(os.path.dirname(S+r),exist_ok=True);open(S+r,'wb').write(b);n+=1
for a,_,F in os.walk(A+'S'):
    for f in F:
        r=os.path.relpath(a+'/'+f,A+'S')
        if '.part' not in f: pose(r,open(a+'/'+f,'rb').read())
for r in J['morceaux']:
    b=b'';k=0
    while os.path.exists(A+'S/'+r+'.part%d'%k): b+=open(A+'S/'+r+'.part%d'%k,'rb').read();k+=1
    pose(r,b)
for r,x in J['du_jeu'].items(): pose(r,FI.octets(x))
print(n,'fichiers posés dans',S)
