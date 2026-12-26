import sys; sys.path.insert(0, "/tmp/claude-0/s/676820219990/scratchpad/v18/outils")
from maisons import *
M = Maison('etage', garder=True)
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

Z, E, HP = .15, 3.15, 2.86; T = (-1.4, 3.1, 3.5, 4.25)                              # two floors, the hole of the stairs
# The old concrete stairs and their cables go; wooden ones come at the same place.
M.ote((-1.76, 3.098, Z + .01), (-1.399, 4.27, 2.95)); M.ote((-1.399, 3.098, Z + .01), (3.499, 4.27, 4.4)); M.ote((-1.5, 3.0, E + .005), (-1.39, 4.27, 4.4)); M.ote((-1.76, 3.0, Z - .02), (3.6, 4.31, 4.4), col=False); M.ote((3.4, 4.15, E + .02), (3.6, 4.275, E + 1.3))
# Partitions: the living room is closed (chimney on its north wall), the hall runs to the stairs, a bathroom upstairs.
abat((-5.79, -.12, Z), (-1.58, .05, 3.02)); abat((-5.79, -.12, E), (5.79, .05, 6.02)); abat((3.04, -4.29, Z), (3.19, 2.81, 3.02))
cloison('x', -.1, -5.78, -.42, Z, [-4.75]); cloison('y', -.55, -4.28, -.1, Z, [(-2.4, 1.6, 2.2)])
cloison('y', 3.05, -4.28, 2.8, Z, [.7]); M.box((3.05, 2.8, Z), (3.18, 4.28, 2.905), 'Mur blanc', 'snwe', 'in'); M.box((3.19, 3.09, 2.95), (3.5, 4.28, 3.005), 'Bois peint', layer='meuble', col=False)                 # under the stairs, between hall and kitchen
cloison('x', -.1, -5.78, 5.78, E, [-1.3, 3.]); cloison('y', -2.6, .03, 4.28, E, [.85])
M.box((-3.5, -.46, 1.62), (-2.22, -.1, 3.01), 'Mur blanc', 'swe', 'in'); M.box((-3.36, -.5, E), (-2.36, -.1, 6.01), 'Mur blanc', 'swe', 'in')      # the chimney breast
for v, lo, hi in ((3.115, (-9, -9, 0), (9, 9, 3.14)), (-.485, (-9, -9, 0), (9, 9, 3.14))): coupe('x', v, lo, hi)
coupe('y', -.035, (-9, -9, 0), (-.48, 9, 3.14)); coupe('y', -.035, (-9, -9, 3.1), (9, 9, 9)); coupe('x', .065, (-9, -9, 3.1), (9, 0, 9)); coupe('x', -2.535, (-9, -.04, 3.1), (9, 9, 9))
salon = M.espace(-5.78, -4.28, -.55, -.1, Z, HP, 'salon', mur='Papier damas bleu', sol='Parquet')
sam = M.espace(-5.78, .03, -.485, 4.28, Z, HP, 'salle à manger', mur='Papier raye vert', sol='Parquet')
hall = M.espace(-.42, -4.28, 3.05, 4.28, Z, HP, 'entrée', mur='Papier raye creme', sol='Carreaux')
cui = M.espace(3.18, -4.28, 5.78, 4.28, Z, HP, 'cuisine', mur='Mur blanc', sol='Tomettes')
ch1 = M.espace(-5.78, -4.28, 0., -.1, E, HP, 'chambre des parents', mur='Papier fleurs', sol='Vieux plancher')
ch2 = M.espace(.13, -4.28, 5.78, -.1, E, HP, 'chambre des enfants', mur='Papier fleurs bleu', sol='Vieux plancher')
sdb = M.espace(-5.78, .03, -2.6, 4.28, E, HP, 'salle de bain', mur='Mur blanc', sol='Carrelage')
pal = M.espace(-2.47, .03, 5.78, 4.28, E, HP, 'palier', mur='Papier raye creme', sol='Vieux plancher')
hall['tremie'] = (-.42, 3.1, 3.05, 4.28); sam['tremie'] = (-2.7, 3.1, -.485, 4.28); pal['tremie'] = T
M.porte_la('s', 1.5, -4.5, z=Z, style='panneaux', bois='Porte bleue'); M.porte_la('n', 4.5, 4.5, z=Z, style='vitree', bois='Porte blanche')
M.r = hall; M.escalier(-1.4, 3.675, 'e', Z, 3., 1.06, 4.9, rampe='d')
M.garde_corps((-1.4, 3.08, E), (3.42, 3.08, E), 1.); M.garde_corps((-1.42, 3.12, E), (-1.42, 4.24, E), 1.)
# Living room: the fire, the sofa towards the television, books
M.r = salon
M.au_mur('cheminee_b', 'n', -2.86); M.au_mur('pendule', 'n', -2.86, z=1.49, e=.45, col=False); M.au_mur('cadre_b', 'n', -2.86, z=1.82, e=.39); M.au_mur('bougeoir', 'n', -3.35, z=1.49, e=.47, col=False); M.au_mur('bougeoir', 'n', -2.4, z=1.49, e=.47, col=False)
M.meuble('tapis_3', -3.6, -2.65, 0, s=.85); M.meuble('canape_a', -2.05, -2.95, 270); M.meuble('coussins', -2.0, -3.2, 270, z=.38, s=.8, col=False); M.meuble('fauteuil_a', -3.3, -3.72, 165); M.meuble('table_basse_c', -3.4, -2.5, 0, s=.8); M.meuble('bol', -3.4, -2.5, 20, z=.39, col=False)
M.au_mur('meuble_tv', 'w', -2.4); M.au_mur('tele_a', 'w', -2.4, z=.68, e=.05, col=False); M.au_mur('vase_a', 'w', -3.35, z=.68, e=.15, col=False); M.au_mur('cadre_a', 'w', -2.4, z=1.6)
M.au_mur('biblio_a', 'e', -.84, s=(.96, 1, 1)); M.au_mur('lampadaire', 'e', -3.92); M.au_mur('plante_b', 's', -5.35, e=.12)
for t, z in ((-1.1, 1.28), (-.55, 1.28), (-1.05, .96), (-1.1, .39)): M.au_mur('livres_a', 'e', t, z=z, e=.25, col=False)
rideau('s', -5.62, -3.37); rideau('s', -2.13, -1.); M.lampe('lustre_c', -3.3, -2.3)
# Dining room at the foot of the stairs
M.r = sam
M.meuble('tapis_6', -3.6, 2.3, 90, s=.8); M.meuble('table_a', -3.6, 2.3, 0); M.meuble('service_the', -3.7, 2.3, 10, z=.75, col=False); M.meuble('bol', -2.95, 2.25, 0, z=.7, col=False)
for x, y, a in ((-4.05, 3.12, 0), (-3.15, 3.12, 0), (-4.05, 1.48, 180), (-3.15, 1.48, 180)): M.meuble('chaise_a', x, y, a)
M.au_mur('vitrine', 'w', 2.75); M.au_mur('commode_b', 's', -1.35); M.au_mur('miroir', 's', -1.35, z=1.2, s=1.1); M.au_mur('vase_b', 's', -1.75, z=.82, e=.2, col=False); M.au_mur('cadre_a', 'n', -2.3, z=1.6); M.au_mur('cadre_a', 's', -2.95, z=1.55)
M.lampe('lustre_a', -3.6, 2.3, long=.25)
# Hall
M.r = hall
M.au_mur('horloge', 'w', -3.78); M.au_mur('console', 'w', -.75); M.au_mur('miroir', 'w', -.75, z=1.35); M.au_mur('cruche', 'w', -.5, z=.95, e=.2, col=False); M.au_mur('portemanteau', 'e', -2.7, z=1.65); M.au_mur('banc', 'e', -2.7); M.meuble('tapis_2', 1.45, -1.5, 0, s=.85); M.au_mur('plante_a', 'e', -.55, e=.06); M.au_mur('cadre_b', 'e', 1.95, z=1.45)
M.meuble('caisse_b', 2.38, 3.8, 0); M.meuble('valise', .95, 3.95, 0); M.meuble('carton', 2.2, 3.8, 15, z=.46, col=False); M.au_mur('commode_c', 'e', 2.15, s=(.9, .9, 1))
M.lampe('plafonnier', 1.4, -2.4, s=.85); M.lampe('plafonnier', 1.4, 1.3, s=.85)
# Kitchen
M.r = cui
M.au_mur('cuisine_evier', 'e', -1.24); M.au_mur('gaziniere', 'e', .16); M.au_mur('cuisine_plan', 'e', 1.13, s=(.84, 1, 1)); M.au_mur('marmite', 'e', .05, z=.86, e=.3, col=False); M.au_mur('bouilloire', 'e', .75, z=.9, e=.15, col=False); M.au_mur('cruche', 'e', -.45, z=.9, e=.25, col=False); M.au_mur('micro_ondes', 'e', 1.45, z=.9, e=.1, col=False)
M.au_mur('frigo_b', 'w', 2.15); M.au_mur('poubelle', 'w', 2.8, s=.7); M.au_mur('buffet_b', 'w', -.4); M.au_mur('etagere_c', 'w', -1.2); M.au_mur('vivres', 'w', -1.2, z=.74, e=.12, s=.8, col=False); M.au_mur('horloge_mur', 'w', -3.7, z=1.9); M.box((3.18, -3.0, 1.62), (3.40, -1.75, 1.65), 'Bois clair', layer='meuble', col=False)
for y in (-2.85, -1.9): M.box((3.18, y - .015, 1.44), (3.36, y + .015, 1.62), 'Bois clair', layer='meuble', col=False)
M.au_mur('marmite', 'w', -2.75, z=1.5, col=False); M.au_mur('cruche', 'w', -2.35, z=1.5, col=False); M.au_mur('conserves', 'w', -2.05, z=1.5, e=.08, s=1.3, col=False)
M.meuble('table_f', 4.3, -2.95, 90); M.meuble('bol', 4.3, -2.9, 90, z=.8, col=False); M.meuble('chaise_c', 3.72, -3.05, 90); M.meuble('chaise_c', 4.86, -2.75, 270); M.meuble('chaise_c', 4.32, -2.2, 10)
M.lampe('lampe_indus', 4.4, -2.5, s=.8); M.lampe('lampe_indus', 4.4, 1.2, s=.8)
# Parents
M.r = ch1
M.au_mur('lit_b', 'e', -2.55); M.au_mur('chevet_a', 'e', -1.45); M.au_mur('chevet_a', 'e', -3.62); M.au_mur('lampe_tuyau', 'e', -1.45, z=.7, e=.12, col=False); M.au_mur('reveil', 'e', -3.62, z=.7, e=.2, col=False); M.au_mur('cadre_a', 'e', -2.55, z=1.6, s=1.2); M.meuble('tapis_7', -2.1, -2.55, 90, s=.95)
M.au_mur('armoire_b', 'n', -4.62); M.au_mur('commode_a', 's', -2.75); M.au_mur('miroir', 's', -2.75, z=1.42); M.au_mur('vase_a', 's', -3.1, z=1.21, e=.2, col=False); M.meuble('bascule', -4.75, -2.6, 130); M.meuble('malle', -2.62, -2.55, 270)
rideau('s', -5.62, -3.37); rideau('s', -2.13, -1.); M.lampe('lustre_c', -3., -2.2)
# Children: two beds, a desk, toys
M.r = ch2
M.au_mur('lit_c', 'w', -.86, s=.8); M.au_mur('lit_c', 'e', -.86, s=.8); M.au_mur('armoire_a', 'w', -2.35); M.meuble('tapis_16', 3., -2.3, 0, s=.95); M.au_mur('table_g', 's', 4.5, s=(1.3, 1.2, 1.35)); M.meuble('chaise_b', 4.5, -3.35, 200, s=.9); M.au_mur('chevet_b', 'e', -1.78); M.au_mur('lampe_tuyau', 'e', -1.78, z=.62, e=.12, col=False); M.au_mur('livres_a', 's', 4.35, z=.715, e=.3, col=False)
M.meuble('tableau_noir', 2.75, -3.72, 170, s=.8); M.au_mur('etagere_b', 'e', -3.15, s=(1, 1, .75)); M.au_mur('radio', 'e', -3.0, z=1.155, e=.1, s=.8, col=False); M.au_mur('flechettes', 'w', -3.4, z=1.55); M.meuble('coussins', 2.3, -2.6, 40, s=.8, z=.05, col=False); M.au_mur('cadre_a', 'n', 1.3, z=1.5)
rideau('s', 3.37, 5.62); M.lampe('plafonnier', 3., -2.2)
# Bathroom
M.r = sdb
M.au_mur('baignoire', 'w', 1.35, e=.08, tourne=0); M.au_mur('toilettes', 'n', -3.15); M.au_mur('lavabo', 'e', 2.55); M.au_mur('lave_linge', 's', -3.78); M.au_mur('etagere_a', 's', -4.72); M.au_mur('bidon', 's', -3.78, z=.88, e=.12, s=.7, col=False); M.meuble('tapis_8', -4.05, 2.3, 0, s=.6); M.au_mur('tabouret_a', 'w', 3.95)
M.lampe('plafonnier', -4.1, 2.2)
# Landing: books, a desk under the window
M.r = pal
M.au_mur('armoire_c', 's', .45); M.au_mur('cadre_b', 's', 1.85, z=1.4); M.meuble('tapis_10', .9, 1.65, 90, s=.8); M.au_mur('bureau_bois', 'e', 1.75); M.au_mur('lampe_tuyau', 'e', 1.2, z=.66, e=.3, col=False); M.au_mur('livres_a', 'e', 2.1, z=.66, e=.2, col=False); M.au_mur('cadre_a', 'e', 1.4, z=1.5); M.meuble('fauteuil_b', 5.1, 3.5, 250); M.au_mur('caisse_a', 'n', -1.95); M.au_mur('cadre_b', 'w', 2.7, z=1.4); M.au_mur('commode_b', 's', 4.72); M.au_mur('vase_a', 's', 4.5, z=.82, e=.2, col=False)
M.lampe('plafonnier', .4, 1.5, s=.85); M.lampe('plafonnier', 4.1, 2.0, s=.8)
bas_de_mur('Planches blanches', 1.15, ['cuisine', 'salle de bain']); plinthes(); M.trap += [[5.0, -4.28, 5.78, -3.4, 0.15], [-3.36, -0.55, -2.36, -0.1, 3.15], [-2.0, -4.28, -0.9, -3.75, 3.15]]; M.fini()          # no chest in the counters nor in the corners one cannot reach
