#!/bin/bash
# controle.sh : deux passages depuis la meme map = meme fichier ; 3e passage sur le resultat = presque rien ; puis la mesure de l'equipe collisions (liens.py, sur une ligne droite)
cd "$(dirname "$0")"; m=$(md5sum < essai/pret/m2_jeu.json)
T=170 ./go.sh chemins.py essai/pret essai/data | grep -v tour; echo "== relance ci-dessus ; depuis le debut :"
./copie.sh; T=170 ./go.sh chemins.py essai/pret essai/data | tail -4; [ "$m" = "$(md5sum < essai/pret/m2_jeu.json)" ] && echo MEME FICHIER || echo DIFFERENT
sed 's#open(ICI+#open("essai/"+#g' ../collisions/liens.py > essai/liens2.py
PRET=essai/pret DATA=essai/data CARTE=essai/pret PYTHONPATH=../collisions T=100 ./go.sh essai/liens2.py | cut -c1-600
