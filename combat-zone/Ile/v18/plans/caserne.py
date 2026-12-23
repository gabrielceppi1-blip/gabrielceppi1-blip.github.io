import sys; sys.path.insert(0, "/tmp/claude-0/s/676820219990/scratchpad/v18/outils")
from maisons import *
M = Maison('caserne', garder=True)
# --- what these generated houses need: partitions taken away or built, faces cut where a room ends, skirting, curtains ---
def sans_anciens(esc=None):
    """The old furniture is gone from the picture, but not from what one bumps into: takes it away there too (it comes after the house in the list; esc: the box of the stairs, which stay)."""
    T = M.col[..., :3]; c = T.mean(1); A = np.array([q[1].min(0) for q in M.quads]).min(0) + .23, np.array([q[1].max(0) for q in M.quads]).max(0) - .23; ins = ((c[:, :2] > A[0][:2]) & (c[:, :2] < A[1][:2])).all(1) & (c[:, 2] > A[0][2] - .25) & (c[:, 2] < A[1][2] + .1); on = np.zeros(len(T), bool)
    for m, q, uv, n in M.quads: on |= (np.abs((T - q[0]) @ n).max(1) < .012) & ((T.min(1) >= q.min(0) - .03) & (T.max(1) <= q.max(0) + .03)).all(1)
    st = np.zeros(len(T), bool) if esc is None else (c[:, 0] > esc[0]) & (c[:, 1] > esc[1]) & (c[:, 0] < esc[2]) & (c[:, 1] < esc[3]); L = np.where(ins & ~on & ~st)[0]
    if len(L): k = L.min(); M.col = M.col[~(ins & (np.arange(len(T)) >= k))]; print(f"  old furniture: {len(T) - len(M.col)} faces of {len(T)} no longer in the way (from {k})")
sans_anciens((-2.75, 4.55, 2.55, 5.8))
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

def hublot(x, y, r=None):
    """A flat round lamp under the ceiling."""
    r = r or M.r; t = r['z'] + r['h']; cyl((x, y, t), (x, y, t - .05), .17, 'Fer', 12); C = [(math.cos(2 * math.pi * i / 12), math.sin(2 * math.pi * i / 12)) for i in range(12)]
    for (r0, z0), (r1, z1) in (((.155, .05), (.15, .085)), ((.15, .085), (.08, .115))):
        for i in range(12): p, q = C[i], C[(i + 1) % 12]; M.poly([(x + p[0] * r0, y + p[1] * r0, t - z0), (x + p[0] * r1, y + p[1] * r1, t - z1), (x + q[0] * r1, y + q[1] * r1, t - z1), (x + q[0] * r0, y + q[1] * r0, t - z0)], 'Verre lampe', 'meuble', False)
    M.poly([(x + p[0] * .08, y + p[1] * .08, t - .115) for p in C[::-1]], 'Verre lampe', 'meuble', False); M.poly([(x + p[0] * .17, y + p[1] * .17, t - .05) for p in C[::-1]], 'Fer', 'meuble', False); M.lamps.append([x, y, t - .28])
matiere('Verre lampe', None, None, [1., .95, .82], .3, 1.)
def carte(F, w, h, graine=3):
    """A map: paper, woods, water, roads, the lines of the front. F(u, v) gives a place on it."""
    R_ = np.random.RandomState(graine); L = lambda pts, m, k: M.poly([F(u * w, v * h, k) for u, v in pts], m, 'meuble', False)
    L([(-.5, -.5), (.5, -.5), (.5, .5), (-.5, .5)], 'Carte papier', 0.)
    for cx, cy, r in ((-.28, .22, .15), (.26, .27, .12), (.05, -.30, .14), (-.36, -.26, .09), (.38, -.20, .08)): L([(cx + r * (.8 + .45 * R_.rand()) * math.cos(t * math.pi / 4), cy + r * 1.35 * (.8 + .45 * R_.rand()) * math.sin(t * math.pi / 4)) for t in range(8)], 'Carte vert', .0015)
    x = [-.5 + i / 7 for i in range(8)]; y = [.02 + .07 * math.sin(i * 1.3 + graine) for i in range(8)]
    for i in range(7): L([(x[i], y[i] - .018), (x[i + 1], y[i + 1] - .018), (x[i + 1], y[i + 1] + .018), (x[i], y[i] + .018)], 'Carte bleu', .003)
    for a, b in (((-.45, -.38), (-.05, .40)), ((-.05, .40), (.42, .12)), ((-.02, -.45), (.30, .10))): d = np.subtract(b, a); q = np.array([-d[1], d[0]]) / np.linalg.norm(d) * .0045; L([np.subtract(a, q), np.subtract(b, q), np.add(b, q), np.add(a, q)], 'Carte rouge', .0045)
    for cx, cy in ((-.12, .10), (.20, -.12), (-.30, .05), (.33, .33)): L([(cx - .017, cy - .02), (cx + .017, cy - .02), (cx + .017, cy + .02), (cx - .017, cy + .02)], 'Carte rouge', .005)
for n_, t_ in (('Carte papier', [1.02, .95, .76]), ('Carte vert', [.52, .60, .36]), ('Carte bleu', [.38, .52, .64]), ('Carte rouge', [.62, .14, .10])): matiere(n_, 'plus_dedans_rough_linen_d.webp', None, t_, .9, 1.4)
Z, E, G, HP = .15, 3.15, 6.15, 2.86; A, B = -5.78, 5.78                            # barracks: guard, arms, mess below; dormitories; officers above; the roof one can hold
for z in (E, G): abat((-5.79, -.82, z), (5.79, -.65, z + 2.87)); abat((-.02, -5.79, z), (.15, -.78, z + 2.87))
abat((-5.79, 1.18, Z), (5.79, 1.35, 3.02)); abat((-.42, -5.79, Z), (-.25, 1.22, 3.02))
cloison('x', 1.2, A, B, Z, [0., 4.2], bois='Bois sombre'); cloison('y', -.4, A, 1.2, Z, [-1.4], bois='Bois sombre')
cloison('x', -.8, A, B, E, [-3.4, 3.4], bois='Bois sombre'); cloison('y', 0., A, -.8, E, [-2.], bois='Bois sombre'); cloison('y', -4.1, -.67, 3.2, E, [1.7], bois='Bois sombre'); cloison('x', 3.2, A, -3.97, E, bois='Bois sombre')
cloison('x', -.8, A, B, G, [-3.4, 3.4], bois='Bois sombre'); cloison('y', 0., A, -.8, G, [-4.4], bois='Bois sombre'); cloison('y', -4.1, -.67, 3.2, G, [1.7], bois='Bois sombre'); cloison('x', 3.2, A, -3.97, G, bois='Bois sombre')
bb = lambda z: ((-9, -9, z - .15), (9, 9, z + 2.99))
coupe('y', 1.265, *bb(Z)); coupe('x', -.335, (-9, -9, Z - .15), (9, 1.28, 3.14))
for z in (E, G): coupe('y', -.735, *bb(z)); coupe('x', .065, (-9, -9, z - .15), (9, -.72, z + 2.99))
for z in (E, G): coupe('x', -4.035, (-9, -.75, z - .15), (9, 9, z + 2.99)); coupe('y', 3.265, (-9, -.75, z - .15), (-4.02, 9, z + 2.99))
gar = M.espace(-.27, A, B, 1.2, Z, HP, 'corps de garde', mur='Mur blanc', sol='Carreaux uses'); arm = M.espace(A, A, -.4, 1.2, Z, HP, 'armurerie', mur='Brique peinte', sol='Dalle'); nor = M.espace(A, 1.33, B, B, Z, HP, 'réfectoire', mur='Mur blanc', sol='Carreaux uses')
d1 = M.espace(A, A, 0., -.8, E, HP, 'dortoir 1', mur='Mur blanc', sol='Parquet use'); d2 = M.espace(.13, A, B, -.8, E, HP, 'dortoir 2', mur='Mur blanc', sol='Parquet use'); san = M.espace(A, -.67, -4.1, 3.2, E, HP, 'lavabos', mur='Mur blanc', sol='Carreaux'); foy = M.espace(-3.97, -.67, B, B, E, HP, 'foyer', mur='Mur blanc', sol='Parquet use'); coi = M.espace(A, 3.33, -3.97, B, E, HP, 'coin du foyer', mur='Mur blanc', sol='Parquet use')
cap = M.espace(A, A, 0., -.8, G, HP, 'bureau du capitaine', mur='Papier raye vert', sol='Parquet'); sal = M.espace(.13, A, B, -.8, G, HP, 'salle de briefing', mur='Mur blanc', sol='Parquet use'); sa2 = M.espace(A, -.67, -4.1, 3.2, G, HP, 'lavabos des officiers', mur='Mur blanc', sol='Carreaux'); rad = M.espace(-3.97, -.67, B, B, G, HP, 'transmissions', mur='Mur blanc', sol='Parquet use'); co2 = M.espace(A, 3.33, -3.97, B, G, HP, 'groupe électrogène', mur='Mur blanc', sol='Parquet use')
nor['tremie'] = (-3.9, 4.45, 2.6, 5.78); foy['tremie'] = rad['tremie'] = (-3.9, 4.45, 3.6, 5.78)
M.porte_la('s', 1.5, -6., z=Z, style='metal', bois='Porte grise', son='metal'); M.porte_la('n', 1.5, 6., z=Z, style='metal', bois='Porte grise', son='metal')
for z in (Z, E, G): M.garde_corps((-2.25, 4.63, z + .16), (2.32, 4.63, z + 2.96), .95, 'Fer')
for z in (E, G): M.garde_corps((-2.4, 4.57, z), (2.42, 4.57, z), 1., 'Fer')
# Guard room: the counter, the sergeant, the waiting bench
M.r = gar
M.box((3.05, -4.5, Z), (3.55, -1.6, Z + 1.02), 'Planches de mur', 'snwe', 'meuble'); M.box((2.97, -4.58, Z + 1.02), (3.63, -1.52, Z + 1.07), 'Bois sombre', layer='meuble')
M.meuble('poste_radio', 3.32, -2.1, 270, z=1.07, s=.95, col=False); M.meuble('livres_a', 3.3, -3.0, 270, z=1.07, s=.75, col=False); M.meuble('lampe_tuyau', 3.3, -4.2, 300, z=1.07, col=False)
M.au_mur('bureau', 'e', -4.0, s=(.95, 1, 1)); M.meuble('chaise_ecole', 4.35, -3.9, 90, s=.95); M.au_mur('portable', 'e', -4.1, z=.79, e=.3, col=False); M.au_mur('cadre_a', 'e', -4.0, z=1.6) if 0 else None; M.au_mur('rayon_a', 'e', -.75); M.au_mur('casier_b', 'e', -.95, z=.64, e=.1, s=.85, col=False); M.au_mur('carton', 'e', -.55, z=1.15, e=.08, s=.75, col=False); M.au_mur('boite_outils', 'e', -.95, z=1.15, e=.12, col=False); M.au_mur('casier_b', 'e', -.6, z=.13, e=.1, s=.85, col=False)
M.au_mur('banc', 'w', -3.9); M.au_mur('portemanteau', 'w', -3.9, z=1.62); M.au_mur('horloge_mur', 'n', .95 + .3, z=2.05); vestiaires('n', .75, 7, 'Tole grise'); M.meuble('tapis_3', 1.45, -2.4, 0, s=.75); M.au_mur('tableau_noir', 'w', .15, s=.9) if 0 else M.au_mur('cadre_b', 'w', -.25, z=1.4)
M.lampe('lampe_indus', 1.3, -3.6, s=.8); M.lampe('lampe_indus', 1.3, -.8, s=.8); M.lampe('lampe_indus', 4.6, -2.7, s=.8)
# Armoury: rifles on the walls, crates of ammunition, the bench where one cleans the weapons
M.r = arm
ratelier('n', -4.65, .75, 6); ratelier('n', -3.25, .75, 6); ratelier('n', -1.85, .75, 6)
M.au_mur('rayon_c', 'e', -4.25, s=(.98, .9, .95)); M.au_mur('rack', 'w', 0.45 + .1); M.au_mur('etabli', 'w', -2.45)
for n, y, z, s, t in (('caisse_a', -4.85, .62, .9, 0), ('boite_outils', -4.1, .62, 1., 0), ('casier_b', -3.55, .62, .85, 0), ('caisse_a', -4.75, 1.04, .7, 5), ('caisse_a', -3.7, 1.255, .85, 0), ('carton', -4.7, 1.665, .8, 0), ('boite_outils', -4.2 + .5, .29, .9, 0)): M.au_mur(n, 'e', y, z=z, s=s, e=.12, col=False, tourne=t)
for n, y, z, s in (('boite_outils', .3, .43, 1.), ('casier_b', .75, .43, .8), ('caisse_a', .55, .92, .9), ('casier_b', .35, 1.41, .8), ('bidon', .8, 1.41, .8)): M.au_mur(n, 'w', y, z=z, s=s, e=.12, col=False)
M.meuble('caisse_mil', -3.0, -2.9, 92); M.meuble('caisse_mil', -2.0, -2.95, 270) if 0 else M.meuble('caisse_b', -2.05, -3.1, 90); M.meuble('caisse_b', -2.05, -3.1, 86, z=.46, col=False); M.meuble('boite_outils', -2.05, -2.95, 100, z=.92, col=False); M.au_mur('caisse_mil', 's', -4.5); M.au_mur('fut', 's', -3.0, s=.95); M.au_mur('caisse_b', 'e', .5); M.au_mur('caisse_a', 'e', .5, z=.46, e=.05, col=False)
M.lampe('lampe_indus', -3.1, -3.6, s=.8); M.lampe('lampe_indus', -3.1, -.6, s=.8)
# Mess: long tables, the kitchen of the canteen behind the stairs
M.r = nor
for x in (-4.75, -2.55):
    M.meuble('table_e', x + .02, 2.9, 0) if x > -4 else M.meuble('table_e', x, 2.9, 0)
    for y in (2.22, 3.58): M.meuble('table_c', x, y, 0, s=(1.02, .52, .80))
for n, x, y in (('marmite', -4.6, 2.95), ('bol', -5.2, 2.8), ('cruche', -2.6, 2.95), ('bol', -2.0, 2.85)): M.meuble(n, x, y, 20, z=.77, s=1.1, col=False)
M.au_mur('cuisine_blanche', 'e', 2.45); M.au_mur('frigo_a', 'e', 3.95 + .1) if 0 else M.au_mur('frigo_b', 's', 2.6 + .1); M.au_mur('marmite', 'e', 2.0, z=.9, e=.25, s=1.3, col=False); M.au_mur('table_d', 'e', 4.6); M.au_mur('casier_b', 'e', 4.4, z=.83, e=.1, s=.85, col=False); M.au_mur('vivres', 'e', 4.95, z=.83, e=.2, col=False); M.au_mur('poubelle', 'n', 3.2, s=.8); M.au_mur('rack', 's', 1.6); M.au_mur('carton', 's', 1.4, z=.92, e=.08, s=.85, col=False); M.au_mur('casier_b', 's', 1.75, z=.43, e=.1, s=.85, col=False); M.au_mur('vivres', 's', 1.6, z=1.41, e=.12, col=False); M.au_mur('horloge_mur', 'w', 2.9, z=2.); M.au_mur('banc', 's', -4.6) if 0 else None
M.au_mur('fut', 'n', -5.3); M.au_mur('caisse_b', 'n', -4.45)
M.lampe('lampe_indus', -3.8, 3.0, s=.8); M.lampe('lampe_indus', .1, 2.9, s=.8); M.lampe('lampe_indus', 4.4, 3.4, s=.8)
# Dormitories
M.r = d1
for y, k in ((-4.7, 0), (-3.0, 1)): lit_camp(-4.74, y, 90, 2, 'Fer', 'Couverture kaki', bool(k))
lit_camp(-1.04, -4.7, 270, 2, 'Fer', 'Couverture kaki'); vestiaires('n', -2.55, 6); M.au_mur('caisse_a', 'w', -1.55) if 0 else None; M.meuble('table_h', -3.05, -3.9, 0, s=1.05); M.meuble('radio', -3.05, -3.9, 10, z=.52, s=.8, col=False); M.meuble('tabouret_a', -2.7, -3.1, 0, s=.8); M.au_mur('portemanteau', 'w', -1.55, z=1.6); M.au_mur('caisse_b', 'w', -1.55); M.au_mur('miroir', 'e', -3.3, z=1.1)
M.lampe('lampe_indus', -2.9, -2.6, s=.8)
M.r = d2
for y, k in ((-4.75, 1), (-3.0, 0)): lit_camp(4.74, y, 270, 2, 'Fer', 'Couverture grise', bool(k))
lit_camp(1.17, -4.75, 90, 2, 'Fer', 'Couverture grise'); vestiaires('n', .35, 5); M.au_mur('caisse_a', 'e', -1.6); M.meuble('table_g', 2.95, -4.7, 90, s=(1, 1.1, 1.3)); M.meuble('chaise_ecole', 2.95, -3.7, 10, s=.92); M.meuble('lampe_tuyau', 2.95, -4.95, 90, z=.69, col=False); M.au_mur('flechettes', 'w', -3.1, z=1.5) if 0 else None; M.au_mur('malle', 's', 2.95, s=.9) if 0 else None
M.lampe('lampe_indus', 2.9, -2.6, s=.8)
M.r = san
for y in (.22, .92): M.au_mur('lavabo', 'w', y)
M.au_mur('toilettes', 'w', 1.92); M.au_mur('toilettes', 'w', 2.76)
for y in (1.45, 2.32): M.box((A + .02, y, E + .12), (-5.40, y + .035, E + 1.95), 'Planches blanches', 'sntb', 'meuble', False); M.box((-5.40, y, E + .12), (-5.063, y + .035, E + 1.95), 'Planches blanches', 'sntb', 'meuble', False); M.box((A, y, E + .12), (-5.02, y + .035, E + 1.95), 'Noir', 'snwet', '', True); M.box((-5.06, y - .01, E), (-5.0, y + .045, E + 1.98), 'Bois peint', layer='meuble', col=False); hublot(-4.9, 1.2)
M.r = foy
M.meuble('tapis_0', 3.9, 2.2, 90, s=.85); M.meuble('canape_c', 3.75, .95, 180, s=.92) if 0 else M.meuble('canape_c', 3.9, 3.3, 0, s=.9); M.meuble('table_basse_b', 3.9, 2.15, 0); M.au_mur('meuble_tv', 's', 4.72, s=(.80, 1, 1)); M.au_mur('tele_a', 's', 4.72, z=.68, col=False); M.meuble('fauteuil_c', 2.15, 2.1, 75, s=.88)
M.meuble('table_b', -.6, 2.0, 0); M.meuble('chaise_c', -.6, 1.15, 180); M.meuble('chaise_c', -1.4, 2.1, 90); M.meuble('chaise_c', .22, 2.1, 270); M.meuble('bol', -.6, 2.0, 0, z=.78, col=False); M.au_mur('biblio_a', 's', 1.55)
for x, z in ((1.3, 1.28), (1.85, .96)): M.au_mur('livres_a', 's', x, z=z, e=.25, col=False)
M.au_mur('flechettes', 's', -.4, z=1.5); M.au_mur('cadre_a', 's', -1.55, z=1.55); M.lampe('plafonnier', -.6, 2.0); M.lampe('plafonnier', 3.9, 1.9)
M.r = coi; M.au_mur('frigo_b', 'w', 5.2); M.au_mur('caisse_b', 's', -4.9)
# The captain
M.r = cap
M.meuble('tapis_4', -2.7, -3.3, 90, s=1.1); M.meuble('bureau_bois', -4.0, -3.45, 90) if 0 else M.meuble('bureau', -3.7, -3.4, 270); M.meuble('fauteuil_b', -4.75, -3.4, 90); M.meuble('chaise_d', -2.4, -2.7, 285, s=.95); M.meuble('chaise_d', -2.4, -4.05, 255, s=.95); M.meuble('lampe_tuyau', -3.75, -4.1, 250, z=.79, col=False); M.meuble('livres_a', -3.5, -2.75, 80, z=.79, s=.8, col=False); M.meuble('buste', -3.55, -4.1, 90, z=.79, s=.6, col=False)
M.au_mur('armoire_c', 'n', -1.35); M.au_mur('livres_a', 'n', -1.6, z=1.25, e=.25, col=False); M.au_mur('cadre_b', 'n', -5.0 + .1, z=1.5) if 0 else M.au_mur('commode_a', 'n', -4.85); M.au_mur('cadre_a', 'n', -4.85, z=1.6, s=1.2); M.au_mur('lampadaire', 'w', -5.35) if 0 else M.au_mur('horloge', 'e', -2.2); M.au_mur('plante_b', 's', -.45, e=.08) if 0 else None
rideau('s', -5.62, -3.37); M.lampe('lustre_c', -2.9, -3.2)
M.r = sal
M.meuble('table_e', 3.0, -3.2, 90, s=(1.1, 1, 1))
for y in (-3.95, -3.2, -2.45): M.meuble('chaise_ecole', 2.15, y, 95, s=.92); M.meuble('chaise_ecole', 3.85, y, 265, s=.92)
M.meuble('tableau_noir', 3.0, -5.2, 180, s=1.1); M.meuble('portable', 3.0, -3.9, 180, z=.77, col=False); M.meuble('livres_a', 2.95, -2.7, 80, z=.77, s=.8, col=False); M.au_mur('etagere_a', 'n', 1.6); M.au_mur('commode_c', 'e', -1.4 - .1) if 0 else None; M.au_mur('caisse_mil', 'e', -1.9 - .2) if 0 else None; M.au_mur('gueridon', 'n', 5.2); M.au_mur('bouilloire', 'n', 5.2, z=.55, e=.12, col=False)
M.lampe('lampe_indus', 3.0, -3.1, s=.8); M.box((3.75 - .72, -.83, G + 1.0), (3.75 + .72, -.80, G + 2.1), 'Bois sombre', layer='meuble', col=False) if 0 else None
M.box((.13, -2.95, G + 1.12), (.155, -1.25, G + 2.22), 'Bois sombre', layer='meuble', col=False); carte(lambda u, v, k: (.158 + k, -2.1 + u, G + 1.67 + v), 1.6, 1.0, 5)
M.r = rad
M.au_mur('table_e', 's', .1, s=(1.25, .85, 1)); M.au_mur('poste_radio', 's', -.6, z=.77, e=.2, s=1.1, col=False); M.au_mur('poste_radio', 's', .55, z=.77, e=.2, col=False); M.au_mur('portable', 's', 0., z=.77, e=.25, col=False); M.meuble('chaise_ecole', -.45, .75, 5, s=.92); M.meuble('chaise_ecole', .55, .8, 350, s=.92); M.au_mur('horloge_mur', 's', .1, z=1.95)
M.meuble('table_a', 4.2, 2.35, 90) if 0 else M.meuble('table_f', 4.4, 2.6, 0, s=(1.3, 1.2, 1)); M.meuble('lanterne', 4.0, 2.7, 0, z=.8, col=False); M.meuble('chaise_c', 4.4, 1.85, 180); M.meuble('chaise_c', 4.3, 3.35, 0); vestiaires('w', -.45, 3); M.au_mur('rack', 's', 2.15 - .1); M.au_mur('casier_b', 's', 1.9, z=.92, e=.1, s=.85, col=False); M.au_mur('boite_outils', 's', 2.25, z=1.41, e=.12, col=False); M.au_mur('carton', 's', 2.0, z=.43, e=.08, s=.85, col=False); M.meuble('table_e', .7, 3.05 - .4, 0, s=(1.05, 1.2, 1)); carte(lambda u, v, k: (.7 + u, 2.65 + v, G + .775 + k), 1.75, .95); M.meuble('lanterne', 1.4, 3.0, 0, z=.775, col=False); M.r = co2; M.meuble('groupe', -5.1, 5.1, 0); M.au_mur('fut', 's', -5.3, s=.95); M.au_mur('bidon', 's', -4.75, e=.1); M.r = sa2; M.au_mur('lavabo', 'w', .3); M.au_mur('toilettes', 'w', 2.5); M.au_mur('baignoire', 'w', 1.15, e=.06) if 0 else M.au_mur('tabouret_a', 'w', 1.05, s=.8); hublot(-4.9, 1.2); M.r = rad
M.lampe('lampe_indus', -2.2, 2.0, s=.8); M.lampe('lampe_indus', 1.2, 2.0, s=.8); M.lampe('lampe_indus', 4.4, 2.5, s=.8, eclaire=True)
bas_de_mur('Bas gris', 1.1, ['corps de garde', 'réfectoire', 'dortoir 1', 'dortoir 2', 'lavabos', 'foyer', 'coin du foyer', 'salle de briefing', 'transmissions', 'lavabos des officiers', 'groupe électrogène'], 'Bois sombre'); bas_de_mur('Lambris', 1.0, ['bureau du capitaine'], 'Bois sombre'); plinthes('Bois sombre'); M.trap += [[2.97, -4.58, 3.63, -1.52, 0.15], [-3.3, -5.78, -2.6, -4.7, 3.15]]; M.fini()          # no chest in the counters nor in the corners one cannot reach
