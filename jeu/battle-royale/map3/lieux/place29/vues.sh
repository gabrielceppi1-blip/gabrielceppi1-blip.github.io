#!/bin/bash
# vues.sh image.jpg ["vue" …] : ciel, entree, rue ouest, rue de la poste, derriere la halle, rue du Lavoir, parvis et jardin, muret de la poste
cd "$(dirname "$0")"; export L=${L:-840} H=${H:-525}; o=$1; shift
[ $# = 0 ] && set -- "8,-112,72>8,-4,0,56" "8,-61,+1.7>8,0,+6,72" "-58,-39.5,+2.4>-38,-31,+0.3,75" "64,-44.5,+2.6>46,-36.5,+0.2,75" "-43,-55,+1.8>-18,-60,+0.8,75" "-34,-12.9,+1.8>-4,-3.5,+1,75" "4,37,+2.2>-20,51,+0.2,75" "37,-68,+3>44,-50,+0,75"
bash ../../place.sh python3 vue_sol.py $o "$@" 2>&1 | grep -v "GL Driver" | tail -5 | cut -c1-600
