"""python ensembles26.py : farms and park as they stand together: do two buildings or a thing of the yard meet, is there 1.2 m free before every door and from the gate to every door (a man of 0.6 m, plain ground)."""
import json, math, sys, os, numpy as np
O = os.path.dirname(os.path.abspath(__file__)); S = "/tmp/claude-0/s/676820219990/scratchpad/v22/maisons/"; sys.path[:0] = [O, S + "outils"]; import liste26
E = {n: L + [("cour_" + n.replace("ferme", "fer"), 0, 0, 0)] for n, L in liste26.FERMES.items()}; E["domaine_21"] = [("maison_man_21", 0, 10, 0), ("parc_man_21", 0, 0, 0)]; q = .15
for e, L in E.items():
    X = np.arange(-32, 32, q); own = np.zeros((len(X), len(X)), int); bad = {}; D = []
    for k, (n, x, y, t) in enumerate(L):
        a = json.load(open(S + f"sortie/{n}.json"))["assets"][n]; b = np.fromfile(S + f"sortie/{n}.bin", np.uint8); T = b[a["col"]["p"]:a["col"]["p"] + a["col"]["n"] * 36].view(np.float32).reshape(-1, 3, 3).astype(float); g = math.radians(t); c, s = math.cos(g), math.sin(g); R = np.stack([T[..., 0] * c - T[..., 1] * s + x, T[..., 0] * s + T[..., 1] * c + y, T[..., 2]], -1); m = np.zeros_like(own, bool)
        for w in np.linspace(0, 1, 60):                      # edges and middles of all that stops a body between 0.4 and 1.7 m
            for i, j in ((0, 1), (1, 2), (2, 0)): P = R[:, i] * (1 - w) + R[:, j] * w; P = P[(P[:, 2] > .4) & (P[:, 2] < 1.7)]; m[np.clip(((P[:, 1] + 32) / q).astype(int), 0, len(X) - 1), np.clip(((P[:, 0] + 32) / q).astype(int), 0, len(X) - 1)] = 1
        if n.startswith("maison"):
            p = a["pied"]; XX, YY = np.meshgrid(X - x, X - y); u, v = XX * c + YY * s, -XX * s + YY * c; m |= (u > p[0]) & (u < p[2]) & (v > p[1]) & (v < p[3])
            for d in {(*b_["d"], b_["v"]) for b_ in a["battants"]}: o = dict(s=(0, -1), n=(0, 1), e=(1, 0), w=(-1, 0))[d[2]]; h = 2.2 + a["battants"][0]["z"] * 1.3; u0, v0 = d[0] + o[0] * h, d[1] + o[1] * h; D.append((n, d[2], u0 * c - v0 * s + x, u0 * s + v0 * c + y))
        z = m & (own > 0)
        for w in np.unique(own[z]): bad[(L[w - 1][0], n)] = int((z & (own == w)).sum())
        own[m] = k + 1
    from scipy import ndimage as nd
    F = ~nd.binary_dilation(own > 0, iterations=2); lab, _ = nd.label(F); I = lambda x, y: lab[max(0, int((y + 32) / q) - 4):int((y + 32) / q) + 5, max(0, int((x + 32) / q) - 4):int((x + 32) / q) + 5]; out = lab[3, 3]; print(e, "meet:", bad or "none", "| doors shut in:", [(n[7:], v) for n, v, x, y in D if not (I(x, y) == out).any()] or "none")
