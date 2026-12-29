#!/bin/bash
# vues.sh NOM [ci an tr] : six vues par lieu dans la visionneuse -> essai/NOM_<lieu>.jpg
cd /tmp/claude-0/s/676820219990/scratchpad/equipes/petits2/donnees;n=$1;shift
declare -A V
V[ci]="-30,-27,27>-1,0,4.6,50;-17,-7.2,1.7>-1.5,1.5,7.4,74;-5.9,1.3,1.7>-2,6.5,3.9,80;6.7,-10.1,1.7>10,-5.4,1.3,80"
V[an]="-33,-24,30>5,0,5,56;-21,11.5,1.7>2,-4,5.5,66;-11.5,-11,1.7>-1,-4.4,4.4,75;-3.9,-.2,1.7>-2.4,-4.5,1.3,80"
V[tr]="-31,-26,27>-2,0,3,50;-20.5,-1.5,1.7>-6,5.6,5.2,68;-1.6,3.2,5.3>-11,7,2.2,80;-20,-12.6,1.7>-6,3,4.,66"
for q in ${@:-ci an tr};do PU=$q timeout 900 python3 vue_pu.py ${n}_$q "${V[$q]}" | cut -c1-500;done
