# Brings the houses of V2.6 (S/v26/maisons/pret) into data/, under the names the assembly gives (plus_<name>, shared materials settled).
import json,shutil,sys,os,re
S='/tmp/claude-0/s/676820219990/scratchpad/';P=S+'v26/maisons/pret/';D=S+'v26/valbrune/data/'
T=open(S+'v26/valbrune/outils/valbrune.table').read()
noms=['maison_'+m for m in sorted(set(re.findall(r'\b(?:aba|bou|man)_2\d\b',re.sub(r'#.*','',T))))]
for f in os.listdir(D):os.remove(D+f)
for n in noms:
    j=json.load(open(P+n+'.json'))
    for k,d in j['mats'].items():
        if k.startswith('kit_') and k!='kit_vitre':d.update(couleur=k+'_col.webp',relief=k+'_nor.webp',rugosite_metal=k+'_arm.webp')
    json.dump(j,open(D+'plus_'+n+'.json','w'));shutil.copy(P+n+'.bin',D+'plus_'+n+'.bin');shutil.copy(P+'lum_'+n+'.webp',D)
for f in os.listdir(P):
    if f.startswith('kit_enseigne26'):shutil.copy(P+f,D)
shutil.copy(S+'v26/valbrune/outils/carte_valbrune.webp',D)
print(len(noms),'maisons de la V2.6',round(sum(os.path.getsize(D+f) for f in os.listdir(D))/1e6,1),'Mo')
