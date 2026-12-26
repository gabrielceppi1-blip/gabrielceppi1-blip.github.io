"""python3 fais_corr.py : writes corr.json, each old text checked once in v25/Final25; copies neuf/."""
import json,os
S='/tmp/claude-0/s/676820219990/scratchpad';B=S+'/v25/Final25/';C=[]
def c(f,o,n):C.append([f,o,n])
c('armes_neuves.js',"import {L as C} from './neuves_c.js';","import {L as C} from './neuves_c.js';\nimport {L as D26} from './neuves_d.js';")
c('armes_neuves.js',"export const NEUVES=[...A,...B,...C];","export const NEUVES=[...A,...B,...C,...D26];")
c('fusils.js',"const COURTES=/^(Vector|MP5|UMP45|MP9|Scorpion EVO|M870|M1014)$/;","const COURTES=/^(Vector|MP5|UMP45|MP9|Scorpion EVO|M870|M1014|KS7|SPAS-12|Saiga-12|Thompson)$/;")
c('fusils.js',"if(k==='double_tambour')return!!a.auto&&a.size<100;","if(k==='double_tambour')return!!a.auto&&(a.base?.size??a.size)<70;")
c('munitions.js',"const PAR_ARME={","const PAR_ARME={'KS7':'12','SPAS-12':'12','Saiga-12':'12','USP45':'45','Thompson':'45','AKS-74U':'545','VSS Vintorez':'762',")
c('munitions.js',"export const FENETRES={","export const FENETRES={'Five-seveN':[.0060,.004,7],'USP45':[.0068,.004,6],")
T=""" 'Arme m14 material':[GRIS,BRUN,.22],'Arme m14 Blue':[GRIS,BRUN,.22],'Arme vss':[[.098,.094,.088],BRUN,.30],'Arme tommy lowpoly':[GRIS,BRUN,.25],'Arme aks Krinkov':[[.098,.094,.088],[.135,.062,.038],.55],'Arme aks Magazine':[GRIS,[.150,.070,.042],.60],'Arme mg42 B_002':[GRIS,BRUN,.40],'Arme mg42 tambour':[[.150,.145,.085],OLIVE,.55,.5],
"""
c('matiere_armes.js'," defaut:[GRIS,POLY,.72],\n"," defaut:[GRIS,POLY,.72],\n"+T)
cr=[l.strip() for l in open(S+'/v26/armes/licences.txt') if l.strip()]
noms=' · '.join('« %s » : %s%s'%(p[0].replace("`",""),p[1].replace("`",""),' (CC0)' if 'CC0' in p[3] else '') for p in (l.split(' — ') for l in cr))
c('credits.js',"<b>Armes de la V2.5</b>","<b>Armes de la V2.6</b><br>Modèles 3D (Sketchfab, licence Creative Commons Attribution 4.0, creativecommons.org/licenses/by/4.0, sauf mention CC0), modifiés et allégés pour ce jeu : "+noms+"<br><br><b>Armes de la V2.5</b>")
c('corps25.js',"D.prises=json('prises25.json').armes;","D.prises={...json('prises25.json').armes,...PRISES26};")
l1=next(l for l in open(B+'corps25.js',encoding='utf8') if l.startswith('import '))
c('corps25.js',l1,l1+"import {PRISES26} from './prises26.js';\n")
F={}
for f,o,n in C:
    t=F.setdefault(f,open(B+f,encoding='utf8').read());assert t.count(o)==1,(f,t.count(o),o);F[f]=t.replace(o,n)
json.dump(C,open('corr.json','w',encoding='utf8'),ensure_ascii=False,indent=1);print(len(C),'corrections')
