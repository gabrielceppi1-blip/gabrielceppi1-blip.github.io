#!/bin/bash
# essai.sh : the whole V2.6 of the day assembled with « fermes » in v26/fermes/essai/{code,data} (hard links for the data), by a copy of the assembler that has our line. Nothing is written elsewhere.
S=/tmp/claude-0/s/676820219990/scratchpad; cd $S/v26/fermes; mkdir -p essai
python3 - <<'P'
S='/tmp/claude-0/s/676820219990/scratchpad/';t=open(S+'v26/assemble26.py',encoding='utf8').read()
L=" 'fermes':P('fermes',data=[],outil=['python3',V+'fermes/fermes.py','seulement=data']),\n"
if "'fermes':" not in t:t=t.replace(" 'ligne13':P('ligne13'),",L+" 'ligne13':P('ligne13'),",1)
for a in('lots26.json','rapport26.txt','assemble26.lock'):t=t.replace("V+'"+a+"'","V+'fermes/essai/"+a+"'")
open(S+'v26/fermes/outils/assemble_essai.py','w',encoding='utf8').write("# Copy of v26/assemble26.py for our trials only (essai.sh): writes in v26/fermes/essai/.\n"+t)
P
python3 outils/assemble_essai.py avec=fermes out=fermes/essai/code data=v26/fermes/essai/data
