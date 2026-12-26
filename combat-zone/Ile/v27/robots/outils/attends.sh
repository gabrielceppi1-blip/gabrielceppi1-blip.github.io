#!/bin/bash
f=/tmp/claude-0/s/676820219990/scratchpad/v27/robots/log/$1.log; for((i=0;i<$2;i+=3));do grep -q '^FINI' $f 2>/dev/null && break; [ -n "$5" ] && grep -q "$5" $f && break; sleep 3; done; tail -${3:-20} $f | cut -c1-${4:-500}
