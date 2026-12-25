"""python3 fiches.py <out.json> [folder of the houses of V2.6] : one light sheet for every model known in the repository (old lists of the game, V2.2, V2.5, V2.6): footprint, height, doors, triangles, what stops people yes or no"""
import json, glob, os, sys
ILE = os.path.abspath(os.path.dirname(__file__) + "/../../..") + "/"
def fiches(mz=None):
    A = {}
    def met(k, a, src, j=None):
        P = a["parts"].get("near") or a["parts"].get("far") or []
        if not P: return
        lo = [min(p["mn"][i] for p in P) for i in range(3)]; hi = [max(p["mn"][i] + p["sz"][i] for p in P) for i in range(3)]; t = lambda *l: sum(p["i"] // 3 for q in l for p in a["parts"].get(q, []))
        A[k] = dict(src=src, parts=dict(near=[dict(mn=lo, sz=[h - l for h, l in zip(hi, lo)], i=t("near") * 3)]), haut=round(hi[2], 2), tris=[t("near", "meuble", "in"), t("moyen") or t("far"), t("far")], col=a.get("col", {}).get("n", 0), **({"pied": a["pied"]} if a.get("pied") else {}), **({"entrees": j["portes"][k]} if j and k in (j.get("portes") or {}) else {}), garni=bool(a.get("garni") or a["parts"].get("meuble")))
    for k, (a, f) in json.load(open(ILE + "v25/industrie/actifs.json")).items(): met(k, a, "ancien")
    def prend(g, src):
        for f in sorted(glob.glob(g)):
            try: j = json.load(open(f))
            except Exception: continue
            if isinstance(j, dict) and "assets" in j: [met(k, a, src + os.path.basename(f)[:-5], j) for k, a in j["assets"].items()]
    for f in ("plus_dedans", "plus_ville", "plus_bus", "plus_grenade", "rues0", "rues1", "rues2", "rues3", "objets", "lieux", "village"): prend(f"{ILE}v2/menage/donnees/{f}.json", "ancien ")
    for g, s in (("v22/rue/sortie/plus_rue.json", "v22/rue/"), ("v22/pret/*.json", "v22/pret/"), ("v25/pret/plus_*.json", "v25/pret/"), ("v25/pret/*.json", "v25/pret/"), ("v25/pret/industrie/*.json", "v25/pret/industrie/"), ("v25/pret/vehicules/data/*.json", "v25/pret/vehicules/data/"), ("v26/lieux/modeles/*.json", "v26/lieux/modeles/"), ("v26/ligne13/data/l13_*.json", "v26/ligne13/data/")): prend(ILE + g, s)
    if mz: prend(mz + "/*.json", "v26/maisons/pret/")
    return A
if __name__ == "__main__": A = fiches(sys.argv[2] if len(sys.argv) > 2 else None); json.dump(A, open(sys.argv[1], "w")); print(len(A), "models")
