# bash cuisson_petits.sh <samples> <maison_pet_…> : full shell, light of the rooms, join, controls, delivery in ../pret. Log: v22/maisons/log/cuisson_pet.txt
S=/tmp/claude-0/s/676820219990/scratchpad; O=$(cd "$(dirname "$0")" && pwd); P=$S/blender/env/bin/python; M=$S/v22/maisons; SPP=$1; shift; cd $S
printf "%s\n" "$@" | xargs -P 3 -I{} sh -c "timeout 300 $P $O/petits.py {} > $M/log/pp_{}.txt 2>&1"
for n in "$@"; do case $n in maison_*) FILS=4 SPP_MAX=96 timeout 900 $P $O/../../maisons/outils/cuire26.py $n $SPP 2>&1 | grep "LUMIERE\|Error" | cut -c1-90 > $M/log/k_$n.txt; timeout 200 $P $O/petits.py lum $n >> $M/log/k_$n.txt 2>&1; cp $M/sortie/lum_$n.webp $O/../pret/;; esac
 c=$($P $O/../../maisons/outils/controle26.py $n 2>/dev/null); cp $M/sortie/$n.bin $M/sortie/$n.json $O/../pret/; echo "$(date -u +%H:%M) $(echo "$c" | cut -c1-240) | $(head -1 $M/log/k_$n.txt 2>/dev/null)" >> $M/log/cuisson_pet.txt; done; echo FINI >> $M/log/cuisson_pet.txt
