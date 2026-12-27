#!/bin/bash
# attends.sh <nom> <s> : waits for the last line of a journal, then shows its end
f=/tmp/claude-0/s/676820219990/scratchpad/v27/fluide/log/$1; for((i=0;i<$2;i+=3));do grep -q '^FINI' $f 2>/dev/null && break; sleep 3; done; tail -${3:-30} $f | cut -c1-${4:-420}
