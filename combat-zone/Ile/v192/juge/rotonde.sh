# the whole of the last touches on rotonde, from what the builder handed in
cd /tmp/claude-0/s/676820219990/scratchpad/v192; python3 - <<'Q'
import json,os
p='/tmp/claude-0/s/676820219990/scratchpad/v192/cartes/rotonde/sortie/plus_esc_rotonde.json';J=json.load(open(p));J['parts']=json.load(open('/tmp/claude-0/s/676820219990/scratchpad/v192/juge/avant/rotonde/plus_esc_rotonde.json'))['parts'];open(p+'.n','w').write(json.dumps(J,separators=(',',':')));os.rename(p+'.n',p)
Q
nice python3 juge/leve.py rotonde 1.4 .50 .17 && nice python3 juge/retouche_formes.py rotonde
