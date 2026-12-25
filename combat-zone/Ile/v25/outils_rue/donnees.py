"""The data of the valley: plus21 by hard links, the houses placed (monts/sortie), the materials and the street objects."""
import os,json,shutil
S='/tmp/claude-0/s/676820219990/scratchpad/';D=S+'v22/rue/monts/donnees/';shutil.rmtree(D,ignore_errors=True);os.makedirs(D)
for f in os.listdir(S+'plus21'):os.link(S+'plus21/'+f,D+f)
def met(a,n):
    if os.path.exists(D+n):os.remove(D+n)
    os.link(a,D+n)
for P in(S+'v22/pret/',S+'v22/rue/sortie/'):
    for f in os.listdir(P):
        if f.endswith('.webp') or f in('plus_rue.json','plus_rue.bin'):met(P+f,f)
for f in os.listdir(S+'v22/rue/monts/sortie'):met(S+'v22/rue/monts/sortie/'+f,f)
print(len(os.listdir(D)),'fichiers',round(sum(os.path.getsize(D+f) for f in os.listdir(D))/1e6),'Mo')
