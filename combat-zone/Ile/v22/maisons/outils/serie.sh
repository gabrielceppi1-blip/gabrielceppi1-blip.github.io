# bash serie.sh <vite|plein> <house…> : builds them three at a time, then the walk; short report
cd /tmp/claude-0/s/676820219990/scratchpad; m=$1; shift; [ $m = plein ] && m=""; printf "%s\n" "$@" | xargs -P 3 -I{} sh -c "timeout 400 blender/env/bin/python v22/maisons/outils/bati.py $m {} > v22/maisons/log/b_{}.txt 2>&1"
for n in "$@"; do grep -h -A9 "^RATE" v22/maisons/log/b_$n.txt | tail -4 | cut -c1-260; grep -h "^FAIT" v22/maisons/log/b_$n.txt | cut -c1-230; grep -h "^ !" v22/maisons/log/b_$n.txt | grep -v "no light\|older than\|out of reach" | cut -c1-140; done
blender/env/bin/python v22/maisons/outils/marche.py "$@" 2>&1 | grep -v "Error loading" | cut -c1-260
