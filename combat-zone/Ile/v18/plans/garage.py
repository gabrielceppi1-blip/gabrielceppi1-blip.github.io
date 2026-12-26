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
# The garage by the lake: its own hall, car under a cover, shelves and desk stay; a car on a real lift, tools, spare parts, and an office with a corner to wait.
M = Maison('garage', vider=(), garder=True); Z = .06
A = M.espace(-7.26, -4.76, 2.30, 4.76, Z, 4.40, nom='atelier'); B = M.espace(2.44, -4.76, 7.26, 4.76, Z, 4.40, nom='bureau')
for x0, y0, x1, y1, h, n in ((-.93, -1.8, 1.07, 2.52, 1.44, 'voiture'), (-6.75, 4.05, -5.65, 4.55, 2.2, 'rayon 1'), (-4.45, 4.05, -3.35, 4.55, 2.2, 'rayon 2'), (.05, 4.05, 1.15, 4.55, 2.2, 'rayon 3'), (-7.2, -3.68, -6.6, -2.82, .7, 'pneus'), (4.93, 0, 5.88, 1.99, .85, 'bureau'), (6.66, 2.83, 7.15, 3.97, 1.93, 'commode'), (1.39, 3.88, 2.02, 4.52, .99, 'fut'), (-1.8, 3.92, -1.01, 4.47, .63, 'groupe')): M.hulls.append(((x0 + x1) / 2, (y0 + y1) / 2, (x1 - x0) / 2, (y1 - y0) / 2, 0., Z, h, n, True))
M.porte_la('s', 3.15, -5.0, 1.10, 2.20, Z, style='vitree', bois='Alu sombre', e=.24, dp=.09, vieille=False, seuil='Acier sombre', son='metal')
M.porte_la('n', 3.80, 5.0, 1.20, 2.20, Z, style='metal', bois='Porte rouge', e=.24, dp=.09, vieille=False, seuil='Acier sombre', son='metal')
# ---- the lift: two posts, four arms, a car without its wheels
M.ote((-6.05, -1.7, Z + .01), (-3.7, 1.9, 2.6)); k = ("near", "Peinture jaune"); M.L[k] = clip(M.L[k], (-6.05, -1.7, -.2), (-3.7, 1.9, 2.6))[0]; X, Y, H = -4.86, .12, 1.72; J, S = 'Peinture jaune', 'Acier sombre'
for s in (-1, 1):
    x = X + s * 1.42
    M.box((x - .25, Y - .32, Z), (x + .25, Y + .32, Z + .03), S, 'snwet'); M.box((x - .02 if s < 0 else x - .13, Y - .17, Z + .03), (x + .13 if s < 0 else x + .02, Y - .11, 3.45), J); M.box((x - .02 if s < 0 else x - .13, Y + .11, Z + .03), (x + .13 if s < 0 else x + .02, Y + .17, 3.45), J); M.box((x + .10 * -s - .03, Y - .17, Z + .03), (x + .10 * -s + .03, Y + .17, 3.45), J) if 0 else M.box((x + .13 * s - .03, Y - .17, Z + .03), (x + .13 * s + .03, Y + .17, 3.45), J)
    M.box((x - .12, Y - .13, H + .02), (x + .12, Y + .13, H + .52), S, col=False); M.box((x - .16, Y - .19, 3.45), (x + .16, Y + .19, 3.50), S, col=False)
    for t in (-1, 1): a = np.array([x - s * .08, Y + t * .08, H + .10]); b = np.array([X + s * .62, Y + t * .98, H + .10]); M.bar(a, b, .062, J, 'near'); M.bar(b + (0, 0, -.02), b + (0, 0, .13), .075, S, 'near')
M.box((X - 1.5, Y - .06, 3.50), (X + 1.5, Y + .06, 3.62), J, col=False)
M.r = A; objet(M, 'auto_calee', X, Y, 0, z=H - Z + .02)
M.box((X - .25, Y - 1.5, Z), (X + .35, Y - .75, Z + .10), 'Acier sombre', col=False)                 # the oil tray under it
# ---- the workshop
M.au_mur('etabli', 'w', 2.35); M.au_mur('perceuse', 'w', 1.75, z=.90, e=.04, s=.9, col=False); M.au_mur('boite_outils', 'w', 2.25, z=.92, e=.22, col=False); M.meuble('servante', -2.55, .95, 82); M.meuble('coffre_outils', -2.55, .95, 82, z=.90, s=.9, col=False)
M.au_mur('chariot', 'e', -2.6, s=.85); M.au_mur('bidon', 'e', -2.35, z=1.10, e=.3, col=False); M.au_mur('poubelle', 'e', -3.95); M.au_mur('rack', 'e', 1.35); M.au_mur('horloge_mur', 'e', -.35, z=2.35, s=1.4)
objet(M, 'escabeau', 1.93, .05, 90); objet(M, 'jantes', -6.85, -.95, 90)
for y, a in ((-1.55, 90), (-2.25, 90)): objet(M, 'pneu', -7.13, y, a, z=.30)
for y in (-1.9,): objet(M, 'pneu', -6.97, y, 96, z=.30)
for n, x, z in (('carton', -6.45, .16), ('carton', -5.95, .16), ('casier_b', -6.2, .66), ('bidon', -6.5, 1.16), ('bidon', -6.15, 1.16), ('boite_outils', -5.9, 1.68), ('carton', -4.2, .16), ('caisse_a', -3.9, .66), ('bidon', -4.2, 1.16), ('boite_outils', -3.75, 1.16), ('carton', -3.75, 1.68), ('casier_b', .35, .66), ('carton', .85, .16), ('bidon', .85, .66), ('caisse_a', .6, 1.16), ('carton', .35, 1.68)): M.meuble(n, x, 4.30, 0 if n != 'carton' else 90, z=z, s=.92, col=False)
for n, y, z in (('bidon', 1.2, .45), ('carton', 1.5, .93), ('conserves', 1.25, 1.43), ('conserves', 1.5, 1.43), ('casier_b', 1.35, 1.92)): M.au_mur(n, 'e', y, z=z, e=.10, s=1.5 if n == 'conserves' else .95, col=False)
M.au_mur('fut', 'n', -5.05); M.au_mur('fut', 'n', -.45, e=.08)
# ---- the office
M.r = B
M.meuble('tapis_15', 5.45, 1.0, 0, s=.86); M.meuble('fauteuil_b', 6.50, 1.0, 270); M.meuble('chaise_ecole', 4.22, .45, 95); M.meuble('chaise_ecole', 4.25, 1.55, 80)
M.meuble('portable', 5.45, .95, 90, z=.79, col=False); M.meuble('lampe_bureau', 5.20, 1.72, 200, z=.79, s=.7, col=False); M.meuble('plante_c', 5.2, .22, 0, z=.79, col=False); M.meuble('livres_a', 5.12, .62, 90, z=.79, s=.7, col=False)
M.au_mur('armoire_c', 'n', 5.62); M.au_mur('livres_a', 'n', 5.45, z=.95, e=.22, col=False); M.au_mur('livres_a', 'n', 5.75, z=1.27, e=.22, col=False)
M.au_mur('canape_b', 'e', -2.95); M.meuble('table_basse_c', 5.35, -2.95, 20, s=.72); M.meuble('bol', 5.35, -2.95, 0, z=.35, s=.8, col=False); M.au_mur('plante_a', 'e', -4.35, e=.12); M.au_mur('gueridon', 's', 5.55); M.au_mur('tele_b', 's', 5.55, z=.55, e=.05, col=False)
objet(M, 'machine_cafe', 2.79, -.95, 90); objet(M, 'distributeur', 2.83, -1.75, 90); M.au_mur('etagere_b', 'w', .55); M.au_mur('livres_a', 'w', .75, z=.79, e=.08, s=.6, col=False); M.au_mur('casier_b', 'w', .3, z=1.17, e=.02, s=.62, col=False); M.au_mur('reveil', 'w', .9, z=1.55, e=.12, col=False); M.au_mur('plante_c', 'w', .3, z=1.55, e=.08, col=False)
M.au_mur('flechettes', 'w', 1.72, z=1.45); M.au_mur('portemanteau', 'w', 4.2, z=1.6, s=.7); M.au_mur('cadre_a', 'e', 2.0, z=1.75, s=1.3); M.au_mur('horloge_mur', 's', 5.55, z=2.65, s=1.3)
cache(M, 0, 0, 4.55); M.fini(lum=32)
