# bash tout.sh : every piece with three hands, then the two pictures
cd /tmp/claude-0/s/676820219990/scratchpad/v18/meubles; PY=../../blender/env/bin/python; L=$($PY - 2>/dev/null <<'P'
import re
t=open('emballer.py').read();n=[l.split()[0] for l in re.search(r'for l in """(.*?)"""',t,re.S).group(1).replace('\n',';').split(';') if l.strip()]+re.findall(r'P\("(\w+)"',t)
print(' '.join(n)+' tapis')
P
); set -- $L; N=$#; for h in 0 1 2; do S=""; i=0; for x in $L; do [ $((i%3)) = $h ] && S="$S,$x"; i=$((i+1)); done; (SEUL=${S#,} PIECES=1 $PY emballer.py > piece$h.log 2>&1) & done; wait; $PY emballer.py > pages.log 2>&1; echo FINI $N $(date -u +%H:%M:%S) >> pages.log
