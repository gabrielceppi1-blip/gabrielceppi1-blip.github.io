#!/bin/bash
# dm_vues.sh : true pictures of both maps (one drawn page), in vues/
S=/tmp/claude-0/s/676820219990/scratchpad; D=$S/v26/deux_maps; cd $D/atelier; . ./moi.sh; O=log/vues.log; : > $O
SRC=${SRC:-$D}; cp $SRC/corr.json corr.json; cp $SRC/neuf/* neuf/; cp $D/outils/dm_photo.js essais/; grep -q '^window.CZ_VRAI' neuf/carte_essai.js || sed -i '1i window.CZ_VRAI=1;' neuf/carte_essai.js
bash $AT fermer >/dev/null; curl -s -m 2 http://127.0.0.1:$PORT/liste.json >/dev/null && { echo "port pris" >> $O; echo FINI >> $O; exit 1; }; exec 8>$S/v25/assemble.lock; flock -s 8; nice bash $S/v15/outils/refaire.sh $DOSSIER > log/refaire.txt 2>&1 || exit 1
GENRE=plein bash $AT ouvrir >> $O 8>&-; bash $AT neuf mode=rien ile=2 w=1280 h=720 2>&1 | tail -1 | cut -c1-200 >> $O; flock -u 8
python3 - "$AT" "$D" $QUOI <<'P' >> $O
import subprocess,sys,json,os
AT,D=sys.argv[1:3]
V={'fonderie':[['carte_fonderie',-14.4,9.6,14.2,2,5.9,-3,66],['f1',-13.5,6.65,13,2,6.5,-3,74],['f2',-2,6.65,12,-4,6.7,1,80],['f3',-1.2,6.65,-1.2,-9,5.9,-5.5,74],['f4',13.5,6.65,2.6,2,6.7,-8,78]],
   'moulin':[['carte_moulin',4.6,9.6,14.8,-5,6.5,0,64],['m1',.5,6.75,-10.8,.3,7.0,0,74],['m2',-7,6.65,-5.5,-12,5.8,1,80],['m3',21,6.65,13,8,6.4,4,76],['m4',-4,6.65,9.6,-10,7.7,-3,76]]}
CAT=os.environ.get('CAT','');EXTRA=[['cat1',0,66.5,14.5,0,60,0,58],['cat2',-7,63.2,9.5,-7,60.4,-2,62],['cat3',7,63.2,9.5,7,60.4,-2,62]] if CAT else []
if os.environ.get('VUES'): V={k:[v for v in L if v[0] in os.environ['VUES'].split(',')] for k,L in V.items()}
if len(sys.argv)>3: V={k:V[k] for k in sys.argv[3].split(',')}
def at(*a,t=600):
    r=subprocess.run(['timeout',str(t),'bash',AT,*a],capture_output=True,text=True);print(a[0],r.stdout[:2600],flush=True)
for k,L in V.items():
    at('run','essais/dm_photo.js','s=500','args='+json.dumps({'k':k,'cat':CAT.split(',') if CAT else None,'seul':1}))
    for n,*v in L+EXTRA: at('photo',f'{D}/vues/{os.environ.get("SOUS",".")}/{n}.jpg','vue='+','.join(map(str,v)))
P
bash $AT fermer >> $O; echo "FINI $(date -u +%H:%M:%S)" >> $O
