# bash cuisson26.sh <samples> <house…> : the light of the rooms one house at a time (four threads), then the join, the controls, the delivery in v26/maisons/pret. Log: v22/maisons/log/cuisson26.txt
S=/tmp/claude-0/s/676820219990/scratchpad; O=$(cd "$(dirname "$0")" && pwd); P=$S/blender/env/bin/python; D=$O/../pret; M=$S/v22/maisons; SPP=$1; shift; cd $S; mkdir -p $D
for n in "$@"; do t=$(date +%s); FILS=4 SPP_MAX=96 timeout 900 $P $O/cuire26.py $n $SPP 2>&1 | grep "LUMIERE\|Error" | cut -c1-90 > $M/log/k_$n.txt; timeout 200 $P $O/batir26.py lum $n >> $M/log/k_$n.txt 2>&1
 c=$($P $O/controle26.py $n 2>/dev/null); w=$($P $M/outils/marche.py $n 2>/dev/null | grep -c "all doors walked through"); cp $M/sortie/$n.bin $M/sortie/$n.json $D/; cp $M/sortie/lum_$n.webp $D/
 echo "$(date -u +%H:%M) $(($(date +%s) - t))s walk $w | $(echo "$c" | cut -c1-260) | $(head -1 $M/log/k_$n.txt)" >> $M/log/cuisson26.txt; done; echo FINI >> $M/log/cuisson26.txt
