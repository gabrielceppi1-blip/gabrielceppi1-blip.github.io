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
# The big shack on its two containers: a workshop and a barn with an open gate below; above, reached by the outside stairs, a bedroom, a big common room with its kitchen, a dormitory.
M = Maison('manoir', garder=True); Z, E = .71, 3.69
ate = M.espace(-8.29, -3.05, -4.83, 5.11, Z, 2.88, nom='atelier'); gra = M.espace(2.07, -3.04, 5.53, 5.12, Z, 2.88, nom='remise ouverte')
ch = M.espace(-8.32, -3.10, -4.79, 5.15, E, 3.45, nom='chambre'); gd = M.espace(-2.41, -3.02, 1.97, 5.14, 3.59, 4.1, nom='grande salle'); co = M.espace(-4.72, 2.80, -2.41, 5.14, 3.59, 3.6, nom='passage'); do = M.espace(2.03, -3.07, 5.57, 5.16, E, 3.45, nom='dortoir')
abrite(M, .95)
K = dict(style='planches', vieille=False, seuil='Bois sombre')
M.porte_la('e', 3.50, -4.74, 1.36, 2.28, Z, bois='Porte rouge', e=.12, dp=.04, **K); M.porte_la('w', -1.40, 1.98, 1.36, 2.28, Z, bois='Porte rouge', e=.12, dp=.04, **K); M.porte_la('s', -6.52, -3.18, 1.38, 2.32, E, bois='Porte verte', e=.12, dp=.04, **K)
def sur(L, side, r):
    M.r = r
    for n, t, z, e in L: M.au_mur(n, side, t, z=z, e=e, col=False)
# ---- the workshop
M.r = ate; M.au_mur('etabli', 'w', -.85); M.au_mur('rack', 'w', 1.15); M.au_mur('rayon_c', 'n', -6.85); M.au_mur('coffre_outils', 's', -5.35); M.au_mur('tonneau', 's', -7.75); M.au_mur('caisse_b', 'e', .42); M.au_mur('caisse_a', 'e', .42, z=.46, e=.06, col=False); M.au_mur('caisse_mil', 'e', -1.2, s=.8); M.au_mur('servante', 'e', 1.92, e=.04); M.au_mur('seau', 's', -6.7); M.au_mur('fut', 'w', 2.35)
sur((('bidon', .95, .45, .1), ('casier_b', 1.3, .45, .08), ('carton', 1.15, .93, .03), ('conserves', .95, 1.43, .2), ('vivres', 1.3, 1.43, .2), ('boite_outils', 1.15, 1.91, .1)), 'w', ate); sur((('carton', -7.7, .67, .08), ('carton', -7.2, .67, .08), ('bidon', -6.4, .67, .12), ('bidon', -6.05, .67, .12), ('caisse_a', -7.4, 1.33, .12), ('casier_b', -6.5, 1.10, .1), ('boite_outils', -6.0, 1.10, .12), ('carton', -6.3, 1.76, .06)), 'n', ate); sur((('boite_outils', -1.35, .92, .2), ('lampe_tuyau', .05, .92, .2)), 'w', ate)
M.lampe('lampe_indus', -6.5, -.3, s=.8); M.lampe('lampe_indus', -6.5, 3.2, s=.8)
# ---- the barn
M.r = gra; objet(M, 'stere', 3.9, -2.45, 0, s=.74); M.au_mur('groupe', 'w', .25); M.au_mur('fut', 'w', 1.15); M.au_mur('fut', 'w', 1.85); M.au_mur('bidon', 'w', 1.15, z=.93, e=.2, col=False); M.au_mur('chariot', 'w', 3.35, s=.9); M.au_mur('tonneau', 'n', 2.75); objet(M, 'sacs_ciment', 3.85, 4.05, 0); M.au_mur('rayon_a', 'e', -.55); M.au_mur('echelle', 'e', 0) if 0 else None; objet(M, 'escabeau', 5.2, .55, 90) if 0 else None
sur((('bidon', -.8, .14, .08), ('bidon', -.4, .14, .08), ('carton', -.75, .64, .0), ('caisse_a', -.55, 1.14, .05), ('casier_b', -.7, 1.66, .05)), 'e', gra); M.lampe('lampe_indus', 3.8, .6, s=.8)
# ---- the bedroom
M.r = ch; M.au_mur('lit_a', 'w', .75); M.au_mur('chevet_a', 'w', 2.0); M.lampe('lanterne', -8.0, 2.0, z=.70); M.au_mur('commode_a', 'n', -6.6); M.au_mur('miroir', 'e', 1.55, z=1.05) if 0 else None; M.au_mur('armoire_b', 'e', -1.75); M.meuble('tapis_3', -6.1, .75, 0, s=.62); M.meuble('fauteuil_c', -5.48, 4.48, 215, s=.8); M.au_mur('caisse_b', 'w', -1.35); M.au_mur('cadre_a', 'w', .75, z=1.65, s=1.2) if 0 else None; M.au_mur('radio', 'n', -6.6, z=1.21, e=.12, col=False); M.au_mur('biblio_a', 'n', -7.65, s=.8) if 0 else None
q = dict(ch, h=3.12); M.lampe('lampe_indus', -6.2, -.2, r=q, s=.8)
# ---- the common room and its kitchen
M.r = gd; M.au_mur('cuisine_evier', 'n', -1.25); M.au_mur('gaziniere', 'n', .25); M.au_mur('marmite', 'n', .25, z=.87, e=.3, col=False); M.au_mur('frigo_b', 'n', .92); M.meuble('table_a', -.45, 2.35, 0)
for x, y, a in ((-1.0, 3.2, 0), (.1, 3.2, 0), (-1.0, 1.5, 180), (.1, 1.5, 180)): M.meuble('chaise_c', x, y, a)
M.meuble('bol', -.65, 2.35, 0, z=.72, col=False); M.meuble('cruche', -.05, 2.25, 210, z=.72, col=False)
M.au_mur('canape_c', 's', -.35, s=.82); M.meuble('tapis_0', -.35, -1.15, 90, s=.72); M.meuble('table_basse_c', -.35, -1.1, 0, s=.75); M.au_mur('poele_masse', 'w', .55, s=.9); M.au_mur('biblio_a', 'w', -1.65); M.au_mur('livres_a', 'w', -1.4, z=.96, e=.14, col=False); M.au_mur('livres_a', 'w', -1.85, z=1.28, e=.14, col=False); M.au_mur('vase_a', 'w', -1.3, z=1.28, e=.15, col=False); M.au_mur('gueridon', 'e', .15); M.au_mur('tele_a', 'e', .15, z=.55, e=.02, col=False); M.au_mur('lampadaire', 'e', -2.55, e=.06) if 0 else M.lampe('lampadaire', 1.6, -2.6, z=0.)
q = dict(gd, h=3.46); M.lampe('lampe_indus', -.45, 2.35, r=dict(gd, h=3.9), s=.8) if 0 else M.lampe('lampe_indus', -.9, .1, r=q, s=.85); M.lamps.append([-.45, 2.6, 6.4])
M.r = co; M.au_mur('buffet_b', 'n', -3.1); M.au_mur('panier', 'n', -3.1, z=.0, col=False) if 0 else None
# ---- the dormitory
M.r = do; M.au_mur('lit_c', 'e', -2.25); M.au_mur('divan', 'e', .75); M.au_mur('chevet_b', 'e', -1.05); M.lampe('lanterne', 5.3, -1.05, z=.62); M.au_mur('caisse_mil', 's', 3.2, s=.75) if 0 else M.au_mur('caisse_b', 's', 4.9) if 0 else None; M.au_mur('armoire_a', 'w', 1.05); M.meuble('bureau', 4.55, 3.35, 270, s=.85); M.meuble('chaise_ecole', 3.7, 3.35, 80) ; M.meuble('radio', 4.7, 3.7, 270, z=.67, s=.8, col=False); M.meuble('lampe_tuyau', 4.75, 2.75, 270, z=.67, col=False); M.meuble('valise', 5.35, 1.95, 270, s=.6) if 0 else None; M.meuble('tapis_11', 3.35, .1, 0, s=.5) if 0 else None; M.au_mur('commode_b', 'n', 4.95, s=.8) if 0 else None
q = dict(do, h=3.12); M.lampe('lampe_indus', 3.6, .2, r=q, s=.8)
cache(M, -6, 0, 3.64); M.fini(lum=32); adoucit(M.kind)
