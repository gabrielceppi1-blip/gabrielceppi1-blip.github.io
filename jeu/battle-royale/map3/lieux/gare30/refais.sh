#!/bin/bash
# refais.sh : verification, pose sur la copie, essais « rien ne flotte », lien du jeu
S=/tmp/claude-0/s/676820219990/scratchpad;Q=$S/equipes;PY=$S/blender/env/bin/python;cd $Q/gare30/donnees
$PY verifie_gm.py ../essai/pret ${MODE:-pose} > verif.log 2>&1; grep -a "PAR ZONE\|VUES\|Error\|BOTS\|ABRI" verif.log | cut -c1-330; $PY preuve_rail.py ../essai/pret 2>&1 | grep -a "GENE" | cut -c1-120
python3 pose_essai.py gare 2>&1 | grep -a "GARE\|RAT\|Error" | cut -c1-300; $PY $Q/final/flotte.py ../essai/etat/pret GARE-MINUIT > ../essai/flotte.log 2>&1; grep "^FLOTTE\|^VIDE" ../essai/flotte.log | cut -c1-600; python3 preuve_roues.py ../essai/etat/pret; pgrep -f 'page.cjs http://127.0.0.1:8826' >/dev/null && { echo 'ESSAI EN COURS : lien non refait'; exit; }; python3 lien_essai.py ../essai/fichiers.json | cut -c1-60
