"""noms.py : les outils de VERTIGE relus avec les noms de l'hopital (vt_ gardes : haies, bacs, bancs, lampadaires ; sf_ : ce qui est a nous)"""
import re
S='/tmp/claude-0/s/676820219990/scratchpad/equipes/'
MIENS='bus2 bus camionnette2 camionnette camion_glace colonne2 colonne totem haut etals mur2b mur2 mur3b mur3 claustra2 claustra chantier2 chantier affiche4'.split()
def lire(f):
    t=open(S+'hopital29/donnees/vt/'+f,encoding='utf8').read()
    for n in MIENS: t=re.sub(r"\bvt_%s\b"%n,'sf_'+n,t)
    t=t.replace("'VERTIGE'","'SANG-FROID'").replace('equipes/vertige/donnees','equipes/hopital29/donnees').replace('equipes/vertige/pylib','equipes/hopital29/pylib').replace("S+'equipes/vertige/'","S+'equipes/hopital29/'").replace('scratchpad/equipes/vertige/','scratchpad/equipes/hopital29/').replace('plan_vt','plan_sf').replace('lieu_vt','lieu_sf').replace('entrepot_vt_','entrepot_sf_').replace('ajouts_vt','ajouts_sf').replace('bots_vt','bots_sf').replace('avant_vt','avant_sf').replace('coffres_vt','coffres_sf').replace('vt_loin_marque','sf_loin_marque')
    return t
