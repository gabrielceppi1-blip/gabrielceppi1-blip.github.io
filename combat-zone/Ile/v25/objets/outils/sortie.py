"""From shapes to the pack of the game: light asked to Blender (cuisson/), then parts near/far/in/meuble, col, sols, garni, butin."""
import json, math, os, sys, subprocess, numpy as np
from mlib import *; import mlib
from base import Paquet
CU = O + "/cuisson"; os.makedirs(CU, exist_ok=True); os.makedirs(O + "/sortie", exist_ok=True); SL = 1024
mg = lambda n, c, r=None, **k: dict(couleur=c, relief=None, rugosite_metal=None, teinte=[1, 1, 1], rugosite=.5, metal=0., verre=False, **k)
MATS = dict(mag_fiche=mg("", "mag_fiche_col.webp"), mag_produits=mg("", "mag_produits_col.webp"), mag_frais=mg("", "mag_frais_col.webp"), mag_lueur=mg("", "mag_fiche_col.webp"), mag_traces=mg("", "mag_traces_col.webp"), mag_sol={**mg("", "mag_sol_col.webp"), "relief": "mag_sol_nor.webp"}); MATS["Vitrage glass"] = {"teinte": [.1, .14, .15], "rugosite": .04, "metal": 0., "verre": True}
MATS["kit_vitre"] = {"teinte": [.05, .06, .07], "rugosite": .08, "metal": 0., "verre": True}
for k in "kit_crepi kit_brique kit_zinc kit_pierre_seuil kit_pierre_taille kit_moellon kit_planches kit_poutre kit_fer sol_trottoir sol_gravier kit_tuile kit_bois_peint".split(): MATS[k] = dict(couleur=k + "_col.webp", relief=k + "_nor.webp", rugosite_metal=k + "_arm.webp", teinte=[1, 1, 1], rugosite=.85, metal=0., verre=False)
def pieces(F):
    n = sorted({g[0] for g in F.garni}); D = {}
    for k in n: A = produit(k.split("_", 2)[2], k.startswith("d_mags")); D[k] = indexe(A)
    return n, D
def pose(g, V): a = math.radians(g[4]); c, s = math.cos(a), math.sin(a); M = np.array([[c, -s, 0], [s, c, 0], [0, 0, 1.]]); return V[:, :3] @ M.T + np.array(g[1:4]), V[:, 3:6] @ M.T
def rects(F):
    G = {}
    for q in F.quads:
        g = q["g"]
        if g["id"] not in G: G[g["id"]] = dict(g=g, w=int(math.ceil(g["w"] * g["d"])) + 2, h=int(math.ceil(g["h"] * g["d"])) + 2)
    x = y = row = 0
    for k, v in sorted(G.items(), key=lambda t: -t[1]["h"]):
        if x + v["w"] + 2 > SL: x, y, row = 0, y + row + 2, 0
        v["x"], v["y"] = x, y; x += v["w"] + 2; row = max(row, v["h"]); assert y + v["h"] <= SL, "lum"
    return G
def leg(q, G): v = G[q["g"]["id"]]; g = v["g"]; e = q["p"] - g["o"]; a, b = e @ np.asarray(g["ax"], float), e @ np.asarray(g["ay"], float); return np.stack([(v["x"] + 1 + a / g["w"] * (v["w"] - 2)) / SL, (v["y"] + 1 + b / g["h"] * (v["h"] - 2)) / SL], 1)
def normale(p): n = np.cross(p[1] - p[0], p[2] - p[0]); return n / (np.linalg.norm(n) or 1)
def compact(T):
    A = T.reshape(-1, 12); q = np.concatenate([np.round(A[:, :3], 4), np.round(A[:, 3:6], 2), np.round(A[:, 6:8], 5), np.round(A[:, 8:12])], 1); _, f, inv = np.unique(q, axis=0, return_index=True, return_inverse=True); inv = inv.ravel(); C = T[..., :3].mean(1)[f // 3]; return A[f], inv, C
def ecrit(nom, F, S0, PLACES, L, feuilles=(), args=(), gain=None, far=True, lampes=None, ciel=15.):
    spp = next((a for a in args if a.isdigit()), "24"); G = rects(F); n, D = pieces(F); K = {k: compact(np.concatenate(v)) for k, v in F.T.items()}
    if "vite" not in args:
        P, N = [], []
        for (l, m), (A, inv, C) in K.items():
            if l != "meuble": continue
            v = C - A[:, :3]; d = np.maximum(np.linalg.norm(v, axis=1, keepdims=True), 1e-9); P.append(A[:, :3] + v * np.minimum(.12, .03 / d) + A[:, 3:6] * .008); N.append(A[:, 3:6])
        for g in F.garni: V, X = D[g[0]]; p, m = pose(g, V); c = p.mean(0); v = c - p; d = np.maximum(np.linalg.norm(v, axis=1, keepdims=True), 1e-9); P.append(p + v * np.minimum(.1, .004 / d) + m * .006); N.append(m)
        occ = [K[k][0][K[k][1]][:, :3] for k in K if k[1] not in ("Vitrage glass", "mag_traces", "mag_lueur")] + [pose(g, D[g[0]][0])[0][D[g[0]][1]] for g in F.garni]
        np.savez(f"{CU}/{nom}.npz", P=np.concatenate(P).astype(np.float32), N=np.concatenate(N).astype(np.float32), O=np.concatenate(occ).astype(np.float32), Q=np.array([q["p"] for q in F.quads], np.float32), L=np.array([leg(q, G) for q in F.quads], np.float32), sol=np.array([q["m"] == "mag_sol" for q in F.quads]))
        lp = lampes if lampes is not None else [[x, y, L["H"] - .02, .52, 1.12, 46 * (1 if L["ETAT"][(i, j)] == 1 else .7)] for i, x in enumerate(L["LX"]) for j, y in enumerate(L["LY"]) if L["ETAT"][(i, j)]] + [[-7.2, 12.7, 2.9 + S0, 1.2, .28, 55], [6.8, 12.7, 2.9 + S0, 1.2, .28, 40]]
        json.dump(dict(sol=next((i for i, k in enumerate(G) if k == "sol"), 0), S=SL, rects=[[v["x"], v["y"], v["w"], v["h"]] for v in G.values()], lampes=lp, frigos=L.get("frigos", []), ciel=ciel), open(f"{CU}/{nom}.json", "w"))
        if "faux" in args:                                    # flat light, only to look at the shapes
            from PIL import Image
            Nn = np.concatenate(N); np.save(f"{CU}/{nom}_e.npy", np.clip(74 + 14 * Nn[:, 2:3] - 8 * np.abs(Nn[:, 0:1]) + np.zeros((1, 3)), 0, 255).astype(np.uint8)); Image.new("RGB", (SL, SL), (78, 77, 73)).save(f"{O}/sortie/lum_{nom}.webp", quality=95)
        else: r = subprocess.run(["flock", S + "/v16/blender.lock", S + "/blender/env/bin/python", O + "/outils/cuire_mag.py", nom, spp], capture_output=True, text=True); print("" if "faux" in args else "\n".join(l for l in ("" if "faux" in args else r.stdout + r.stderr).split("\n") if "LUM" in l or "rror" in l)[-1500:])
    if "faux" not in args and os.path.exists(f"{CU}/{nom}_hdr.npz"): from force import force; force(nom, gain or .70)
    E = np.load(f"{CU}/{nom}_e.npy"); e0 = 0; Pq = Paquet(); a = dict(parts={})
    lo, hi = np.array([1e9] * 3), np.array([-1e9] * 3)
    for (l, m), (A, inv, C) in sorted(K.items()):
        T = A[inv].reshape(-1, 3, 12); mn, mx = A[:, :3].min(0), A[:, :3].max(0); sz = np.maximum(mx - mn, 1e-5); ps = np.zeros((len(A), 4), np.uint16); ps[:, :3] = np.round((A[:, :3] - mn) / sz * 65535); nn = np.zeros((len(A), 4), np.int8); nn[:, :3] = np.round(np.clip(A[:, 3:6], -1, 1) * 127); ix = inv.astype(np.uint32 if len(A) > 65535 else np.uint16); p = dict(m=m, n=len(A), i=len(ix), w=int(ix.dtype == np.uint32), p=Pq.store(ps), r=Pq.store(nn), u=Pq.store(A[:, 6:8].astype(np.float32)), x=Pq.store(ix), mn=[round(float(v), 5) for v in mn], sz=[round(float(v), 5) for v in sz], c=Pq.store(np.clip(np.round(A[:, 8:12]), 0, 255).astype(np.uint8)))
        a["parts"].setdefault(l, []).append(p); Pq.mats[m] = 1
        if l == "near": lo, hi = np.minimum(lo, mn), np.maximum(hi, mx)
    for (l, m), (A, inv, C) in K.items():                     # same order as the light
        if l != "meuble": continue
        p = next(q for q in a["parts"]["meuble"] if q["m"] == m); k = np.full((len(A), 4), 255, np.uint8); k[:, :3] = E[e0:e0 + len(A)]; e0 += len(A); p["k"] = Pq.store(k)
    a["parts"]["meuble"].sort(key=lambda p: p["m"] in ("mag_traces", "Vitrage glass"))
    ins = {}
    for q in F.quads: ins.setdefault(q["m"], []).append(q)
    for m, Q in ins.items():
        A = np.array([[*p, *normale(q["p"]), *u, *l, *q["c"], 255] for q in Q for p, u, l in zip(q["p"], q["uv"], leg(q, G))]); X = np.array([[4 * i + j for j in (0, 1, 2, 0, 2, 3)] for i in range(len(Q))]).ravel(); q = np.round(A, 5); _, f, inv = np.unique(q, axis=0, return_index=True, return_inverse=True); X = inv.ravel()[X]; A = A[f]; mn, mx = A[:, :3].min(0), A[:, :3].max(0); sz = np.maximum(mx - mn, 1e-5); ps = np.zeros((len(A), 4), np.uint16); ps[:, :3] = np.round((A[:, :3] - mn) / sz * 65535); nn = np.zeros((len(A), 4), np.int8); nn[:, :3] = np.round(A[:, 3:6] * 127)
        a["parts"].setdefault("in", []).append(dict(m=m, n=len(A), i=len(X), w=0, p=Pq.store(ps), r=Pq.store(nn), u=Pq.store(A[:, 6:8].astype(np.float32)), x=Pq.store(X.astype(np.uint16)), mn=[round(float(v), 5) for v in mn], sz=[round(float(v), 5) for v in sz], l=Pq.store(A[:, 8:10].astype(np.float32)), c=Pq.store(np.clip(A[:, 10:14], 0, 255).astype(np.uint8)))); Pq.mats[m] = 1
    if far:
        from loin import loin; H = loin(nom, S0)
        for m, T in H.items(): a["parts"].setdefault("far", []).append(Pq.part(m, T[..., :8], T[..., 8:12]))
    k0 = Pq.store(E[e0:].astype(np.uint8)) if F.garni else -1
    if F.garni: a["garni"] = dict(l=F.garni, k=k0)
    c = np.array(F.col, np.float32); a["col"] = dict(n=len(c), p=Pq.store(c)); a.update(L.get("plus", {})); a["lamps"] = L.get("lamps", []); a["plein"] = 1
    if "LX" in L: a["neons"] = dict(x=L["LX"][0], dx=L["LX"][1] - L["LX"][0], nx=len(L["LX"]), y=L["LY"][0], dy=L["LY"][1] - L["LY"][0], ny=len(L["LY"]), h=L["H"], l=[.26, .56], etat=[L["ETAT"][(i, j)] for j in range(len(L["LY"])) for i in range(len(L["LX"]))], blocs=L.get("blocs", []))
    Pq.assets[nom] = a
    for t, G_ in feuilles: Pq.assets[f"porte_{nom}_{t}"] = dict(parts=dict(near=[Pq.part(m, np.concatenate(v)[..., :8], np.concatenate(v)[..., 8:12]) for (l, m), v in G_.T.items()]), col=dict(n=0, p=0), lamps=[]); [Pq.mats.__setitem__(m, 1) for (l, m) in G_.T]
    for g in n: V, X = D[g]; Pq.assets[g] = dict(parts=dict(near=[Pq.part("mag_produits", V[X].reshape(-1, 3, 12)[..., :8])]), col=dict(n=0, p=0), lamps=[])
    # order of the light = order of the points of the pack: the pieces are written again with their own numbering
    if F.garni:
        k = []; e = e0; ordre = {}
        for g in n:
            V, X = D[g]; p = Pq.assets[g]["parts"]["near"][0]; b = np.frombuffer(bytes(Pq.blob), np.uint8); q = b[p["p"]:p["p"] + p["n"] * 8].view(np.uint16).reshape(-1, 4)[:, :3] / 65535. * np.array(p["sz"]) + np.array(p["mn"]); m = b[p["r"]:p["r"] + p["n"] * 4].view(np.int8).reshape(-1, 4)[:, :3] / 127.; u = b[p["u"]:p["u"] + p["n"] * 8].view(np.float32).reshape(-1, 2); Z = np.concatenate([q * 100, m * 2, u * 40], 1); W = np.concatenate([V[:, :3] * 100, V[:, 3:6] * 2, V[:, 6:8] * 40], 1); ordre[g] = np.array([np.argmin(((W - z) ** 2).sum(1)) for z in Z])
        for g in F.garni: V, X = D[g[0]]; k.append(E[e:e + len(V)][ordre[g[0]]]); e += len(V)
        a["garni"]["k"] = Pq.store(np.concatenate(k).astype(np.uint8))
    x = np.array(PLACES) if len(PLACES) else np.zeros((0, 4)); B = []
    for x0, y0, x1, y1, z in L["sols"]:
        a.setdefault("sols", []).append([x0, y0, x1, y1, round(z, 3)])
        for i in np.arange(x0 + .5, x1 - .4, .5):
            for j in np.arange(y0 + .5, y1 - .4, .5):
                if not len(x) or not ((x[:, 0] - .34 < i) & (x[:, 2] + .34 > i) & (x[:, 1] - .34 < j) & (x[:, 3] + .34 > j)).any(): B.append([round(float(i), 2), round(float(j), 2), round(z, 3)])
    Pq.butin[nom] = B; Pq.portes[nom] = L["portes"]; Pq.ecrit(f"{O}/sortie/{nom}", MATS); tr = {l: sum(p["i"] // 3 for p in v) for l, v in a["parts"].items()}; tg = sum(len(D[g[0]][1]) // 3 for g in F.garni)
    print(nom, f"{len(Pq.blob) / 1e6:.1f} Mo", tr, "garni", len(F.garni), tg, "| total pres", tr.get("near", 0) + tr.get("in", 0) + tr.get("meuble", 0) + tg, "| dessins", sum(len(v) for l, v in a["parts"].items() if l != "far") + (1 if F.garni and not any(p["m"] == "mag_produits" for p in a["parts"].get("meuble", [])) else 1 if F.garni else 0) + sum(len(Pq.assets[f"porte_{nom}_{t}"]["parts"]["near"]) for t, _ in feuilles), "| butin", len(B), "col", len(c))
