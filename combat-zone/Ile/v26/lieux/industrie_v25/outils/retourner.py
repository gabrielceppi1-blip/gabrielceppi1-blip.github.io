"""python retourner.py <out folder> <piece> … : turns the thickness of the walls in the openings the right way in the DELIVERED models of the V2.5 industry pack.
Why not a plain rebuild: some pieces were delivered before the last touch of the tools, a rebuild would change other things. So: the piece is built once more in memory with the corrected line, only to learn where these faces are and what shade and lamp light they get; then only these triangles are turned in the delivered file. All other points, triangles, collisions and sheets stay as they are."""
import sys, json, os, tempfile, numpy as np, bpy
sys.path.insert(0, "/tmp/claude-0/s/676820219990/scratchpad/v25/industrie/outils")
import batir as b, kiti
from scipy.spatial import cKDTree
from mathutils.bvhtree import BVHTree
from mathutils import Vector
PRET = "/tmp/claude-0/s/676820219990/scratchpad/v25/pret/industrie/"; REV = []
def droit(s, r, a0, a1, b0, b1, ep, mat, t=0, seuil=True):
    for q in ([(a0, b0, 0), (a0, b0, -ep), (a0, b1, -ep), (a0, b1, 0)], [(a1, b0, -ep), (a1, b0, 0), (a1, b1, 0), (a1, b1, -ep)], [(a0, b1, 0), (a0, b1, -ep), (a1, b1, -ep), (a1, b1, 0)]) + (([(a0, b0, -ep), (a0, b0, 0), (a1, b0, 0), (a1, b0, -ep)],) if seuil else ()):
        k = (s.couche, mat); n = len(s.T.get(k, [])); s.face(r, [q[3], q[0], q[1], q[2]], mat, t)      # the same two triangles, turned
        if len(s.T.get(k, [])) > n: s.__dict__.setdefault("rev", []).append((k, n))
def couleurs(B, *a, **k):
    K, C = vieilles(B, *a, **k); niv = "far" if B.loin else "moyen" if B.moyen else "near"
    for key in {q[0] for q in B.__dict__.get("rev", [])}:
        if key not in K: continue
        L = B.T[key]; o = np.concatenate([[0], np.cumsum([len(v) for v in L])]); I = np.concatenate([np.arange(o[i], o[i + 1]) for q, i in B.rev if q == key]); REV.append((niv if key[0] == "near" or niv != "near" else key[0], key[1], K[key][I], C[key][0][I], C[key][1][I] if C[key][1] is not None else None))
    return K, C
vieilles = b.couleurs; b.couleurs = couleurs; kiti.Kit.tableau = droit
nrm = lambda T: (lambda n: n / np.maximum(np.linalg.norm(n, axis=1, keepdims=True), 1e-12))(np.cross(T[:, 1] - T[:, 0], T[:, 2] - T[:, 0]))
trait = lambda T, n: np.concatenate([T.mean(1), np.sort(np.linalg.norm(T - T.mean(1, keepdims=True), axis=2), 1), n * .2], 1)
def retourne(nom, sortie):
    REV.clear(); b.SORTIE = tempfile.mkdtemp(); b.fabrique(nom); j = json.load(open(PRET + nom + ".json")); B = np.fromfile(PRET + nom + ".bin", np.uint8); A = j["assets"][nom]
    # every block of the file, with the place that names it
    refs = []; [refs.extend([(p, q) for q in "pruxck" if q in p]) for a in j["assets"].values() for L in a["parts"].values() for p in L]; refs += [(a["col"], "p") for a in j["assets"].values()] + [(a["garni"], "k") for a in j["assets"].values() if "garni" in a]; O = sorted({d[q] for d, q in refs}); fin = dict(zip(O, O[1:] + [len(B)])); bloc = {o: B[o:fin[o]] for o in O}; neuf = {}
    TT = []
    for L in ("near", "meuble"):
        for p in A["parts"].get(L, []):
            if "wire" in p["m"] or p["m"] == "ind_signes": continue
            Q = B[p["p"]:p["p"] + p["n"] * 8].view(np.uint16).reshape(-1, 4)[:, :3] / 65535. * np.array(p["sz"]) + np.array(p["mn"]); X = B[p["x"]:p["x"] + p["i"] * (4 if p["w"] else 2)].view(np.uint32 if p["w"] else np.uint16).astype(int).reshape(-1, 3); TT.append(Q[X])
    TT = np.concatenate(TT); NT = nrm(TT); bv = BVHTree.FromPolygons(TT.reshape(-1, 3).tolist(), np.arange(len(TT) * 3).reshape(-1, 3).tolist(), all_triangles=True)
    def couvert(T, n):
        """Is there already, at the same place, a face that looks the same way?"""
        n_ = Vector(n); c = T.mean(0)
        return all(any(NT[h[2]] @ n > .95 for h in bv.find_nearest_range(Vector(c + (v - c) * f), .004)) for v in T for f in (.15, .8))
    R = dict(attendues=0, tournees=0, couvertes=0, absentes=0)
    for niv, mat, T, C, K in REV:
        parts = [p for p in A["parts"].get(niv, []) if p["m"] == mat]; R["attendues"] += len(T); reste = np.ones(len(T), bool); n = nrm(T[..., :3]); cache = np.array([couvert(t[:, :3], m) for t, m in zip(T, n)]) if niv in ("near", "meuble") else np.zeros(len(T), bool); R["couvertes"] += int(cache.sum()); reste &= ~cache
        for p in parts:
            if not reste.any(): break
            V = B[p["p"]:p["p"] + p["n"] * 8].view(np.uint16).reshape(-1, 4); Q = V[:, :3] / 65535. * np.array(p["sz"]) + np.array(p["mn"]); X = B[p["x"]:p["x"] + p["i"] * (4 if p["w"] else 2)].view(np.uint32 if p["w"] else np.uint16).astype(int).reshape(-1, 3).copy(); D = Q[X]; W = np.where(reste)[0]; d, i = cKDTree(trait(D, nrm(D))).query(trait(T[W][..., :3], -n[W]), k=min(6, len(D))); d, i = d.reshape(len(W), -1), i.reshape(len(W), -1); pris = set(); add = []
            for w, dd, ii in zip(W, d, i):
                for e, t in zip(dd, ii):
                    if e < .006 and t not in pris: pris.add(t); reste[w] = False; q = X[t][::-1].copy(); Pq = Q[q]; m = [int(np.linalg.norm(T[w][:, :3] - v, axis=1).argmin()) for v in Pq]; add.append((t, q, w, m)); break
            if not add: continue
            N0 = p["n"]; vp, vr, vu, vc, vk = [], [], [], [], []
            for t, q, w, m in add:
                X[t] = [N0 + len(vp) + s for s in range(3)]
                for s in range(3): vp.append(V[q[s]]); vr.append(np.append(np.round(np.clip(T[w][m[s], 3:6], -1, 1) * 127), 0).astype(np.int8)); vu.append(T[w][m[s], 6:8].astype(np.float32)); vc.append(np.clip(np.round(C[w][m[s]]), 0, 255).astype(np.uint8)); vk.append(np.clip(np.round(K[w][m[s]]), 0, 255).astype(np.uint8) if K is not None else np.zeros(4, np.uint8))
            lu = lambda q, l: B[p[q]:p[q] + l * p["n"]]; joint = lambda q, l, v: np.concatenate([lu(q, l), np.ascontiguousarray(np.array(v)).view(np.uint8).ravel()]); neuf[p["p"]] = joint("p", 8, vp); neuf[p["r"]] = joint("r", 4, vr); neuf[p["u"]] = joint("u", 8, vu); neuf[p["c"]] = joint("c", 4, vc)
            if "k" in p: neuf[p["k"]] = joint("k", 4, vk)
            elif np.array(vk).any(): p["k"] = -1 - len(neuf); neuf[p["k"]] = np.concatenate([np.zeros(4 * p["n"], np.uint8), np.array(vk).ravel()]); refs.append((p, "k")); O.append(p["k"])
            p["n"] = N0 + len(vp); w_ = p["n"] > 65535 or p["w"]; neuf[p["x"]] = X.astype(np.uint32 if w_ else np.uint16).ravel().view(np.uint8); p["w"] = int(w_); R["tournees"] += len(add)
        R["absentes"] += int(reste.sum())
    out = bytearray(); ou = {}
    for o in O:
        while len(out) % 4: out.append(0)
        ou[o] = len(out); out.extend((neuf[o] if o in neuf else bloc[o]).tobytes())
    for d, q in refs: d[q] = ou[d[q]]
    if R["tournees"]: open(f"{sortie}/{nom}.bin", "wb").write(out); json.dump(j, open(f"{sortie}/{nom}.json", "w"), separators=(",", ":"))
    print("TOURNE", nom, json.dumps(R), flush=True)
if __name__ == "__main__":
    os.makedirs(sys.argv[1], exist_ok=True); cat = b.catalogue()
    for n in sys.argv[2:]:
        if n not in cat: print("TOURNE", n, "no openings (not made by this builder)"); continue
        try: retourne(n, sys.argv[1])
        except Exception: import traceback; print("RATE", n, traceback.format_exc()[-1500:], flush=True)
