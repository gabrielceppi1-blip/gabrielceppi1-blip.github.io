# bash controles.sh <work folder> <map…> : four at a time
T=$1; shift; cd "$(dirname "$0")"; printf "%s\n" "$@" | timeout 115 xargs -P 4 -n 1 /tmp/claude-0/s/676820219990/scratchpad/blender/env/bin/python controle_maps.py $T/avant.json $T/apres.json 2>&1 | grep -v "^ \|Trace" | cut -c1-300
