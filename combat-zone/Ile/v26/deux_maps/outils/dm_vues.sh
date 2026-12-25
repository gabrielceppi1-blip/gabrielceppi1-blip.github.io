#!/bin/bash
# dm_vues.sh : true pictures of both maps (one drawn page), in vues/
S=/tmp/claude-0/s/676820219990/scratchpad; D=$S/v26/deux_maps; cd $D/atelier; . ./moi.sh; O=log/vues.log; : > $O
cp $D/corr.json corr.json; cp $D/neuf/* neuf/; cp $D/outils/dm_photo.js essais/
bash $AT fermer >/dev/null; curl -s -m 2 http://127.0.0.1:$PORT/liste.json >/dev/null && { echo "port pris" >> $O; echo FINI >> $O; exit 1; }; exec 8>$S/v25/assemble.lock; flock -s 8; nice bash $S/v15/outils/refaire.sh $DOSSIER > log/refaire.txt 2>&1 || exit 1
PRIO=1 GENRE=plein bash $AT ouvrir >> $O 8>&-; bash $AT neuf mode=rien ile=2 w=640 h=360 2>&1 | tail -1 | cut -c1-200 >> $O; flock -u 8
python3 - "$AT" "$D" <<'P' >> $O
import subprocess,sys,json,os
AT,D=sys.argv[1:]
V={'fonderie':[['f_haut',9,27,21,0,4,0,52],['f_sol',-13.5,6.65,13,2,6.2,-3,74],['f_passerelle',0,9.65,4.6,-7,6.2,-5,76]],
   'moulin':[['m_haut',14,31,30,0,4,0,52],['m_roue',5.5,6.8,9.5,-1.5,6.6,-1,72],['m_scierie',17.5,6.7,1.5,8,6,7.5,76],['m_moulin',-7,6.65,-5.5,-12,5.8,1,80]]}
def at(*a,t=600):
    r=subprocess.run(['timeout',str(t),'bash',AT,*a],capture_output=True,text=True);print(a[0],r.stdout[:600],flush=True)
for k,L in V.items():
    at('run','essais/dm_photo.js','s=500','args='+json.dumps({'k':k}))
    for n,*v in L: at('photo',f'{D}/vues/{n}.jpg','vue='+','.join(map(str,v)))
P
bash $AT fermer >> $O; echo "FINI $(date -u +%H:%M:%S)" >> $O
