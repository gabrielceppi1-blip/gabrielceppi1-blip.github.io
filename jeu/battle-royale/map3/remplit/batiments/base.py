"""base.py : map de depart de la cuisson = la derniere map du chef (final/etat) SANS nos objets d'avant -> essai/pret, essai/data, connus.json. A relancer avant tout.sh quand le chef a refait la map."""
import json,sys
F='/tmp/claude-0/s/676820219990/scratchpad/equipes/final/etat/';ICI='/tmp/claude-0/s/676820219990/scratchpad/equipes/remplit/batiments/'
C=json.load(open(F+'pret/m2_carte.json'));D=json.load(open(F+'data/m2_placements.json'));O=set()
for f in sys.argv[1:] or ['poses.json','essai/poses_avant.json']:
    for _,L in json.load(open(ICI+f)):
        for _,o in L: O|={(m[0].split('@')[0],round(m[1],1),round(m[2],1),round(m[3],1)) for m in o}
def nous(n,q): return any((n,round(q[0]+a,1),round(q[1]+b,1),round(q[2]+c,1)) in O for a in(0,.01,-.01) for b in(0,.01,-.01) for c in(0,.02,-.02))
ote=0
for I in(C['inst'],D.get('inst') or {}):
    for n in list(I):
        g=[q for q in I[n] if not nous(n,q)];ote+=len(I[n])-len(g);I[n]=g
C['inst']={n:l for n,l in C['inst'].items() if l}
json.dump(C,open(ICI+'essai/pret/m2_carte.json','w'));json.dump(D,open(ICI+'essai/data/m2_placements.json','w'));json.dump({n:[[round(q[0],1),round(q[1],1)] for q in l] for n,l in C['inst'].items()},open(ICI+'connus.json','w'),separators=(',',':'));print('otes',ote,'(2 listes)')
