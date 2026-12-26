# bash dedans.sh <house> <samples> : the rooms, their light, the pack with the light in it
S=/tmp/claude-0/s/676820219990/scratchpad; O=$S/v22/maisons/outils; P=$S/blender/env/bin/python; cd $O
$P interieurs.py $1 2>&1 | grep -v "unknown material"; flock $S/v16/blender.lock $P cuire.py $1 $2 2>&1 | grep "LUMIERE\|MEUBLES\|Error\|error"; $P interieurs.py $1 2>&1 | grep -v "unknown material"
