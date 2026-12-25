# bash tour.sh : the drawing, the true placing of the game, the edges of the road on the true ground, again the placing
cd "$(dirname "$0")"; T=/tmp/claude-0/s/631606274368/scratchpad; PY=/tmp/claude-0/s/676820219990/scratchpad/blender/env/bin/python; export FICHES=$T/fiches.json CODE13=$T/code13; L=..; I=../../..
rm -rf $T/code13; mkdir -p $T/code13; cp $I/v25/code/{cartes,carte_bus,carte_ville,decor_liste,liste_esc}.js $T/code13/
for p in 1 2; do python3 refaire13.py && cp $L/neuf/carte_bus.js $T/code13/ && PORTES=$I/v17/carte2/donnees/portes_2.json node plan.mjs $T/fiches.json $T/code13 ligne $T/apres.json 2>&1 | tail -3 | cut -c1-500
 [ $p = 1 ] && [ "$1" != vite ] && { (cd $I/v26/lieux/outils; SOL13=$T/apres.json SORTIE26=$(cd ../../ligne13/data; pwd) $PY - <<'P'
import sys, json; sys.argv = ["x"]
import batir26 as b, ligne13 as l
L = [k for k in l.PIECES]; json.dump([[k, round(v[1][0], 3), round(v[1][1], 3)] for k, v in l.BORDS.items()], open(b.b.SORTIE + "/bords.json", "w")); print(len(L), "pieces")
P
 L13P=$(SOL13=$T/apres.json $PY -c "import ligne13 as l; print(' '.join(l.PIECES))" 2>/dev/null | tail -1); echo $L13P | xargs -P4 -n8 env SOL13=$T/apres.json SORTIE26=$(cd ../../ligne13/data; pwd) $PY batir26.py 2>&1 | grep "RATE\|Error" | head -5); python3 fiches.py $T/fiches.json $T/mz/combat-zone/Ile/v26/maisons/pret; }
done
