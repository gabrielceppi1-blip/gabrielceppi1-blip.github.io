import json,sys
J='/tmp/claude-0/s/676820219990/scratchpad/v27/tir/log/';A=json.load(open(J+'avant.json'));B=json.load(open(J+(sys.argv[1] if len(sys.argv)>1 else 'apres')+'.json'));b={o['n']:o for o in B['armes']}
print('arme | entre sort zoom | saut° | oeil au départ des balles° | haut° | 250 ms après | 800 ms | éclair [force,images] | croix repos/tir | clic tôt')
for o in A['armes']:
    q=b[o['n']];f=lambda k:f"{o.get(k)}→{q.get(k)}"
    print(o['n'][:12],'|',f('entre'),f('sort'),q.get('zoom'),'|',f('saut'),'|',f('avant'),'|',f('haut'),'|',f('apres250'),'|',f('apres800'),'|',o['eclair'],q['eclair'],'|',q['croix'],o['croixtir'],q['croixtir'],'|',f('tot') if 'tot' in q else '','| pas',f('pas'))
print(A['M'],B['M'])
