"""python3 corr_fait.py : writes corr.json and checks every old text: once in the assembled V2.6 of the day, and not in the texts of the other teams."""
import json,os
S='/tmp/claude-0/s/676820219990/scratchpad/';F=S+'v26/Final26/';C=[];add=lambda f,a,b:C.append([f,a,b])
# the yards and the park are drawn like houses: far away, one common mesh for all
add('monde.js',"const HOUSE=/^(supermarche|","const HOUSE=/^(cour_fer|parc_man|supermarche|")
# the lawn of the park keeps its grass (the drive and the paths are bare in sol_2.webp)
add('nature.js',"if(/^(rocher|buisson|terre_|bois|botte|auto|break|camion|fourgon|voiture|caisse|ballon)/.test(n))continue;const P=","if(/^(parc_man|rocher|buisson|terre_|bois|botte|auto|break|camion|fourgon|voiture|caisse|ballon)/.test(n))continue;const P=")
json.dump(C,open(S+'v26/fermes/corr.json','w',encoding='utf8'),ensure_ascii=False,indent=0);mal=0
for f,a,b in C:
    k=open(F+f,encoding='utf8').read().count(a)
    if k!=1:mal+=1;print('TROUVE',k,'FOIS',f,a[:90])
for o in('pose','collisions','beaute','deux_maps','valbrune','armes','ligne13','petites_maps'):
    if not os.path.exists(S+f'v26/{o}/corr.json'):continue
    for x in json.load(open(S+f'v26/{o}/corr.json',encoding='utf8')):
        for f,a,b in C:
            if f==x[0]:
                for t in(x[1],x[2]):
                    if a in t or t in a:print('VOISIN',o,f,'| le mien :',a[:60],'| le sien :',x[1][:60])
print(len(C),'corrections,',mal,'mauvaises')
