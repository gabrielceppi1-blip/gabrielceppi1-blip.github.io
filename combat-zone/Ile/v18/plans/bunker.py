import sys; sys.path.insert(0, "/tmp/claude-0/s/676820219990/scratchpad/v18/outils")
from maisons import *
def adoucit(kind, R=.8, part=.5):
    """After fini(): the light of the walls has no black spot any more where a frame, a shutter or a piece of furniture touches them."""
    f = f"{PACK}/{kind}"; j = json.load(open(f + ".json")); b = np.fromfile(f + ".bin", np.uint8); L = [p for p in j["assets"][kind]["parts"].get("abri", []) if "k" in p]
    if not L: return
    P = np.concatenate([b[p["p"]:p["p"] + p["n"] * 8].view(np.uint16).reshape(-1, 4)[:, :3] / 65535. * np.array(p["sz"]) + np.array(p["mn"]) for p in L]); N = np.concatenate([b[p["r"]:p["r"] + p["n"] * 4].view(np.int8).reshape(-1, 4)[:, :3] / 127. for p in L]); K = np.concatenate([b[p["k"]:p["k"] + p["n"] * 4].reshape(-1, 4)[:, :3] for p in L]).astype(float); l = (K / 255.) ** 2; g = l.max(1); new = l.copy()
    c = np.floor(P / R).astype(int); cells = {}
    for i, q in enumerate(map(tuple, c)): cells.setdefault(q, []).append(i)
    for q, I in cells.items():
        J = np.array([i for d in np.ndindex(3, 3, 3) for i in cells.get((q[0] + d[0] - 1, q[1] + d[1] - 1, q[2] + d[2] - 1), ())])
        for i in I:
            w = J[(((P[J] - P[i]) ** 2).sum(1) < R * R) & (N[J] @ N[i] > .8)]
            if len(w) > 3: t = np.percentile(g[w], 75) * part; t > g[i] and new.__setitem__(i, l[w].mean(0) / max(l[w].mean(0).max(), 1e-6) * t)
    K = (np.sqrt(np.clip(new, 0, 1)) * 255).round().astype(np.uint8); o = 0
    for p in L: v = b[p["k"]:p["k"] + p["n"] * 4].reshape(-1, 4); v[:, :3] = K[o:o + p["n"]]; o += p["n"]
    b.tofile(f + ".bin")
def objet(M, n, x, y, a=0, z=0., s=1., col=True, garde=None):
    """A thing of the game's own packs (not of the furniture sheet) placed in the last room said."""
    A, _, b = source(n); an = math.radians(a); at = np.array([x, y, M.r["z"] + z]); s = np.array([s, s, s] if np.isscalar(s) else s); Q = []
    for p in A["parts"]["near"]:
        if garde and not re.search(garde, p["m"]): continue
        T = corners(p, b); T[..., :3] = turn(T[..., :3] * s, an) + at; T[..., 3:6] = turn(T[..., 3:6], an); M.tri("meuble", p["m"], T); Q.append(turn((T[..., :3] - at).reshape(-1, 3), -an))
    Q = np.concatenate(Q); lo, hi = Q.min(0), Q.max(0); C = turn(((lo + hi) / 2)[None], an)[0] + at; w, d = (hi - lo)[:2] / 2; M.hulls.append((C[0], C[1], w, d, an, at[2] + lo[2], at[2] + hi[2], n, bool(col)))
    if col:
        q = [np.array([C[0], C[1], 0]) + turn(np.array([i * w * .94, k * d * .94, 0.]), an) for i, k in ((-1, -1), (1, -1), (1, 1), (-1, 1))]; up = np.array([0, 0, 1.]); u, v = at[2] + lo[2] + .03, at[2] + hi[2]
        for i in range(4): M.poly([q[i] + up * u, q[(i + 1) % 4] + up * u, q[(i + 1) % 4] + up * v, q[i] + up * v], "Noir", "", True)
        M.poly([p + up * v for p in q], "Noir", "", True)
def cache(M, x, y, z): M.poly([(x, y, z), (x + .2, y, z), (x + .2, y + .2, z), (x, y + .2, z)], "Plafond", "in", col=False)      # one small hidden face: without a baked face the light is not made
# A shelter of soldiers: bunks, map table, radio, rack of weapons, ammunition. The painted blast doors become three steel doors that turn.
M = Maison('bunker', garder=True); Z = 0.
def sans_portes(M, L):
    for k in [k for k in M.L if k[0] == "near" and k[1].endswith("Doors")]:
        c = M.L[k][..., :3].mean(1); go = np.zeros(len(c), bool)
        for lo, hi in L: go |= ((c > lo) & (c < hi)).all(1)
        M.L[k] = M.L[k][~go]
sans_portes(M, [((-6.6, -2.8, 0), (-4.4, -.4, 3)), ((4.4, -2.8, 0), (5.4, -.4, 3)), ((-.95, -4.5, 0), (1., -3.7, 2.8))])
for lo, hi in (((-6.6, -2.33, .36), (-4.5, -.84, 2.62)), ((-6.6, -2.7, .2), (-5.18, -1.7, 2.8)), ((4.5, -2.33, .36), (5.3, -.84, 2.62)), ((-.84, -4.5, .14), (.90, -3.9, 2.68))): M.col = clip(M.col, lo, hi)[0]
# the room is an octagon: thin slices for the light, then one room
for i in range(10): y0, y1 = .6 + .26 * i, .6 + .26 * (i + 1); w = 4.55 - (y0 + y1 - 1.2) / 2 * 1.04; M.espace(-w, y0, w, y1, Z, 3.16)
M.espace(-4.48, -3.84, 4.48, .6, Z, 3.16); M.abrite(maille=.55); M.rooms = []
R = M.espace(-4.46, -3.82, 4.46, 3.17, Z, 3.14, nom='abri')
K = dict(style='metal', bois='Peinture verte', vieille=False, seuil='Fer', son='metal')
M.porte_la('w', -1.58, -4.50, 2.24, 2.82, .09, e=.012, dp=.05, battants=2, ouverte=88, **K); M.porte_la('e', -1.58, 4.50, 2.24, 2.82, .09, e=.012, dp=.05, battants=2, ouverte=88, **K)
M.porte_la('s', .035, -3.86, 1.94, 2.64, .06, e=.012, dp=.05, battants=2, **K)
M.r = R; T = 'tourne'
# bunks along the south wall, with their mattresses
for z in (0, 1.24):
    M.meuble('lit_fer', -2.55, -3.30, 90, z=z); M.box((-3.46, -3.70, z + .44), (-1.64, -2.90, z + .55), 'Rideau lin', layer='meuble', col=False, k=.5); M.box((-3.43, -3.67, z + .55), (-1.67, -2.93, z + .575), 'Rideau lin', 'snwet', 'meuble', False, k=.5); M.box((-2.35, -3.72, z + .57), (-1.62, -2.88, z + .61), 'Finale lit toile', 'snwet', 'meuble', False); M.box((-3.38, -3.55, z + .57), (-3.02, -3.05, z + .66), 'Finale drap', 'snwet', 'meuble', False)
# shelves of the store on the other side of the door
M.au_mur('rayon_c', 's', 2.55, e=.05); 
for n, x, z in (('caisse_a', 3.15, .67), ('carton', 2.92, 1.33), ('carton', 3.42, 1.33), ('bidon', 1.66, .67), ('bidon', 2.02, .67), ('casier_b', 2.35, 1.10), ('boite_outils', 1.78, 1.10), ('caisse_a', 2.05, 1.76)): M.au_mur(n, 's', x, z=z, e=.10, col=False)
M.meuble('caisse_mil', -2.75, -2.35, 5, s=.7); M.lampe('lanterne', -2.1, 2.42, z=.42)
# the map table in the middle
objet(M, 'table_carte', 0, -.35, 0); M.meuble('tabouret_b', -.6, -1.25, 20); M.meuble('tabouret_b', .75, .55, 190); M.meuble('chaise_ecole', .55, -1.35, 170)
M.lampe('lampe_cage', 0, -.35); M.lampe('lampe_cage', -2.7, -.6, s=.8, long=.0); M.lampe('lampe_cage', 2.7, -.6, s=.8)
# radio, under the slit of the north-east
M.meuble('bureau', 2.80, 1.36, 315, s=.86); M.meuble('poste_radio', 3.05, 1.40, 320, z=.68, col=False); M.meuble('portable', 2.45, 1.75, 300, z=.68, col=False); M.meuble('lampe_tuyau', 3.32, 1.1, 300, z=.68, col=False); M.meuble('tabouret_c', 2.10, .72, 120)
# ammunition, under the slit of the north-west
M.meuble('caisse_mil', -2.72, 1.62, 45, s=.75); M.meuble('caisse_b', -3.62, .72, 55); M.meuble('caisse_a', -3.62, .72, 48, z=.46, col=False); M.meuble('caisse_b', -2.02, 2.36, 40, s=.9); 
# north: something to stand on under the slit, food
M.au_mur('caisse_b', 'n', -.75); M.au_mur('vivres', 'n', -.7, z=.46, e=.15, col=False)
# east and west walls, on the north of the doors
M.au_mur('rack', 'e', .09); M.au_mur('carton', 'e', -.05, z=.45, e=.02, col=False); M.au_mur('casier_b', 'e', .17, z=.93, e=.08, col=False); M.au_mur('conserves', 'e', -.08, z=1.43, e=.2, s=1.4, col=False); M.au_mur('vivres', 'e', .19, z=1.43, e=.22, col=False); M.au_mur('boite_outils', 'e', .07, z=1.91, e=.12, col=False)
M.au_mur('horloge_mur', 's', 1.25, z=2.05); 
M.au_mur('fut', 'w', .28, e=.06); M.au_mur('bidon', 'w', .25, z=.93, e=.2, col=False); M.au_mur('caisse_a', 'w', -.30, e=.04, s=.62)
# rack of weapons
def arme(n, x, y, a, z, k=.2):
    A, _, b = source(n)
    for p in A["parts"]["far"]:
        T = corners(p, b); 
        for o in (0, 3): T[..., o:o + 3] = np.stack([T[..., o], T[..., o + 2], -T[..., o + 1]], -1)            # stands, muzzle up
        for o in (0, 3): q = T[..., o:o + 3].copy(); T[..., o + 1] = q[..., 1] * math.cos(k) + q[..., 2] * math.sin(k); T[..., o + 2] = -q[..., 1] * math.sin(k) + q[..., 2] * math.cos(k)
        an = math.radians(a); T[..., :3] = turn(T[..., :3], an) + np.array([x, y, z]); T[..., 3:6] = turn(T[..., 3:6], an); M.tri("meuble", p["m"], T)
X, Y, B = .72, 3.15, 'Planches'                                      # against the north wall, under the slit
M.box((X - .62, Y - .36, .0), (X + .62, Y, .10), B, layer='meuble', col=False); 
for i in range(8):
    for h in range(4): M.box((X - .60 + .15 * i + .004, Y - .05, .10 + .31 * h), (X - .45 + .15 * i - .004, Y - .012 * (i % 2), .10 + .31 * (h + 1)), B, 's', layer='meuble', col=False)
M.box((X - .62, Y - .20, .80), (X + .62, Y - .05, .85), B, layer='meuble', col=False); M.box((X - .62, Y - .24, 1.28), (X + .62, Y - .05, 1.33), B, layer='meuble', col=False)
for u in (-.61, .61): M.box((X + u - .025, Y - .36, .0), (X + u + .025, Y, 1.34), B, layer='meuble', col=False)
for i, (n, h) in enumerate((('rk', .31), ('lance6', .56), ('rk', .31), ('lance6', .56), ('rk', .31))): arme(n, X - .44 + .22 * i, Y - .21, 0, h, .12)
M.box((X - .63, Y - .37, 0), (X + .63, Y, 1.33), 'Noir', layer='', col=True); M.hulls.append((X, Y - .18, .63, .19, 0., 0., 1.33, 'ratelier', True))
cache(M, 0, 0, 3.4); M.fini(lum=32); adoucit(M.kind)
