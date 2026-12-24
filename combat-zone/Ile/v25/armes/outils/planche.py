import json,sys
L=['M4A1','AK-47','M2010','M9','Desert Eagle','Magnum 357','Vector','M870','M249','MP5','UMP45','L96A1','SCAR-L','AUG A3','M1014','Minigun','MGL','RPG','FAMAS','HK416','G36C','FN FAL','M16A4','AK-12','MP9','Scorpion EVO','SVD','Ballista','VKS','PKM','M60','RPK-74M','Glock 19','M1911','CZ 75 Auto']
o=[]
for p in range(3):
    q=L[p*12:p*12+12];o.append(dict(nom=f'planche_{p+1}',c=6,no=p*12,par=2,t=13,l=[x for n in q for x in ([n,'hanche',{},dict(mot=f'{L.index(n)+1}. {n}')],[n,'vise',{},dict(mot='')])]))
for p in range(3):
    q=L[p*12:p*12+12];o.append(dict(nom=f'cote_{p+1}',c=4,r=.5,t=13,l=[[n,'gros',{},dict(mot=f'{L.index(n)+1}. {n}',fov=24)] for n in q]))
json.dump(o,open('/tmp/claude-0/s/676820219990/scratchpad/v25/armes/log/planche.json','w'))
