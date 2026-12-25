"""python sizes.py : sizes, doors and shapes of all finished packs of V2.2, V2.5 and V2.6 that may stand on a small map -> ../data/neufs.json, neufs.bin (not to be delivered)."""
import json, glob, os, sys, numpy as np
O = os.path.dirname(os.path.abspath(__file__)); I = O + "/../../../"; out, blob, nt = {}, [], 0
for f in sorted(glob.glob(I + "v22/pret/*.json") + glob.glob(I + "v25/pret/*.json") + glob.glob(I + "v25/pret/industrie/*.json") + glob.glob(I + "v26/maisons/pret/*.json") + glob.glob(O + "/../pret/*.json") + [f for d in sys.argv[1:] for f in glob.glob(d + "/*.json")]):
    try: j = json.load(open(f))
    except Exception: continue
    if not isinstance(j, dict) or not isinstance(j.get("assets"), dict) or not os.path.exists(f[:-5] + ".bin"): continue
    b = np.fromfile(f[:-5] + ".bin", np.uint8); mo = round(len(b) / 1e6, 2)
    for k, a in j["assets"].items():
        if k.startswith(("porte_", "d_")) or "parts" not in a: continue
        P = a["parts"].get("near") or a["parts"].get("far") or []; c = a.get("col") or {}; T = b[c["p"]:c["p"] + c["n"] * 36].view(np.float32) if c.get("n") else np.zeros(0, np.float32)
        if not P: continue
        blob.append(T.copy()); lo = [min(p["mn"][i] for p in P) for i in range(3)]; hi = [max(p["mn"][i] + p["sz"][i] for p in P) for i in range(3)]
        out[k] = dict(f=os.path.basename(f)[:-5], bo=[round(v, 3) for v in lo + hi], col=[nt, len(T) // 9], tri={l: sum(p["i"] // 3 for p in v) for l, v in a["parts"].items()}, mo=mo, **{q: a[q] for q in ("pied", "sols", "battants", "lamps", "entrees") if q in a}); nt += len(T) // 9
# borders and far rings that noms.json forgot: from the old packs of the repository; without their .bin only the size is known (a box stands for the shape)
SOL = json.load(open(O + "/../data/solides.json"))
for f in sorted(glob.glob(I + "v2/menage/donnees/*.json") + glob.glob(I + "v17/carte2/donnees/*.json") + glob.glob(I + "v21/materiel/pret/*.json")):
    j = json.load(open(f))
    if not isinstance(j, dict) or not isinstance(j.get("assets"), dict): continue
    b = np.fromfile(f[:-5] + ".bin", np.uint8) if os.path.exists(f[:-5] + ".bin") else None
    for k in set("grillage palissade cloture_bois muret conteneur_a conteneur_b conteneur_c voie0 immeuble_ocre etage maison maison_bourg immeuble residence manufacture entrepot depot silo cheminee chalet ferme_blanche eolienne rocher_2 rocher_3 sapin arbre_a arbre_b botte_ronde caisse_b fut caisse_armee caisse helico_geant helico_geant_avant helico_geant_arriere helico_geant_rampe quatre4 quatre4_roue".split()) & set(j["assets"]) - set(SOL):
        a = j["assets"][k]; P = a["parts"].get("near") or a["parts"].get("far"); c = a.get("col") or {}; lo = [min(p["mn"][i] for p in P) for i in range(3)]; hi = [max(p["mn"][i] + p["sz"][i] for p in P) for i in range(3)]
        T = b[c["p"]:c["p"] + c["n"] * 36].view(np.float32) if b is not None and c.get("n") else np.zeros(0, np.float32); blob.append(T.copy()); out[k] = dict(f=os.path.basename(f)[:-5], bo=[round(v, 3) for v in lo + hi], col=[nt, len(T) // 9], boite=int(not len(T) and c.get("n", 0) > 0), tri={}, mo=round(len(b) / 1e6, 2) if b is not None else 2.5); nt += len(T) // 9; print("old", k, os.path.basename(f), out[k]["col"][1], out[k]["boite"])
np.concatenate(blob).astype(np.float32).tofile(O + "/../data/neufs.bin"); json.dump(out, open(O + "/../data/neufs.json", "w"), separators=(",", ":")); print(len(out), "assets", nt, "triangles")
