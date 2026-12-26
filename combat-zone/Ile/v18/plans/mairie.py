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
# The town hall was an empty shell: hall with its stairs, registry, archives, waiting room, staff kitchen; above, the mayor's office, secretaries, library of the archives and the council chamber.
M = Maison('mairie'); Z, E = .12, 3.62; A, B, C, D = -3.88, -3.76, 2.90, 3.02
T = M.trou_escalier(2.36, -.90, 'n', E - Z, 1.)
hal = M.piece(B, -5.15, C, 5.92, z=Z, h=3.25, mur='Mur creme', sol='Carreaux', tremie_h=T, nom='hall')
eta = M.piece(-8.25, -5.15, A, .30, z=Z, h=3.25, mur='Papier raye vert', sol='Parquet use', nom='état civil')
arc = M.piece(-8.25, .42, A, 5.92, z=Z, h=3.25, mur='Mur use', sol='Dalle', nom='archives')
acc = M.piece(D, -5.15, 8.42, -.16, z=Z, h=3.25, mur='Mur creme', sol='Carreaux', nom="salle d'attente")
reu = M.piece(D, -.04, 8.42, 5.92, z=Z, h=3.25, mur='Mur blanc', sol='Tomettes', nom='cuisine du personnel')
pal = M.piece(B, -.30, C, 5.92, z=E, h=3.25, mur='Papier raye creme', sol='Parquet use', tremie=T, nom='palier')
mai = M.piece(B, -5.15, C, -.42, z=E, h=3.25, mur='Papier damas rouge', sol='Parquet', nom='bureau du maire')
sec = M.piece(-8.25, -5.15, A, .30, z=E, h=3.25, mur='Papier raye creme', sol='Parquet use', nom='secrétariat')
ar2 = M.piece(-8.25, .42, A, 5.92, z=E, h=3.25, mur='Mur creme', sol='Vieux plancher', nom='bibliothèque')
con = M.piece(D, -5.15, 8.42, 5.92, z=E, h=3.25, mur='Papier damas brun', sol='Parquet', nom='salle du conseil')
K = dict(style='sienne', battants=2, cadre='Bois sombre', tableau='Brique rouge')
M.porte('s', 1.885, 1.42, 2.42, z=.13, **K); M.porte('s', -4.71, 1.42, 2.42, z=.13, **K); M.porte('s', 6.94, 1.62, 2.26, z=.28, style='panneaux', bois='Bois clair', battants=2, cadre='Bois sombre', tableau='Brique rouge'); M.porte('n', -2.95, 1.36, 2.46, z=.14, style='metal', bois='Acier sombre', battants=2, cadre='Fer', tableau='Brique rouge', son='metal')
W = dict(cadre='Bois sombre', tableau='Brique rouge', croisillons=1)
for a, b in ((-7.44, -6.43), (-3.02, -1.98), (-.83, .21), (3.58, 4.64)): M.fenetre('s', a, b, .69, 2.42, **W)
for a, b in ((-1.70, -.64), (-4.93, -3.95), (-6.33, -5.27), (-8.18, -7.12), (7.08, 8.10), (.48, 1.53)): M.fenetre('n', a, b, .86, 2.64, **W)
for a, b in ((-4.30, -3.27), (.15, 1.14), (2.39, 3.39)): M.fenetre('e', a, b, .89, 2.66, **W)
for a, b in ((-7.48, -6.44), (-5.31, -4.25), (-3.05, -1.97), (-.85, .22), (1.37, 2.43), (3.59, 4.65), (6.47, 7.53)): M.fenetre('s', a, b, 4.10, 5.84, **W)
for a, b in ((-1.70, -.64), (-3.53, -2.44), (-4.95, -3.96), (-6.36, -5.30), (-8.21, -7.15), (7.12, 8.18), (.52, 1.54)): M.fenetre('n', a, b, 4.10, 5.90, **W)
for a, b in ((-4.31, -3.29), (-2.08, -1.07), (2.32, 3.38)): M.fenetre('e', a, b, 4.12, 5.88, **W)
P = dict(bois='Bois sombre', h=2.15)
M.passage('y', A, B, -2.75, -1.55, z=Z, **P); M.passage('y', A, B, 1.55, 2.65, z=Z, **P); M.passage('y', C, D, -3.55, -2.35, z=Z, **P); M.passage('y', C, D, 4.60, 5.60, z=Z, **P); M.passage('x', .30, .42, -6.55, -5.55, z=Z, **P); M.passage('x', -.16, -.04, 5.2, 6.3, z=Z, **P)
M.passage('x', -.42, -.30, -1.75, -.55, z=E, **P); M.passage('y', A, B, 1.55, 2.65, z=E, **P); M.passage('y', A, B, -2.95, -1.95, z=E, **P); M.passage('y', C, D, 4.55, 5.65, z=E, **P); M.passage('y', C, D, -3.15, -2.05, z=E, **P); M.passage('x', .30, .42, -6.55, -5.55, z=E, **P)
M.r = hal; M.escalier(2.36, -.90, 'n', Z, E - Z, 1., rampe='g'); x0, y0, x1, y1 = T
for a, b in (((x0, y0, E), (x0, y1, E)), ((x0, y0, E), (x1, y0, E))): M.garde_corps(a, b, 1.)
def sur(L, side, r, s=1.):
    M.r = r
    for n, t, z, e in L: M.au_mur(n, side, t, z=z, e=e, s=s, col=False)
# ---- the hall
M.r = hal; M.meuble('tapis_15', -.75, -2.55, 90, s=.95); M.au_mur('banc_eglise', 'w', -4.0); M.au_mur('console', 'w', .15); M.au_mur('buste', 'w', .15, z=.95, e=.16, col=False); M.au_mur('cadre_b', 'w', -.65, z=1.45, s=1.25) if 0 else None; M.au_mur('horloge', 'n', -.1); M.au_mur('banc', 'w', 4.05, s=1.2); M.au_mur('chaise_ecole', 's', .72, e=.06); M.meuble('tableau_noir', -2.75, 3.6, 60) if 0 else None; M.au_mur('cadre_a', 'w', 4.05, z=1.7, s=1.5); M.au_mur('portemanteau', 'e', -4.35, z=1.6); M.lampe('lustre_b', -.75, -2.55, long=.35); M.lampe('plafonnier', -.9, 3.4); M.meuble('tapis_8', -.9, 3.35, 90, s=.95); M.meuble('tableau_noir', -3.05, -1.05, 60, s=.95); M.au_mur('cadre_b', 'e', -2.0, z=1.5, s=1.4); M.au_mur('gueridon', 'e', -1.75, e=.05); M.au_mur('vase_a', 'e', -1.75, z=.55, e=.15, col=False); M.au_mur('poubelle', 'n', 2.15, s=.8)
# ---- the registry
M.r = eta; M.meuble('bureau', -6.15, -3.35, 0, s=.95); M.meuble('chaise_a', -6.15, -2.5, 0); M.meuble('chaise_ecole', -6.6, -4.35, 175); M.meuble('chaise_ecole', -5.75, -4.4, 190); M.meuble('portable', -6.3, -3.3, 180, z=.75, col=False); M.meuble('lampe_bureau', -5.5, -3.2, 160, z=.75, s=.7, col=False); M.au_mur('rayon_a', 'w', -.55); M.au_mur('rayon_a', 'w', -1.75); M.au_mur('commode_c', 'n', -7.6) if 0 else None; M.au_mur('commode_a', 'n', -4.75) ; M.au_mur('vase_b', 'n', -4.95, z=1.21, e=.12, col=False); M.au_mur('horloge_mur', 'n', -5.0, z=2.35, s=1.2); M.lampe('plafonnier', -6.1, -2.9)
sur((('carton', -.8, .14, 0), ('carton', -.35, .14, 0), ('casier_b', -.55, .64, .03), ('casier_b', -.7, 1.14, .03), ('carton', -.75, 1.66, 0), ('carton', -2.0, .14, 0), ('carton', -1.55, .64, 0), ('carton', -1.55, 1.14, 0), ('casier_b', -1.8, 1.66, .03)), 'w', eta)
M.r = eta; M.meuble('tapis_2', -6.15, -3.1, 90, s=1.05); M.au_mur('etagere_a', 'e', -3.6, s=1.05); M.au_mur('cadre_b', 'e', -.75, z=1.45, s=1.2); M.au_mur('poubelle', 'w', -4.55, s=.7); M.au_mur('cadre_a', 'w', -3.3, z=1.6, s=1.3)
# ---- the archives
M.r = arc; M.au_mur('rayon_c', 'w', 1.75); M.au_mur('rayon_c', 'w', 4.25); M.meuble('rayon_c', -6.35, 3.55, 90); M.au_mur('rack', 'e', 3.5); M.au_mur('rack', 'e', .95) if 0 else None; M.au_mur('table_g', 'n', -4.55, s=1.15); M.au_mur('carton', 'n', -4.7, z=.61, e=.03, s=.8, col=False); objet(M, 'escabeau', -7.0, 5.35, 0) if 0 else None
for y in (1.75, 4.25): sur((('carton', y - .85, .67, .05), ('carton', y - .4, .67, .05), ('carton', y + .35, .67, .05), ('carton', y + .85, .67, .05), ('carton', y - .7, 1.33, .05), ('livres_a', y - .15, 1.33, .12), ('carton', y + .4, 1.10, .05), ('casier_b', y + .9, 1.10, .1), ('carton', y + .55, 1.76, .05)), 'w', arc)
for y, z in ((2.7, .67), (3.2, .67), (4.0, .67), (4.45, 1.10), (2.85, 1.33), (3.95, 1.76)): M.meuble('carton', -6.35, y, 90, z=z, col=False)
sur((('carton', 3.35, .45, .03), ('carton', 3.65, .93, .03), ('casier_b', 3.4, 1.43, .05)), 'e', arc); M.lampe('lampe_indus', -5.05, 2.6, s=.8); M.lampe('lampe_indus', -7.2, 3.1, s=.8)
# ---- the waiting room
M.r = acc; M.meuble('bureau', 4.35, -1.15, 180, s=.9); M.meuble('chaise_a', 4.35, -.5, 0); M.meuble('portable', 4.2, -1.1, 0, z=.71, col=False); M.au_mur('banc', 'e', -1.75, s=1.2)
for x in (3.55, 4.15, 4.75, 5.35): M.au_mur('chaise_ecole', 's', x, e=.06)
M.au_mur('gueridon', 'e', -4.8, e=.05) if 0 else None; M.au_mur('plante_c', 'n', 3.4, z=0.) if 0 else None; M.au_mur('cadre_a', 'n', 7.35, z=1.55, s=1.4); M.au_mur('commode_c', 'n', 7.35); M.lampe('plafonnier', 5.9, -2.6)
M.meuble('tapis_17', 6.6, -2.5, 0, s=.9); M.meuble('table_c', 6.95, -1.75, 90, s=.85); M.au_mur('cadre_b', 'w', -1.1, z=1.5, s=1.2); M.au_mur('bac_fleurs', 'e', -3.75, s=.9); M.au_mur('etagere_a', 'w', -4.55)
# ---- the kitchen of the staff
M.r = reu; M.au_mur('cuisine_evier', 'n', 5.0); M.au_mur('bouilloire', 'n', 5.7, z=.91, e=.15, col=False); M.au_mur('frigo_b', 'n', 6.6); M.meuble('table_e', 6.2, 2.4, 0)
for x, y, a in ((5.7, 3.12, 0), (6.7, 3.12, 0), (5.7, 1.68, 180), (6.7, 1.68, 180)): M.meuble('chaise_c', x, y, a)
M.meuble('bol', 5.9, 2.4, 0, z=.77, col=False); M.meuble('vivres', 6.6, 2.4, 0, z=.77, col=False); M.au_mur('buffet_a', 'w', 1.75) ; M.au_mur('micro_ondes', 'w', 1.75, z=1.19, e=.1, col=False); M.au_mur('horloge_mur', 'w', 1.75, z=2.2); M.au_mur('poubelle', 'w', 2.95); M.lampe('lampe_indus', 6.2, 2.4, s=.9)
M.r = reu; M.meuble('tapis_16', 6.2, 2.4, 90, s=1.05); M.au_mur('etagere_a', 's', 4.1); M.au_mur('cadre_a', 's', 7.4, z=1.55, s=1.2); M.au_mur('table_d', 's', 7.4)
# ---- first floor: landing
M.r = pal; M.au_mur('canape_b', 'w', .55); M.au_mur('cadre_a', 'w', .55, z=1.5, s=1.4); M.au_mur('console', 'w', 3.75); M.au_mur('vase_a', 'w', 3.75, z=.95, e=.2, col=False); M.au_mur('miroir', 'w', 3.75, z=1.4, s=1.2); M.meuble('tapis_4', -1.0, 2.5, 0, s=.95); M.lampe('plafonnier', -1.0, 2.6); M.au_mur('plante_a', 'n', -.1, e=.06) if 0 else None
M.au_mur('cadre_b', 'n', 0., z=1.5, s=1.3) if 0 else None; M.meuble('table_h', -2.55, .55, 90); M.au_mur('etagere_a', 's', 1.6, s=1.05); M.au_mur('cadre_a', 's', .35, z=1.5, s=1.2); M.au_mur('banc', 'n', -2.05)
# ---- the mayor
M.r = mai; M.meuble('tapis_0', -.35, -2.9, 90, s=.95); M.meuble('bureau_bois', -.35, -3.1, 0, s=1.15); M.meuble('lampe_bureau', -.95, -3.0, 170, z=.76, s=.7, col=False); M.meuble('fauteuil_a', -.95, -1.55, 185) if 0 else M.meuble('fauteuil_a', -1.05, -4.35, 172); M.meuble('fauteuil_a', .3, -4.35, 188); M.au_mur('cheminee_a', 'e', -1.35); M.au_mur('pendule', 'e', -1.35, z=1.24, e=.15, col=False); M.au_mur('armoire_c', 'n', .75); M.au_mur('livres_a', 'n', .55, z=.95, e=.22, col=False); M.au_mur('commode_a', 'n', -2.75); M.au_mur('buste', 'n', -2.75, z=1.21, e=.12, col=False); M.au_mur('cadre_b', 'w', -4.1, z=1.5, s=1.3); M.lampe('lustre_a', -.35, -2.7, long=.35)
# ---- the secretaries
M.r = sec
for x, y, a in ((-6.9, -3.4, 90), (-6.9, -1.0, 90)): M.meuble('bureau', x, y, a, s=.88); M.meuble('chaise_ecole', x - .74, y, 270); M.meuble('portable', x, y + .1, 270, z=.70, col=False); M.meuble('lampe_tuyau', x - .1, y - .6, 90, z=.70, col=False)
M.au_mur('etagere_b', 'e', -4.1); M.au_mur('casier_b', 'e', -4.4, z=1.17, e=.02, s=.62, col=False); M.au_mur('commode_c', 'e', -.6); M.lampe('plafonnier', -5.9, -2.4)
M.r = sec; M.meuble('tapis_13', -6.6, -2.2, 0, s=1.1); M.au_mur('cadre_a', 'n', -7.4, z=1.55, s=1.3); M.au_mur('etagere_a', 'n', -4.7); M.au_mur('carton', 'n', -7.7, e=.03); M.au_mur('poubelle', 'w', -4.6, s=.7)
# ---- the library
M.r = ar2
for y in (1.35, 2.85, 4.35): M.au_mur('biblio_a', 'w', y); M.au_mur('livres_a', 'w', y + (.25 if y < 2 else -.2), z=.96 if y > 2 else 1.28, e=.14, col=False); M.au_mur('carton', 'w', y + .35 * (1 if y > 2 else -1), z=.68, e=.02, s=.75, col=False)
M.meuble('table_e', -5.7, 3.2, 90); M.meuble('chaise_d', -5.0, 3.2, 270) ; M.meuble('chaise_d', -6.4, 3.2, 90) if 0 else None; M.meuble('lampe_tuyau', -5.75, 3.7, 200, z=.77, col=False); M.meuble('livres_a', -5.7, 2.7, 80, z=.77, s=.8, col=False); M.meuble('tapis_11', -5.7, 3.1, 0, s=.95); M.au_mur('etagere_a', 'e', 4.1); M.lampe('plafonnier', -5.7, 3.2)
# ---- the council
M.r = con; M.meuble('tapis_12', 5.75, -.2, 0, s=1.35)
for y in (-2.12, -.2, 1.72): M.meuble('table_e', 5.75, y, 90)
for y in (-1.6, .9): M.meuble('chaise_a', 4.95, y, 90); M.meuble('chaise_a', 6.55, y, 270)
M.meuble('chaise_d', 5.75, -3.55, 180) ; M.meuble('bol', 5.75, -.2, 0, z=.77, col=False); M.meuble('tableau_noir', 7.65, -4.3, 330); M.au_mur('buffet_b', 'w', .85); M.au_mur('cadre_a', 'w', 2.6, z=1.4, s=1.8); M.au_mur('cadre_b', 'w', -.9, z=1.4, s=1.5); M.au_mur('banc_eglise', 'n', 5.35); M.lampe('plafonnier', 5.75, -1.6); M.lampe('plafonnier', 5.75, 2.4)
M.r = con; M.au_mur('cheminee_a', 'e', .62); M.au_mur('buste', 'e', .62, z=1.24, e=.12, col=False); M.au_mur('cadre_b', 'e', 4.55, z=1.5, s=1.4) if 0 else None; M.au_mur('etagere_a', 'w', -4.35, s=1.05); M.au_mur('commode_b', 'w', 3.75) if 0 else None
M.fini()
