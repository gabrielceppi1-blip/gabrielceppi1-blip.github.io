import sys; sys.path.insert(0, "/tmp/claude-0/s/676820219990/scratchpad/v18/outils")
from maisons import *
M = Maison('cabane', garder=True)
# --- what these generated houses need: partitions taken away or built, faces cut where a room ends, skirting, curtains ---
def sans_anciens(esc=None):
    """The old furniture is gone from the picture, but not from what one bumps into: takes it away there too (it comes after the house in the list; esc: the box of the stairs, which stay)."""
    T = M.col[..., :3]; c = T.mean(1); A = np.array([q[1].min(0) for q in M.quads]).min(0) + .23, np.array([q[1].max(0) for q in M.quads]).max(0) - .23; ins = ((c[:, :2] > A[0][:2]) & (c[:, :2] < A[1][:2])).all(1) & (c[:, 2] > A[0][2] - .25) & (c[:, 2] < A[1][2] + .1); on = np.zeros(len(T), bool)
    for m, q, uv, n in M.quads: on |= (np.abs((T - q[0]) @ n).max(1) < .012) & ((T.min(1) >= q.min(0) - .03) & (T.max(1) <= q.max(0) + .03)).all(1)
    st = np.zeros(len(T), bool) if esc is None else (c[:, 0] > esc[0]) & (c[:, 1] > esc[1]) & (c[:, 0] < esc[2]) & (c[:, 1] < esc[3]); L = np.where(ins & ~on & ~st)[0]
    if len(L): k = L.min(); M.col = M.col[~(ins & (np.arange(len(T)) >= k))]; print(f"  old furniture: {len(T) - len(M.col)} faces of {len(T)} no longer in the way (from {k})")
sans_anciens()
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
        for s in (-1, 1): M.box(P(d + s * l / 2 - (.05 if s < 0 else .01), p - .02, z), P(d + s * l / 2 + (.01 if s < 0 else .05), p + e + .02, z + k + .05), bois, 'snwet', 'meuble', False)
        M.box(P(d - l / 2, p - .02, z + k - .03), P(d + l / 2, p + e + .02, z + k + .05), bois, 'snwetb', 'meuble', False)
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

Z, HP = .15, 2.86                                                                   # the hut of a forest warden: bed, stove, table, bench with tools
R = M.espace(-2.78, -2.78, 2.78, 2.78, Z, HP, 'cabane', mur='Lambris', sol='Plancher brut', plafond='Plafond bois')
M.porte_la('s', -1.5, -3., z=Z, style='planches', bois='Bois sombre')
M.poutres(n=4, sens='y', s=.14)
# The stove on its slab, its pipe through the roof
M.box((-.42, 1.38, Z), (.92, 2.78, Z + .045), 'Pierre de taille', 'swet', 'meuble', False)
M.au_mur('poele_masse', 'n', .25, z=.045, s=.92, e=.02)
cyl((.25, 2.13, Z + 2.1), (.25, 2.13, 3.02), .085, 'Fer', 10); cyl((.25, 2.13, 3.0), (.25, 2.13, 4.7), .10, 'Zinc', 10, 'near'); cyl((.25, 2.13, 4.72), (.25, 2.13, 4.77), .19, 'Zinc', 10, 'near', 'Zinc')
# Fire wood along the wall
for j in range(5):
    for i in range(8 - (j % 2)):
        y = -.62 + (i + .5 * (j % 2)) * .125; z = Z + .065 + j * .112; k = ((i * 7 + j * 3) % 5) * .012; cyl((-2.76, y, z), (-2.40 + k, y + .01 * (i % 3 - 1), z), .050 + .004 * ((i * 5 + j) % 3), 'Bois sombre', 7, bout='Bois clair')
M.box((-2.77, -.70, Z), (-2.40, .36, Z + .6), 'Noir', 'snwet', '', True)
M.au_mur('lit_c', 'n', 2.05, s=.86); M.au_mur('chevet_b', 'n', 1.18, s=.9); M.au_mur('lanterne', 'n', 1.18, z=.56, e=.18, col=False); M.au_mur('malle', 'e', -.12, s=.95)
M.meuble('table_f', -2.35, 1.5, 90, s=(.95, 1, .95)); M.meuble('chaise_c', -1.78, 1.45, 262); M.meuble('vivres', -2.45, 1.75, 100, z=.76, col=False); M.meuble('bol', -2.25, 1.3, 0, z=.76, col=False); M.meuble('bougeoir', -2.5, 1.45, 0, z=.76, col=False)
M.au_mur('etabli', 'e', -1.62, s=(.93, 1, 1))
M.au_mur('rayon_a', 's', .62); M.meuble('bascule', -.75, .55, 142); M.meuble('tapis_1', -.1, -.35, 90, s=.72)
for n, x, z, e, k, t in (('carton', .38, .64, .08, .8, 8), ('boite_outils', .85, .64, .1, .95, 0), ('vivres', .42, 1.15, .15, 1., 0), ('conserves', .85, 1.15, .2, 1.5, 0), ('radio', .62, 1.65, .15, .8, 0), ('casier_b', .4, .13, .05, .85, 0), ('bidon', .88, .13, .08, .95, 90)): M.au_mur(n, 's', x, z=z, e=e, s=k, col=False, tourne=t)
M.meuble('tonneau', -.32, -2.33, 0, s=.88); M.meuble('seau', -.32, -2.33, 40, z=.74, s=.8, col=False); M.au_mur('portemanteau', 'w', -.15, z=1.62); M.au_mur('flechettes', 's', 1.62, z=1.42); M.au_mur('cadre_a', 'n', 1.95, z=1.6, s=.9); M.meuble('coussins', 2.02, 2.2, 0, z=.48, s=.55, col=False) if 0 else None
M.au_mur('caisse_a', 's', 1.6)
M.lampe('lampe_indus', -.45, -.1, s=.75); M.lampe('lampe_indus', 1.35, -1.45, s=.75)
plinthes('Bois sombre', .08); M.trap += [[-2.78, -0.75, -2.38, 0.4, 0.15], [-1.2, 2.0, -0.5, 2.78, 0.15]]; M.fini()          # no chest in the counters nor in the corners one cannot reach
