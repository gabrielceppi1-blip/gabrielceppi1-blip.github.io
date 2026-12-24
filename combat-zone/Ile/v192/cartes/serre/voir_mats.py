import sys; sys.path.insert(0,'/tmp/claude-0/s/676820219990/scratchpad/v192/outils')
from atelier import *
import atelier
packs(); J=atelier._MJ
for k in sorted(J):
    v=J[k]
    if any(w in k.lower() for w in ('bois','feuil','corde','jute','tissu','velours','cuir','tapis','drap','marbre','dor','laiton','papier','moquette','bronze','rideau','bache','ajour','cuivre','eau')) and not k.startswith(('M ','d_')): print(k,'|',v.get('couleur'),v.get('relief'),v.get('teinte'),v.get('metal'),v.get('rugosite'))
