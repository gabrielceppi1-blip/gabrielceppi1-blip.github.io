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
# The shack of a poacher: workshop and kitchen below, his bedroom above (the stairs are outside).
M = Maison('cabanon', garder=True)
B, H = .68, 3.51
bas = M.espace(-2.91, -.76, 4.87, 2.53, B, 2.72, nom='atelier et cuisine')
haut = M.espace(-2.92, -.80, 4.90, 2.56, H, 3.15, nom='chambre')          # the roof goes down to the north: 3.14 to 2.83
M.abrite(maille=.45)
M.porte_la('s', 3.30, -.83, 1.30, 2.19, B, style='planches', bois='Planches grises', e=.10, dp=.03, vieille=False, seuil='Bois sombre')
M.porte_la('w', .83, -3.0, 1.33, 2.12, H, style='planches', bois='Porte verte', e=.10, dp=.03, vieille=False, seuil='Bois sombre')
# ---- below
M.r = bas
M.au_mur('etabli', 'e', 1.30); M.au_mur('boite_outils', 'e', .85, z=.92, e=.12, col=False); M.au_mur('coffre_outils', 'n', 3.75, e=.05); M.au_mur('rack', 'n', 2.55)
M.au_mur('caisse_mil', 'n', 1.05, s=.8, e=.05); M.au_mur('bidon', 'n', 2.75, z=1.92, e=.1, col=False); M.au_mur('carton', 'n', 2.4, z=.46, e=.03, col=False); M.au_mur('casier_b', 'n', 2.65, z=.94, e=.08, col=False); M.au_mur('vivres', 'n', 2.5, z=1.44, e=.2, col=False); M.au_mur('lampe_tuyau', 'n', 2.9, z=1.44, e=.12, col=False)
M.au_mur('poele_masse', 'n', -.35, s=.85); M.au_mur('buffet_a', 'n', -1.65); M.au_mur('marmite', 'n', -1.45, z=1.19, e=.2, col=False); M.au_mur('bouilloire', 'n', -1.95, z=1.19, e=.18, col=False)
M.au_mur('frigo_b', 'n', -2.52, s=.9)
M.meuble('table_f', -1.75, .35, 0); M.meuble('chaise_c', -1.75, 1.05, 0); M.meuble('chaise_c', -.92, .30, 260); M.meuble('vivres', -1.95, .45, 15, z=.80, col=False); M.meuble('bol', -1.45, .30, 0, z=.80, col=False)
M.au_mur('caisse_b', 's', -.1); M.au_mur('poste_radio', 's', -.1, z=.46, e=.05, col=False); M.au_mur('tonneau', 's', 1.05); M.au_mur('portemanteau', 's', 1.75, z=1.55); M.au_mur('seau', 's', 1.75)
M.au_mur('flechettes', 'n', 1.35, z=1.45)
M.lampe('lampe_indus', 1.6, .9, s=.8); M.lampe('lampe_indus', -1.75, .5, s=.7)
# ---- above
M.r = haut
M.au_mur('lit_c', 'e', 1.55, s=.92, e=.02); M.au_mur('chevet_b', 'e', .35); M.lampe('lanterne', 4.6, .35, z=.62)
M.au_mur('armoire_a', 's', 3.4, s=.92); M.au_mur('commode_b', 's', 1.75, s=.9); M.au_mur('miroir', 's', 1.75, z=1.05); M.au_mur('radio', 's', 1.55, z=.74, e=.14, col=False)
M.meuble('tapis_2', .75, 1.25, 90, s=.8); M.au_mur('malle', 'n', -.75); M.meuble('bascule', 1.75, 1.75, 330); M.meuble('table_b', -.75, .45, 0, s=.8); M.meuble('chaise_b', -.75, -.25, 180); M.meuble('service_the', -.75, .5, 20, z=.62, s=.7, col=False)
M.au_mur('biblio_a', 'n', .75, s=.9); M.au_mur('livres_a', 'n', .55, z=.61, e=.12, s=.85, col=False); M.au_mur('livres_a', 'n', .95, z=.86, e=.12, s=.85, col=False); M.au_mur('livres_a', 'n', .62, z=1.15, e=.12, s=.85, col=False); M.au_mur('pendule', 'n', .8, z=1.5, e=.15, col=False); M.au_mur('cadre_b', 'n', 1.75, z=1.2); M.au_mur('caisse_a', 's', .4); M.au_mur('valise', 's', -2.2, s=.7)
haut['h'] = 3.02; M.lampe('lampe_indus', -.75, .55, s=.7); haut['h'] = 3.15
cache(M, 0, 1, 3.435); M.fini(lum=32); adoucit(M.kind)
