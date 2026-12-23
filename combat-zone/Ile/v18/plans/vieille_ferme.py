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
# The old farmhouse: a kitchen where one lives round the stove, a bedroom behind a new partition, and the shed full of tools.
M = Maison('vieille_ferme', garder=True); Z = .43; P, H = 'Mur use', 2.69
M.box((3.66, .27, -.5), (6.12, 2.74, .12), 'Dalle', 't')                                                    # the shed had no floor
for y0, y1, z0, z1 in ((-2.98, -.62, Z, Z + H), (.46, 2.99, Z, Z + H), (-.62, .46, Z + 2.12, Z + H)): M.box((-1.62, y0, z0), (-1.50, y1, z1), P, 'wensb' if z0 > Z else 'wens')
for y in (-.62, .38): M.box((-1.66, y, Z), (-1.46, y + .08, Z + 2.12), 'Bois sombre', col=False)
M.box((-1.66, -.62, Z + 2.06), (-1.46, .46, Z + 2.16), 'Bois sombre', col=False)
kuh = M.espace(-1.50, -2.97, 3.33, 2.98, Z, H, nom='cuisine'); ch = M.espace(-5.69, -2.97, -1.62, 2.98, Z, H, nom='chambre'); rem = M.espace(3.68, .29, 6.10, 2.72, .12, 2.8, nom='remise')
vraie(M, 's', 1.05, -3.07, 1.36, 2.03, .50, e=.10, dp=.03, prof=.14, garde='Equipment', style='metal', bois='Porte rouge', seuil='Bois sombre', son='metal')
M.porte_la('e', 1.285, 6.17, 1.02, 1.88, .12, style='planches', bois='Planches grises', e=.10, dp=.03, vieille=False, seuil='Bois sombre')
abrite(M, .8); habille(M, ch, 'Papier raye vert', quoi='Wall_001|Mur use'); habille(M, kuh, 'Mur use', 'Tomettes', 'Plafond bois', quoi='Wall_001|Mur use'); habille(M, ch, None, None, 'Planches blanches', quoi='Wall_001')
# ---- the kitchen
M.r = kuh; M.poutres(kuh, 4, sens='y', s=.14)
M.au_mur('poele_masse', 'e', .35, s=.9); M.au_mur('cuisine_evier', 'n', -.32); M.au_mur('gaziniere', 'n', 1.1); M.au_mur('marmite', 'n', 1.1, z=.87, e=.3, col=False); M.au_mur('buffet_c', 'n', 2.35); M.meuble('table_e', .05, .55, 90); M.meuble('chaise_c', -.72, .35, 90); M.meuble('chaise_c', -.62, .95, 88); M.meuble('chaise_c', .62, .8, 270); M.meuble('bol', -.05, .45, 0, z=.77, col=False); M.meuble('cruche', -.05, 1.05, 200, z=.77, col=False); M.meuble('vivres', .05, .75, 90, z=.77, col=False)
M.au_mur('bascule', 'e', -.95, e=.25); M.au_mur('gueridon', 'e', -2.35); M.au_mur('tele_a', 'e', -2.35, z=.55, col=False); M.au_mur('divan', 's', -.55, s=.86) if 0 else M.au_mur('banc', 'w', -1.75); M.au_mur('portemanteau', 'w', -1.75, z=1.6); M.au_mur('horloge', 'w', 1.62); M.au_mur('seau', 's', -.05); M.au_mur('cadre_b', 'e', -1.45, z=1.55)
M.lampe('lampe_indus', .1, .75, s=.7); M.lampe('lampe_indus', 1.3, -1.5, s=.7)
# ---- the bedroom
M.r = ch; M.au_mur('lit_a', 'w', .1); M.au_mur('chevet_a', 'w', 1.35); M.lampe('lanterne', -5.42, 1.35, z=.70); M.au_mur('chevet_a', 'w', -1.15); M.au_mur('armoire_a', 'w', 2.25, s=.95) if 0 else M.au_mur('armoire_a', 'n', -5.0, s=.95); M.au_mur('commode_b', 's', -5.0, s=.95); M.au_mur('miroir', 's', -5.0, z=1.05); M.meuble('tapis_4', -3.1, .1, 0, s=.75); M.au_mur('commode_a', 'e', 1.75); M.au_mur('radio', 'e', 1.75, z=1.21, e=.12, col=False); M.au_mur('biblio_a', 'e', -1.85, s=.92); M.au_mur('livres_a', 'e', -1.65, z=.89, e=.14, s=.9, col=False); M.au_mur('livres_a', 'e', -2.05, z=1.18, e=.14, s=.9, col=False); M.au_mur('valise', 'n', -3.1, s=.75); M.au_mur('cadre_a', 'w', .1, z=1.55, s=1.2); M.lampe('plafonnier', -3.3, .1)
# ---- the shed
M.r = rem; M.au_mur('rack', 'n', 5.45); M.au_mur('bidon', 'n', 5.25, z=.45, e=.1, col=False); M.au_mur('casier_b', 'n', 5.6, z=.45, e=.08, col=False); M.au_mur('carton', 'n', 5.45, z=.93, e=.03, col=False); M.au_mur('boite_outils', 'n', 5.45, z=1.43, e=.12, col=False); M.au_mur('table_g', 'w', 1.75, s=1.25); M.au_mur('boite_outils', 'w', 1.9, z=.66, e=.12, col=False); M.au_mur('tonneau', 's', 4.15); M.au_mur('fut', 'n', 4.2) if 0 else None; M.lampe('lanterne', 3.95, 1.45, z=.66)
cache(M, -3, 0, 3.4); M.fini(lum=32); adoucit(M.kind)
