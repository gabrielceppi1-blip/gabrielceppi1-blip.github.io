"""repare_mat.py : apres les « données » : les matieres que donnees3.py croit deja sur le site alors que leurs images en ont ete retirees (bottes de paille rondes)."""
import json,os
F='/tmp/claude-0/s/676820219990/scratchpad/equipes/final/';D=F+'etat/data/';P=F+'etat/pret/';M=json.load(open(D+'m2_modeles.json'));L=json.load(open(D+'fichiers.json'));V={x[0] for x in L};n=0
for m,k in(('botte_ronde Material_003','m2_objets'),):
    if m not in M['mats']: M['mats'][m]=json.load(open(P+k+'.json'))['mats'][m];n+=1
    for v in M['mats'][m].values():
        if isinstance(v,str) and v.endswith('.webp') and v not in V: L.append([v,F+'images_rep/'+v,os.path.getsize(F+'images_rep/'+v)])
json.dump(M,open(D+'m2_modeles.json','w',encoding='utf8'),ensure_ascii=False,separators=(',',':'));json.dump(L,open(D+'fichiers.json','w'),ensure_ascii=False);print(n,'matiere remise')
