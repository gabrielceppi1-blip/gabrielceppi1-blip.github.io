import sys; sys.path.insert(0, "/tmp/claude-0/s/676820219990/scratchpad/v18/outils")
from maisons import *
M = Maison('immeuble', garder=True)
# --- what these generated houses need: partitions taken away or built, faces cut where a room ends, skirting, curtains ---
def sans_anciens(esc=None):
    """The old furniture is gone from the picture, but not from what one bumps into: takes it away there too (it comes after the house in the list; esc: the box of the stairs, which stay)."""
    T = M.col[..., :3]; c = T.mean(1); A = np.array([q[1].min(0) for q in M.quads]).min(0) + .23, np.array([q[1].max(0) for q in M.quads]).max(0) - .23; ins = ((c[:, :2] > A[0][:2]) & (c[:, :2] < A[1][:2])).all(1) & (c[:, 2] > A[0][2] - .25) & (c[:, 2] < A[1][2] + .1); on = np.zeros(len(T), bool)
    for m, q, uv, n in M.quads: on |= (np.abs((T - q[0]) @ n).max(1) < .012) & ((T.min(1) >= q.min(0) - .03) & (T.max(1) <= q.max(0) + .03)).all(1)
    st = np.zeros(len(T), bool) if esc is None else (c[:, 0] > esc[0]) & (c[:, 1] > esc[1]) & (c[:, 0] < esc[2]) & (c[:, 1] < esc[3]); L = np.where(ins & ~on & ~st)[0]
    if len(L): k = L.min(); M.col = M.col[~(ins & (np.arange(len(T)) >= k))]; print(f"  old furniture: {len(T) - len(M.col)} faces of {len(T)} no longer in the way (from {k})")
sans_anciens((-3.45, 4.35, 1.85, 5.6))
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
def cyl(a, b, r, m, n=8, layer='meuble', bout=None):
    """A round bar (logs, pipes); bout: what its two ends are made of."""
    a, b = np.array(a, float), np.array(b, float); u = (b - a) / np.linalg.norm(b - a); s = np.cross(u, (0, 0, 1) if abs(u[2]) < .9 else (1, 0, 0)); s /= np.linalg.norm(s); t = np.cross(u, s); C = [(s * math.cos(2 * math.pi * i / n) + t * math.sin(2 * math.pi * i / n)) * r for i in range(n)]
    for i in range(n): p, q = C[i], C[(i + 1) % n]; M.poly([a + p, a + q, b + q, b + p], m, layer, False)
    if bout: M.poly([a + c for c in C][::-1], bout, layer, False); M.poly([b + c for c in C], bout, layer, False)

for n_, t_ in (('Verre vert', [.045, .15, .07]), ('Verre brun', [.17, .07, .02]), ('Verre clair', [.50, .58, .56]), ('Etiquette', [.74, .68, .52])): matiere(n_, None, None, t_, .2 if n_ != 'Etiquette' else .8, 1.)
def bouteille(x, y, z, m='Verre vert', h=.29, r=.037):
    """A bottle with its label; z above the floor of the room."""
    z += M.r['z']; cyl((x, y, z), (x, y, z + h * .60), r, m, 8); cyl((x, y, z + h * .16), (x, y, z + h * .46), r + .0012, 'Etiquette', 8); C = [(math.cos(math.pi * i / 4), math.sin(math.pi * i / 4)) for i in range(8)]
    for i in range(8): p, q = C[i], C[(i + 1) % 8]; M.poly([(x + p[0] * r, y + p[1] * r, z + h * .60), (x + q[0] * r, y + q[1] * r, z + h * .60), (x + q[0] * r * .34, y + q[1] * r * .34, z + h * .74), (x + p[0] * r * .34, y + p[1] * r * .34, z + h * .74)], m, 'meuble', False)
    cyl((x, y, z + h * .74), (x, y, z + h), r * .34, m, 6, bout='Bois sombre')
def verre(x, y, z, h=.10):
    z += M.r['z']; cyl((x, y, z + .004), (x, y, z + h), .032, 'Verre clair', 8); M.poly([(x + .031 * math.cos(math.pi * i / 4), y + .031 * math.sin(math.pi * i / 4), z + h * .55) for i in range(8)], 'Verre brun', 'meuble', False)
def hublot(x, y, r=None):
    """A flat round lamp under the ceiling."""
    r = r or M.r; t = r['z'] + r['h']; cyl((x, y, t), (x, y, t - .05), .17, 'Fer', 12); C = [(math.cos(2 * math.pi * i / 12), math.sin(2 * math.pi * i / 12)) for i in range(12)]
    for (r0, z0), (r1, z1) in (((.155, .05), (.15, .085)), ((.15, .085), (.08, .115))):
        for i in range(12): p, q = C[i], C[(i + 1) % 12]; M.poly([(x + p[0] * r0, y + p[1] * r0, t - z0), (x + p[0] * r1, y + p[1] * r1, t - z1), (x + q[0] * r1, y + q[1] * r1, t - z1), (x + q[0] * r0, y + q[1] * r0, t - z0)], 'Verre lampe', 'meuble', False)
    M.poly([(x + p[0] * .08, y + p[1] * .08, t - .115) for p in C[::-1]], 'Verre lampe', 'meuble', False); M.poly([(x + p[0] * .17, y + p[1] * .17, t - .05) for p in C[::-1]], 'Fer', 'meuble', False); M.lamps.append([x, y, t - .28])
matiere('Verre lampe', None, None, [1., .95, .82], .3, 1.)
Z, E, G, HP = .15, 3.15, 6.15, 2.86; T = (-3.1, 4.4, 1.8, 5.55)                    # shops below, two floors of flats, the roof one can hold
X0, X1, Y0, Y1 = -7.28, 7.28, -5.78, 5.78
# Every old partition goes; the new ones follow the windows and leave a landing at both ends of the stairs
abat((-7.29, 1.38, Z), (7.29, 1.55, 3.02)); abat((-.12, -5.79, Z), (.05, 1.42, 3.02))
for z in (E, G): abat((-7.29, -.42, z), (7.29, -.25, z + 2.87)); abat((-2.52, -5.79, z), (-2.35, -.38, z + 2.87)); abat((2.28, -5.79, z), (2.45, -.38, z + 2.87)); abat((2.28, 2.78, z), (2.45, 5.79, z + 2.87))
cloison('x', 1.4, X0, X1, Z, [-6.1, -1.9, .6, 5.35], bois='Bois sombre'); cloison('y', -.1, Y0, 1.4, Z, [-3.9], bois='Bois sombre'); cloison('y', -4.7, 1.53, Y1, Z, [2.5], bois='Bois sombre'); cloison('y', 4., 1.53, Y1, Z, [2.5], bois='Bois sombre')
for z in (E, G):
    cloison('x', -.4, X0, X1, z, [-4.5, -.1, 4.9]); cloison('y', -2.5, Y0, -.4, z, [-4.6] if z == G else []); cloison('y', 2.3, Y0, -.4, z, [-1.5] if z == E else [])
    cloison('x', 1.07, X0, -4.72, z, [-6.]); cloison('y', -4.85, 1.2, Y1, z); cloison('x', 1.07, 3., X1, z, [4.7]); cloison('y', 3., 1.2, Y1, z, [2.4])
b = lambda z: ((-9, -9, z - .15), (9, 9, z + 2.99))
coupe('y', 1.465, *b(Z)); coupe('x', -.035, (-9, -9, Z - .15), (9, 1.48, 3.14)); coupe('x', -4.635, (-9, 1.45, Z - .15), (9, 9, 3.14)); coupe('x', 4.065, (-9, 1.45, Z - .15), (9, 9, 3.14))
for z in (E, G):
    coupe('y', -.335, *b(z)); coupe('x', -2.435, (-9, -9, z - .15), (9, -.32, z + 2.99)); coupe('x', 2.365, (-9, -9, z - .15), (9, -.32, z + 2.99))
    coupe('x', -4.785, (-9, -.34, z - .15), (9, 9, z + 2.99)); coupe('x', 3.065, (-9, -.34, z - .15), (9, 9, z + 2.99)); coupe('y', 1.135, (-9, -.34, z - .15), (-4.77, 9, z + 2.99)); coupe('y', 1.135, (3.05, -.34, z - .15), (9, 9, z + 2.99))
epi = M.espace(X0, Y0, -.1, 1.4, Z, HP, 'épicerie', mur='Planches blanches', sol='Carreaux'); caf = M.espace(.03, Y0, X1, 1.4, Z, HP, 'café', mur='Papier damas rouge', sol='Tomettes')
sto = M.espace(X0, 1.53, -4.7, Y1, Z, HP, 'réserve', mur='Brique peinte', sol='Dalle'); hal = M.espace(-4.57, 1.53, 4., Y1, Z, HP, 'hall', mur='Mur blanc', sol='Carreaux'); cuc = M.espace(4.13, 1.53, X1, Y1, Z, HP, 'cuisine du café', mur='Planches blanches', sol='Carreaux')
F = {}
for z, p, L in ((E, '1er', dict(so='Papier raye creme', ce='Papier fleurs', se='Papier raye vert', bain='Mur blanc', cui='Planches blanches', pal='Mur blanc', s1='Parquet', s2='Parquet clair')), (G, '2e', dict(so='Papier fleurs bleu', ce='Papier raye creme', se='Papier damas brun', bain='Mur blanc', cui='Papier fleurs', pal='Mur blanc', s1='Parquet clair', s2='Parquet use'))):
    F[p] = dict(so=M.espace(X0, Y0, -2.5, -.4, z, HP, p + ' sud-ouest', mur=L['so'], sol=L['s1']), ce=M.espace(-2.37, Y0, 2.3, -.4, z, HP, p + ' milieu', mur=L['ce'], sol=L['s1']), se=M.espace(2.43, Y0, X1, -.4, z, HP, p + ' sud-est', mur=L['se'], sol=L['s2']),
        bain=M.espace(X0, 1.2, -4.85, Y1, z, HP, p + ' bain', mur=L['bain'], sol='Carreaux'), cui=M.espace(3.13, 1.2, X1, Y1, z, HP, p + ' cuisine', mur=L['cui'], sol='Tomettes' if z == E else 'Carreaux'),
        cw=M.espace(X0, -.27, -4.72, 1.07, z, HP, p + ' couloir ouest', mur=L['pal'], sol='Vieux plancher'), ce2=M.espace(3., -.27, X1, 1.07, z, HP, p + ' couloir est', mur=L['pal'], sol='Vieux plancher'), pal=M.espace(-4.72, -.27, 3., Y1, z, HP, p + ' palier', mur=L['pal'], sol='Vieux plancher'))
    F[p]['pal']['tremie'] = (-4.4, 4.3, 1.9, 5.78)
hal['tremie'] = (-4.4, 4.3, 1.9, 5.78)
M.porte_la('s', -3., -6., z=Z, style='vitree', bois='Porte bleue'); M.porte_la('s', 3., -6., z=Z, style='vitree', bois='Porte rouge'); M.porte_la('n', 3., 6., z=Z, style='panneaux', bois='Porte verte')
for z in (Z, E, G): M.garde_corps((-2.95, 4.43, z + .16), (1.62, 4.43, z + 2.96), .95, 'Fer')                 # the open side of the stairs, and of their hole
for z in (E, G): M.garde_corps((-3.1, 4.37, z), (1.72, 4.37, z), 1., 'Fer')
# Grocery: counter by the door, shelves all round
M.r = epi
M.box((-1.95, -3.0, Z), (-1.4, -.6, Z + .94), 'Planches de mur', 'snwe', 'meuble'); M.box((-2.03, -3.08, Z + .94), (-1.32, -.52, Z + .99), 'Bois sombre', layer='meuble')
M.box((-1.92, -1.5, Z + .99), (-1.5, -1.05, Z + 1.09), 'Tole grise', layer='meuble', col=False); M.poly([(-1.54, -1.08, Z + 1.10), (-1.76, -1.08, Z + 1.22), (-1.76, -1.47, Z + 1.22), (-1.54, -1.47, Z + 1.10)], 'Noir', 'meuble', False); M.box((-1.92, -1.5, Z + 1.09), (-1.76, -1.05, Z + 1.34), 'Tole grise', layer='meuble', col=False); M.box((-1.76, -1.42, Z + 1.25), (-1.753, -1.13, Z + 1.31), 'Noir', 'e', 'meuble', False); M.box((-1.90, -1.40, Z + 1.34), (-1.80, -1.15, Z + 1.42), 'Tole grise', layer='meuble', col=False); M.box((-1.907, -1.38, Z + 1.355), (-1.90, -1.17, Z + 1.405), 'Noir', 'w', 'meuble', False)
for i in range(4):
    for j in range(5): x, y = -1.591 - i * .052, -1.44 + j * .068; z = Z + 1.10 + (-1.555 - x) / .22 * .12 - .012; M.box((x, y, z), (x + .036, y + .046, z + .028), 'Etiquette' if (i, j) != (3, 4) else 'Porte rouge', 'snwet', 'meuble', False)
M.meuble('conserves', -1.65, -2.2, 270, z=.99, s=1.5, col=False); M.meuble('vivres', -1.7, -2.72, 270, z=.99, col=False); M.meuble('tabouret_c', -.75, -1.3, 270); M.au_mur('etagere_a', 'e', -.6); M.au_mur('etagere_a', 'e', -1.65)
for i in range(7): bouteille(-.29, -2.02 + i * .115, 1.51, ('Verre vert', 'Verre brun', 'Verre vert', 'Verre clair')[i % 4], .25)
for i in range(6): bouteille(-.29, -.95 + i * .125, 1.51, ('Verre brun', 'Verre clair', 'Verre vert')[i % 3], .24)
for i in range(5): bouteille(-.29, -.92 + i * .14, .38, ('Verre vert', 'Verre brun')[i % 2], .25)
for n, y, z, s in (('vivres', -.45, .94, .9), ('conserves', -.8, 1.22, 1.6), ('bol', -.4, 1.22, .7), ('conserves', -1.45, .94, 1.6), ('vivres', -1.8, 1.22, .9), ('cruche', -1.4, 1.22, .7), ('conserves', -.6, .66, 1.8), ('marmite', -1.65, .38, .9)): M.au_mur(n, 'e', y, z=z, s=s, e=.05, col=False)
def rayons(side, t, k=0):
    M.au_mur('rayon_a', side, t); G_ = [('carton', .78, .13, 0), ('casier_b', .85, .13, 0), ('vivres', 1.05, .64, 0), ('conserves', 2., .64, 0), ('conserves', 1.9, 1.15, 0), ('vivres', 1.05, 1.15, 0), ('carton', .7, 1.65, 12)]
    for i, (n, s, z, a) in enumerate(G_): M.au_mur(n, side, t + (.26 if (i + k) % 2 else -.26), z=z, s=s, e=.1, col=False, tourne=a)
rayons('w', -3.35); rayons('w', .55, 1); rayons('n', -4.6, 1); rayons('n', -3.45)
for x in (-5.15, -4.63): M.meuble('rayon_a', x, -1.75, 90 if x > -5 else 270, s=(1.25, 1, .72))
for i, (n, s, z) in enumerate((('vivres', 1.05, .46), ('conserves', 1.8, .46), ('conserves', 1.7, .83), ('vivres', 1.05, .83), ('carton', .75, 1.53), ('casier_b', .85, 1.53), ('carton', .7, .09))): M.meuble(n, -4.63, -1.75 + (.3 if i % 2 else -.3), 90, z=z, s=s, col=False); M.meuble(n, -5.15, -1.75 + (-.3 if i % 2 else .3), 270, z=z, s=s, col=False)
M.au_mur('frigo_a', 'n', -.85) if 0 else M.au_mur('frigo_a', 'e', .75); M.au_mur('tonneau', 's', -4.45, e=.05, s=.85); M.au_mur('bac_fleurs', 's', -1.9); M.au_mur('table_c', 's', -6., s=(1, 1, .68)); M.au_mur('casier_b', 's', -6.5, z=.375, e=.12, col=False); M.au_mur('bol', 's', -5.95, z=.375, e=.15, s=1.3, col=False); M.au_mur('casier_b', 's', -5.45, z=.375, e=.12, col=False); M.au_mur('horloge_mur', 'n', -1.05, z=2.25)
M.lampe('lampe_indus', -3., -2.9, s=.8); M.lampe('lampe_indus', -3., -.4, s=.8); M.lampe('lampe_indus', -6.2, -1.6, s=.8)
# Café
M.r = caf
M.au_mur('bar', 'n', 2.95); M.meuble('micro_ondes', 3.9, -.42, 0, z=.87, s=.9, col=False) if 0 else None
V_ = ('Verre vert', 'Verre brun', 'Verre clair', 'Verre vert', 'Verre brun')
for j, z in enumerate((1.02, 1.39, 1.73)):
    for i, d in enumerate((-1.24, -1.10, -.95, -.80, -.30, -.15, .02, .17, .31, .80, .95, 1.11, 1.25)):
        if (i * 3 + j * 5) % 7 == 0: continue
        if j == 0 and i % 2: verre(2.95 + d, 1.04, z); verre(2.95 + d + .07, 1.12, z)
        else: bouteille(2.95 + d, 1.10 + .02 * ((i + j) % 3 - 1), z, V_[(i * 2 + j) % 5], .27 + .012 * ((i + 2 * j) % 4))
bouteille(2.35, -.42, .87, 'Verre vert'); verre(2.2, -.52, .87); verre(3.55, -.48, .87); verre(3.66, -.40, .87); bouteille(3.8, -.42, .87, 'Verre brun', .25)
for x in (2.1, 2.95, 3.8): M.meuble('tabouret_c', x, -1.12, 180 + (x - 3) * 14)
for x, y, L in ((5.95, -4.35, (-.72, .72)), (5.9, -1.95, (-.72, .72)), (1.05, -3.2, (.72,)), (1.0, -1.1, ())):
    if y == -1.1: continue
    M.meuble('table_b', x, y, 0, s=.8); M.meuble('bougeoir' if x < 3 else 'bol', x, y, 0, z=.63, s=.8, col=False)
    for d in L: M.meuble('tabouret_a', x + d * (1 if x > 3 else .15), y + (.1 if x > 3 else d), 20 * d, s=.82)
M.meuble('tabouret_a', .95, -3.95, 30, s=.82); M.au_mur('flechettes', 'w', -2.1, z=1.5); M.au_mur('cadre_a', 'w', -.6, z=1.6); M.au_mur('cadre_b', 'e', -3.2, z=1.45); M.au_mur('tele_b', 'e', .85, z=1.9, col=False); M.box((6.86, .6, Z + 1.86), (7.28, 1.1, Z + 1.9), 'Bois sombre', layer='meuble', col=False); M.au_mur('horloge_mur', 'n', 6.4, z=2.); M.au_mur('portemanteau', 'w', .75, z=1.6, s=.9); M.au_mur('radio', 's', 4.35, z=.55, e=.12, s=.8, col=False); M.au_mur('gueridon', 's', 4.3); M.au_mur('cadre_a', 's', 4.3, z=1.55)
M.lampe('lustre_c', 3., -3.1); M.lampe('plafonnier', 5.9, -3.1); M.lampe('plafonnier', 1.2, -1.6)
# Behind: stock, hall, kitchen of the café
M.r = sto
M.au_mur('rack', 'w', 3.3); M.au_mur('rack', 'w', 4.25)
for y, z, n in ((3.15, .92, 'carton'), (3.5, .43, 'casier_b'), (3.3, 1.41, 'carton'), (4.1, .43, 'carton'), (4.45, .92, 'casier_b'), (4.2, 1.41, 'casier_b'), (4.3, 1.9, 'carton')): M.au_mur(n, 'w', y, z=z, s=.9, e=.1, col=False)
for x, y, z, a in ((-5.15, 5.3, 0, 5), (-5.6, 5.35, 0, 80), (-5.3, 5.3, .34, 30), (-5.1, 4.65, 0, 0)): M.meuble('carton', x, y, a, z=z, col=z == 0)
M.au_mur('caisse_b', 'w', 2.05); M.au_mur('bidon', 'w', 2.2, z=.46, e=.1, col=False); M.au_mur('fut', 'e', 3.9); M.lampe('lampe_indus', -5.9, 3.6, s=.75)
M.r = hal
for i in range(4):
    for j in range(2):
        y, z = 3.25 + i * .34, 1.15 + j * .40; M.box((3.78, y, z), (4., y + .32, z + .38), 'Tole grise', 'snwtb', 'meuble', False); M.box((3.772, y + .06, z + .27), (3.781, y + .26, z + .295), 'Noir', 'w', 'meuble', False); M.box((3.77, y + .14, z + .12), (3.781, y + .18, z + .16), 'Laiton', 'wtb', 'meuble', False)
M.au_mur('banc', 's', -3.35); M.au_mur('cadre_a', 's', -3.35, z=1.6); M.meuble('poubelle', .9, 5.2, 170, s=.9); M.meuble('poubelle', .05, 5.25, 190, s=.9); M.meuble('caisse_a', 1.4, 5.35, 0) if 0 else None; M.au_mur('chaise_c', 's', 3.35)
M.lampe('plafonnier', -2.9, 3.0, s=.85); M.lampe('plafonnier', 1.6, 3.0, s=.85)
M.r = cuc
M.au_mur('cuisine_evier', 'e', 4.0); M.au_mur('gaziniere', 'e', 5.4); M.au_mur('frigo_b', 'n', 4.75); M.au_mur('table_f', 'w', 4.35, s=(1.2, 1, 1)); M.au_mur('marmite', 'e', 5.3, z=.86, e=.3, s=1.3, col=False); M.au_mur('bol', 'w', 4.2, z=.8, e=.2, col=False); M.au_mur('casier_b', 'w', 4.65, z=.8, e=.1, s=.8, col=False); M.au_mur('poubelle', 's', 6.6, s=.8); M.lampe('lampe_indus', 5.6, 3.6, s=.75)
# First floor: a family
P = F['1er']; M.r = P['so']
M.meuble('canape_c', -5.35, -3.15, 90, s=.92); M.meuble('tapis_0', -4.35, -3.15, 0, s=.8); M.meuble('table_basse_b', -4.15, -3.15, 90); M.au_mur('meuble_tv', 'e', -3.15, s=(.85, 1, 1)); M.au_mur('tele_a', 'e', -3.05, z=.68, col=False); M.au_mur('vase_b', 'e', -3.9, z=.68, e=.15, col=False); M.au_mur('cadre_a', 'e', -3.15, z=1.6); M.meuble('fauteuil_b', -3.35, -1.35, 325); M.au_mur('biblio_a', 'n', -6.45)
for x, z in ((-6.7, 1.28), (-6.15, .96)): M.au_mur('livres_a', 'n', x, z=z, e=.25, col=False)
M.au_mur('lampadaire', 'w', -2.7); rideau('s', -7.13, -4.87); M.lampe('plafonnier', -4.7, -3.0)
M.r = P['ce']
M.au_mur('lit_a', 'w', -3.2); M.au_mur('chevet_b', 'w', -1.98); M.au_mur('lampe_tuyau', 'w', -1.98, z=.62, e=.12, col=False); M.meuble('tapis_7', -.75, -3.2, 90, s=.8); M.au_mur('armoire_a', 'n', 1.45); M.au_mur('commode_b', 'e', -3.4); M.au_mur('miroir', 'e', -3.4, z=1.1); M.au_mur('cadre_b', 'w', -3.2, z=1.45); M.au_mur('chaise_b', 's', -1.8)
M.lampe('plafonnier', .3, -2.8)
M.r = P['se']
M.meuble('tapis_9', 4.95, -3.3, 90, s=.8); M.meuble('table_a', 4.95, -3.3, 0)
for x, y, a in ((4.5, -2.52, 0), (5.45, -2.52, 0), (4.5, -4.1, 180), (5.45, -4.1, 180)): M.meuble('chaise_a', x, y, a)
M.meuble('service_the', 4.9, -3.3, 0, z=.75, col=False); M.au_mur('buffet_c', 'n', 3.3); M.au_mur('commode_a', 'n', 6.5); M.au_mur('vase_a', 'n', 6.3, z=1.21, e=.2, col=False); M.au_mur('cadre_a', 'w', -3.6, z=1.55, s=1.2); rideau('s', 4.87, 7.13); M.lampe('lustre_c', 4.95, -3.3, long=.1)
M.r = P['cui']
M.au_mur('cuisine_blanche', 'e', 2.35); M.au_mur('frigo_b', 'n', 4.25); M.meuble('table_f', 4.45, 3.85, 90); M.meuble('chaise_b', 5.02, 3.95, 270); M.meuble('chaise_b', 3.85, 3.7, 90); M.meuble('bol', 4.45, 3.9, 0, z=.8, col=False); M.au_mur('buffet_b', 's', 6.0); M.au_mur('marmite', 'e', 2.8, z=.9, e=.25, col=False); M.au_mur('horloge_mur', 'w', 4.6, z=1.9); M.lampe('lampe_indus', 5.1, 3.4, s=.75)
M.r = P['bain']
M.au_mur('baignoire', 'w', 2.35, e=.08); M.au_mur('lavabo', 'e', 2.6); M.au_mur('toilettes', 'e', 3.75); M.au_mur('lave_linge', 'n', -6.8); M.meuble('tapis_8', -6.0, 3.3, 0, s=.5); hublot(-6., 3.2)
M.r = P['pal']
M.meuble('tapis_4', -.4, 1.9, 90, s=.85); M.au_mur('console', 's', 1.75, s=(.85, .8, 1)); M.au_mur('miroir', 's', 1.75, z=1.3); M.au_mur('commode_c', 's', -2.35); M.au_mur('cadre_b', 's', -1.35, z=1.4) if 0 else M.au_mur('cadre_a', 'w', 3.1, z=1.55); M.au_mur('buffet_a', 'w', 2.9); M.au_mur('vase_a', 'w', 2.6, z=1.18, e=.2, col=False); M.au_mur('valise', 'w', 4.0, s=.8) if 0 else M.meuble('chaise_c', 2.35, 3.3, 280)
M.lampe('plafonnier', -2.2, 1.7, s=.85); M.lampe('plafonnier', 1.6, 1.7, s=.85); M.lamps.append([-6., .4, z + 2.2]) if 0 else None
M.r = P['cw']; hublot(-6., .4); M.au_mur('cadre_a', 'w', .4, z=1.55); M.r = P['ce2']; hublot(5.2, .4); M.au_mur('chaise_c', 'e', .4)
# Second floor: older people, a room for the grandchildren
P = F['2e']; M.r = P['so']
M.au_mur('lit_b', 'w', -2.75); M.au_mur('chevet_a', 'w', -1.65) if 0 else M.meuble('chevet_a', -6.97, -4.0, 90); M.au_mur('reveil', 'w', -4.0, z=.7, e=.2, col=False); M.meuble('tapis_14', -5.6, -2.75, 90, s=.85); M.au_mur('armoire_b', 'e', -2.35, s=.95); M.au_mur('commode_a', 'n', -6.45); M.au_mur('pendule', 'n', -6.45, z=1.21, e=.2, col=False); M.au_mur('cadre_b', 'w', -2.75, z=1.5) if 0 else None; M.meuble('bascule', -3.6, -4.7, 320) if 0 else M.meuble('bascule', -5.6, -4.85, 25)
rideau('s', -7.13, -4.87); M.lampe('plafonnier', -4.8, -2.9)
M.r = P['ce']
M.au_mur('lit_c', 'e', -1.35, s=.82); M.au_mur('chevet_b', 'e', -2.35); M.au_mur('lampe_tuyau', 'e', -2.35, z=.62, e=.12, col=False); M.au_mur('etagere_b', 'w', -2.4); M.au_mur('livres_a', 'w', -2.55, z=.79, e=.08, col=False); M.au_mur('coussins', 'w', -2.3, z=1.545, s=.6, e=.02, col=False); M.meuble('tapis_16', 0., -3., 0, s=.85); M.au_mur('table_g', 's', 0., s=(1.3, 1.2, 1.35)); M.meuble('chaise_ecole', 0., -4.8, 185, s=.85); M.meuble('tableau_noir', -1.7, -4.4 + .9, 60, s=.8) if 0 else M.meuble('tableau_noir', 1.55, -3.6, 300, s=.8); M.au_mur('malle', 'n', -1.6, s=.9)
rideau('s', -1.13, 1.13); M.lampe('plafonnier', 0., -2.8)
M.r = P['se']
M.meuble('tapis_3', 5., -3.1, 0, s=.8); M.meuble('canape_a', 6.35, -3.0, 270); M.meuble('fauteuil_a', 3.8, -1.5, 40); M.meuble('table_basse_a', 5., -3.05, 90, s=.8); M.meuble('service_the', 5., -3.05, 90, z=.42, s=.75, col=False); M.au_mur('cheminee_a', 'w', -3.2); M.au_mur('pendule', 'w', -3.2, z=1.24, e=.2, col=False); M.au_mur('cadre_b', 'w', -3.2, z=1.55); M.au_mur('vitrine', 'n', 6.35, s=(.82, 1, 1)); M.au_mur('gueridon', 'w', -4.6); M.au_mur('tele_a', 'w', -4.6, z=.55, col=False); M.au_mur('horloge', 'w', -1.6)
rideau('s', 4.87, 7.13); M.lampe('lustre_c', 4.9, -3.)
M.r = P['cui']
M.au_mur('cuisine_plan', 'e', 2.4); M.au_mur('gaziniere', 'n', 4.35); M.au_mur('frigo_b', 'w', 4.4); M.au_mur('table_d', 's', 5.95, s=(.7, 1, 1)); M.meuble('table_b', 5.1, 3.95, 0, s=.88); M.meuble('chaise_c', 5.1, 3.15, 180); M.meuble('chaise_c', 5.05, 4.72, 5); M.meuble('cruche', 5.1, 3.95, 0, z=.69, col=False); M.au_mur('bouilloire', 'n', 4.35, z=.86, e=.25, col=False); M.lampe('lampe_indus', 5., 3.4, s=.75)
M.r = P['bain']
M.au_mur('baignoire', 'w', 2.4, e=.08); M.au_mur('lave_linge', 's', -5.25) if 0 else None; M.au_mur('lavabo', 'e', 2.8); M.au_mur('toilettes', 'e', 3.9); M.meuble('tapis_17', -6., 3.9, 0, s=.5); M.au_mur('tabouret_a', 'n', -5.3, s=.85); hublot(-6., 3.4)
M.r = P['pal']
M.meuble('tapis_2', -.6, 1.9, 90, s=.85); M.au_mur('etagere_a', 's', 1.9); M.au_mur('livres_a', 's', 1.75, z=1.22, e=.05, s=.8, col=False); M.au_mur('banc', 's', -2.35); M.au_mur('cadre_a', 's', -2.35, z=1.55); M.au_mur('commode_a', 'w', 2.7); M.au_mur('lanterne', 'w', 2.4, z=1.21, e=.2, col=False); M.au_mur('cadre_b', 'w', 2.8, z=1.55); M.au_mur('carton', 'w', 3.75, tourne=15)
M.lampe('plafonnier', -2.2, 1.7, s=.85); M.lampe('plafonnier', 1.6, 1.7, s=.85)
M.r = P['cw']; hublot(-6., .4); M.r = P['ce2']; hublot(5.2, .4); M.au_mur('cadre_b', 'e', .4, z=1.4)
C = [r['nom'] for r in M.rooms if 'palier' in r['nom'] or 'couloir' in r['nom'] or r['nom'] == 'hall']
bas_de_mur('Lambris', 1.0, ['café'], 'Bois sombre'); bas_de_mur('Bas brun', 1.05, C, 'Bois sombre'); bas_de_mur('Planches blanches', 1.15, ['1er bain', '2e bain']); plinthes(); M.trap += [[-2.03, -3.08, -1.32, -0.52, 0.15], [-7.28, -5.78, -6.2, -4.7, 6.15], [3.3, 5.2, 4.0, 5.78, 6.15]]; M.fini()          # no chest in the counters nor in the corners one cannot reach
