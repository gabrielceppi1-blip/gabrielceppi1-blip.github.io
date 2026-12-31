import sys,json;E='/tmp/claude-0/s/676820219990/scratchpad/equipes/';sys.path[:0]=[E+'voies',E+'train',E+'voies/neuf'];import terrain as TT
P=E+'remplit/gares4/essai/pret/';W=json.load(open(P+'m2_reseau.json'))['W'];W=sorted(W,key=lambda w:w['nom']!='RAIL');TT.murs(P,{},W)
