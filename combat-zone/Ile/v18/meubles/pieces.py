"""The furniture once, small, for the game: f/plus_dedans_meubles.json + .bin (d_<name>: places on 16 bits, shared points)."""
import json, numpy as np
V = "/tmp/claude-0/s/676820219990/scratchpad/v18"; J = json.load(open(V + "/meubles/sortie/meubles.json")); b = np.fromfile(V + "/meubles/sortie/meubles.bin", np.uint8); blob = bytearray(); A = {}
def store(a):
    while len(blob) % 4: blob.append(0)
    k = len(blob); blob.extend(a.tobytes()); return k
for n, a in J.items():
    L = []
    for p in a["parts"]:
        k = p["n"] * 12; P = b[p["p"]:p["p"] + k].view(np.float32).reshape(-1, 3); N = b[p["nr"]:p["nr"] + k].view(np.float32).reshape(-1, 3); U = b[p["u"]:p["u"] + p["n"] * 8].view(np.float32).reshape(-1, 2).copy(); U[:, 1] = 1 - U[:, 1]
        q = np.concatenate([np.round(P, 3), np.round(N, 1), np.round(U, 4)], 1); _, first, inv = np.unique(q, axis=0, return_index=True, return_inverse=True); inv = inv.ravel(); mn, mx = P.min(0), P.max(0); sz = np.maximum(mx - mn, 1e-5)
        ps = np.zeros((len(first), 4), np.uint16); ps[:, :3] = np.round((P[first] - mn) / sz * 65535); nn = np.zeros((len(first), 4), np.int8); nn[:, :3] = np.round(np.clip(N[first], -1, 1) * 127); ix = inv.astype(np.uint32 if len(first) > 65535 else np.uint16)
        L.append(dict(m=p["m"], n=len(first), i=len(ix), w=int(ix.dtype == np.uint32), p=store(ps), r=store(nn), u=store(U[first].astype(np.float32)), x=store(ix), mn=[float(v) for v in mn], sz=[float(v) for v in sz]))
    A["d_" + n] = dict(parts=dict(near=L), col=dict(n=0, p=0), lamps=[], box=a["box"])
M = {"Meubles " + p: dict(couleur=f"plus_dedans_meubles_{p}.webp", relief=f"plus_dedans_meubles_{p}_n.webp", rugosite=.75, metal=0., verre=False) for p in sorted({q["m"][-1] for a in A.values() for q in a["parts"]["near"]})}
json.dump(dict(assets=A, mats=M), open(V + "/meubles/f/plus_dedans_meubles.json", "w"), separators=(",", ":")); open(V + "/meubles/f/plus_dedans_meubles.bin", "wb").write(blob); print(len(A), "pieces", round(len(blob) / 1e6, 2), "Mo", sum(q["n"] for a in A.values() for q in a["parts"]["near"]), "points")
