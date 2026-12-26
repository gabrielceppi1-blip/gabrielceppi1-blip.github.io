import sys; sys.path.insert(0, "/tmp/claude-0/s/676820219990/scratchpad/v18/outils")
from maisons import *
def adoucit(kind, R=.8, part=.5, suie=None, fond=None):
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
    if fond is not None: new = new + np.array(fond)
    if suie: new = new * suie(P, N)[:, None]
    K = (np.sqrt(np.clip(new, 0, 1)) * 255).round().astype(np.uint8); o = 0
    for p in L: v = b[p["k"]:p["k"] + p["n"] * 4].reshape(-1, 4); v[:, :3] = K[o:o + p["n"]]; o += p["n"]
    g = j["assets"][kind].get("garni")
    if suie and g and g["k"] >= 0:                         # the furniture too
        P = np.concatenate([q for it in g["l"] for _, q, _, _ in pose(it)]); v = b[g["k"]:g["k"] + len(P) * 3].reshape(-1, 3); l = (v / 255.) ** 2 + (np.array(fond) if fond is not None else 0); v[:] = (np.sqrt(np.clip(l * suie(P, None)[:, None], 0, 1)) * 255).round().astype(np.uint8)
    b.tofile(f + ".bin")
def decoupe(M, grand=.5):
    """Before M.abrite(): the big faces that run through several rooms (floors, ceilings, walls) are cut along the rooms, so that none stays in the light of the outside."""
    for k in [k for k in M.L if k[0] == "near" and not k[1].startswith(("Vitrage", "Feuilles"))]:
        T = M.L[k]; P = T[..., :3]; e = np.max([np.linalg.norm(P[:, i] - P[:, (i + 1) % 3], axis=1) for i in range(3)], 0); S_ = T[e > grand]
        if not len(S_): continue
        for r in M.rooms: a, b = clip(S_, (r["x0"] - .04, r["y0"] - .04, r["z"] - .05), (r["x1"] + .04, r["y1"] + .04, r["z"] + r["h"] + .05)); S_ = np.concatenate([a, b])
        M.L[k] = np.concatenate([T[e <= grand], S_])
def abrite(M, maille=.9):
    decoupe(M); M.abrite(maille=maille)
    for k in [k for k in M.L if k[0] == "abri"]:                          # normals of the model that look away from their own face make a black light
        T = M.L[k]; n = np.cross(T[:, 1, :3] - T[:, 0, :3], T[:, 2, :3] - T[:, 0, :3]); n /= np.maximum(np.linalg.norm(n, axis=1, keepdims=True), 1e-9); bad = (T[..., 3:6].mean(1) * n).sum(1) < .3; T[bad, :, 3:6] = n[bad][:, None]
def habille(M, r, mur=None, sol=None, plafond=None, quoi="."):
    """After abrite(): new clothes for the walls, floor and ceiling of a room of a ready-made model (quoi: which of its materials)."""
    for k in [k for k in M.L if k[0] == "abri" and re.search(quoi, k[1])]:
        T = M.L[k]; n = np.cross(T[:, 1, :3] - T[:, 0, :3], T[:, 2, :3] - T[:, 0, :3]); n /= np.maximum(np.linalg.norm(n, axis=1, keepdims=True), 1e-9); q = T[..., :3].mean(1) + n * .05; done = np.zeros(len(T), bool)
        ins = (q[:, 0] > r["x0"] - .03) & (q[:, 0] < r["x1"] + .03) & (q[:, 1] > r["y0"] - .03) & (q[:, 1] < r["y1"] + .03) & (q[:, 2] > r["z"] - .03) & (q[:, 2] < r["z"] + r["h"] + .05)
        for sel, m in ((np.abs(n[:, 2]) < .35, mur), (n[:, 2] > .7, sol), (n[:, 2] < -.7, plafond)):
            g = ins & sel & ~done
            if not m or m == k[1] or not g.any(): continue
            X = T[g].copy(); P = X[..., :3]; nn = n[g]; f = metres(m)
            if m == mur: u = np.stack([-nn[:, 1], nn[:, 0], 0 * nn[:, 0]], 1); u /= np.maximum(np.linalg.norm(u, axis=1, keepdims=True), 1e-9); X[..., 6] = (P * u[:, None]).sum(2) / f; X[..., 7] = -P[..., 2] / f
            else: X[..., 6] = P[..., 0] / f; X[..., 7] = -P[..., 1] / f
            X[..., 3:6] = nn[:, None]; M.tri("abri", m, X); done |= g
        M.L[k] = T[~done]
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
def tombe(M, n, x, y, z=0., a=0, axe=0, t=90, s=1., col=True):
    """A piece of furniture that has fallen: t degrees round its own axis 0 (x) or 1 (y), then turned by a, its lowest point at z."""
    A, b, _ = pieces(); w, an = math.radians(t), math.radians(a); L = [(p["m"], corners(p, b)) for p in A["d_" + n]["parts"]["near"]]
    def tourne(V):
        q = V.copy(); i, j = (1, 2) if axe == 0 else (2, 0); q[..., i] = V[..., i] * math.cos(w) - V[..., j] * math.sin(w); q[..., j] = V[..., i] * math.sin(w) + V[..., j] * math.cos(w); return turn(q, an)
    for _, T in L: T[..., :3] = tourne(T[..., :3] * s); T[..., 3:6] = tourne(T[..., 3:6])
    Q = np.concatenate([T[..., :3].reshape(-1, 3) for _, T in L]); lo, hi = Q.min(0), Q.max(0); at = np.array([x - (lo[0] + hi[0]) / 2, y - (lo[1] + hi[1]) / 2, M.r["z"] + z - lo[2]])
    for m, T in L: T[..., :3] += at; M.tri("meuble", m, T)
    lo, hi = lo + at, hi + at; M.hulls.append(((lo[0] + hi[0]) / 2, (lo[1] + hi[1]) / 2, (hi[0] - lo[0]) / 2, (hi[1] - lo[1]) / 2, 0., lo[2], hi[2], n, bool(col))); col and M.box(lo + (.05, .05, 0), hi - (.05, .05, .02), "Noir", "snwet", "", True)
def vraie(M, side, x, c, w, h, z, e=.10, dp=.03, col=None, prof=.16, garde=None, **k):
    """The closed leaf that the model shows in a hole of its wall becomes the leaf that turns. garde: materials that belong to the leaf."""
    F = M.local(side, c); A, B = F(x - w / 2, -prof, z + .006), F(x + w / 2, prof, z + h); lo, hi = np.minimum(A, B), np.maximum(A, B); got = {}
    for q in [q for q in M.L if q[0] == "near" and (garde is None or re.search(garde, q[1]))]: M.L[q], i = clip(M.L[q], lo, hi); len(i) and got.__setitem__(q, i)
    M.col = clip(M.col, *(col or (lo, hi)))[0]; M.porte_la(side, x, c, w, h, z, e=e, dp=dp, vieille=False, **k); n = f"porte_{M.kind}_{len(M.portes) - 1}"; q = M.portes[-1]; q["w"] = round(w - .006, 3); M.assets[n] = M.feuille("sienne", w - .006, h - .014, .045, None, got, (side, c, x - w / 2, z, w, h), 1)
def cache(M, x, y, z): M.poly([(x, y, z), (x + .2, y, z), (x + .2, y + .2, z), (x, y + .2, z)], "Plafond", "in", col=False)      # one small hidden face: without a baked face the light is not made
# The villa: its own sofas, tables, stoves and shelves stay; its rooms shut by glass doors are open now and every one is lived in.
M = Maison('villa', garder=True); Z, E, H = .06, 2.96, 2.73
def creuse(lo, hi, col=None, sauf="Structure|Pierre|Base_Stone|Roof"):
    """Takes the old doors out of the holes, not the walls."""
    for k in [k for k in M.L if k[0] == "near" and not re.search(sauf, k[1])]: M.L[k] = clip(M.L[k], lo, hi)[0]
    a, b = col or (lo, hi); M.col = clip(M.col, a, b)[0]
DED = ((-1.52, -1.30, 1.27, 2.30, Z), (-3.92, -3.70, 1.12, 1.94, Z), (-1.52, -1.30, 1.03, 2.18, E), (-3.92, -3.70, 1.13, 1.95, E), (-3.26, -3.05, -1.50, -.68, E), (-1.52, -1.30, -.82, .27, E), (0., .22, -.70, .45, E))
for x0, x1, a, b, z in DED: creuse((x0 - .10, a - .04, z + .004), (x1 + .10, b + .04, z + 2.34), ((x0 - .10, a + .02, z + .02), (x1 + .10, b - .02, z + 2.25)))
creuse((4.30, 2.43, Z + .004), (4.80, 3.58, 2.20)); creuse((3.02, 2.02, E + .004), (4.70, 4.45, 5.24), ((3.02, 2.08, E + .02), (4.70, 4.40, 5.2))); creuse((.38, -4.30, E + .004), (1.48, -3.85, 5.16))
creuse((-5.86, -2.50, Z + .01), (-4.80, -2.06, 2.32))                              # the old leaf that stood open
R = {}
for n, *r in (('cuisine', -5.87, -5.34, -1.52, -.52, Z, H), ('recoin', -3.70, -.52, -1.52, .73, Z, H), ('bain du bas', -5.87, -.30, -3.92, 2.10, Z, H), ('bibliothèque', -5.87, 2.32, -1.52, 5.31, Z, H), ('passage', -3.70, .95, -1.52, 2.32, Z, H), ('séjour', -1.30, -3.95, 3.06, 5.31, Z, H), ('entrée', 3.06, .95, 4.37, 5.31, Z, H), ('chambre', -5.87, 2.32, -1.52, 5.31, E, 4.35), ('chambre 2', -3.70, .98, -1.52, 2.32, E, 4.35), ('bain', -5.87, -1.53, -3.26, 2.10, E, 2.79), ('salon du haut', -5.87, -5.34, -1.52, -1.75, E, 4.35), ('recoin du haut', -3.05, -1.75, -1.52, .76, E, 4.35), ('jeux', .22, -3.95, 3.06, .73, E, 4.35), ('devant le poêle', -1.52, -3.95, .22, -1.06, E, 4.35), ('couloir', -1.30, -.84, 0., .95, E, 2.79), ('palier', -1.30, .95, 3.06, 5.31, E, 3.95)): R[n] = M.espace(*r, nom=n)
for k in [k for k in M.L if k[0] == "near" and "Structure" in k[1]]:                # faces that look up inside the slab between the floors: black strokes on the ceilings
    T = M.L[k]; n = np.cross(T[:, 1, :3] - T[:, 0, :3], T[:, 2, :3] - T[:, 0, :3]); z = T[..., 2]; M.L[k] = T[~((n[:, 2] > .7 * np.linalg.norm(n, axis=1)) & (z.min(1) > 2.70) & (z.max(1) < 2.90))]
for k in [k for k in M.L if k[0] == "near" and "Wood_A" in k[1]]: M.L[k] = clip(M.L[k], (.55, .96, E + .01), (1.5, 1.95, 7.6))[0]                 # the ladder that shut the landing
M.col = clip(M.col, (.55, .98, E + .03), (1.5, 1.95, 7.6))[0]
abrite(M, 1.2)
K = dict(vieille=False, seuil='Pierre de taille')
M.porte_la('e', 3.005, 4.66, 1.15, 2.14, Z, style='panneaux', bois='Porte blanche', e=.30, dp=.06, **K)
M.porte_la('w', -1.80, -6.12, .96, 2.22, Z, style='panneaux', bois='Porte blanche', e=.25, dp=.10, seuil='Pierre de taille')
M.porte_la('e', 3.085, 3.31, 2.12, 2.24, E, style='vitree', bois='Porte blanche', battants=2, e=.25, dp=.10, **K)
M.porte_la('s', .93, -4.20, 1.09, 2.19, E, style='vitree', bois='Porte blanche', e=.25, dp=.08, **K)
for x0, x1, a, b, z in DED: M.passage('y', x0, x1, a + .012, b - .012, z=z, h=2.27, bois='Bois sombre')
for x0, y0, x1, y1, z, h, n in ((-5.87, -1.16, -3.30, -.54, Z, 2.3, 'rayon bas'), (-2.16, 2.4, -1.54, 5.0, Z, 2.3, 'rayon livres'), (-.80, -3.15, .96, -1.70, Z, 1., 'table'), (.6, .08, 2.32, .80, Z, .8, 'canapé 1'), (2.24, -2.12, 2.97, -.36, Z, .8, 'canapé 2'), (-1.22, -.08, -.50, .62, Z, 1.2, 'poêle vert'), (-1.3, 2.25, 2.2, 5.31, Z, 2., 'escalier'), (-2.16, 2.4, -1.54, 5.0, E, 2.3, 'rayon haut'), (-4.8, -2.5, -3.05, -1.75, E, .8, 'canapé 3'), (-2.16, -5.34, -1.54, -2.7, E, 2.3, 'rayon salon'), (-1.12, -1.56, -.36, -1.08, E, 1.2, 'poêle vert 2'), (-1.3, 2.25, 2.05, 5.31, E, 1., 'trémie')): M.hulls.append(((x0 + x1) / 2, (y0 + y1) / 2, (x1 - x0) / 2, (y1 - y0) / 2, 0., z, z + h, n, True))
# ---- ground floor
M.r = R['cuisine']; M.au_mur('cuisine_evier', 's', -4.65); M.au_mur('gaziniere', 's', -3.2); M.au_mur('marmite', 's', -3.2, z=.87, e=.3, col=False); M.au_mur('frigo_a', 's', -2.35); M.meuble('table_d', -3.75, -3.15, 0); M.meuble('bol', -3.95, -3.15, 10, z=.84, col=False); M.meuble('cruche', -3.35, -3.1, 200, z=.84, col=False); M.meuble('tabouret_a', -3.95, -2.55, 0); M.meuble('tabouret_a', -3.35, -2.5, 20); M.lampe('lampe_indus', -3.7, -3.1, s=.8)
for n, x, z in (('conserves', -5.3, .46), ('marmite', -4.6, .46), ('casier_b', -3.8, .46), ('vivres', -5.2, .90), ('bol', -4.4, .90), ('conserves', -3.8, .90), ('cruche', -5.3, 1.35), ('vivres', -4.5, 1.35), ('bouilloire', -3.75, 1.35)): M.meuble(n, x, -.92, 0, z=z, col=False)
M.r = R['recoin']; M.au_mur('buffet_a', 'n', -2.75); M.au_mur('poubelle', 'n', -1.98, s=.8)
M.r = R['bain du bas']; M.au_mur('lave_linge', 's', -5.3); M.au_mur('toilettes', 'w', 1.62); M.au_mur('lavabo', 's', -4.38); M.meuble('tapis_17', -4.75, .85, 90, s=.45); M.lampe('plafonnier', -4.9, .95, s=.8)
M.r = R['bibliothèque']; M.meuble('tapis_6', -4.05, 3.75, 90, s=.62); M.meuble('bureau_bois', -4.05, 3.55, 180, s=.95); M.meuble('lampe_bureau', -4.6, 3.75, 160, z=.63, s=.75, col=False); M.meuble('portable', -3.95, 3.72, 180, z=.63, col=False); M.au_mur('divan', 'w', 3.75, s=.95); M.au_mur('lampadaire', 'w', 5.0); M.au_mur('cadre_a', 'w', 3.7, z=1.55, s=1.2); M.lampe('plafonnier', -3.9, 3.9, s=.8); M.au_mur('commode_c', 's', -4.75)
for y, z in ((2.85, .90), (3.5, 1.35), (4.4, .90)): M.meuble('livres_a', -1.86, y, 270, z=z, col=False)
M.meuble('vase_a', -1.86, 4.3, 0, z=1.80, col=False); M.meuble('pendule', -1.86, 3.75, 270, z=.90, col=False)
M.r = R['séjour']; M.meuble('tapis_9', 1.15, -.72, 90, s=.66); M.meuble('table_basse_a', 1.15, -.72, 0, s=.85); M.meuble('bol', 0., -2.42, 0, z=.77, col=False); M.meuble('cruche', .35, -2.3, 200, z=.77, col=False); M.au_mur('gueridon', 'w', -.95); M.au_mur('tele_a', 'w', -.95, z=.55, col=False); M.au_mur('lampadaire', 'e', -2.5, e=.10); M.lampe('lustre_c', 1.15, -.72); M.lampe('plafonnier', .05, -2.42); M.au_mur('cadre_b', 'w', .98, z=1.45)
M.r = R['entrée']; M.meuble('tapis_10', 3.45, 3.0, 90, s=.62); M.au_mur('plante_a', 'n', 3.45, e=.08); M.au_mur('banc', 's', 3.72); M.lampe('plafonnier', 3.55, 3.2, s=.7)
# ---- first floor
M.r = R['chambre']; M.au_mur('lit_b', 'w', 3.8); M.au_mur('chevet_b', 'w', 4.98); M.au_mur('chevet_b', 'w', 2.62, e=.03); M.lampe('lampe_tuyau', -5.6, 4.98, z=.62); M.meuble('tapis_12', -3.45, 3.75, 0, s=.62); M.au_mur('cadre_a', 'w', 3.75, z=1.6, s=1.3); M.au_mur('commode_b', 's', -4.6, s=.85); M.au_mur('miroir', 's', -4.6, z=1.15)
for n, y, z, a in (('livres_a', 2.9, .90, 270), ('carton', 3.6, .46, 180), ('radio', 3.6, .90, 270), ('vase_b', 4.6, .90, 0), ('casier_b', 4.4, .46, 270)): M.meuble(n, -1.86, y, a, z=z, col=False)
M.r = R['chambre 2']; M.au_mur('valise', 's', -2.45, s=.8)
M.r = R['bain']; M.au_mur('baignoire', 'w', .75); M.au_mur('lavabo', 'w', -.55); M.au_mur('toilettes', 's', -4.55); M.meuble('tapis_17', -4.45, .55, 0, s=.5); M.lampe('plafonnier', -4.6, .1, s=.8); M.lamps.append([-4.9, 1.2, 5.2])
M.r = R['salon du haut']; M.meuble('tapis_13', -3.95, -3.75, 90, s=.75); M.meuble('table_basse_b', -3.95, -3.35, 0, s=.95); M.au_mur('table_c', 's', -3.95); M.au_mur('tele_b', 's', -3.95, z=.55, e=.12, col=False); M.au_mur('fauteuil_b', 'w', -3.75, e=.10, tourne=-12); M.lampe('lampadaire', -5.5, -2.2, z=0.)
for n, y, z, a in (('livres_a', -4.9, .90, 270), ('livres_a', -3.9, 1.35, 270), ('buste', -3.1, .90, 270), ('vase_a', -5.0, 1.35, 0), ('conserves', -3.1, 1.35, 270)): M.meuble(n, -1.86, y, a, z=z, col=False)
M.r = R['recoin du haut']; M.au_mur('commode_a', 'n', -2.3); M.au_mur('bougeoir', 'n', -2.0, z=1.21, e=.2, col=False)
M.r = R['jeux']; M.meuble('tapis_5', 1.65, -2.3, 0, s=.85); M.meuble('table_b', 1.65, -2.3, 0)
for a in (0, 180): t = math.radians(a - 90); M.meuble('chaise_a', 1.65 + .82 * math.cos(t), -2.3 + .82 * math.sin(t), (a + 180) % 360)
M.meuble('bol', 1.65, -2.3, 0, z=.78, col=False); M.au_mur('etagere_a', 'n', 1.75); M.au_mur('flechettes', 'n', 2.65, z=1.45); M.lampe('lampadaire', 2.72, -.35, z=0.); M.meuble('fauteuil_c', 2.45, -1.05, 300, s=.8) if 0 else None
M.r = R['palier']; M.au_mur('horloge', 's', 2.45); M.lampe('plafonnier', 1.9, 1.75, long=0., s=.8) if 0 else None
M.palier = 0; r = dict(R['palier'], h=2.79); M.lampe('plafonnier', -.3, 1.6, r=r, s=.8); M.au_mur('cadre_b', 's', -.62, z=1.4) if 0 else None
cache(M, -4, 0, 2.87); M.fini(lum=32); adoucit(M.kind)
