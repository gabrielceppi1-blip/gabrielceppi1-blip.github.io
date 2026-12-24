# bash serie.sh <n at a time> <pieces…> : full quality, then the walk
cd /tmp/claude-0/s/676820219990/scratchpad/v25/industrie; k=$1; shift
printf "%s\n" "$@" | xargs -P $k -I{} sh -c "nice -n 5 timeout 600 ../../blender/env/bin/python outils/batir.py {} > log/f_{}.txt 2>&1"
for n in "$@"; do grep -h "FAIT\|RATE" -A6 log/f_$n.txt | grep -v "rror load" | cut -c1-330; done
nice -n 5 ../../blender/env/bin/python outils/marche.py "$@" 2>&1 | grep -v "rror load" | cut -c1-330
