#!/bin/bash
cd /tmp/claude-0/s/676820219990/scratchpad/v192; NODE_PATH=/opt/node22/lib/node_modules timeout ${T:-98} node outils/banc/banc.cjs "$@" 2>&1 | tail -12; date -u +%T
