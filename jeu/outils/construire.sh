#!/bin/bash
# construire.sh [--attente [--interieurs]] : réunit jeu/<dossier>/code/*.js et fabrique le programme : jeu/sortie/m2.js, et m2.dev.js (lisible) pour les essais. sans_modes.py y laisse seulement le Battle Royale (--attente et --interieurs ne servent plus). Un nom de fichier est unique dans tout le jeu, les imports s'écrivent './nom.js'.
set -e; O=$(cd "$(dirname "$0")" && pwd); J=$(dirname "$O"); N="$O/node_modules"; T="$J/sortie/code"
[ -x "$N/.bin/esbuild" ] || (cd "$O" && npm install --no-audit --no-fund --silent)
L=$(ls "$J"/*/code/*.js | grep -vE '/(sortie|en-attente)/code/'); double=$(sed 's#.*/##' <<<"$L" | sort | uniq -d); [ -z "$double" ] || { echo "Même nom dans deux dossiers : $double"; exit 1; }
mkdir -p "$T"; find "$T" -name '*.js' -delete; cp $L "$T/"; python3 "$O/sans_modes.py" "$T"
export NODE_PATH="$N"; "$N/.bin/esbuild" "$T/jeu.js" --bundle --minify --format=iife --outfile="$J/sortie/m2.js" --log-level=warning --log-override:suspicious-logical-operator=silent &
"$N/.bin/esbuild" "$T/jeu.js" --bundle --format=iife --outfile="$J/sortie/m2.dev.js" --log-level=warning --log-override:suspicious-logical-operator=silent & wait -n; wait; md5sum "$J/sortie/m2.js"
