"""prend_bois.py : photos CC0 de Poly Haven (couleur, relief, rugosite) en 2k -> essai/ph/"""
import json,subprocess
O='/tmp/claude-0/s/676820219990/scratchpad/equipes/hameau/essai/ph/'
g=lambda u:subprocess.run(['curl','-s',u],capture_output=True).stdout
for n in('wood_planks_dirt','raw_plank_wall','brown_planks_08','weathered_brown_planks','roof_slates_03','roof_slates_02','old_stone_wall','broken_wall','wood_planks'):
    d=json.loads(g('https://api.polyhaven.com/files/'+n))
    for k,c in(('Diffuse','col'),('nor_gl','nor'),('arm','arm')):
        if k in d: b=g(d[k]['2k']['jpg']['url']);open(O+n+'_'+c+'.jpg','wb').write(b);print(n,c,len(b)//1000,end=' ; ')
        else: print(n,'sans',k,end=' ; ')
