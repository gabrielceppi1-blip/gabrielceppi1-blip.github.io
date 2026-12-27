#!/bin/bash
# construire.sh : réunit jeu/*/code/*.js et en fait le programme du jeu : jeu/sortie/m2.js (et m2.dev.js, lisible, pour les essais). Le nom d'un fichier est unique dans tout le jeu, les imports s'écrivent './nom.js' quel que soit le dossier.
set -e; O=$(cd "$(dirname "$0")" && pwd); J=$(dirname "$O"); N="$O/node_modules"; T="$J/sortie/code"
[ -x "$N/.bin/esbuild" ] || (cd "$O" && npm install --no-audit --no-fund --silent)
double=$(ls "$J"/*/code/*.js | sed 's#.*/##' | sort | uniq -d); [ -z "$double" ] || { echo "Même nom dans deux dossiers : $double"; exit 1; }
mkdir -p "$T"; find "$T" -name '*.js' -delete; cp "$J"/*/code/*.js "$T/"
export NODE_PATH="$N"
"$N/.bin/esbuild" "$T/jeu.js" --bundle --minify --format=iife --outfile="$J/sortie/m2.js" --log-level=warning
"$N/.bin/esbuild" "$T/jeu.js" --bundle --format=iife --outfile="$J/sortie/m2.dev.js" --log-level=warning
md5sum "$J/sortie/m2.js"
