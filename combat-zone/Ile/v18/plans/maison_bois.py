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
# A shack of boards on two floors: kitchen and store below, stairs of concrete and wood, bedroom, sitting room and covered terrace above. Its two iron doors turn now.
M = Maison('maison_bois', garder=True); Z, E = .10, 3.16
k = [k for k in M.L if k[0] == "near" and k[1].endswith("tilesglass")][0]; T = M.L[k]; n = np.cross(T[:, 1, :3] - T[:, 0, :3], T[:, 2, :3] - T[:, 0, :3]); s = np.linalg.norm(n, axis=1) / 2; c = T[..., :3].mean(1); toile = (c[:, 0] > .57) & ((c[:, 1] > 3.6) | (c[:, 1] < -3.4)) & (c[:, 2] > 3.7); go = (((s > .03) & (np.abs(n[:, 2]) < .2 * s)) | toile) & ~((np.abs(c[:, 0] - .55) < .2) & (c[:, 1] > .5) & (c[:, 1] < 2.)); M.L[k] = T[~go]; M.tri("near", "Vitrage glass", T[go])          # the black panes let one see through
kuh = M.espace(-4.53, -3.46, .15, .66, Z, 2.98, nom='cuisine'); sto = M.espace(-4.53, .73, .15, 3.73, Z, 2.98, nom='remise'); esc = M.espace(.17, .77, 3.37, 3.59, Z, 2.98, nom='escalier')
ch = M.espace(-4.73, .16, .48, 3.91, E, 2.51, nom='chambre'); sal = M.espace(-4.73, -3.67, .48, .08, E, 2.51, nom='salon'); ter = M.espace(.54, -3.67, 3.75, 3.91, E, 2.51, nom='terrasse')
vraie(M, 'n', -2.575, 3.83, 1.12, 2.16, Z, e=.10, dp=.03, prof=.15, style='metal', bois='Tole verte', seuil='Bois sombre', son='metal')
vraie(M, 'e', 1.27, .62, 1.27, 2.08, E, e=.10, dp=.03, prof=.16, garde='iron|tilesglass', style='metal', bois='Tole verte', seuil='Bois sombre', son='metal')
abrite(M, .9)
M.hulls.append((1.9, 2.2, 1.45, 1.4, 0., Z, Z + 2., 'escalier', True)); M.hulls.append((2.1, 2.2, 1.6, 1.65, 0., E, E + 1., 'trémie', True))
# ---- the kitchen
M.r = kuh; M.au_mur('cuisine_evier', 'w', -1.62); M.au_mur('frigo_b', 's', -4.15); M.au_mur('gaziniere', 's', -3.45); M.au_mur('marmite', 's', -3.45, z=.87, e=.3, col=False)
M.meuble('table_e', -2.12, -1.75, 90, s=.92); M.meuble('chaise_c', -2.72, -1.4, 90); M.meuble('chaise_c', -2.72, -2.15, 84); M.meuble('chaise_c', -2.12, -.72, 4); M.meuble('bol', -2.1, -2.1, 0, z=.71, col=False); M.meuble('cruche', -2.05, -1.25, 200, z=.71, col=False); M.meuble('vivres', -2.1, -1.65, 85, z=.71, col=False)
M.au_mur('buffet_b', 'e', -2.98); M.au_mur('poele_masse', 'e', -1.72, s=.72); M.au_mur('horloge_mur', 'e', -.75, z=1.9); M.au_mur('table_d', 'n', -3.4); M.au_mur('radio', 'n', -3.4, z=.84, e=.15, col=False); M.au_mur('cadre_b', 'n', -2.3, z=1.45); M.au_mur('portemanteau', 's', -1.0, z=1.55); M.lampe('lampe_indus', -2.0, -1.6, s=.8)
# ---- the store behind the front door
M.r = sto; M.au_mur('etabli', 'w', 2.05); M.au_mur('boite_outils', 'w', 1.5, z=.92, e=.2, col=False); M.au_mur('rack', 'e', 2.95); M.au_mur('carton', 'e', 2.8, z=.45, col=False); M.au_mur('bidon', 'e', 3.15, z=.93, e=.12, col=False); M.au_mur('casier_b', 'e', 2.8, z=.93, e=.08, col=False); M.au_mur('vivres', 'e', 2.95, z=1.43, e=.2, col=False); M.au_mur('caisse_b', 'n', -1.15); M.au_mur('caisse_a', 'n', -1.15, z=.46, e=.08, col=False)
M.au_mur('tonneau', 's', -2.25); M.au_mur('seau', 's', -2.9); M.au_mur('banc', 's', -3.7) if 0 else M.au_mur('coffre_outils', 's', -3.55); M.lampe('lampe_indus', -1.6, 2.2, s=.75)
M.r = esc; M.lampe('lanterne', .42, 3.35, z=0.)
# ---- upstairs
M.r = ch; M.au_mur('lit_b', 'w', 1.75, e=.05); M.au_mur('chevet_b', 'w', 2.92); M.lampe('lampe_tuyau', -4.45, 2.92, z=.62); M.au_mur('armoire_a', 'n', -.95); M.au_mur('commode_b', 'n', -2.85, s=.95); M.au_mur('miroir', 'n', -2.85, z=1.05); M.meuble('tapis_5', -1.85, 1.75, 90, s=.75); M.au_mur('malle', 's', -3.9, s=.95) if 0 else None; M.lampe('lampe_indus', -1.6, 1.9, s=.6)
M.r = sal; M.au_mur('canape_c', 's', -2.7, s=.8); M.meuble('tapis_16', -2.7, -1.85, 90, s=.85); M.meuble('table_basse_b', -2.7, -1.75, 0); M.au_mur('gueridon', 'n', -2.7); M.au_mur('tele_a', 'n', -2.7, z=.55, e=.02, col=False); M.au_mur('fauteuil_a', 'w', -1.75, e=.15); M.au_mur('biblio_a', 'e', -2.55, s=.95); M.au_mur('livres_a', 'e', -2.35, z=.93, e=.14, s=.9, col=False); M.au_mur('livres_a', 'e', -2.75, z=1.23, e=.14, s=.9, col=False); M.au_mur('vase_a', 'e', -2.2, z=1.23, e=.15, col=False)
M.au_mur('cadre_a', 's', -.75, z=1.35); M.meuble('table_h', -.75, -3.35, 180) if 0 else None; M.lampe('lampe_indus', -2.4, -1.6, s=.6); M.au_mur('flechettes', 'n', -3.7, z=1.35)
M.r = ter; M.meuble('bascule', 2.75, -2.55, 35); M.meuble('table_h', 1.85, -2.95, 0); M.meuble('conserves', 1.85, -2.95, 30, z=.50, s=1.3, col=False); M.au_mur('banc', 'w', -1.4); M.meuble('bac_fleurs', 3.4, -.55, 90); M.au_mur('tonneau', 'w', -2.95); M.lampe('lanterne', 1.0, -1.05, z=.52) if 0 else None
cache(M, -2, 0, 3.12); M.fini(lum=32); adoucit(M.kind)
