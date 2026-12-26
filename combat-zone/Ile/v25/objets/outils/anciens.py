"""Reads a building of the game as loose triangles: {(layer, material): [t,3,8]}, its shapes for collisions, its asset."""
import json, numpy as np
S = "/tmp/claude-0/s/676820219990/scratchpad"
FICH = dict(eglise="village", eglise_creuse="plus_ville", chapelle="plus_dedans", chapelle_lierre="plus_dedans", eglise_ruine="plus_dedans"); _c = {}
def lire(n):
    f = FICH[n]
    if f not in _c: _c[f] = (json.load(open(f"{S}/plus21/{f}.json")), np.fromfile(f"{S}/plus21/{f}.bin", np.uint8))
    j, b = _c[f]; a = j["assets"][n]; o = {}
    for l, L in a["parts"].items():
        for p in L:
            P = b[p["p"]:p["p"] + p["n"] * 8].view(np.uint16).reshape(-1, 4)[:, :3] / 65535. * np.array(p["sz"]) + np.array(p["mn"]); N = b[p["r"]:p["r"] + p["n"] * 4].view(np.int8).reshape(-1, 4)[:, :3] / 127.; U = b[p["u"]:p["u"] + p["n"] * 8].view(np.float32).reshape(-1, 2); X = b[p["x"]:p["x"] + p["i"] * (4 if p["w"] else 2)].view(np.uint32 if p["w"] else np.uint16).astype(int); o[(l, p["m"])] = np.concatenate([P[X], N[X], U[X]], 1).reshape(-1, 3, 8)
    c = a["col"]; C = b[c["p"]:c["p"] + c["n"] * 36].view(np.float32).reshape(-1, 3, 3).copy() if c["n"] else np.zeros((0, 3, 3)); return o, C, a, j["mats"], b
def morceaux(T, q=200):
    k = np.round(T[..., :3].reshape(-1, 3) * q).astype(int); _, v = np.unique(k, axis=0, return_inverse=True); v = v.ravel().reshape(-1, 3); p = np.arange(v.max() + 1)
    def f(i):
        while p[i] != i: p[i] = p[p[i]]; i = p[i]
        return i
    for a, b, c in v.tolist():
        for x, y in ((a, b), (b, c)):
            x, y = f(x), f(y)
            if x != y: p[x] = y
    r = np.array([f(i) for i in v[:, 0]]); return [np.where(r == g)[0] for g in np.unique(r)]
