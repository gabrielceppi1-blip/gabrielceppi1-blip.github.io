"""python batir.py <piece> … [vite] : the shell at three distances with its things, shade and lamps, one pack in sortie/"""
import time, importlib
from halles import *
MODULES = ["entrepots", "port", "bases", "bases2", "usines", "routes", "grues", "bateaux"]
MATS = {}
def mats():
    IM = dict(ind_enduit="kit_crepi", ind_bois="kit_bois_peint", ind_fer="kit_fer", ind_zinc="kit_zinc", ind_brique="kit_brique", ind_brique_claire="kit_brique_claire", ind_planches="kit_planches", ind_poutre="kit_poutre")
    for m in ("ind_tole", "ind_peint", "ind_ondulee", "ind_plaques", "ind_beton", "ind_beton_use", "ind_dalle", "ind_larmee", "ind_toile", *IM): i = IM.get(m, m); MATS[m] = dict(couleur=i + "_col.webp", relief=i + "_nor.webp", rugosite_metal=i + "_arm.webp", rugosite=.9, metal=0., verre=False)
    for m, i in (("ind_signes", "ind_signes"), ("ind_flaque", "ind_signes"), ("ind_grille_wire", "ind_grille"), ("ind_filet_wire", "ind_filet")): MATS[m] = dict(couleur=i + "_col.webp", rugosite=.7, metal=0., verre=False)
    for m in ("ind_verre_wire glass", "ind_lampe", "ind_braise", "ind_noir"): MATS[m] = dict(teinte=[.1, .1, .1], rugosite=.5, metal=0., verre=False)
mats()
def catalogue():
    C = {}
    for m in MODULES:
        if os.path.exists(f"{ICI}/outils/{m}.py"): C.update(importlib.import_module(m).PIECES)
    return C
def fabrique(nom, vite=False):
    t0 = time.time(); d = catalogue()[nom]; f = d["f"]; P = Paquet(); a = dict(parts={}, lamps=[], plein=1); N = {}; Q = None
    for couche, loin, moyen in (("near", 0, 0), ("moyen", 0, 1), ("far", 1, 0)):
        if loin and d.get("loin"): B = Kit(d.get("graine", 1), True, False); d["loin"](B)
        elif couche == "moyen" and d.get("sans_moyen"): continue
        else: B = Kit(d.get("graine", 1), bool(loin), bool(moyen)); f(B)
        B.T = {k: v for k, v in B.T.items() if v and (not loin or k[0] == "near")}
        K, C = couleurs(B, 7, 5 if vite else 22 if couche == "near" else 12)
        for (l, m), T in sorted(K.items(), key=lambda q: q[0][1]): L = couche if l == "near" or couche != "near" else l; (couche == "near" or l == "near" or m) and a["parts"].setdefault(L, []).append(P.part(m, T, C[(l, m)]))
        if loin: a["parts"]["far"] = a["parts"].get("far", [])
        N[couche] = {l: sum(len(T) for (q, m), T in K.items() if q == l) for l in {q[0] for q in K}}
        if couche == "near":
            Q = np.concatenate([v[..., :3].reshape(-1, 3) for v in K.values()]); col = np.array(B.col, np.float32); G = B; dess = {l: len({m for q, m in K if q == l}) for l in {q[0] for q in K}}; gros = sorted(((len(v), m) for (l, m), v in K.items()), reverse=True)[:6]
    # several entries of one material in one layer are grouped
    a["col"] = dict(n=len(col), p=P.store(col.reshape(-1))); a["taille"] = [round(float(v), 2) for v in (*Q.min(0), *Q.max(0))]; a["pied"] = [round(float(v), 2) for v in d["pied"]]; a["vieux"] = d["vieux"]
    if d.get("sols"): a["sols"] = d["sols"]
    if d.get("exact"): a["plein"] = 0
    if d.get("battants"):                                # true doors (key E): the leaves are pieces of the same pack
        old = json.load(open(ICI + "/actifs.json"))[d["vieux"]][0]["battants"]; a["battants"] = []; V = {}
        for q in old:
            cle = (round(q["w"], 2), round(q["h"], 2), q["s"]); n = V.get(cle)
            if n is None:
                n = V[cle] = f"porte_{nom}_{len(V)}"; L = Kit(3); w, h, s_ = q["w"] - .012, q["h"] - .01, q["s"]; f_ = R((0, 0, 0), (1, 0, 0), (0, 0, 1)); x0, x1 = (0, w) if s_ > 0 else (-w, 0); L.boite(f_, x0, x1, 0, h, -.028, .028, PE, "xXyYzZ", d["battants"])
                for g in (1, -1):
                    r = f_ if g > 0 else R((0, 0, 0), (-1, 0, 0), (0, 0, 1)); u0, u1 = (x0, x1) if g > 0 else (-x1, -x0); [L.boite(r, u0 + .10, u1 - .10, a_, b_, .028, .040, PE, "xXyYZ", d["battants"]) for a_, b_ in ((.12, h * .33), (h * .38, h * .62))]; [L.boite(r, u0 + .02, u1 - .02, z_, z_ + .05, .028, .036, FE, "xXyYZ") for z_ in (.05, h - .12)]; p_ = u1 - .13 if (s_ > 0) == (g > 0) else u0 + .04; L.boite(r, p_, p_ + .09, 1.0, 1.05, .028, .085, FE, "xXyYZ"); L.boite(r, (u0 + u1) / 2 - .16, (u0 + u1) / 2 + .16, h * .70, h * .88, .028, .040, FE, "xXyYZ")
                Kl, Cl = couleurs(L, 7, 8); P.assets[n] = dict(parts=dict(near=[P.part(m, T, Cl[(l, m)]) for (l, m), T in sorted(Kl.items(), key=lambda v: v[0][1])]), col=dict(n=0, p=0), lamps=[])
            a["battants"].append({**q, "m": n, "t": "metal"})
    a["lamps"] = [[round(float(v), 2) for v in l[:3]] for l in G.lampes]; a["dedans"] = [[round(float(v), 2) for v in b] for b in G.dedans]
    if d.get("butin"): P.butin[nom] = d["butin"]
    if G.garni: meubles(P, a, G)
    P.assets[nom] = a; P.ecrit(f"{SORTIE}/{nom}", MATS); print(f"FAIT {nom} near {N['near']} moyen {N.get('moyen')} far {N['far']} draws {dess} col {len(col)} lamps {len(G.lampes)} {len(P.blob) / 1e6:.2f} Mo {time.time() - t0:.0f} s biggest {gros}", flush=True)
def meubles(P, a, B):
    """Pieces of the game (garni), with the light that falls on each point."""
    from mathutils.bvhtree import BVHTree
    A = json.load(open(ICI + "/actifs.json")); K = {k: np.concatenate(v) for k, v in B.T.items()}; F = [k for k in K if k[1] not in SANS]; V = np.concatenate([K[k][..., :3] for k in F]).reshape(-1, 3); g = 90.; V = np.concatenate([V, [(-g, -g, B.sol_ext), (g, -g, B.sol_ext), (g, g, B.sol_ext), (-g, g, B.sol_ext)]]); n = len(V) - 4; X = np.arange(n).reshape(-1, 3).tolist() + [[n, n + 1, n + 2], [n, n + 2, n + 3]]; bvh = BVHTree.FromPolygons(V.tolist(), X, all_triangles=True); out = []; ry = 14; a_ = np.arange(ry) * 2.39996; h = np.sqrt((np.arange(ry) + .5) / ry); D = np.stack([np.cos(a_) * h, np.sin(a_) * h, np.sqrt(1 - h * h)], 1)
    for it in B.garni:
        nom, x, y, z, deg, sx, sy, sz = it; v, f = A[nom]; b = np.fromfile(f"{S}/plus21/{f[:-5]}.bin", np.uint8); c, k = math.cos(math.radians(deg)), math.sin(math.radians(deg))
        for p in v["parts"]["near"]:
            Q = b[p["p"]:p["p"] + p["n"] * 8].view(np.uint16).reshape(-1, 4)[:, :3] / 65535. * np.array(p["sz"]) + np.array(p["mn"]); M = b[p["r"]:p["r"] + p["n"] * 4].view(np.int8).reshape(-1, 4)[:, :3] / 127.; Q = Q * [sx, sy, sz]; W = np.stack([x + Q[:, 0] * c - Q[:, 1] * k, y + Q[:, 0] * k + Q[:, 1] * c, z + Q[:, 2]], 1); M = np.stack([M[:, 0] * c - M[:, 1] * k, M[:, 0] * k + M[:, 1] * c, M[:, 2]], 1)
            key = np.round(np.concatenate([W * 7, M * 1.6], 1)).astype(int); _, fi, inv = np.unique(key, axis=0, return_index=True, return_inverse=True); E = np.zeros((len(fi), 3))
            for i, j in enumerate(fi):
                o = W[j] + M[j] * .05; m = N3(M[j]); u = N3(np.cross((0, 0, 1) if abs(m[2]) < .9 else (1, 0, 0), m)); w = np.cross(m, u); t = 0.
                for d in (D[:, :1] * u + D[:, 1:2] * w + D[:, 2:] * m).tolist(): q = bvh.ray_cast(o, d, 60.)[3]; t += 1. if q is None else min(.3, .04 + .02 * q)
                E[i] = np.array([.80, .95, 1.1]) * (t / ry) ** 1.1 * 1.5 + .03
                for (lx, ly, lz, col, port, bas) in B.lampes:
                    dv = V3(lx, ly, lz) - o; d = np.linalg.norm(dv)
                    if d > port or d < .05: continue
                    dv /= d; cs = max(0, dv @ m)
                    if bas: cs *= min(1., max(0., (dv[2] - .18) / .35))
                    if cs > .02 and bvh.ray_cast(o, dv, d - .12)[0] is None: E[i] += np.array(col) * cs / (d * d + .6) * (1 - (d / port) ** 2) ** 2 * 24.
            out.append(np.clip(np.sqrt(E[inv.ravel()] / 11.25) * 255, 0, 255).astype(np.uint8).reshape(-1))
    a["garni"] = dict(l=[[it[0], *[round(float(v), 3) for v in it[1:]]] for it in B.garni], k=P.store(np.concatenate(out)))
if __name__ == "__main__":
    v = "vite" in sys.argv
    for n in sys.argv[1:]:
        if n == "vite": continue
        try: fabrique(n, v)
        except Exception: import traceback; print("RATE", n, traceback.format_exc()[-420:], flush=True)
