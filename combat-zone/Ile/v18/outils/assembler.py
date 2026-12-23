"""Puts all the finished buildings in one pack for the game. python3 assembler.py <folder PLUS> [kinds…]
plus_dedans.json/.bin (houses and leaves), the furniture, pictures of light, materials; portes.json / butin.json of both maps."""
import json, os, sys, glob, shutil, numpy as np
S = "/tmp/claude-0/s/676820219990/scratchpad"; V = S + "/v18"; P = sys.argv[1].rstrip("/"); only = sys.argv[2:]
OPEN = set("maison etage residence immeuble cabane baraque caserne cabanon maison_rondins maison_bois maison_verte maison_brulee manoir vieille_ferme grange_atelier cabane_tole bunker garage villa mairie epicerie commerce".split())   # one could already go in: on the small maps their doors stay open
A, M, blob, D, B, used = {}, {}, bytearray(), {}, {}, set()
for f in sorted(glob.glob(V + "/pack/*.json")):
    k = os.path.basename(f)[:-5]
    if k.startswith(("lum_", "plus_", "_")) or only and k not in only: continue
    j = json.load(open(f)); b = open(f[:-5] + ".bin", "rb").read()
    while len(blob) % 4: blob.append(0)
    o = len(blob); blob += b
    for n, a in j["assets"].items():
        for L in a["parts"].values():
            for p in L:
                for q in "pruxlk":
                    if q in p: p[q] += o
        if a["col"].get("n"): a["col"]["p"] += o
        if a.get("garni") and a["garni"]["k"] >= 0: a["garni"]["k"] += o
        for it in (a.get("garni") or {}).get("l", []): used.add(it[0])
        if n == k and k not in OPEN: a["ferme"] = 1
        if n == k and "portes" in a: a["battants"] = a.pop("portes")
        A[n] = a
    M.update({m: d for m, d in j["mats"].items() if not m.startswith("Meubles ")}); D.update({x: v for x, v in j["portes"].items() if v}); B.update(j["butin"])
    if os.path.exists(f"{V}/pack/lum_{k}.webp"): shutil.copy(f"{V}/pack/lum_{k}.webp", f"{P}/lum_{k}.webp")
    if any("in" in a["parts"] for a in [j["assets"][k]]) and not os.path.exists(f"{V}/pack/lum_{k}.webp"): print("SANS LUMIERE", k)
for f in ("plus_dedans.json", "plus_dedans.bin"): os.path.exists(P + "/" + f) and os.remove(P + "/" + f)
json.dump(dict(assets=A, mats=M), open(P + "/plus_dedans.json", "w"), separators=(",", ":")); open(P + "/plus_dedans.bin", "wb").write(blob)
# The furniture that is used, and nothing else.
j = json.load(open(V + "/meubles/f/plus_dedans_meubles.json")); b = np.fromfile(V + "/meubles/f/plus_dedans_meubles.bin", np.uint8); C = {}; bl = bytearray()
for n in sorted(used):
    a = j["assets"][n]
    for p in a["parts"]["near"]:
        for q, z in (("p", 8), ("r", 4), ("u", 8)): v = b[p[q]:p[q] + p["n"] * z].tobytes(); p[q] = len(bl); bl += v
        v = b[p["x"]:p["x"] + p["i"] * (4 if p["w"] else 2)].tobytes(); p["x"] = len(bl); bl += v + b"\0" * (-len(v) % 4)
    C[n] = a
for f in glob.glob(P + "/plus_dedans_*"): os.remove(f)
json.dump(dict(assets=C, mats=j["mats"]), open(P + "/plus_dedans_meubles.json", "w"), separators=(",", ":")); open(P + "/plus_dedans_meubles.bin", "wb").write(bl)
need = {d[k] for d in [*M.values(), *j["mats"].values()] for k in ("couleur", "relief") if k in d}; t = 0
for n in need:
    for d in (V + "/matieres/", V + "/meubles/f/"):
        if os.path.exists(d + n): shutil.copy(d + n, P + "/" + n); t += os.path.getsize(d + n)
for f, src in (("portes.json", S + "/ile/sortie/portes.json"), ("portes_2.json", S + "/plus17/portes_2.json")): q = json.load(open(src)); q.update(D); os.path.exists(P + "/" + f) and os.remove(P + "/" + f); json.dump(q, open(P + "/" + f, "w"))
for f, src in (("butin.json", S + "/ile/sortie/butin.json"), ("butin_2.json", S + "/plus17/butin_2.json")): q = json.load(open(src)); q.update({k: v for k, v in B.items() if len(v) > 1}); os.path.exists(P + "/" + f) and os.remove(P + "/" + f); json.dump(q, open(P + "/" + f, "w"))
print(len(B), "batiments", sum(len(a.get("battants") or []) for a in A.values()), "battants,", round(len(blob) / 1e6, 1), "Mo +", len(C), "meubles", round(len(bl) / 1e6, 1), "Mo + images", round(t / 1e6, 1), "Mo", sorted(B))
