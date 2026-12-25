# bash cuire.sh <kind> [samples] : the plan, its light, the pack with the light in it
cd /tmp/claude-0/s/676820219990/scratchpad/v18; python3 plans/$1.py > cuisson/$1.log 2>&1 || { tail -5 cuisson/$1.log; exit 1; }; ../blender/env/bin/python outils/cuire.py $1 $2 2>&1 | grep "LUMIERE\|MEUBLES\|Error\|error" ; python3 plans/$1.py
