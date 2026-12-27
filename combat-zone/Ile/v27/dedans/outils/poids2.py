"""poids2.py : poids EXACT ajoute au site par les interieurs : fichiers de la map 2 du lien d'essai (m2d) contre ceux du livrable 1, plus le programme."""
import json,os
S='/tmp/claude-0/s/676820219990/scratchpad/web/'
def L(d):
    J=json.load(open(S+d+'/f/liste.json',encoding='utf8'))['f'];return {e[0]:(e[3],e[1]) for e in J if e[0].startswith(('m2','dd_','sapin27'))or(len(e)>6 and e[6]==1)},{e[3] for e in J}
a,A=L('v27_livrable1');b,B=L('m2d');sz=lambda d,h:os.path.getsize(S+d+'/f/'+h)
neuf={h:sz('m2d',h) for h in B-A};vieux={h:sz('v27_livrable1',h) for h in A-B if os.path.exists(S+'v27_livrable1/f/'+h)}
js=os.path.getsize(S+'m2d/m2.js')-os.path.getsize(S+'v27_livrable1/m2.js')
print('fichiers neufs %d : %.2f Mo ; plus utiles %d : %.2f Mo ; programme %+.2f Mo ; TOTAL %+.2f Mo'%(len(neuf),sum(neuf.values())/1e6,len(vieux),sum(vieux.values())/1e6,js/1e6,(sum(neuf.values())-sum(vieux.values())+js)/1e6))
