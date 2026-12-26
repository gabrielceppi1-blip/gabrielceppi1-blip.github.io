# bash file_lumieres.sh <samples> kind… : the lights of these houses, one after the other
cd /tmp/claude-0/s/676820219990/scratchpad/v18; n=$1; shift; for k in "$@"; do echo "$k $( { time FILS=${FILS:-3} bash outils/cuire.sh $k $n; } 2>&1 | grep "LUM\|real\|Error\|SANS\|older" | cut -c1-120 | tr '\n' ' ')"; done; echo FINI $(date -u +%H:%M:%S)
