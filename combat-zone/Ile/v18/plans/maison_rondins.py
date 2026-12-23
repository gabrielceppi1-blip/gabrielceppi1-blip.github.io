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
# An old log house: a shed with a workbench and firewood, the kitchen with its big stove, the room where one lives and sleeps.
M = Maison('maison_rondins', garder=True); Z = 1.01
M.box((.62, -3.55, .90), (1.05, 5.0, .985), 'Planches grises', 't', col=False)                       # the slit between the floor of the shed and the logs
app = M.espace(.84, -3.62, 4.70, 4.96, .99, 2.75, nom='appentis')
cui = M.espace(-4.29, -3.47, .53, -.50, Z, 2.71, nom='cuisine')
sal = M.espace(-4.29, -.20, .53, 4.75, Z, 2.71, nom='pièce à vivre')
M.abrite(maille=.85)
M.porte_la('s', 2.286, -3.80, 1.145, 2.09, 1.01, style='planches', bois='Planches grises', e=.14, dp=.04, vieille=False, seuil='Planches grises')
M.porte_la('e', -2.283, .82, 1.145, 2.09, 1.01, style='planches', bois='Porte bleue', e=.29, dp=.19, vieille=False, seuil='Planches grises')
# ---- the shed
M.r = app
M.au_mur('etabli', 'e', 1.55, e=.12); M.au_mur('boite_outils', 'e', 1.0, z=.92, e=.2, col=False); M.au_mur('lampe_tuyau', 'e', 2.4, z=.92, e=.22, col=False)
M.au_mur('banc', 'e', -1.25, e=.12); M.au_mur('seau', 'e', -2.25, e=.12); M.au_mur('tonneau', 'n', 4.05, e=.12); M.au_mur('tonneau', 'n', 3.2, e=.12, s=.9); M.au_mur('caisse_b', 'n', 1.6, e=.12); M.au_mur('casier_b', 'n', 1.55, z=.46, e=.18, col=False)
M.au_mur('rack', 'w', 3.5, e=.08); M.au_mur('carton', 'w', 3.6, z=.45, e=.1, col=False); M.au_mur('bidon', 'w', 3.3, z=.93, e=.2, col=False); M.au_mur('conserves', 'w', 3.6, z=.93, e=.25, s=1.5, col=False); M.au_mur('carton', 'w', 3.45, z=1.43, e=.12, col=False)
objet(M, 'stere', 1.28, 1.15, 90, s=.62)
M.lampe('lampe_indus', 2.8, .9, s=.7, long=.0)
# ---- the kitchen
M.r = cui
M.au_mur('poele_masse', 'n', -.25, s=.82); M.au_mur('buffet_b', 'n', -1.55); M.au_mur('cruche', 'n', -1.55, z=.75, e=.22, col=False); M.au_mur('caisse_a', 'n', -2.35, e=.05); M.au_mur('horloge_mur', 'n', -2.4, z=1.75)
M.au_mur('gaziniere', 's', -1.05); M.au_mur('marmite', 's', -1.05, z=.87, e=.3, col=False); M.au_mur('table_f', 's', -2.15, e=.06); M.meuble('chaise_c', -2.15, -2.15, 0); M.meuble('chaise_c', -3.05, -3.0, 95); M.au_mur('vivres', 's', -2.35, z=.80, e=.2, col=False); M.au_mur('bol', 's', -1.9, z=.80, e=.22, col=False); M.au_mur('bougeoir', 's', -2.62, z=.80, e=.25, col=False)
M.au_mur('tonneau', 'w', -1.2, s=.85); M.au_mur('portemanteau', 's', -.15, z=1.55); M.au_mur('seau', 's', .22)
M.lampe('lampe_indus', -1.9, -1.75, s=.7)
# ---- the living room
M.r = sal
M.au_mur('lit_b', 'e', 3.55); M.au_mur('chevet_a', 'e', 2.35); M.au_mur('reveil', 'e', 2.25, z=.70, e=.15, col=False); M.au_mur('armoire_a', 'e', .72)
M.au_mur('divan', 's', -1.65); M.au_mur('cadre_a', 's', -1.65, z=1.45); M.meuble('tapis_3', -1.55, 2.0, 0, s=.72); M.meuble('table_basse_b', -1.65, 1.35, 0, s=.9)
M.au_mur('commode_a', 'w', 2.05); M.au_mur('radio', 'w', 2.05, z=1.21, e=.12, col=False); M.au_mur('horloge', 'n', -1.85); M.meuble('table_b', -3.3, 3.75, 0, s=.95); M.meuble('chaise_b', -3.3, 2.95, 180); M.meuble('chaise_b', -2.45, 3.85, 262); M.meuble('service_the', -3.3, 3.75, 40, z=.74, s=.8, col=False); M.au_mur('valise', 'n', -.75, s=.6)
M.lampe('lustre_c', -1.75, 2.0); M.lampe('lampadaire', -3.95, 4.42, z=0.)
cache(M, -2, 2, 4.0); M.fini(lum=32); adoucit(M.kind)
