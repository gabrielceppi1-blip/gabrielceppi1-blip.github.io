import sys; sys.path.insert(0, "/tmp/claude-0/s/676820219990/scratchpad/v18/outils")
from maisons import *
M = Maison('residence', garder=True)
# --- what these generated houses need: partitions taken away or built, faces cut where a room ends, skirting, curtains ---
def sans_anciens(esc=None):
    """The old furniture is gone from the picture, but not from what one bumps into: takes it away there too (it comes after the house in the list; esc: the box of the stairs, which stay)."""
    T = M.col[..., :3]; c = T.mean(1); A = np.array([q[1].min(0) for q in M.quads]).min(0) + .23, np.array([q[1].max(0) for q in M.quads]).max(0) - .23; ins = ((c[:, :2] > A[0][:2]) & (c[:, :2] < A[1][:2])).all(1) & (c[:, 2] > A[0][2] - .25) & (c[:, 2] < A[1][2] + .1); on = np.zeros(len(T), bool)
    for m, q, uv, n in M.quads: on |= (np.abs((T - q[0]) @ n).max(1) < .012) & ((T.min(1) >= q.min(0) - .03) & (T.max(1) <= q.max(0) + .03)).all(1)
    st = np.zeros(len(T), bool) if esc is None else (c[:, 0] > esc[0]) & (c[:, 1] > esc[1]) & (c[:, 0] < esc[2]) & (c[:, 1] < esc[3]); L = np.where(ins & ~on & ~st)[0]
    if len(L): k = L.min(); M.col = M.col[~(ins & (np.arange(len(T)) >= k))]; print(f"  old furniture: {len(T) - len(M.col)} faces of {len(T)} no longer in the way (from {k})")
sans_anciens((-1.75, 3.05, 3.55, 4.3))
def abat(lo, hi):
    """Takes a partition away: its lit faces, its door frame, what one bumps into."""
    a, b = np.array(lo, float) - .004, np.array(hi, float) + .004; M.quads = [q for q in M.quads if not ((q[1].min(0) >= a).all() and (q[1].max(0) <= b).all())]; M.ote(a, b, col=False); M.col = clip(M.col, a + np.array([0, 0, .02]), b - np.array([0, 0, .03]))[0]          # the floor and the ceiling stay
def cloison(ax, p, a, b, z, portes=(), h=2.86, e=.13, m='Mur blanc', hp=2.12, lp=1.1, bois='Bois peint'):
    """A partition along ax, its first face at p, from a to b; portes: the middles of its openings (or (middle, width, height))."""
    P = lambda u, v, w: (u, v, w) if ax == 'x' else (v, u, w); L = [(d, lp, hp) if np.isscalar(d) else d for d in portes]; ed = [a] + [v for d, l, _ in L for v in (d - l / 2, d + l / 2)] + [b]
    for i in range(0, len(ed), 2):
        if ed[i + 1] - ed[i] > .02: M.box(P(ed[i], p, z), P(ed[i + 1], p + e, z + h), m, 'snwe', 'in')
    for d, l, k in L:
        M.box(P(d - l / 2, p, z + k), P(d + l / 2, p + e, z + h), m, 'snweb', 'in')
        for s in (-1, 1):
            u0, u1 = sorted((d + s * (l / 2 - .012), d + s * (l / 2 + .05))); H_ = k - .03
            for j in range(3): M.box(P(u0, p - .02, z + H_ * j / 3), P(u1, p + e + .02, z + H_ * (j + 1) / 3), bois, 'snwe', 'meuble', False)
            M.box(P(u0, p - .02, z + H_), P(u1, p + e + .02, z + k + .05), bois, 'snwet', 'meuble', False)
        M.box(P(d - l / 2 + .012, p - .02, z + k - .03), P(d + l / 2 - .012, p + e + .02, z + k + .05), bois, 'sntb' if ax == 'x' else 'ewtb', 'meuble', False)
def coupe(ax, v, lo=(-99, -99, -99), hi=(99, 99, 99)):
    """Cuts the lit faces (walls, floors, ceilings) that cross a plane, so that each room has its own clothes."""
    i = 'xyz'.index(ax); out = []
    for m, q, uv, n in M.quads:
        a, b = q.min(0), q.max(0); uv = np.array(uv, float)
        if not (a[i] < v - .02 and b[i] > v + .02 and (a >= np.array(lo) - .01).all() and (b <= np.array(hi) + .01).all()): out.append((m, q, uv, n)); continue
        s = 0 if abs(q[1][i] - q[0][i]) > .01 else 1; r = [0, 1, 2, 3] if s == 0 else [1, 2, 3, 0]; Q, U = q[r], uv[r]; k = (v - Q[0][i]) / (Q[1][i] - Q[0][i]); A, B, a_, b_ = Q[0] + (Q[1] - Q[0]) * k, Q[3] + (Q[2] - Q[3]) * k, U[0] + (U[1] - U[0]) * k, U[3] + (U[2] - U[3]) * k
        back = np.argsort(r); out += [(m, np.array([Q[0], A, B, Q[3]])[back], np.array([U[0], a_, b_, U[3]])[back], n), (m, np.array([A, Q[1], Q[2], B])[back], np.array([a_, U[1], U[2], b_])[back], n)]
    M.quads = out
def plinthes(m='Bois peint', h=.09, sauf=()):
    """A skirting board at the foot of every wall of the rooms said."""
    for _, q, _, n in list(M.quads):
        a, b = q.min(0), q.max(0); u = 0 if abs(n[1]) > .5 else 1; c = (a + b) / 2 + n * .1; R = [r for r in M.rooms if r['x0'] - .02 < c[0] < r['x1'] + .02 and r['y0'] - .02 < c[1] < r['y1'] + .02 and abs(a[2] - r['z']) < .03 and r['nom'] not in sauf]
        if abs(n[2]) > .5 or not R or b[u] - a[u] < .16: continue
        k = max(1, round((b[u] - a[u]) / .6)); f = 't' + (('n' if n[1] > 0 else 's') if u == 0 else ('e' if n[0] > 0 else 'w')) + ('we' if u == 0 else 'sn'); z = R[0]['z']; w = 1 - u
        for j in range(k):
            t0, t1 = a[u] + (b[u] - a[u]) * j / k, a[u] + (b[u] - a[u]) * (j + 1) / k; p, r_ = np.zeros(3), np.zeros(3); p[u], p[w], p[2] = t0, a[w], z; r_[u], r_[w], r_[2] = t1, a[w] + n[w] * .015, z + h; M.box(p, r_, m, f, 'meuble', False)
def bas_de_mur(m, h, noms, rail='Bois peint'):
    """The lower part of the walls of some rooms in another dress (paint, boards), and a rail on top of it."""
    R = [r for r in M.rooms if r['nom'] in noms]; Q = []; out = []
    for m_, q, uv, n in M.quads:
        a, b = q.min(0), q.max(0); c = (a + b) / 2 + n * .1; r = next((r for r in R if abs(n[2]) < .5 and r['x0'] - .02 < c[0] < r['x1'] + .02 and r['y0'] - .02 < c[1] < r['y1'] + .02 and r['z'] - .05 < c[2] < r['z'] + r['h'] + .1), None); z = r and r['z'] + h
        if r is None or a[2] > z - .03: out.append((m_, q, uv, n)); continue
        k = metres(m); f = lambda p: (lambda u: np.stack([p @ u, -(p @ np.cross(n, u))], 1) / k)((p[1] - p[0]) / (np.linalg.norm(p[1] - p[0]) or 1))
        if b[2] < z + .03: out.append((m, q, f(q), n)); continue
        lo, hi = q.copy(), q.copy(); lo[:, 2] = np.minimum(lo[:, 2], z); hi[:, 2] = np.maximum(hi[:, 2], z); s = 0 if abs(q[1][2] - q[0][2]) > .01 else 1; uv = np.array(uv, float); g = (z - a[2]) / (b[2] - a[2]); U = uv.copy(); L = [i for i in range(4) if q[i][2] < z]
        for i in L: j = next(j for j in ((i + 1) % 4, (i + 3) % 4) if q[j][2] > z); U[i] = uv[i] + (uv[j] - uv[i]) * g
        out += [(m, lo, f(lo), n), (m_, hi, U, n)]
        u = 0 if abs(n[1]) > .5 else 1; w = 1 - u; k = max(1, round((b[u] - a[u]) / .5))
        if rail and b[u] - a[u] > .16:
            for j in range(k): t0, t1 = a[u] + (b[u] - a[u]) * j / k, a[u] + (b[u] - a[u]) * (j + 1) / k; p, p_ = np.zeros(3), np.zeros(3); p[u], p[w], p[2] = t0, a[w], z - .02; p_[u], p_[w], p_[2] = t1, a[w] + n[w] * .022, z + .025; Q.append((p, p_, ('n' if n[1] > 0 else 's') if u == 0 else ('e' if n[0] > 0 else 'w'), u))
    M.quads = out
    for p, p_, f_, u in Q: M.box(p, p_, rail, 'tb' + f_ + ('we' if u == 0 else 'sn'), 'meuble', False)
for n_, t_ in (('Bas vert', [.17, .27, .19]), ('Bas brun', [.30, .17, .10]), ('Bas gris', [.30, .34, .36])): matiere(n_, 'plus_dedans_white_stucco_02_d.webp', 'plus_dedans_white_stucco_02_n.webp', t_, .55, 2.5)
def rideau(side, a, b, hi=2.25, r=None, k=1., bas=.12):
    """Curtains before a window from a to b; hi: its top above the floor."""
    r = r or M.r; W, D, H = taille('rideaux'); c = dict(s=r['y0'], n=r['y1'], w=r['x0'], e=r['x1'])[side]; M.meuble('rideaux', *M.local(side, c)((a + b) / 2, .13, 0)[:2], (ANG[side] + 180) % 360, z=bas, s=((b - a + .5) / W * k, .6, (hi - bas + .22) / H), col=False, r=r)

Z, E, G, HP = .15, 3.15, 6.15, 2.86; T = (-1.4, 3.1, 3.5, 4.25)                    # three floors, the hole of the stairs
M.ote((-1.76, 3.098, Z + .01), (-1.399, 4.27, 2.95)); M.ote((-1.76, 3.098, E + .01), (-1.399, 4.27, 5.95)); M.ote((-1.399, 3.098, Z + .01), (3.499, 4.27, 7.4)); M.ote((-1.5, 3.0, E + .005), (-1.39, 4.27, 4.4)); M.ote((-1.5, 3.0, G + .005), (-1.39, 4.27, 7.4)); M.ote((-1.76, 3.0, Z - .02), (3.6, 4.31, 7.4), col=False); M.ote((3.4, 4.15, E + .02), (3.6, 4.275, E + 1.3)); M.ote((3.4, 4.15, G + .02), (3.6, 4.275, G + 1.3)); M.ote((-1.5, 3.0, E + .005), (3.499, 3.099, 4.4)); M.ote((-1.5, 3.0, G + .005), (3.499, 3.099, 7.4))      # concrete stairs and cables
abat((-5.79, -.12, Z), (-1.58, .05, 3.02)); abat((-5.79, -.12, E), (5.79, .05, 6.02)); abat((-.02, -4.29, E), (.15, -.08, 6.02)); abat((-5.79, -.12, G), (5.79, .05, 9.02)); abat((-.02, -4.29, G), (.15, -.08, 9.02))
# Ground: a hall for all, the flat of the old lady on the left, the laundry on the right
cloison('x', -.1, -5.78, -.42, Z, [-4.4]); cloison('y', -.55, -4.28, -.1, Z, [-2.6]); cloison('y', -2.9, .03, 4.28, Z, [1.3]); cloison('y', 3.05, -4.28, 2.9, Z, [.7]); M.box((3.05, 2.9, Z), (3.18, 4.28, 2.905), 'Mur blanc', 'snwe', 'in'); M.box((3.19, 3.09, 2.95), (3.5, 4.28, 3.005), 'Bois peint', layer='meuble', col=False)
# First floor: living room, bedroom, bathroom; second: a loft
cloison('x', -.1, -5.78, 5.78, E, [-4.4, -1.3, 3.]); cloison('y', 0., -4.28, -.1, E, [-2.6]); cloison('y', -2.9, .03, 4.28, E)
cloison('x', -.1, -5.78, 5.78, G, [-4.4, (-.7, 2., 2.3), 3.]); cloison('y', 2.13, -4.28, -.1, G, [-3.3]); cloison('y', -2.9, .03, 4.28, G)
for v, z in ((3.115, Z), (-.485, Z), (2.195, G)): coupe('x', v, (-9, -9, z - .15), (9, 9 if z == Z else 0, z + 2.99))
coupe('x', .065, (-9, -9, E - .15), (9, 9, E + 2.99))
for z, x1 in ((Z, -.48), (E, 9), (G, 9)): coupe('y', -.035, (-9, -9, z - .15), (x1, 9, z + 2.99)); coupe('x', -2.835, (-9, -.04, z - .15), (9, 9, z + 2.99))
for z in (E, G): coupe('x', .065 if z == E else 2.195, (-9, -9, z - .15), (9, 0, z + 2.99))
H = [dict(mur='Mur blanc', sol='Carreaux uses')] * 2
stu = M.espace(-5.78, -4.28, -.55, -.1, Z, HP, 'studio', mur='Papier damas brun', sol='Parquet use')
cu0 = M.espace(-5.78, .03, -2.9, 4.28, Z, HP, 'petite cuisine', mur='Papier fleurs bleu', sol='Carreaux uses')
bas = M.espace(-2.77, .03, -.485, 4.28, Z, HP, "pied de l'escalier", mur='Mur blanc', sol='Carreaux'); hall = M.espace(-.42, -4.28, 3.05, 4.28, Z, HP, 'hall', mur='Mur blanc', sol='Carreaux')
bua = M.espace(3.18, -4.28, 5.78, 4.28, Z, HP, 'buanderie', mur='Brique peinte', sol='Dalle')
sal = M.espace(-5.78, -4.28, 0., -.1, E, HP, 'séjour', mur='Papier raye creme', sol='Parquet clair'); ch1 = M.espace(.13, -4.28, 5.78, -.1, E, HP, 'chambre', mur='Papier fleurs bleu', sol='Parquet clair')
sd1 = M.espace(-5.78, .03, -2.9, 4.28, E, HP, 'salle de bain', mur='Mur blanc', sol='Carrelage'); pa1 = M.espace(-2.77, .03, 5.78, 4.28, E, HP, 'palier', mur='Mur blanc', sol='Vieux plancher')
lof = M.espace(-5.78, -4.28, 2.13, -.1, G, HP, 'loft', mur='Brique rouge', sol='Vieux plancher', plafond='Planches blanches'); ch2 = M.espace(2.26, -4.28, 5.78, -.1, G, HP, 'chambre du haut', mur='Planches blanches', sol='Vieux plancher', plafond='Planches blanches')
sd2 = M.espace(-5.78, .03, -2.9, 4.28, G, HP, 'salle de bain du haut', mur='Mur blanc', sol='Carreaux'); pa2 = M.espace(-2.77, .03, 5.78, 4.28, G, HP, 'bureau du haut', mur='Mur blanc', sol='Vieux plancher', plafond='Planches blanches')
hall['tremie'] = (-.42, 3.1, 3.05, 4.28); bas['tremie'] = (-2.77, 3.1, -.485, 4.28); pa1['tremie'] = pa2['tremie'] = (-2.6, 3.1, 3.5, 4.28)
M.porte_la('s', 1.5, -4.5, z=Z, style='vitree', bois='Porte verte'); M.porte_la('n', 4.5, 4.5, z=Z, style='planches', bois='Porte grise')
for z in (Z, E):
    M.r = hall if z == Z else pa1; M.escalier(-1.4, 3.675, 'e', z, 3., 1.06, 4.9, m='Bois clair', rampe='d')
for z in (E, G): M.garde_corps((-1.36, 3.08, z), (3.42, 3.08, z), 1., 'Bois clair')
M.garde_corps((-1.42, 3.12, G), (-1.42, 4.24, G), 1., 'Bois clair')
# Hall: letter boxes, bench
M.r = hall
for i in range(4):
    for j in range(2):
        y, z = -3.35 + i * .34, 1.15 + j * .40; M.box((2.83, y, z), (3.05, y + .32, z + .38), 'Tole grise', 'snwtb', 'meuble', False); M.box((2.822, y + .06, z + .27), (2.831, y + .26, z + .295), 'Noir', 'w', 'meuble', False); M.box((2.82, y + .14, z + .12), (2.831, y + .18, z + .16), 'Laiton', 'wtb', 'meuble', False)
M.box((2.81, -3.38, 1.10), (3.05, -1.97, 1.15), 'Bois sombre', 'snwtb', 'meuble', False); M.box((2.81, -3.38, 1.93), (3.05, -1.97, 1.98), 'Bois sombre', 'snwtb', 'meuble', False)
M.au_mur('banc', 'w', -.95); M.au_mur('plante_a', 'e', -.75, e=.06); M.au_mur('horloge_mur', 'e', -.75, z=2.0); M.au_mur('cadre_a', 'w', -.95, z=1.6); M.meuble('tapis_17', 1.5, -3.2, 90, s=(.55, .55, 1))
M.meuble('caisse_b', 2.35, 3.8, 0); M.meuble('carton', 1.55, 3.75, 25); M.meuble('carton', 2.3, 3.8, 80, z=.46, col=False); M.au_mur('chaise_c', 'e', 2.2)
M.lampe('plafonnier', 1.35, -2.2, s=.85); M.lampe('plafonnier', 1.35, 1.5, s=.85)
M.r = bas; M.au_mur('cadre_b', 's', -1.6, z=1.4); M.au_mur('table_g', 's', -1.6); M.au_mur('vase_a', 's', -1.4, z=.53, e=.1, col=False)
# The old lady: her bed, her chair before the television
M.r = stu
M.au_mur('lit_b', 'w', -2.95); M.au_mur('chevet_a', 'w', -1.85); M.au_mur('bougeoir', 'w', -1.9, z=.7, e=.15, col=False); M.au_mur('reveil', 'w', -1.72, z=.7, e=.2, col=False); M.au_mur('cadre_b', 'w', -2.95, z=1.62)
M.au_mur('gueridon', 's', -2.75); M.au_mur('tele_a', 's', -2.75, z=.55, e=.02, col=False); M.meuble('tapis_1', -2.65, -2.35, 0, s=.8); M.meuble('bascule', -2.2, -1.85, 12); M.meuble('fauteuil_a', -3.2, -1.7, 340); M.meuble('coussins', -3.2, -1.72, 340, z=.42, s=.6, col=False)
M.au_mur('buffet_c', 'n', -3.1); M.au_mur('cruche', 'n', -3.0, z=.87, e=.4, col=False); M.au_mur('armoire_a', 'n', -1.5); M.au_mur('lampadaire', 'e', -3.85); M.au_mur('cadre_a', 'e', -1.1, z=1.6); M.au_mur('cadre_a', 's', -2.75, z=1.55, s=.85)
rideau('s', -5.62, -3.37); M.lampe('lustre_c', -2.7, -2.2)
M.r = cu0
M.au_mur('cuisine_blanche', 'w', 2.35); M.au_mur('frigo_b', 'n', -3.32); M.meuble('table_b', -4.05, 2.55, 0, s=.88); M.meuble('chaise_b', -3.95, 1.78, 180); M.meuble('chaise_b', -4.1, 3.32, 5); M.meuble('bol', -4.05, 2.55, 0, z=.69, col=False); M.au_mur('marmite', 'w', 2.85, z=.9, e=.25, col=False); M.au_mur('etagere_c', 's', -3.35); M.au_mur('conserves', 's', -3.35, z=.74, e=.12, s=1.3, col=False); M.au_mur('horloge_mur', 'e', 3.4, z=1.9)
M.lampe('lampe_indus', -4.3, 2.2, s=.75)
# Laundry of the house, linen on the lines
M.r = bua
for y in (-1.75, -.98, -.21): M.au_mur('lave_linge', 'e', y, e=.08)
M.box((5.48, -2.2, 1.45), (5.78, .25, 1.49), 'Bois clair', layer='meuble', col=False)
for y in (-2.0, -.98, .05): M.box((5.52, y - .02, 1.22), (5.78, y + .02, 1.45), 'Fer', layer='meuble', col=False)
M.au_mur('bidon', 'e', -1.8, z=1.345, s=.8, e=.05, col=False); M.au_mur('vivres', 'e', -1.1, z=1.345, e=.08, col=False); M.au_mur('casier_b', 'e', -.4, z=1.345, s=.8, e=.02, col=False)
M.au_mur('rack', 'w', -1.4); M.au_mur('carton', 'w', -1.55, z=.92, e=.05, col=False); M.au_mur('boite_outils', 'w', -1.2, z=.43, e=.12, col=False); M.au_mur('casier_b', 'w', -1.35, z=1.41, e=.08, col=False); M.au_mur('poele_masse', 'w', 2.3, s=.82); M.au_mur('seau', 'w', 1.55, e=.1); M.au_mur('poubelle', 'e', 2.4, s=.9); M.au_mur('table_e', 'w', -.42, s=(.5, .8, 1)) if 0 else M.au_mur('table_c', 'w', -2.95, s=(.75, 1, 1)); M.au_mur('casier_b', 'w', -2.95, z=.55, e=.1, col=False)
M.au_mur('table_f', 'e', -3.0) if 0 else M.meuble('casier_b', 3.55, -3.2, 90, z=.0, col=False); M.au_mur('chaise_b', 'e', -2.75, s=.95)
M.lampe('lampe_indus', 4.4, -1.4, s=.75); M.lampe('lampe_indus', 4.4, 2.2, s=.75)
# First floor: a young couple
M.r = sal
M.au_mur('cuisine_blanche', 'n', -2.85); M.au_mur('frigo_a', 'w', -1.25); M.au_mur('bouilloire', 'n', -3.1, z=.9, e=.2, col=False); M.meuble('tapis_13', -2.35, -3.0, 90, s=.95); M.meuble('canape_b', -2.3, -2.2, 0); M.meuble('table_basse_b', -2.3, -3.05, 0); M.meuble('bol', -2.1, -3.05, 0, z=.39, col=False); M.au_mur('table_g', 's', -2.72, s=(1.1, 1, 1)); M.au_mur('tele_b', 's', -2.72, z=.53, e=.03, col=False)
M.meuble('table_f', -4.9, -2.75, 90, s=(.95, 1, 1)); M.meuble('chaise_b', -4.32, -2.65, 265); M.meuble('chaise_b', -4.95, -3.55, 180); M.meuble('cruche', -4.9, -2.75, 0, z=.8, col=False)
M.au_mur('etagere_b', 'e', -1.1); M.au_mur('livres_a', 'e', -1.1, z=1.155, e=.06, col=False); M.au_mur('radio', 'e', -1.1, z=1.545, e=.08, s=.85, col=False); M.au_mur('lampadaire', 'e', -3.75); M.au_mur('cadre_a', 'n', -.45, z=1.55, s=.9); M.au_mur('plante_b', 's', -.4, e=.1, s=.8) if 0 else None
rideau('s', -5.62, -3.37); M.lampe('plafonnier', -2.6, -2.2)
M.r = ch1
M.au_mur('lit_a', 'e', -3.05); M.au_mur('chevet_b', 'e', -1.88); M.au_mur('lampe_tuyau', 'e', -1.88, z=.62, e=.12, col=False); M.meuble('tapis_14', 3.35, -2.9, 90, s=.9); M.au_mur('armoire_a', 'n', 1.35); M.au_mur('commode_b', 'n', 4.75); M.au_mur('miroir', 'n', 4.75, z=1.1); M.meuble('fauteuil_c', 2.45, -3.55, 155, s=.85); M.au_mur('cadre_b', 'w', -1.2, z=1.45)
rideau('s', 3.37, 5.62); M.lampe('plafonnier', 3., -2.1)
M.r = sd1
M.au_mur('baignoire', 'e', 3.0, e=.08); M.au_mur('lave_linge', 's', -3.38); M.au_mur('bidon', 's', -3.5, z=.88, e=.15, s=.7, col=False); M.au_mur('lavabo', 'w', 1.75); M.au_mur('toilettes', 'w', .75); M.meuble('tapis_8', -4.55, 2.3, 0, s=.55); M.au_mur('tabouret_a', 'n', -5.4); M.lampe('plafonnier', -4.5, 2.2)
M.r = pa1
M.au_mur('commode_a', 's', .5); M.au_mur('miroir', 's', .5, z=1.45); M.au_mur('vase_a', 's', .8, z=1.21, e=.2, col=False); M.meuble('tapis_5', .9, 1.7, 90, s=.8); M.au_mur('valise', 's', 4.75); M.au_mur('cadre_a', 's', 4.75, z=1.5); M.au_mur('chaise_c', 'e', 1.6); M.au_mur('cadre_a', 's', -2.35, z=1.55, s=.9)
M.lampe('plafonnier', .4, 1.5, s=.85); M.lampe('plafonnier', 4.4, 2.0, s=.8)
# Second floor: a painter under the roof
M.r = lof; M.poutres(n=5, sens='y', s=.15)
M.au_mur('cuisine_evier', 'w', -3.08); M.au_mur('gaziniere', 'w', -1.68); M.au_mur('marmite', 'w', -1.75, z=.86, e=.3, col=False); M.au_mur('frigo_b', 'n', -3.2)
M.box((-3.95, -3.6, G), (-3.45, -1.9, G + .98), 'Planches de mur', 'snwe', 'meuble'); M.box((-4.03, -3.68, G + .98), (-3.32, -1.82, G + 1.03), 'Bois clair', layer='meuble')
M.meuble('tabouret_d', -3.05, -3.2, 280); M.meuble('tabouret_d', -3.02, -2.35, 260); M.meuble('service_the', -3.7, -2.8, 90, z=1.03, s=.7, col=False); M.meuble('panier', -3.7, -2.1, 90, z=1.03, col=False) if 0 else M.meuble('bol', -3.7, -2.15, 90, z=1.03, col=False)
M.au_mur('divan', 's', -.02); M.meuble('table_basse_a', -.05, -2.75, 0, s=.85); M.meuble('tapis_12', -.1, -2.65, 90, s=.8); M.meuble('fauteuil_c', -1.75, -2.4, 70, s=.9); M.au_mur('biblio_a', 'n', 1.22)
for x, z in ((.95, 1.28), (1.45, .96)): M.au_mur('livres_a', 'n', x, z=z, e=.25, col=False)
M.au_mur('meuble_tv', 'e', -1.72, s=(.84, 1, 1)); M.au_mur('radio', 'e', -1.9, z=.68, e=.12, col=False); M.au_mur('buste', 'e', -.85, z=.68, e=.1, col=False); M.au_mur('cadre_b', 'e', -1.5, z=1.45, s=1.15); M.au_mur('cadre_a', 'n', -2.25, z=1.6)
M.meuble('tableau_noir', -2.25, -3.55, 215); M.lampe('lampe_indus', -3.7, -2.7, s=.75); M.lampe('lustre_c', -.1, -2.2)
M.r = ch2
M.au_mur('lit_c', 'e', -1.35, s=.84); M.meuble('tapis_16', 3.4, -2.1, 90, s=.75); M.au_mur('commode_c', 'w', -1.35); M.au_mur('livres_a', 'w', -1.35, z=1.12, e=.1, col=False); M.au_mur('chevet_b', 'e', -2.35, e=.6) if 0 else None; M.au_mur('table_g', 's', 4.5, s=(1.3, 1.2, 1.35)); M.meuble('chaise_ecole', 4.45, -3.3, 190, s=.9); M.au_mur('lampe_tuyau', 's', 4.0, z=.715, e=.12, col=False); M.au_mur('coussins', 'w', -2.3, e=.1, s=.9, col=False)
M.lampe('plafonnier', 3.9, -2.2)
M.r = sd2
M.au_mur('baignoire', 'w', 2.65, e=.08); M.au_mur('lavabo', 'e', 2.3); M.au_mur('toilettes', 'n', -3.35); M.meuble('tapis_7', -4.2, 2.4, 0, s=.55); M.au_mur('tabouret_b', 'w', 1.45); M.lampe('plafonnier', -4.3, 2.2)
M.r = pa2
M.au_mur('bureau', 'e', 1.05); M.meuble('chaise_ecole', 4.35, 1.05, 90, s=.95); M.au_mur('portable', 'e', 1.15, z=.79, e=.3, col=False); M.au_mur('etagere_a', 's', 4.35, s=(1, 1, .95)); M.au_mur('cadre_a', 'e', 1.05, z=1.55); M.meuble('tapis_15', .3, 1.6, 90, s=.75); M.au_mur('malle', 's', 1.2); M.au_mur('carton', 'n', -2.4, tourne=20); M.au_mur('carton', 'n', -1.85)
M.lampe('plafonnier', .3, 1.5, s=.85); M.lampe('plafonnier', 4., 2.0, s=.8)
bas_de_mur('Bas vert', 1.05, ['hall', "pied de l'escalier", 'palier', 'bureau du haut']); bas_de_mur('Planches blanches', 1.15, ['salle de bain', 'salle de bain du haut']); plinthes(); M.trap += [[-5.6, 3.6, -4.4, 4.28, 0.15], [-4.03, -3.68, -3.32, -1.82, 6.15]]; M.fini()          # no chest in the counters nor in the corners one cannot reach
