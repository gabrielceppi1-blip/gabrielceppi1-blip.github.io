"""Where things may lie inside our places (a grid of 50 cm, free of furniture, under a roof), and their doors: log/butin.json {butin:{name:[[x,y,z]]}, portes:{name:[[x,y,side]]}}"""
import json, glob, numpy as np
D = "/tmp/claude-0/s/676820219990/scratchpad/v25/decors/"; A = {}; PO = {}
for f in glob.glob(D + "sortie/plus_*.json"):
    j = json.load(open(f)); PO |= j.get("portes", {})
    for n, a in j["assets"].items(): A[n] = (a, f[:-5] + ".bin")
def tris(n): a, f = A[n]; b = np.fromfile(f, np.uint8); c = a["col"]; return b[c["p"]:c["p"] + c["n"] * 36].view(np.float32).reshape(-1, 3, 3).astype(float)
def coupe(T, O, d, L):
    """Nearest hit of each ray O + d t, t in 0..L ; T [t,3,3], O [n,3]."""
    e1, e2 = T[:, 1] - T[:, 0], T[:, 2] - T[:, 0]; p = np.cross(d, e2); det = (e1 * p).sum(1); ok = np.abs(det) > 1e-9; T, e1, e2, p, det = T[ok], e1[ok], e2[ok], p[ok], det[ok]; out = np.full(len(O), 1e9)
    for i, o in enumerate(O): s = o - T[:, 0]; u = (s * p).sum(1) / det; q = np.cross(s, e1); v = (q @ d) / det; t = (e2 * q).sum(1) / det; h = t[(u >= 0) & (v >= 0) & (u + v <= 1) & (t > 1e-5) & (t < L)]; out[i] = h.min() if len(h) else 1e9
    return out
Z = dict(station_corvanne=(.22, -7.4, 5.4, 3.2, 8.6), vieille_station_granval=(.24, -4.8, 4.8, -.2, 3.6), garage_trevanne=(.14, -7.2, 7.2, -4.8, 4.8), wagon_voyageurs=(1.63, -1.2, 1.2, -6.6, 6.6), train_couvert=(1.75, -1.4, 1.4, -4.0, 4.3), tente_accueil=(.012, -2.4, 2.4, -3.2, 3.2), serre_jardin=(.02, -1.3, 1.3, -2.3, 2.3)); B = {}
for n, (z, x0, x1, y0, y1) in Z.items():
    T = tris(n); G = np.array([(x, y, z + .45) for x in np.arange(x0, x1 + .01, .5) for y in np.arange(y0, y1 + .01, .5)]); bas = coupe(T, G, np.array((0, 0, -1.)), 1.0); haut = coupe(T, G, np.array((0, 0, 1.)), 6); ok = ((np.abs(bas - .45) < .05) | ((bas > 1e8) & (z < .1))) & (haut < 1e8) & (haut > 1.2)
    for h in (.12, .45, .95):
        for a in np.arange(0, 6.28, .785): O = G.copy(); O[:, 2] = z + h; ok &= coupe(T, O, np.array((np.cos(a), np.sin(a), 0)), .34) > 1e8
    B[n] = [[round(float(x), 2), round(float(y), 2), round(z + .02, 3)] for (x, y, _), k in zip(G, ok) if k]; print(n, len(B[n]))
PO |= dict(wagon_voyageurs=[[1.45, 6.1, "e"], [-1.45, -6.1, "w"]], tente_accueil=[[0, -3.5, "s"], [0, 3.5, "n"]], serre_jardin=[[0, -2.5, "s"], [0, 2.5, "n"]])
json.dump(dict(butin=B, portes=PO), open(D + "log/butin.json", "w"))
