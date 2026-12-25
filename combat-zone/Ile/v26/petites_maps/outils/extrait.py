"""python extrait.py <folder of the data of the game> [<other folder> …] : for the names of noms.json, what the small maps need to be checked on a machine that has only the repository:
../data/solides.json {name: {f: file, bo: [box of the near shape], col: [first triangle, number], pied, sols, battants, lamps, entrees, plein, tri: {level: n}, mo: size of its file}} and ../data/solides.bin (float32, 9 numbers a triangle, x east, y north, z up).
Files are read in the order of monde.js (batiments, objets, lieux, village, rues0-3, train, armes, armes2, soins, machines, then plus_* by name); a later file wins, as in the game."""
import json, glob, os, sys, numpy as np
O = os.path.dirname(os.path.abspath(__file__)); D = O + "/../data"; os.makedirs(D, exist_ok=True); N = set(json.load(open(O + "/noms.json"))); F = {}
for d in sys.argv[1:]:
    for f in glob.glob(d + "/*.json"): F[os.path.basename(f)[:-5]] = f[:-5]
order = [n for n in ("batiments", "objets", "lieux", "village", "rues0", "rues1", "rues2", "rues3", "train", "armes", "armes2", "soins", "machines") if n in F] + sorted(n for n in F if n.startswith(("plus_", "maison_", "chapelle", "eglise")))
out, blob, nt = {}, [], 0
for n in order:
    try: j = json.load(open(F[n] + ".json"))
    except Exception: continue
    A = j.get("assets") if isinstance(j, dict) else None
    if not isinstance(A, dict) or not os.path.exists(F[n] + ".bin") or not (N & set(A)): continue
    b = np.fromfile(F[n] + ".bin", np.uint8)
    for k in N & set(A):
        a = A[k]; P = a["parts"].get("near") or a["parts"].get("far") or []; c = a.get("col") or {}; T = b[c["p"]:c["p"] + c["n"] * 36].view(np.float32) if c.get("n") else np.zeros(0, np.float32); blob.append(T.copy())
        lo = [min(p["mn"][i] for p in P) for i in range(3)] if P else [0] * 3; hi = [max(p["mn"][i] + p["sz"][i] for p in P) for i in range(3)] if P else [0] * 3
        out[k] = dict(f=n, bo=[round(v, 3) for v in lo + hi], col=[nt, len(T) // 9], tri={l: sum(p["i"] // 3 for p in v) for l, v in a["parts"].items()}, mo=round(os.path.getsize(F[n] + ".bin") / 1e6, 2), **{q: a[q] for q in ("pied", "sols", "battants", "lamps", "entrees", "plein", "portes") if q in a}); nt += len(T) // 9
np.concatenate(blob).astype(np.float32).tofile(D + "/solides.bin"); json.dump(out, open(D + "/solides.json", "w"), separators=(",", ":")); print(len(out), "of", len(N), "names,", nt, "triangles; missing:", sorted(N - set(out)))
