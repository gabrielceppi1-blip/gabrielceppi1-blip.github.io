#!/bin/bash
# py.sh <script> <args…> : Blender's Python under the shared lock, 2 threads, low priority
S=/tmp/claude-0/s/676820219990/scratchpad; export PYTHONDONTWRITEBYTECODE=1 OMP_NUM_THREADS=2 OPENBLAS_NUM_THREADS=2; exec flock $S/v16/blender.lock nice -n 6 taskset -c 2,3 $S/blender/env/bin/python "$@" 2>&1 | grep -vE "rror load|^Fra:|Saved:|^Time|^$|Read new|Info:"
