"""python corr.py [<copy of the code>] : writes ../corr.json ([file, exact old text found once in v25/code, new text]); with a folder, applies it there with ../neuf."""
import json, os, sys, shutil
O = os.path.dirname(os.path.abspath(__file__)); C = O + "/../../../v25/code/"; T = json.load(open(O + "/../data/change.json")); pet = sorted(f[:-5] for f in os.listdir(O + "/../pret") if f.endswith(".json")); import re
noms = sorted({q.split()[0] for m in re.findall(r"o:`([^`]*)`", open(O + "/../neuf/petites26.js").read()) for q in m.split(";")}); deja = open(C + "charge_liste.js").read(); m0 = re.search(r"POSES=new Set\('([^']*)'", deja).group(1).split(); LOINS = ["maison_mai_11", "maison_bou_11", "maison_eta_11", "maison_cha_11", "maison_cha_12", "maison_fer_11"]; neufs = [n for n in pet if n not in m0]
L = [["cartes.js", "import {creux} from './sol_rue.js';\n", "import {creux} from './sol_rue.js';\nimport {visage} from './petites26.js';\n"],
 ["cartes.js", "BUS,VILLE,...ESC];\n", "BUS,VILLE,...ESC];\n/* the new look of the small maps: one table */visage(CARTES,MULTI);\n"],
 ["cartes.js", "box(h,-.35))))continue}", "box(h,K.marge??-.35))))continue}"],
 ["cartes.js", "// The fence.\n", "if(K.graine!==undefined)seed=K.graine;\n// The fence.\n"],
 ["cartes.js", "things.push(['conteneur_'+'abc'[q++%3],X,Y,d,h+e*.5,1])", "things.push(['conteneur_mur_'+'abc'[q++%3],X,Y,d,h+e*.5,1])"],
 ["cartes.js", "for(let i=0;i<12;i++)for(const a of H)for(const b of H)", "for(let i=K.graine===undefined?0:12;i<12;i++)for(const a of H)for(const b of H)"],
 ["cartes.js", "for(let i=0;i<40;i++){let n=0;for(const e of loose)", "for(let i=K.graine===undefined?0:40;i<40;i++){let n=0;for(const e of loose)"],
 ["cartes.js", "big=e=>e.house||e.k==='halle',box=", "big=e=>e.house||e.k==='halle'||e.k==='halle_pet',box="],
 ["cartes.js", "||a.k==='chantier'||", "||a.k==='chantier'||a.k==='chantier_pet'||"],
 ["cartes.js", "const RING={port:[['conteneur_a',26],['conteneur_b',26],['caisse_b',10]],village:[['maison',9],['maison_bourg',8],['etage',4],", "const RING={port:[['conteneur_ind_a',26],['conteneur_ind_b',26],['caisse_b',10]],village:[['maison_mai_11',5],['maison_val_06',3],['maison_bou_11',3],['maison_eta_11',3],"],
 ["cartes.js", "ville:[['immeuble',8],['residence',8],['immeuble_ocre',4],['etage',6],", "ville:[['maison_pet_11',3],['maison_pet_01',2],['maison_pet_09',2],['maison_pet_19',3],['immeuble_ocre',4],['maison_eta_11',4],"],
 ["cartes.js", "industrie:[['entrepot',5],['depot',4],['silo',5],['manufacture',3],", "industrie:[['entrepot_ind_1',3],['depot_ind_1',2],['silo_ind_1',6],['maison_pet_06',1],"],
 ["cartes.js", "['cheminee',2],['sapin',30]],foret", "['cheminee_ind',2],['sapin',30]],foret"],
 ["cartes.js", "['rocher_3',44],['chalet',4]],champs", "['rocher_3',44],['maison_cha_11',2],['maison_cha_12',2]],champs"],
 ["cartes.js", "['ferme_blanche',2],['silo',3],['eolienne',3]", "['maison_fer_11',2],['silo_ind_1',3],['eolienne',3]"],
 ["cartes.js", "&&/^(auto_|break_|fourgon|camionnette|ambulance)/.test(k)", "&&/^(auto_|break_|fourgon|camionnette|ambulance)/.test(k)"],
 ["air.js", "import {ILE,AIR2} from './iles.js';\n", "import {ILE,AIR2} from './iles.js';\nimport {HEURES} from './petites26.js';\n"],
 ["air.js", "for(const k in DE)AIRS[k]={...JOUR", "Object.assign(DE,HEURES);for(const k in DE)AIRS[k]={...JOUR"],
 ["charge_liste.js", "export const POSES=new Set('", "export const POSES=new Set('" + " ".join(neufs) + " "]]
L = [q for q in L if q[1] != q[2]]; tete = {f: open(C + f).read() for f in {q[0] for q in L}}
for f, a, b in L: n = tete[f].count(a); n == 1 or print("NOT ONCE", n, f, a[:70])
json.dump(L, open(O + "/../corr.json", "w"), ensure_ascii=False, indent=0); print(len(L), "corrections;", len(neufs), "new names for POSES")
if len(sys.argv) > 1:
    D = sys.argv[1]; shutil.rmtree(D, ignore_errors=True); shutil.copytree(C, D)
    for f, a, b in L: s = open(f"{D}/{f}").read(); open(f"{D}/{f}", "w").write(s.replace(a, b, 1))
    for f in os.listdir(O + "/../neuf"): shutil.copy(O + "/../neuf/" + f, D)
