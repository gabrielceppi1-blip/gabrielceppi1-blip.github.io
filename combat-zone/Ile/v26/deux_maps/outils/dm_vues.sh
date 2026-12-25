#!/bin/bash
# dm_vues.sh : true pictures of both maps (one drawn page), in vues/
S=/tmp/claude-0/s/676820219990/scratchpad; D=$S/v26/deux_maps; cd $D/atelier; . ./moi.sh; O=log/vues.log; : > $O
cp $D/corr.json corr.json; cp $D/neuf/* neuf/; cp $D/outils/dm_photo.js essais/
bash $AT fermer >/dev/null; curl -s -m 2 http://127.0.0.1:$PORT/liste.json >/dev/null && { echo "port pris" >> $O; echo FINI >> $O; exit 1; }; exec 8>$S/v25/assemble.lock; flock -s 8; nice bash $S/v15/outils/refaire.sh $DOSSIER > log/refaire.txt 2>&1 || exit 1
GENRE=plein bash $AT ouvrir >> $O 8>&-; bash $AT neuf mode=rien ile=2 w=1280 h=720 2>&1 | tail -1 | cut -c1-200 >> $O; flock -u 8
python3 - "$AT" "$D" $QUOI <<'P' >> $O
import subprocess,sys,json,os
AT,D=sys.argv[1:3]
V={'fonderie':[['carte_fonderie',-14.4,9.6,14.2,2,5.9,-3,66],['f_coulee',-1.2,6.65,-1.2,-9,5.9,-5.5,74]],
   'moulin':[['carte_moulin',4.6,9.6,14.8,-5,6.5,0,64],['m_est',1.4,6.65,-8,-7,7.3,1,76],['m_pont',.5,6.75,-10.8,.3,7.0,0,74],['m_grenier',-15,9.65,-7.5,-8,8.6,5,82]]}
if len(sys.argv)>3: V={k:V[k] for k in sys.argv[3].split(',')}
def at(*a,t=600):
    r=subprocess.run(['timeout',str(t),'bash',AT,*a],capture_output=True,text=True);print(a[0],r.stdout[:600],flush=True)
for k,L in V.items():
    at('run','essais/dm_photo.js','s=500','args='+json.dumps({'k':k}))
    for n,*v in L: at('photo',f'{D}/vues/{n}.jpg','vue='+','.join(map(str,v)))
P
bash $AT fermer >> $O; echo "FINI $(date -u +%H:%M:%S)" >> $O
