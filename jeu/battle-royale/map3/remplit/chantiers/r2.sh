#!/bin/bash
E=/tmp/claude-0/s/676820219990/scratchpad/equipes
exec flock -w 300 $E/calcul.lock timeout 110 $E/../blender/env/bin/python "$@"
