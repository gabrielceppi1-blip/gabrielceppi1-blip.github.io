"""python3 corr_fait.py : writes corr.json and checks every old text: once in the assembled V2.6 of the day, and not in the texts of the other teams."""
import json,os
S='/tmp/claude-0/s/676820219990/scratchpad/';F=S+'v26/Final26/';C=[];add=lambda f,a,b:C.append([f,a,b])
# the yards and the park are drawn like houses: far away, one common mesh for all
add('monde.js',"const HOUSE=/^(supermarche|","const HOUSE=/^(cour_fer|parc_man|supermarche|")
# the lawn of the park keeps its grass (the drive and the paths are bare in sol_2.webp)
add('nature.js',"if(/^(rocher|buisson|terre_|bois|botte|auto|break|camion|fourgon|voiture|caisse|ballon)/.test(n))continue;const P=","if(/^(parc_man|rocher|buisson|terre_|bois|botte|auto|break|camion|fourgon|voiture|caisse|ballon)/.test(n))continue;const P=")
# the bots: a yard is a place, not a block. Low walls, gate, well, hedges are felt between one square and the next (a gate of 4 m never held a whole free square of 2 m)
add('ia.js',"|quai|heliport|perron|pile|","|quai|cour_fer|parc_man|heliport|perron|pile|")
add('iles.js'," for(let i=0;i<N*N;i++){if(i%N<N-1&&Math.abs(f[i]-f[i+1])>2.4)",""" /* 2.6: the farm yards and the park of the manor: what stands between two neighbouring squares */{const t=(x,z)=>{const g=W.floor(x,z,W.terrain(x,z)+1);q.start.set(x,g+.62,z);q.end.set(x,g+1.4,z);return W.touch(q)};for(const e of W.solids)if(/^(cour_fer|parc_man)/.test(e.n))for(let x=e.x-e.r;x<=e.x+e.r+1;x+=2)for(let z=e.z-e.r;z<=e.z+e.r+1;z+=2){const i=ix(x,z);if(mur[i])continue;if(t(X(i),Z(i))){mur[i]=1;continue}for(const[b,u,v]of[[1,1,0],[2,0,1]])for(let k=.4;k<1.9;k+=.4)if(t(X(i)+u*k,Z(i)+v*k)){bar[i]|=b;break}}}
 for(let i=0;i<N*N;i++){if(i%N<N-1&&Math.abs(f[i]-f[i+1])>2.4)""")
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
