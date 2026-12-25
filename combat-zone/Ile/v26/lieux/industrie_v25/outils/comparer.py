"""python comparer.py <folder A> <folder B> <piece> … : what differs between two builds of the same pieces: triangles by level and material (places, side they face), pictures, shade and lamp light, collisions, sheet"""
import json, sys, numpy as np
def lit(d, n):
    j = json.load(open(f"{d}/{n}.json")); b = np.fromfile(f"{d}/{n}.bin", np.uint8); O = {}
    for k, a in j["assets"].items():
        for l, L in a["parts"].items():
            for p in L:
                Q = b[p["p"]:p["p"] + p["n"] * 8].view(np.uint16).reshape(-1, 4)[:, :3] / 65535. * np.array(p["sz"]) + np.array(p["mn"]); X = b[p["x"]:p["x"] + p["i"] * (4 if p["w"] else 2)].view(np.uint32 if p["w"] else np.uint16).astype(int).reshape(-1, 3); U = b[p["u"]:p["u"] + p["n"] * 8].view(np.float32).reshape(-1, 2); C = b[p["c"]:p["c"] + p["n"] * 4].reshape(-1, 4) if "c" in p else np.zeros((p["n"], 4), np.uint8); K = b[p["k"]:p["k"] + p["n"] * 4].reshape(-1, 4) if "k" in p else np.zeros((p["n"], 4), np.uint8); O.setdefault((k, l, p["m"]), []).append((Q[X], U[X], C[X].astype(int), K[X].astype(int)))
        c = a["col"]; O[(k, "col", "")] = b[c["p"]:c["p"] + c["n"] * 36].tobytes()
    return j, {k: ([np.concatenate(v) for v in zip(*q)] if isinstance(q, list) else q) for k, q in O.items()}
def cles(T, pas=.004):
    """Each triangle by its middle and corners, whatever its turn; and the side it faces."""
    m = np.round(T.mean(1) / pas).astype(int); e = np.round(np.sort(np.linalg.norm(T - T.mean(1, keepdims=True), axis=2), 1) / pas).astype(int); n = np.cross(T[:, 1] - T[:, 0], T[:, 2] - T[:, 0]); n /= np.maximum(np.linalg.norm(n, axis=1, keepdims=True), 1e-12); return m, e, n
def compare(A, B, n):
    from scipy.spatial import cKDTree
    ja, a = lit(A, n); jb, b = lit(B, n); r = dict(tris=0, tournes=0, deplaces=0, manque=0, trop=0, teinte=0, ombre=0, col="same", fiche=[]); niv = {}; ou = {}
    for k in sorted(set(a) | set(b), key=str):
        if k[1] == "col":
            if a.get(k) != b.get(k): r["col"] = "DIFFERENT"
            continue
        ta, tb = (a[k][0] if k in a else np.zeros((0, 3, 3))), (b[k][0] if k in b else np.zeros((0, 3, 3))); niv.setdefault(k[1], [0, 0]); niv[k[1]][0] += len(ta); niv[k[1]][1] += len(tb)
        if not len(ta) or not len(tb): r["manque"] += len(ta); r["trop"] += len(tb); continue
        na, nb = cles(ta)[2], cles(tb)[2]; f = lambda T, n: np.concatenate([T.mean(1), np.sort(np.linalg.norm(T - T.mean(1, keepdims=True), axis=2), 1), n * .2], 1); d, i = cKDTree(f(tb, nb)).query(f(ta, na)); same = d < .004; dv = cKDTree(f(tb, nb)).query(f(ta, -na))[0]; d3 = cKDTree(f(ta, na)).query(f(tb, nb))[0]; flip = ~same & (dv < .004); ok = same | flip; d2 = np.where(d3 < .004, 0, np.where(cKDTree(f(ta, na)).query(f(tb, -nb))[0] < .004, 0, 1)); r["tris"] += len(ta); r["tournes"] += int(flip.sum()); r["manque"] += int((~ok).sum()); r["trop"] += int((d2 >= .004).sum())
        if (~ok).any(): ou[k[1] + ":" + k[2]] = int((~ok).sum())
        j0, s = i, same; r["teinte"] += int((a[k][2][s][:, 0, 3] != b[k][2][j0[s]][:, 0, 3]).sum()); r["ombre"] += int((np.abs(a[k][2][s][:, :, 2].mean(1) - b[k][2][j0[s]][:, :, 2].mean(1)) > 12).sum())
    for k in ja["assets"]:
        for q, v in ja["assets"][k].items():
            if q not in ("parts", "col") and v != jb["assets"].get(k, {}).get(q) and not (q == "garni" and v.get("l") == jb["assets"][k].get("garni", {}).get("l")): r["fiche"].append(q)
    if ja["butin"] != jb["butin"]: r["fiche"].append("butin")
    if ja["portes"] != jb["portes"]: r["fiche"].append("portes")
    r["niveaux"] = {k: tuple(v) for k, v in niv.items()}; r["ou"] = ou; return r
if __name__ == "__main__":
    for n in sys.argv[3:]: print(n, compare(sys.argv[1], sys.argv[2], n))
