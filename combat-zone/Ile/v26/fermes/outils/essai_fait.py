"""Writes atelier/essais/lieux_f.js: the loot, doors and places of our houses in front of the common test."""
import json
S='/tmp/claude-0/s/676820219990/scratchpad/';D=S+'v26/fermes/essai/data/';J=lambda n:json.load(open(D+n));pl=J('placements_2.json');bu=J('butin_2.json');po=J('portes_2.json')
INV=json.load(open(S+'v26/maisons/inventaire_v26.json'));PL=json.load(open(S+'v26/fermes/places.json'));L=[p['neuf'] for e in PL['ensembles'] for p in INV['ensembles'][e['e']]]+[e[0] for e in PL['echanges']]
H=[k for k in L if k.startswith('maison')]+['maison_val_01','maison_cha_01','maison_fer_01','maison_man_01','maison_ron_01','maison_gra_01']
open(S+'v26/fermes/atelier/essais/lieux_f.js','w').write('A={...A};A.tout='+json.dumps(L)+';A.butin='+json.dumps({k:bu[k] for k in H},separators=(',',':'))+';A.portes='+json.dumps({k:po[k] for k in H},separators=(',',':'))+';\n'+open(S+'v26/fermes/outils/lieux_f.js').read())
