"""python murs_conteneurs.py : conteneur_mur_a/b/c, the containers that shut quai7 and cale: the middle level of conteneur_ind_* serves near too (242 triangles instead of 1 724), some fifty of them stand round a map."""
import json, os, shutil
O = os.path.dirname(os.path.abspath(__file__)); I = O + "/../../../v25/pret/industrie/"
for k in "abc": j = json.load(open(I + f"conteneur_ind_{k}.json")); a = j["assets"].pop(f"conteneur_ind_{k}"); a["parts"]["near"] = a["parts"]["moyen"]; a["parts"].pop("meuble", None); j["assets"][f"conteneur_mur_{k}"] = a; [j[q].__setitem__(f"conteneur_mur_{k}", j[q].pop(f"conteneur_ind_{k}")) for q in ("butin", "portes") if isinstance(j.get(q), dict) and f"conteneur_ind_{k}" in j[q]]; json.dump(j, open(O + f"/../pret/conteneur_mur_{k}.json", "w"), separators=(",", ":")); shutil.copy(I + f"conteneur_ind_{k}.bin", O + f"/../pret/conteneur_mur_{k}.bin")
print("ok")
