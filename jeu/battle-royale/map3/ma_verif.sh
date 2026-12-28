#!/bin/bash
# ma_verif.sh NOM LIEUX... : repose les lieux, prépare l'envoi à blanc, puis photos du chef (VUES dans vues_chef.txt) et test du butin, deux pages l'une après l'autre
S=/tmp/claude-0/s/676820219990/scratchpad; cd $S/equipes/final; N=$1; shift
python3 pose_lieux.py "$@" > jeu/sortie/$N.pose 2>&1 || { echo RATE; exit 1; }
PY=$S/blender/env/bin/python; A=$($PY points_vue.py etat/pret etat/data 2 pr_cabane pr_cabane2 pr_cabane3 pr_remorque pr_tracteur2 pr_bateau pr_etal tf_conteneur_bleu 2>/dev/null | tail -1)
echo "$A;$(cat vues_chef.txt)" > jeu/sortie/$N.vues
(cd jeu && bash outils/construire.sh --attente --interieurs) > jeu/sortie/$N.cons 2>&1
CZ_DEPOT=/home/user/gabrielceppi1-blip.github.io python3 jeu/outils/publier.py --normal --retirer ../place/donnees --liste fichiers.json 2>&1 | grep -v "^GARD" | tail -3 > jeu/sortie/$N.prep
mkdir -p jeu/sortie/$N; pkill -f "final/jeu/outils/serveur.py 8791"; rm -f jeu/sortie/refus.txt
bash $S/v25/tour.sh 11 env REDUIT=1 EQUIPE=v26/tout27 PORT=8791 VIDE= CHEF=1 PHOTO=$S/equipes/final/jeu/sortie/$N LARGE=1280 HAUT=720 HASH= VUES="$(cat jeu/sortie/$N.vues)" bash jeu/outils/essai.sh ${N}_v vues > jeu/sortie/${N}_v.out 2>&1
bash $S/v25/tour.sh 6 env EQUIPE=v26/tout27 PORT=8791 CHEF=1 HASH= LIEUX="TÔLE-FROIDE,BÉTON-FRAIS,PORT-ROUILLE,FORT-SILENCE" bash jeu/outils/essai.sh ${N}_b butin > jeu/sortie/${N}_b.out 2>&1
echo FINI
