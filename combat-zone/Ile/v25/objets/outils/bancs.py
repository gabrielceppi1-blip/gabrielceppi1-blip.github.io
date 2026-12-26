"""Turns the pews of the two churches whose people sat with their backs to the altar. Each pew turns half round about its own middle; its shape for collisions turns with it. python3 bancs.py : checks, writes sortie/bancs.json"""
import json, numpy as np
S = "/tmp/claude-0/s/676820219990/scratchpad"; O = S + "/v25/objets"
def lire(f, n):
    j = json.load(open(f"{S}/plus21/{f}.json")); b = np.fromfile(f"{S}/plus21/{f}.bin", np.uint8); a = j["assets"][n]; o = {}
    for p in a["parts"]["near"]:
        P = b[p["p"]:p["p"] + p["n"] * 8].view(np.uint16).reshape(-1, 4)[:, :3] / 65535. * np.array(p["sz"]) + np.array(p["mn"]); N = b[p["r"]:p["r"] + p["n"] * 4].view(np.int8).reshape(-1, 4)[:, :3] / 127.; U = b[p["u"]:p["u"] + p["n"] * 8].view(np.float32).reshape(-1, 2); X = b[p["x"]:p["x"] + p["i"] * (4 if p["w"] else 2)].view(np.uint32 if p["w"] else np.uint16).astype(int); o[p["m"]] = np.concatenate([P[X], N[X], U[X]], 1).reshape(-1, 3, 8)
    c = a["col"]; return o, b[c["p"]:c["p"] + c["n"] * 36].view(np.float32).reshape(-1, 3, 3).copy(), a, j["mats"]
def dossier(T):
    """Where the back of a pew is: +1 towards the altar (north), -1 towards the door. The back = what rises above the seat, away from the ends."""
    P = T[..., :3].reshape(-1, 3); m = P.mean(0); h = P[:, 2].max(); q = P[P[:, 2] > h - .12]; x = np.abs(q[:, 0] - (P[:, 0].min() + P[:, 0].max()) / 2) < np.ptp(P[:, 0]) * .46; q = q[x] if x.any() else q; return float(q[:, 1].mean() - (P[:, 1].min() + P[:, 1].max()) / 2)
def tourne(T, cx, cy):
    Q = T.copy(); Q[..., 0] = 2 * cx - T[..., 0]; Q[..., 1] = 2 * cy - T[..., 1]
    if T.shape[-1] > 3: Q[..., 3] = -T[..., 3]; Q[..., 4] = -T[..., 4]
    return Q
if __name__ == "__main__":
    o, C, a, _ = lire("village", "eglise"); pl, gr = o["Planches"], o["Planches grises"]; c = pl[..., :3].mean(1); k = (np.abs(c[:, 0]) < 3.2) & (c[:, 1] > -8) & (c[:, 1] < 2.4) & (c[:, 2] < 1.6); s = 0
    for i in range(10):
        y = -7.36 + 1.02 * i; q = pl[k & (np.abs(c[:, 1] - y) < .42)]
        if len(q): d = dossier(q); s += d > 0; print("eglise rang", i, round(y, 2), "dossier", round(d, 2), "vers", "l'autel (faux)" if d > 0 else "la porte (juste)")
    e = np.abs(C[..., 1].mean(1) + 2.8) < 5.4; z = C[..., 2]; b = e & (np.abs(C[..., 0].mean(1)) < 3.3) & (z.max(1) > .7) & (z.max(1) < 1.7); print("faces de choc des bancs", b.sum(), "hauteurs", np.unique(z[b].round(2))[:12])
    o, C, a, _ = lire("plus_ville", "eglise_creuse"); T = o["Ruine plancher"]; c = T[..., :3].mean(1)
    for y in np.unique((c[:, 1] * 1).round(0)): q = T[(np.abs(c[:, 1] - y) < .5)]; print("creuse", y, len(q), "dossier", round(dossier(q), 2))
