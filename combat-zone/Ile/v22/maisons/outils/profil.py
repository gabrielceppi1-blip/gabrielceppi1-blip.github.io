import math, sys, json, numpy as np; sys.argv = ["x"]
src = open("/tmp/claude-0/s/676820219990/scratchpad/v22/maisons/outils/place.py").read().split("pb = {}; oter")[0]; exec(src[:src.index("AUTRES = ")])
def hauteur_col(a, b, x, y):
    c = a["col"]; T = b[c["p"]:c["p"] + c["n"] * 36].view(np.float32).reshape(-1, 3, 3).astype(float); A, B, C = T[:, 0], T[:, 1], T[:, 2]; d = (B[:, 0] - A[:, 0]) * (C[:, 1] - A[:, 1]) - (C[:, 0] - A[:, 0]) * (B[:, 1] - A[:, 1]); ok = np.abs(d) > 1e-6; d = np.where(ok, d, 1); u = ((x - A[:, 0]) * (C[:, 1] - A[:, 1]) - (C[:, 0] - A[:, 0]) * (y - A[:, 1])) / d; v = ((B[:, 0] - A[:, 0]) * (y - A[:, 1]) - (x - A[:, 0]) * (B[:, 1] - A[:, 1])) / d; ok &= (u >= -.01) & (v >= -.01) & (u + v <= 1.01); h = (A[:, 2] + u * (B[:, 2] - A[:, 2]) + v * (C[:, 2] - A[:, 2]))[ok]; h = h[h < 1.6]; return round(float(h.max()), 2) if len(h) else None
for n, k, i, (dx, dy), (nx, ny) in (("maison_ter_02", "cabanon", 1, (3.3, -.85), (0, -1)), ("maison_pla_01", "baraque_bois", 3, (1.29, 3.65), (0, 1)), ("maison_pla_01", "baraque_bois", 3, (-1.46, -2.4), (0, -1)), ("maison_fer_04", "longere", 2, (-.75, 5.4), (0, 1)), ("maison_fer_04", "longere", 2, (-1.9, -3.46), (1, 0))):
    p = P["inst"][k][i]; L = []
    for r in (.5, 1.2, 2., 2.8, 3.6, 4.4, 5.2, 6.):
        x, y = dx + nx * r, dy + ny * r; g = monde(np.array([[x, y]]), p)[0]; q = [hauteur_col(json.load(open(f + ".json"))["assets"][m], np.fromfile(f + ".bin", np.uint8), x, y) for m, f in ((n, S + f"v22/pret/{n}"), (k, S + "plus21/" + I[k]["f"][:-5]))]; L.append((r, round(sol(*g) - p[2], 2), *q))
    print(n, k, i, "door", (dx, dy), "| out, ground, new, old:", L)
