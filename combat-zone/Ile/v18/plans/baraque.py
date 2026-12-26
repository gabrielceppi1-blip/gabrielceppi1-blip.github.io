import sys; sys.path.insert(0, "/tmp/claude-0/s/676820219990/scratchpad/v18/outils")
from maisons import *
M = Maison('baraque', garder=True)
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
# --- soldiers' things: iron bunks with their bedding, lockers, rifles on the wall ---
for n_, t_ in (('Couverture kaki', [.47, .39, .19]), ('Couverture grise', [.50, .46, .42]), ('Drap', [1.15, 1.02, .84])): matiere(n_, 'plus_dedans_rough_linen_d.webp', 'plus_dedans_rough_linen_n.webp', t_, .95, .6)
def tourne(x, y, z, a):
    c, s = round(math.cos(math.radians(a))), round(math.sin(math.radians(a))); return lambda u, v, w: (x + u * c - v * s, y + u * s + v * c, z + w)
def mou(F, u0, v0, u1, v1, z0, z1, m, c=.03):
    """Something soft: a block with broken edges."""
    A, B = [(u0, v0), (u1, v0), (u1, v1), (u0, v1)], [(u0 + c, v0 + c), (u1 - c, v0 + c), (u1 - c, v1 - c), (u0 + c, v1 - c)]
    for i in range(4): p, q, r, s = A[i], A[(i + 1) % 4], B[(i + 1) % 4], B[i]; M.poly([F(*p, z0), F(*q, z0), F(*q, z1 - c), F(*p, z1 - c)], m, 'meuble', False); M.poly([F(*p, z1 - c), F(*q, z1 - c), F(*r, z1), F(*s, z1)], m, 'meuble', False)
    M.poly([F(*b, z1) for b in B], m, 'meuble', False)
def lit_camp(x, y, a=0, etages=2, fer='Peinture verte', couv='Couverture kaki', defait=False):
    """An iron bunk (its head on the side a piece of furniture has its back), .92 x 2.0."""
    z = M.r['z']; F = tourne(x, y, z, a); W, L = .46, 1.; H = 1.72 if etages == 2 else .92; B = lambda p, q, m=fer: M.box(F(*p), F(*q), m, layer='meuble', col=False)
    for i in (-1, 1):
        for j in (-1, 1): B((i * W - .02, j * L - .02, 0), (i * W + .02, j * L + .02, H + (.0 if j < 0 else .10)))
    for j in (-1, 1):
        for h in ((.62, .92 + (.1 if j > 0 else 0)) if etages == 1 else (.62, 1.18, 1.60, H + (.08 if j > 0 else -.02))): B((-W + .021, j * L - .013, h - .013), (W - .021, j * L + .013, h + .013))
        for u in (-.23, 0, .23): M.bar(F(u, j * L, .635 if etages == 1 else 1.195), F(u, j * L, .905 if etages == 1 else 1.585), .008, fer, 'meuble')
    for k in range(etages):
        h = .34 + k * .98
        for i in (-1, 1): B((i * W - .015, -L + .021, h - .03), (i * W + .015, L - .021, h + .03))
        mou(F, -W + .02, -L + .06, W - .02, L - .03, h - .01, h + .125, 'Drap', .035); e = .02
        v1 = .42 if not defait else .1
        for q in range(2): mou(F, -W - .024, -L + .026 + (v1 + L - .026) * q / 2, W + .024, -L + .026 + (v1 + L - .026) * (q + 1) / 2 + .004, h - .045, h + .162, couv, .04 if q == 9 else .03)
        mou(F, -W - .026, v1 - .03, W + .026, v1 + .17, h - .02, h + .172, 'Drap', .03)
        mou(F, -.27, .62, .27, .94, h + .12, h + .25, 'Drap', .07); lo, hi = F(-W, -L, 0 if k == 0 else h - .06), F(W, L, h + .16); M.box(lo, hi, 'Noir', 'snwetb', '', True)
    if etages == 2:
        for u in (W + .02, W + .02): pass
        for v in (-.55, -.20): M.bar(F(W + .02, v, .05), F(W + .02, v, 1.42), .013, fer, 'meuble')
        for i in range(4): M.bar(F(W + .02, -.55, .32 + i * .30), F(W + .02, -.20, .32 + i * .30), .011, fer, 'meuble')
    M.hulls.append((x, y, W, L, math.radians(a), z, z + H, 'lit_camp', True))
def vestiaires(side, t, n=4, m='Peinture verte', w=.38, h=1.85, d=.46):
    """n iron lockers against a wall of the last room said, the first at t."""
    r = M.r; c = dict(s=r['y0'], n=r['y1'], w=r['x0'], e=r['x1'])[side]; s = 1 if side in 'sw' else -1; z = r['z']; P = (lambda u, v, k: (u, c + s * v, z + k)) if side in 'sn' else (lambda u, v, k: (c + s * v, u, z + k)); f = dict(s='n', n='s', w='e', e='w')[side]
    M.box(P(t, .01, .06), P(t + n * w, d, h), m, layer='meuble', col=False); M.box(P(t + .02, .03, 0), P(t + n * w - .02, d - .04, .06), 'Noir', layer='meuble', col=False)
    for i in range(n):
        a, b = t + i * w + .012, t + (i + 1) * w - .012; M.box(P(a, d, .08), P(b, d + .012, h - .02), m, layer='meuble', col=False)
        for q in range(4): M.box(P(a + .07, d + .012, h - .16 - q * .035), P(b - .07, d + .015, h - .148 - q * .035), 'Noir', f, 'meuble', False)
        M.box(P(b - .06, d + .012, .98), P(b - .035, d + .035, 1.10), 'Fer', layer='meuble', col=False)
    M.box(P(t, .01, 0), P(t + n * w, d + .01, h), 'Noir', 'snwet', '', True); q = P(t + n * w / 2, d / 2, 0); M.hulls.append((q[0], q[1], n * w / 2 if side in 'sn' else d / 2, d / 2 if side in 'sn' else n * w / 2, 0., z, z + h, 'vestiaires', True))
def decoupe(O, U, V, pts, e, m):
    """A flat shape with a thickness: pts in the plane (U, V), from O."""
    O, U, V = [np.array(q, float) for q in (O, U, V)]; W = np.cross(U, V); A = sum(p[0] * q[1] - q[0] * p[1] for p, q in zip(pts, pts[1:] + pts[:1])); pts = pts if A > 0 else pts[::-1]; f = lambda p, w: O + U * p[0] + V * p[1] + W * w
    M.poly([f(p, e) for p in pts], m, 'meuble', False); M.poly([f(p, -e) for p in pts[::-1]], m, 'meuble', False)
    for p, q in zip(pts, pts[1:] + pts[:1]): M.poly([f(p, -e), f(q, -e), f(q, e), f(p, e)], m, 'meuble', False)
def fusil(O, U, V, bois='Bois sombre'):
    """An assault rifle, .88 m: O its butt, U towards the muzzle, V up."""
    for m, e, p in ((bois, .017, [(0, -.075), (.03, -.08), (.23, -.012), (.23, .03), (0, .022)]), ('Fer', .017, [(.22, -.014), (.47, -.014), (.47, .036), (.40, .052), (.24, .048), (.22, .03)]), (bois, .013, [(.262, -.012), (.225, -.095), (.262, -.105), (.302, -.012)]), ('Fer', .012, [(.345, -.012), (.352, -.075), (.385, -.155), (.432, -.140), (.408, -.075), (.402, -.012)]), (bois, .019, [(.47, -.016), (.63, -.008), (.63, .022), (.47, .024)]), (bois, .012, [(.47, .026), (.62, .026), (.62, .046), (.47, .046)]), ('Fer', .005, [(.79, .006), (.785, .052), (.805, .052), (.812, .006)]), ('Fer', .006, [(.425, .036), (.42, .064), (.445, .064), (.47, .036)])): decoupe(O, U, V, p, e, m)
    O, U, V = [np.array(q, float) for q in (O, U, V)]; cyl(O + U * .62 + V * .006, O + U * .88 + V * .006, .0085, 'Fer', 6); cyl(O + U * .62 + V * .036, O + U * .74 + V * .032, .008, 'Fer', 5)
def ratelier(side, t, z, n=4, larg=1.05, pas=.27):
    """Rifles on the wall, one above the other."""
    r = M.r; c = dict(s=r['y0'], n=r['y1'], w=r['x0'], e=r['x1'])[side]; s = 1 if side in 'sw' else -1; z0 = r['z'] + z; P = (lambda u, v, k: (u, c + s * v, k)) if side in 'sn' else (lambda u, v, k: (c + s * v, u, k)); U = np.array(P(1, 0, 0), float) - np.array(P(0, 0, 0), float)
    for u in (t - .26, t + .22): M.box(P(u - .035, 0, z0 - .16), P(u + .035, .03, z0 + n * pas - .10), 'Bois clair', layer='meuble', col=False)
    for i in range(n):
        g = 1 if i % 2 == 0 else -1; k = z0 + i * pas; fusil(P(t - .44 * g, .085, k), U * g, (0, 0, 1), 'Bois sombre' if i % 3 else 'Bois clair')
        for u in (t - .26, t + .22): M.box(P(u - .012, .03, k - .045), P(u + .012, .115, k - .028), 'Fer', layer='meuble', col=False)

Z, HP = .15, 2.86                                                                   # a long barrack: guard room, mess, dormitory
abat((-5.11, -2.79, Z), (-4.96, 2.79, 3.02)); abat((2.89, -2.79, Z), (3.04, 2.79, 3.02)); cloison('y', -5.1, -2.78, 2.78, Z, [-.1], bois='Bois sombre'); cloison('y', 2.9, -2.78, 2.78, Z, [-.1], bois='Bois sombre')
coupe('x', -5.035); coupe('x', 2.965)
gar = M.espace(-10.28, -2.78, -5.1, 2.78, Z, HP, 'poste de garde', mur='Planches blanches', sol='Vieux plancher', plafond='Planches blanches')
mes = M.espace(-4.97, -2.78, 2.9, 2.78, Z, HP, 'réfectoire', mur='Planches blanches', sol='Vieux plancher', plafond='Planches blanches')
dor = M.espace(3.03, -2.78, 10.28, 2.78, Z, HP, 'dortoir', mur='Planches blanches', sol='Vieux plancher', plafond='Planches blanches')
M.porte_la('s', -6., -3., z=Z, style='planches', bois='Porte verte'); M.porte_la('s', 6., -3., z=Z, style='planches', bois='Porte verte'); M.porte_la('n', 0., 3., z=Z, style='planches', bois='Porte verte')
for r, n in ((gar, 3), (mes, 4), (dor, 4)): M.poutres(r, n, sens='y', s=.13)
# Guard room: the desk and its radio set, rifles on the wall, stores
M.r = gar
M.meuble('bureau', -8.6, .05, 270); M.meuble('chaise_d', -9.45, .05, 90, s=.92); M.meuble('poste_radio', -8.55, .55, 270, z=.79, col=False); M.meuble('lampe_tuyau', -8.75, -.65, 250, z=.79, col=False); M.meuble('livres_a', -8.3, -.2, 90, z=.79, s=.7, col=False)
M.meuble('chaise_ecole', -7.55, .35, 280, s=.95); ratelier('w', -1.35, 1.0, 4); M.au_mur('caisse_mil', 's', -9.1); M.au_mur('horloge_mur', 'w', .55, z=1.95)
M.au_mur('rayon_c', 'n', -6.45, s=(.95, .9, .95)); 
for n, x, z, k, t in (('carton', -7.0, .62, .8, 10), ('boite_outils', -6.45, .62, 1., 0), ('casier_b', -5.85, .62, .9, 0), ('vivres', -7.0, 1.255, 1., 0), ('conserves', -6.7, 1.255, 1.4, 0), ('bidon', -5.65, 1.04, .9, 90), ('carton', -6.1, 1.04, .75, -5), ('casier_b', -5.95, 1.665, .85, 0)): M.au_mur(n, 'n', x, z=z, s=k, e=.14, col=False, tourne=t)
vestiaires('e', -2.3, 3); M.au_mur('tapis_3', 'n', 0) if 0 else M.meuble('tapis_3', -8.0, -.1, 0, s=.62); M.au_mur('poubelle', 'w', 2.4, s=.75); M.au_mur('cadre_a', 'n', -7.95 + .0, z=1.6) if 0 else None
M.lampe('lampe_indus', -8.0, -.1, s=.8); M.lampe('lampe_indus', -6.0, 1.0, s=.8)
# Mess: two long tables, the kitchen, the stove
M.r = mes
for x in (-3.42, -1.2):
    M.meuble('table_e', x, -1.78, 0)
    for y in (-2.45, -1.12): M.meuble('table_c', x, y, 0, s=(1.02, .52, .80))
for n, x, y, t in (('marmite', -3.4, -1.75, 20), ('bol', -2.85, -1.9, 0), ('cruche', -1.2, -1.75, 200), ('bol', -.7, -1.65, 60), ('bougeoir', -1.75, -1.8, 0)): M.meuble(n, x, y, t, z=.77, s=1.1, col=False)
M.au_mur('frigo_b', 'w', 2.3); M.au_mur('gaziniere', 'w', 1.62); M.au_mur('marmite', 'w', 1.72, z=.86, e=.28, s=1.3, col=False); M.au_mur('table_d', 'n', -3.35); M.au_mur('micro_ondes', 'n', -3.65, z=.83, e=.1, col=False); M.au_mur('bouilloire', 'n', -3.0, z=.83, e=.12, col=False)
M.au_mur('rayon_a', 'n', -1.45)
for n, x, z, k, t in (('casier_b', -1.7, .13, .85, 0), ('seau', -1.2, .13, .8, 0), ('carton', -1.65, .64, .75, 10), ('casier_b', -1.2, .64, .8, 0), ('vivres', -1.65, 1.15, 1., 0), ('conserves', -1.2, 1.15, 1.6, 0), ('panier', -1.45, 1.65, .8, 0)): M.au_mur(n, 'n', x, z=z, s=k, e=.09, col=False, tourne=t)
M.box((.98, 1.42, Z), (2.24, 2.78, Z + .04), 'Pierre de taille', 'swet', 'meuble', False); M.au_mur('poele_masse', 'n', 1.6, z=.04, s=.9, e=.02); cyl((1.6, 2.14, Z + 2.05), (1.6, 2.14, 3.02), .085, 'Fer', 10); cyl((1.6, 2.14, 3.0), (1.6, 2.14, 4.7), .10, 'Zinc', 10, 'near'); cyl((1.6, 2.14, 4.72), (1.6, 2.14, 4.77), .19, 'Zinc', 10, 'near', 'Zinc')
M.meuble('canape_b', 1.85, -1.35, 180) if 0 else None; M.au_mur('table_b', 'e', -1.95, e=.12, s=.9); M.meuble('tabouret_b', .95, -1.75, 90); M.meuble('tabouret_b', 1.5, -2.45, 200); M.meuble('tabouret_a', 1.35, -1.15, 20, s=.8); M.au_mur('flechettes', 'e', -1.2, z=1.5); M.meuble('radio', 2.4, -2.05, 300, z=.70, s=.75, col=False); M.au_mur('cadre_a', 'e', 1.4, z=1.55)
M.lampe('lampe_indus', -2.4, -.6, s=.8); M.lampe('lampe_indus', 1.1, -.2, s=.8)
# Dormitory: bunks in a row, one bed under the window, lockers
M.r = dor
for x, k in ((4.55, 0), (5.95, 1), (7.35, 0)): lit_camp(x, 1.76, 0, 2, defait=bool(k)); M.meuble('caisse_a', x, .55, 180, s=.92)
lit_camp(9.3, 1.76, 0, 1, defait=True); M.au_mur('chevet_b', 'n', 8.45, s=.85); M.au_mur('lanterne', 'n', 8.45, z=.53, e=.14, col=False); M.au_mur('reveil', 'n', 8.35, z=.53, e=.1, col=False)
vestiaires('w', -2.72, 5); M.au_mur('miroir', 's', 7.25, z=1.1); M.au_mur('lavabo', 's', 7.25, z=0) if 0 else M.au_mur('table_g', 's', 7.25, s=(1, 1, 1.35)); M.au_mur('seau', 's', 7.05, z=.715, e=.06, s=.55, col=False)
M.meuble('table_f', 8.55, -1.1, 0); M.meuble('chaise_c', 8.1, -.5, 10); M.meuble('chaise_c', 9.45, -1.05, 268); M.meuble('chaise_c', 8.6, -1.72, 180); M.meuble('bol', 8.7, -1.1, 0, z=.8, col=False); M.meuble('bougeoir', 8.3, -1.2, 0, z=.8, col=False)
M.au_mur('malle', 'e', -.35, s=.95); M.au_mur('portemanteau', 'e', -.35, z=1.6); M.au_mur('valise', 'e', -1.75, s=.9) if 0 else None
M.lampe('lampe_indus', 4.9, -.4, s=.8); M.lampe('lampe_indus', 8.4, -.3, s=.8)
bas_de_mur('Bas vert', 1.0, ['poste de garde', 'réfectoire', 'dortoir'], 'Bois sombre'); plinthes('Bois sombre'); M.trap += [[9.4, -2.78, 10.28, -1.75, 0.15]]; M.fini()          # no chest in the counters nor in the corners one cannot reach
