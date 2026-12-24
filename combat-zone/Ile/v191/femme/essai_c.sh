#!/bin/bash
# bash essai_c.sh script.js [args] : a blind page with what corps hands in AND what I hand in (folder t/, port 9434). VUE=leger: tiny pictures; GARDE=1: leaves it open
F=/tmp/claude-0/s/676820219990/scratchpad/v191/femme; C=$F/../corps; T=$F/t; mkdir -p $T/log; ln -sfn $F/essais $T/essais; ln -sfn $F/vues $T/vues
cd $F; python3 monte.py; rm -rf $T/Ile; cp -r IleC $T/Ile
rm -rf $T/f; cp -rl $F/f $T/f; for n in $(ls $C/f | grep -v " "); do [ "$(stat -c %h $C/f/$n)" -lt 5 ] && ln -f $C/f/$n $T/f/$n; done; rm -f $T/f/*.x $T/f/*.x.webp; for n in $(ls $F/f | grep -E "femme|banquise|eclipse|louve"); do ln -f $F/f/$n $T/f/$n; done
python3 -c "f='$T/Ile/page.html'; t=open(f,encoding='utf8').read(); open(f,'w',encoding='utf8').write(t.replace('<script>','<script>window.CZ_PRUDENT=1</script><script>',1))"
export DOSSIER=$T PORT=9434; AT=/tmp/claude-0/s/676820219990/scratchpad/v17/outils/m2/at_libre.sh; cd $T
bash $AT fermer >/dev/null; GENRE=${VUE:-aveugle} bash $AT ouvrir > /dev/null; bash $AT neuf mode=rien ile=2 ${TAILLE:-w=1280 h=720} 2>&1 | tail -5 | cut -c1-900
S=$1; shift; [ -n "$S" ] && timeout 175 bash $AT run essais/$S s=160 "$@" 2>&1 | cut -c1-6000
[ -z "$GARDE" ] && bash $AT fermer; echo FINI $(date -u +%H:%M:%S)
