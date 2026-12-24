"""python3 marche.py <pack> : where a body of 34 cm can stand and go, from the first door; prints what cannot be reached and draws the plan."""
import json, sys, numpy as np
from PIL import Image
O = "/tmp/claude-0/s/676820219990/scratchpad/v25/objets"; n = sys.argv[1]; j = json.load(open(f"{O}/sortie/{n}.json")); b = np.fromfile(f"{O}/sortie/{n}.bin", np.uint8); a = j["assets"][n]; c = a["col"]; T = b[c["p"]:c["p"] + c["n"] * 36].view(np.float32).reshape(-1, 3, 3)
z0 = a["sols"][0][4]; lo = np.array(a["taille"][:2]) - 2.5; hi = np.array(a["taille"][3:5]) + 2.5; pas = .08; W, H = np.ceil((hi - lo) / pas).astype(int); mur = np.zeros((H, W), bool)
nz = np.cross(T[:, 1] - T[:, 0], T[:, 2] - T[:, 0]); nz = np.abs(nz[:, 2]) / np.maximum(np.linalg.norm(nz, axis=1), 1e-9)
for t, u in zip(T, nz):
    if t[:, 2].max() < z0 + .32 or t[:, 2].min() > z0 + 1.75: continue
    if u > .75 and t[:, 2].min() > z0 - 1 and t[:, 2].max() < z0 + .33: continue
    k = max(2, int(max(np.linalg.norm(t[1] - t[0]), np.linalg.norm(t[2] - t[0]), np.linalg.norm(t[2] - t[1])) / .05)); q = np.array([(i / k, l / k) for i in range(k + 1) for l in range(k + 1 - i)]); p = t[0] + q[:, :1] * (t[1] - t[0]) + q[:, 1:] * (t[2] - t[0]); p = p[(p[:, 2] > z0 + .32) & (p[:, 2] < z0 + 1.75)]
    if len(p): i = ((p[:, :2] - lo) / pas).astype(int); i = i[(i >= 0).all(1) & (i[:, 0] < W) & (i[:, 1] < H)]; mur[i[:, 1], i[:, 0]] = True
r = .34; k = int(r / pas) + 1; dy, dx = np.mgrid[-k:k + 1, -k:k + 1]; d = [(y, x) for y, x in zip(dy.ravel(), dx.ravel()) if math_ok] if False else [(int(y), int(x)) for y, x in zip(dy.ravel(), dx.ravel()) if (y * y + x * x) * pas * pas <= r * r]; pris = np.zeros_like(mur)
for y, x in d: pris |= np.roll(np.roll(mur, y, 0), x, 1)
libre = ~pris; vu = np.zeros_like(mur); p = j["portes"][n][0]; dd = dict(s=(0, -1), n=(0, 1), e=(1, 0), w=(-1, 0))[p[2]]; s = (int((p[1] + dd[1] * 1. - lo[1]) / pas), int((p[0] + dd[0] * 1. - lo[0]) / pas)); L = [s]; vu[s] = True; print("depart libre", libre[s])
while L:
    N = []
    for y, x in L:
        for q in ((y + 1, x), (y - 1, x), (y, x + 1), (y, x - 1)):
            if 0 <= q[0] < H and 0 <= q[1] < W and libre[q] and not vu[q]: vu[q] = True; N.append(q)
    L = N
ded = np.zeros_like(mur)
for x0, y0, x1, y1, z in a["sols"]: ded[int((y0 - lo[1]) / pas):int((y1 - lo[1]) / pas), int((x0 - lo[0]) / pas):int((x1 - lo[0]) / pas)] = True
f = libre & ded; print("sol libre", round(f.sum() * pas * pas, 1), "m2, atteint", round((f & vu).sum() * pas * pas, 1), "m2")
for q in j["portes"][n]: d_ = dict(s=(0, 1), n=(0, -1), e=(-1, 0), w=(1, 0))[q[2]]; g = [(int((q[1] + d_[1] * t - lo[1]) / pas), int((q[0] + d_[0] * t - lo[0]) / pas)) for t in (-.9, 0., .9)]; print("porte", q, "dehors, seuil, dedans atteints", [bool(vu[z]) for z in g])
u = [(round(q[0], 1), round(q[1], 1)) for q in j["butin"][n] if not vu[int((q[1] - lo[1]) / pas), int((q[0] - lo[0]) / pas)]]; print("places de butin hors d'atteinte", len(u), u[:14], "sur", len(j["butin"][n]))
if "garde" in sys.argv:                                     # loot only where one can go
    j["butin"][n] = [q for q in j["butin"][n] if vu[int((q[1] - lo[1]) / pas), int((q[0] - lo[0]) / pas)]]; import os; json.dump(j, open(f"{O}/sortie/{n}.json.tmp", "w"), separators=(",", ":")); os.replace(f"{O}/sortie/{n}.json.tmp", f"{O}/sortie/{n}.json"); print("butin garde", len(j["butin"][n]))
im = np.zeros((H, W, 3), np.uint8) + 235; im[vu] = (150, 205, 150); im[f & ~vu] = (240, 60, 40); im[pris] = (170, 170, 170); im[mur] = (40, 40, 40); Image.fromarray(im[::-1]).resize((W * 2, H * 2), 0).save(f"{O}/vues/_plan_{n}.png")
