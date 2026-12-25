#!/bin/bash
# file.sh '<line>' … : runs the lines one after the other, detached; the file monts/log/file.fini appears at the end
cd /tmp/claude-0/s/676820219990/scratchpad/v22/rue; rm -f monts/log/file.fini
for l in "$@"; do bash -c "$l"; done; echo TOUT > monts/log/file.fini
