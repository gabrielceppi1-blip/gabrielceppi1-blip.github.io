#!/bin/bash
# monte.sh : essai/pret deja pose -> essai/data -> jeu3/sortie/lien (programme du chef)
cd "$(dirname "$0")"; set -e; python3 data_vt.py; python3 ../jeu3/outils/lien_essai.py ../essai/fichiers.json | cut -c1-600
