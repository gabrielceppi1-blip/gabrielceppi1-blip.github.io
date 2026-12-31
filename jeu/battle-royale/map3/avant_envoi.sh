#!/bin/bash
# avant_envoi.sh NOM ÉTAPE... : les essais du programme et de la map exacts, un par un, avec un seul Blender à côté (mémoire). Étapes : visite, vues, butin, br59 (avec bots et zone : CZ_VISITE=false)
S=/tmp/claude-0/s/676820219990/scratchpad; cd $S/equipes/final; N=$1; shift; mkdir -p jeu/sortie/$N; exec 6>>$S/v16/blender2.lock; flock 6
# assez de mémoire pour une page (3 Go de libre en plus de ses 5)
for e in "$@"; do AV=; [ $e = br59 ] && AV='window.CZ_VISITE=false'; V=; [ $e = br59 ] && V=1
 bash $S/v25/tour.sh 7 env EQUIPE=v26/tout27 PORT=8791 VIDE=$V CHEF=1 MODE=trio AVANT="$AV" PHOTO=$S/equipes/final/jeu/sortie/$N LARGE=1280 HAUT=720 HASH= LIEUX="$LIEUX" VUES="$(cat jeu/sortie/$N.vues 2>/dev/null)" bash jeu/outils/essai.sh ${N}_$e $e 6>&- > jeu/sortie/${N}_$e.out 2>&1; echo "== $e $(date +%H:%M) $(grep -c 'PAGE MORTE' jeu/sortie/${N}_$e.log) page morte ; $(grep 'ERREURS' jeu/sortie/${N}_$e.log | tail -1 | cut -c1-200)"; done
