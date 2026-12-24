"""python3 portes_libres.py <church> : the ways of the old building and of the new one, on the same grid. Nothing that could be reached before may be lost."""
import sys, json, numpy as np; sys.path.insert(0, "/tmp/claude-0/s/676820219990/scratchpad/v25/objets/outils")
from anciens import lire
O = "/tmp/claude-0/s/676820219990/scratchpad/v25/objets"; n = sys.argv[1]; pas = .1; Z = dict(eglise=.42, eglise_creuse=.1, chapelle=.04, chapelle_lierre=.09, eglise_ruine=.08)[n]
j = json.load(open(f"{O}/sortie/{n}.json")); b = np.fromfile(f"{O}/sortie/{n}.bin", np.uint8); c = j["assets"][n]["col"]; N = b[c["p"]:c["p"] + c["n"] * 36].view(np.float32).reshape(-1, 3, 3); V = lire(n)[1]; lo = V.reshape(-1, 3).min(0)[:2] - 2; hi = V.reshape(-1, 3).max(0)[:2] + 2; W, H = np.ceil((hi - lo) / pas).astype(int)
def libre(T):
    m = np.zeros((H, W), bool); nz = np.cross(T[:, 1] - T[:, 0], T[:, 2] - T[:, 0]); nz = np.abs(nz[:, 2]) / np.maximum(np.linalg.norm(nz, axis=1), 1e-9)
    for t in T[(T[:, :, 2].max(1) > Z + .45) & (T[:, :, 2].min(1) < Z + 1.7)]:
        k = max(2, int(max(np.linalg.norm(t[1] - t[0]), np.linalg.norm(t[2] - t[0]), np.linalg.norm(t[2] - t[1])) / .06)); q = np.array([(i / k, l / k) for i in range(k + 1) for l in range(k + 1 - i)]); p = t[0] + q[:, :1] * (t[1] - t[0]) + q[:, 1:] * (t[2] - t[0]); p = p[(p[:, 2] > Z + .45) & (p[:, 2] < Z + 1.7)]
        if len(p): i = ((p[:, :2] - lo) / pas).astype(int); i = i[(i >= 0).all(1) & (i[:, 0] < W) & (i[:, 1] < H)]; m[i[:, 1], i[:, 0]] = True
    r = 3; o = np.zeros_like(m)
    for y in range(-r, r + 1):
        for x in range(-r, r + 1):
            if x * x + y * y <= r * r + 1: o |= np.roll(np.roll(m, y, 0), x, 1)
    f = ~o; vu = np.zeros_like(f); L = [(1, 1)]; vu[1, 1] = True
    while L:
        K = []
        for y, x in L:
            for q in ((y + 1, x), (y - 1, x), (y, x + 1), (y, x - 1)):
                if 0 <= q[0] < H and 0 <= q[1] < W and f[q] and not vu[q]: vu[q] = True; K.append(q)
        L = K
    return f, vu
f0, v0 = libre(V); f1, v1 = libre(N); d = v0 & ~v1; from PIL import Image; im = np.zeros((H, W, 3), np.uint8) + 60; im[v1] = (150, 205, 150); im[f1 & ~v1] = (240, 60, 40); im[d & ~f1] = (120, 120, 200); Image.fromarray(im[::-1]).resize((W * 3, H * 3), 0).save(f"{O}/vues/_libre_{n}.png")
print(n, "atteint avant", round(v0.sum() * pas ** 2, 1), "apres", round(v1.sum() * pas ** 2, 1), "| pris par des meubles", round((d & ~f1).sum() * pas ** 2, 1), "| coupe du reste (piege)", round((f1 & ~v1 & v0).sum() * pas ** 2, 2), "m2")
