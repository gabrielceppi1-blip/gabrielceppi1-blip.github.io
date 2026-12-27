"""python inventaire272.py : reads modeles/ and writes ../inventaire27b.json (one line per piece) ; prints the table by place."""
import json, os, glob
O = os.path.dirname(os.path.abspath(__file__)); A = json.load(open(O + "/../../../v25/industrie/actifs.json")); E = json.load(open(O + "/../ensembles27.json")); I = {}; tri = lambda n: sum(p["i"] for p in A[n][0]["parts"]["near"]) // 3
for f in sorted(glob.glob(O + "/../modeles/*.json")):
    n = os.path.basename(f)[:-5]; j = json.load(open(f)); a = j["assets"][n]; t = {l: sum(p["i"] for p in v) // 3 for l, v in a["parts"].items()}; g = a.get("garni", {}).get("l", []); I[n] = dict(near=t.get("near", 0), meuble=t.get("meuble", 0), garni=sum(tri(q[0]) for q in g), moyen=t.get("moyen", 0), far=t.get("far", 0), collision=a["col"]["n"], taille=a["taille"], pied=a["pied"], butin=len(j["butin"].get(n, [])), lampes=len(a["lamps"]), portes=len(a.get("passages", [])), Mo=round(sum(os.path.getsize(f[:-4] + e) for e in ("bin", "json")) / 1e6, 2))
json.dump(I, open(O + "/../inventaire27b.json", "w"), indent=0); s = lambda L, k: sum(I[n][k] for n in L)
for e, d in E.items():
    L = [p[0] for p in d["pieces"] if p[0] in I]
    if L and not e.startswith("pavillon_"): big = max(L, key=lambda n: I[n]["near"] + I[n]["meuble"] + I[n]["garni"]); print(f"| {e} | {len(L)} | {s(L, 'near') + s(L, 'meuble')} | {s(L, 'garni')} | {I[big]['near'] + I[big]['meuble'] + I[big]['garni']} | {s(L, 'moyen')} | {s(L, 'far')} | {s(L, 'collision')} | {s(L, 'Mo'):.1f} |")
print("ALL", len(I), "pieces", round(sum(v["Mo"] for v in I.values()), 1), "Mo", "mats", sorted({m for f in glob.glob(O + "/../modeles/*.json") for m in json.load(open(f))["mats"]}))
