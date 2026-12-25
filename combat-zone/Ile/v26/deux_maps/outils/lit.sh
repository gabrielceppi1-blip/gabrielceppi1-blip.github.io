#!/bin/bash
# lit.sh <log> : waits for a blind log (9 min at most), says what matters
cd /tmp/claude-0/s/676820219990/scratchpad/v26/deux_maps; for i in $(seq 1 56); do grep -q "^FINI" atelier/log/$1.log 2>/dev/null && break; sleep 10; done; date -u; free -m | sed -n 2p
grep "roue\|bief\|erreurs\|cases\|couverc\|pos.\|CONSOLE" atelier/log/$1.log | cut -c1-900; grep "^BON\|VOIR\|RAT\|NE PART" atelier/log/$1.log | cut -c1-240
python3 - $1 <<'P'
import json,collections,sys
P=collections.defaultdict(list)
for l in open('atelier/log/'+sys.argv[1]+'.log'):
    if l.startswith('MORTS'):P[l.split()[2]+' '+l.split()[1]]+=json.loads(l.split('; P ',1)[1])
for k,L in P.items():
    C=collections.Counter((x//5,y//5) for x,y in L).most_common(3);print(k,len(L),[(c,round(100*n/len(L))) for c,n in C])
P
