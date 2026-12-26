import sys; sys.path.insert(0, "/tmp/claude-0/s/676820219990/scratchpad/v18/outils")
from maisons import *
# ----- small helpers (same block in every plan of this series) -----
def boite(M, x, y, w, d, an, lo, hi, nom, col=True):
    """What one bumps into: a box turned by an (radians), w and d are half sizes."""
    M.hulls.append((x, y, w, d, an, lo, hi, nom, bool(col)))
    if not col: return
    q = [np.array([x, y, 0]) + turn(np.array([i * w * .94, j * d * .94, 0.]), an) for i, j in ((-1, -1), (1, -1), (1, 1), (-1, 1))]; up = np.array([0, 0, 1.])
    for i in range(4): M.poly([q[i] + up * (lo + .02), q[(i + 1) % 4] + up * (lo + .02), q[(i + 1) % 4] + up * hi, q[i] + up * hi], "Noir", "", True)
    M.poly([p + up * hi for p in q], "Noir", "", True)
def pose(M, nom, x, y, a=0, z=0., s=1., col=True, r=None):
    """A model the game already has (tractor, bale of hay, forge…), set down as a piece of furniture."""
    A, _, b = source(nom); r = r or M.r; an = math.radians(a); s = np.array((s, s, s) if np.isscalar(s) else s, float); o = np.array([x, y, r["z"] + z]); lo, hi = np.full(3, 1e9), np.full(3, -1e9)
    for p in A["parts"]["near"]:
        T = corners(p, b); T[..., :3] *= s; lo, hi = np.minimum(lo, T[..., :3].min((0, 1))), np.maximum(hi, T[..., :3].max((0, 1))); T[..., :3] = turn(T[..., :3], an) + o; T[..., 3:6] = turn(T[..., 3:6], an); M.tri("meuble", p["m"], T)
    c = turn(np.array([(lo[0] + hi[0]) / 2, (lo[1] + hi[1]) / 2, 0.]), an); boite(M, x + c[0], y + c[1], (hi[0] - lo[0]) / 2, (hi[1] - lo[1]) / 2, an, o[2] + lo[2], o[2] + hi[2], nom, col)
def face(M, pts, m, vers, layer="in", col=True):
    """A flat face seen from the side it looks to (vers)."""
    q = np.array(pts, float); n = np.cross(q[1] - q[0], q[2] - q[0]); q = q if n @ np.array(vers, float) > 0 else q[::-1]; M.poly(q, m, layer, col)
def barreaux(M, pas=.52):
    """Nobody walks or jumps through a pane: thin bars that one only bumps into, close enough for a body, not for a bullet."""
    for o in M.open:
        z = o.get("r") and o["r"]["z"]; w = o["b"] - o["a"]
        if o.get("porte") or "side" not in o or z is None or o["lo"] - z < .25 or w < pas: continue
        k = int(math.ceil(w / pas))
        for i in range(k): x = o["a"] + w * (i + .5) / k; M.bloc(o["side"], o["c0"], (x - .015, .04, o["lo"]), (x + .015, .07, o["hi"]), "Fer", layer="", col=True)
def poser(M, sauf=()):
    """What lies on a shelf or a table comes down (or up) to it exactly: nothing hovers."""
    import maisons as _m
    NON = ("d_cadre", "d_miroir", "d_horloge_mur", "d_flechettes", "d_portemanteau", "d_lustre", "d_plafonnier", "d_lampe_indus", "d_lampe_cage", "d_rideaux", "d_tapis", "d_ventilo", "d_lavabo", "d_coussins"); T, own = [], []
    for i, it in enumerate(M.items):
        for m, P, N, X in _m.pose(it): T.append(P[X]); own.append(np.full(len(X), i))
    for (l, m), t in M.L.items():
        if l == "meuble": T.append(t[..., :3]); own.append(np.full(len(t), -1))
    T, own = np.concatenate(T).astype(float), np.concatenate(own); A, B, C = T[:, 0], T[:, 1], T[:, 2]; d = (B[:, 0] - A[:, 0]) * (C[:, 1] - A[:, 1]) - (C[:, 0] - A[:, 0]) * (B[:, 1] - A[:, 1]); ok = np.abs(d) > 1e-9; d = np.where(ok, d, 1); J = meubles()[0]
    for i, it in enumerate(M.items):
        z0 = max([r["z"] for r in M.rooms if r["x0"] - .1 <= it[1] <= r["x1"] + .1 and r["y0"] - .1 <= it[2] <= r["y1"] + .1 and r["z"] <= it[3] + .02], default=None)
        if it[0].startswith(NON + tuple(sauf)) or z0 is None or it[3] < z0 + .03: continue
        b = J[it[0][2:]]["box"]; bas = it[3] + b[2] * it[7]; an = math.radians(it[4]); best = -9.
        for ux, uy in ((0, 0), (.3, 0), (-.3, 0), (0, .3), (0, -.3)):
            e = turn(np.array([((b[0] + b[3]) / 2 + ux * (b[3] - b[0])) * it[5], ((b[1] + b[4]) / 2 + uy * (b[4] - b[1])) * it[6], 0.]), an); x, y = it[1] + e[0], it[2] + e[1]
            u = ((x - A[:, 0]) * (C[:, 1] - A[:, 1]) - (C[:, 0] - A[:, 0]) * (y - A[:, 1])) / d; v = ((B[:, 0] - A[:, 0]) * (y - A[:, 1]) - (x - A[:, 0]) * (B[:, 1] - A[:, 1])) / d; k = ok & (u >= 0) & (v >= 0) & (u + v <= 1) & (own != i); z = (A[:, 2] + u * (B[:, 2] - A[:, 2]) + v * (C[:, 2] - A[:, 2]))[k]; z = z[z < bas + .10]
            if len(z): best = max(best, z.max())
        if -.10 < bas - best < .75 and abs(bas - best) > .012: it[3] = round(it[3] - (bas - best) + .002, 3)
# ----- the shack of a tinkerer: workshop in front, his home behind -----
M = Maison('bricole')
Z = .12
for lo, hi in (((-6.05, -6.5, .2), (2.38, 6.66, .6)), ((2.5, -.6, .2), (6.7, 5.71, .6)), ((2.3, .26, 0), (2.7, 1.29, 2.4))): M.ote(lo, hi)      # its old floor stood 40 cm above the door
at = M.piece(-5.95, -6.38, 2.28, -.30, z=Z, h=3.35, mur='Planches de mur', sol='Beton', plafond='Plafond bois', plinthe='', nom='atelier')
se = M.piece(-5.95, -.18, -.20, 6.55, z=Z, h=3.35, mur='Brique peinte', sol='Vieux plancher', plafond='Plafond bois', plinthe='Bois sombre', nom='séjour')
de = M.piece(-.08, -.18, 2.28, 2.2, z=Z, h=3.35, mur='Lambris', sol='Vieux plancher', plafond='Plafond bois', plinthe='Bois sombre', nom='entrée')
sd = M.piece(-.08, 2.32, 2.28, 6.55, z=Z, h=3.35, mur='Mur blanc', sol='Carreaux uses', nom='salle de bain')
ch = M.piece(2.72, -.46, 6.54, 5.56, z=Z, h=2.92, mur='Mur vert', sol='Parquet use', plafond='Planches blanches', nom='chambre')
M.porte('s', -3.09, 1.46, 2.64, z=Z, style='sienne', cadre='Bois sombre', seuil='Bois sombre')
M.porte('n', -4.95, .95, 2.1, z=Z, style='planches', cadre='Bois sombre', bois='Planches grises')
M.fenetre('w', -3.27, -1.52, 1.39, 3.10, cadre='Bois sombre', croisillons=1)
M.fenetre('w', 2.10, 3.82, 1.42, 3.08, cadre='Bois sombre', croisillons=1)
M.fenetre('s', 3.42, 5.12, 1.40, 2.96, cadre='Bois sombre', croisillons=1, rideaux=True)
M.passage('x', -.30, -.18, -1.8, -.7, bois='Bois sombre'); M.passage('y', -.20, -.08, .3, 1.3, bois='Bois sombre'); M.passage('y', 2.28, 2.72, .28, 1.27, bois='Bois sombre'); M.passage('x', 2.2, 2.32, .7, 1.65, bois='Bois sombre')
M.poutres(at, 4, sens='x'); M.poutres(se, 3, sens='x')
# workshop
M.trap.append([-5.95, -1.1, -4.0, -.3, Z])
M.r = at
M.au_mur('table_e', 'w', -2.4); M.meuble('poste_radio', -5.5, -2.9, 80, z=.77, col=False); M.meuble('lampe_bureau', -5.6, -1.7, 120, z=.77, col=False); M.meuble('boite_outils', -5.4, -2.2, 100, z=.77, col=False); M.meuble('tabouret_a', -4.55, -2.3, 20)
M.au_mur('etabli', 'e', -2.6, tourne=180); M.au_mur('servante', 'e', -4.55); M.meuble('boite_outils', 1.8, -4.7, 262, z=.96, col=False); M.au_mur('caisse_b', 'e', -5.75); M.meuble('perceuse', 1.95, -5.75, 270, z=.46, col=False)
M.au_mur('rayon_a', 's', -.95); M.au_mur('rayon_a', 's', .2); M.au_mur('casier_b', 's', -1.15, z=.93, e=.06, col=False); M.au_mur('casier_b', 's', -.65, z=.48, e=.06, col=False); M.au_mur('carton', 's', -.8, z=1.38, e=.02, col=False); M.au_mur('bidon', 's', .1, z=.93, e=.1, col=False); M.au_mur('boite_outils', 's', .4, z=1.38, e=.1, col=False); M.au_mur('carton', 's', .3, z=.05, e=.02, col=False); M.au_mur('vivres', 's', .1, z=1.83, e=.2, col=False)
M.meuble('table_c', -1.75, -3.35, 8); M.meuble('groupe', -1.75, -3.35, 14, z=.55, col=False); M.meuble('tabouret_b', -1.4, -4.35, 40); M.meuble('casier_b', -2.95, -3.0, 20, col=False)
M.au_mur('rack', 'n', .2); M.au_mur('bidon', 'n', .05, z=.95, e=.12, col=False); M.au_mur('carton', 'n', .35, z=.48, e=.05, col=False); M.au_mur('fut', 'n', 1.5, e=.1); M.au_mur('fut', 'n', -2.6, e=.08); M.au_mur('poubelle', 'n', -3.5, e=.05)
for i, (x, a) in enumerate(((-4.35, 84), (-4.62, 78), (-4.92, 70))): pose(M, 'pneu', x, -.72, a, z=.31, col=i == 1)
M.au_mur('flechettes', 'n', -5.4, z=1.5)
M.lampe('lampe_indus', -4.1, -3.2, long=.1); M.lampe('lampe_indus', -.2, -3.2, long=.1); M.lamps.append([-1.7, -5.3, 3.1])
# living room and kitchen
M.r = se
M.au_mur('cuisine_evier', 'w', 2.96); M.au_mur('gaziniere', 'w', 1.5); M.au_mur('frigo_b', 'w', .75); M.au_mur('bouilloire', 'w', 1.6, z=.86, e=.25, col=False); M.au_mur('vivres', 'w', 3.5, z=.92, e=.3, col=False); M.au_mur('buffet_b', 's', -4.5); M.au_mur('micro_ondes', 'w', .75, z=1.42, e=.1, col=False)
M.meuble('table_f', -3.35, 1.55, 90); M.meuble('chaise_c', -3.95, 1.45, 90); M.meuble('chaise_b', -2.72, 1.75, 262); M.meuble('chaise_c', -3.3, .55, 184); M.meuble('marmite', -3.3, 1.4, 30, z=.8, col=False); M.meuble('bol', -3.4, 1.85, 0, z=.8, col=False)
M.meuble('canape_c', -1.8, 3.25, 180, s=.88); M.meuble('tapis_3', -1.95, 4.7, 90, s=.75); M.meuble('table_basse_b', -1.9, 4.45, 4); M.au_mur('table_d', 'n', -2.35); M.au_mur('tele_a', 'n', -2.1, z=.83, e=.05, col=False); M.au_mur('livres_a', 'n', -2.75, z=.83, e=.12, col=False)
M.au_mur('poele_masse', 'e', 5.75, s=.9); M.au_mur('caisse_a', 'e', 2.35); M.au_mur('cadre_a', 'e', 3.4, z=1.55); M.au_mur('horloge_mur', 's', -2.9, z=1.95); M.au_mur('tabouret_d', 's', -5.45, e=.1)
M.lampe('lustre_c', -3.35, 1.55, long=.45); M.lampe('plafonnier', -1.9, 4.5, long=.05)
# entrance to the bedroom, bathroom
M.r = de
M.au_mur('portemanteau', 's', .8, z=1.6); M.au_mur('caisse_a', 's', 1.55); M.au_mur('etagere_c', 'n', 2.0, e=.03); M.meuble('tapis_11', 1.05, .95, 0, s=.5); M.lampe('plafonnier', 1.1, 1.0, long=.05)
M.r = sd
M.au_mur('baignoire', 'n', 1.1); M.au_mur('lave_linge', 'w', 5.05); M.au_mur('lavabo', 'w', 4.0); M.au_mur('toilettes', 'e', 3.95); M.au_mur('miroir', 'e', 2.95, z=1.4); M.au_mur('seau', 'w', 3.1, e=.08); M.meuble('tapis_17', 1.1, 4.4, 0, s=.45); M.lampe('plafonnier', 1.1, 4.1, long=.05)
# bedroom
M.r = ch
M.au_mur('lit_b', 'e', 3.3); M.au_mur('chevet_b', 'e', 4.42); M.au_mur('lampe_tuyau', 'e', 4.42, z=.62, e=.12, col=False); M.au_mur('armoire_a', 'n', 4.0); M.au_mur('commode_c', 'w', 3.6); M.au_mur('livres_a', 'w', 3.6, z=.88, e=.15, col=False); M.meuble('bureau_bois', 4.3, .38, 180, s=.9); M.meuble('portable', 4.25, .12, 180, z=.74, col=False); M.au_mur('chaise_c', 'n', 5.6, e=.1); M.meuble('tapis_2', 4.25, 3.2, 0, s=.7); M.au_mur('cadre_b', 'e', 1.6, z=1.4); M.au_mur('valise', 'e', 1.55)
M.lampe('lustre_c', 4.4, 2.4, long=.1)
barreaux(M)
poser(M); poser(M)
M.fini()
