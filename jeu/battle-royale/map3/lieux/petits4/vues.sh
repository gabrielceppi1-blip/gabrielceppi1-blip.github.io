#!/bin/bash
# vues.sh NOM [cs tg] : les vues de chaque lieu dans la visionneuse -> essai/NOM_<lieu>.jpg
cd /tmp/claude-0/s/676820219990/scratchpad/equipes/petits4/donnees;n=$1;shift
declare -A V
V[cs]="-31,-34,29>2,-3,1,50;-17.8,13.6,1.7>5,-3,3.4,74;17.8,-8.6,1.7>2,-3,3.4,80;2.2,2.2,1.7>13.5,9.6,3.2,84;9.6,8.4,1.7>14,2.,2.,84"
V[tg]="-24,-38,27>-1,1,2.6,50;19.5,-17,1.7>-1.5,4.6,3.9,74;-17.2,-1.4,1.7>-1,-3,2.4,84;1.4,3.6,1.7>-14,8.4,4.4,84;12.5,-12.5,1.9>18.4,-7,1.9,56;-15.8,8.4,5.6>4,6.5,3.2,84"
for q in ${@:-cs tg};do PU=$q timeout 900 python3 vue_pk.py ${n}_$q "${V[$q]}" | cut -c1-500;done
