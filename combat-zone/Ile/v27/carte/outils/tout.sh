#!/bin/bash
# tout.sh : the whole island again (1 minute): models, ways, ground, things, far houses, match, views. No page.
cd /tmp/claude-0/s/676820219990/scratchpad/v27/carte && python3 -B outils/patche.py && python3 -B outils/fiches.py && node outils/batir.mjs > outils/log/batir.log 2>&1 && node outils/assise.mjs && python3 -B outils/lointain.py && python3 -B outils/tertre.py && python3 -B outils/extrait.py && node outils/jeu.mjs > outils/log/jeu.log && node outils/vues.mjs && python3 -B outils/mini.py && nice python3 -B outils/charge.py; tail -1 outils/log/batir.log | cut -c1-400
