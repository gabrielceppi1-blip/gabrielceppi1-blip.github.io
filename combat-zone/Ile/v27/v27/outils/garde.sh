#!/bin/bash
# garde.sh : met de côté le lien d'essai qui marche (liens durs, rien de plus sur le disque) → S/web/v27_garde ; le programme et ses sources dans garde/
S=/tmp/claude-0/s/676820219990/scratchpad; cd $S/web || exit 1; rm -rf ./v27_garde; cp -al v27 v27_garde; cd $S/v27/v27; rm -rf garde/neuf garde/multi_neuf garde/outils; cp -r neuf multi_neuf outils garde/; cp corr*.json rendu_retouches.json m2.min.js garde/; date -u +%H:%M > garde/QUAND; du -sh garde | cut -f1
