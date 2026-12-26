# Helpers shared by cloitre and chai (read by exec inside plan.py: everything of atelier.py is there).
import pickle
def vite(C, chemin, tris, **k):
    """A model made lighter once, kept on the disk."""
    if (chemin, tris) in C.OBJ: return chemin
    f = f"{S}/v192/cartes/cache_{os.path.basename(chemin).split('.')[0]}_{tris}{k.get('garde') or ''}.pkl"
    if os.path.exists(f):
        v, mats = pickle.load(open(f, 'rb'))
        for a, b in mats.items(): MAT.setdefault(a, b)
        C.OBJ[(chemin, tris)] = v; return chemin
    v = lit_modele(chemin, tris, k.get('nom'), k.get('m_tex', 1024), k.get('garde')); C.OBJ[(chemin, tris)] = v; t = f + str(os.getpid()); pickle.dump((v, {a: MAT[a] for a, _, _ in v[0]}), open(t, 'wb')); os.replace(t, f); return chemin
def M_(n): return f'{O}/modeles/{n}/{n}.gltf'
def leger(C, nom, x, y, z=0., d=0., t=1., couche='far', c='menu', dur=False, penche=(0, 0)):
    """An object of the game in its light version (far): few triangles, its pictures cost nothing."""
    k = nom + ':' + couche
    if k not in C.OBJ: C.OBJ[k] = lit_objet(nom, couche)
    C.objet(k, x, y, z, d, t, c, dur, penche)
_L = {}
def au_loin(C, nom, x, y, z=0., t=1., n=2, a0=None):
    """A tree far away: n crossed cards with the whole tree (picture of the game: 4 x 2 views)."""
    if nom not in _L: _L[nom] = lit_objet(nom, 'loin')[0][0]
    m, P, U = _L[nom]; q = P.reshape(-1, 3); l = float(q[:, :2].max() - q[:, :2].min()) or 6.; h0, h1 = float(q[:, 2].min()), float(q[:, 2].max()); a0 = C.R.uniform(0, 180) if a0 is None else a0; i0 = C.R.randrange(4)
    for k in range(n):
        a = rad(a0 + k * 180 / n); i = (i0 + k * (2 if n == 2 else 1)) % 4; j = C.R.randrange(2); u0, v0 = i / 4 + .002, j / 2 + .002; C.carte_feuille((x, y, z + h0 * t), V(math.cos(a), math.sin(a), 0), V(0, 0, 1), l * t, (h1 - h0) * t, (u0, v0, u0 + .246, v0 + .496), m)
def _oriente(T, vers):
    """Triangles turned so that they look towards the point given for each."""
    T = np.asarray(T, np.float64); n = np.cross(T[:, 1] - T[:, 0], T[:, 2] - T[:, 0]); d = np.asarray(vers) - T.mean(1); w = (n * d).sum(1) < 0; T[w] = T[w][:, ::-1]; return T
def voussoirs(C, M, u, v, r, eh=.26, sa=.03, mat='bloc', n=9, a0=0., a1=180., ep=None, c='menu', ry=None):
    """Stones of an arch in the plane of a wall: centre u v (height of the springing), inner radius r (ry: rise, if not round). Eight triangles for each stone: its joints are not seen."""
    ep = ep or M['ep']; n |= 1; e = (a1 - a0) / n; g = .006 / r * 57.3; ry = ry or r; o, X, N = [np.array(M[k], np.float64) for k in 'oXN']; P = lambda q, h: o + X * q[0] + np.array([0, 0, q[1]]) + N * h; ce = P((u, v), 0); T, L = [], []
    for i in range(n):
        b0, b1 = rad(a0 + i * e + g), rad(a0 + (i + 1) * e - g); k = eh * (1.18 if i == n // 2 else C.R.uniform(.9, 1.06)); q = -.016; h = ep / 2 + sa * C.R.uniform(.6, 1.25); f = lambda b, s: (u + math.cos(b) * (r + s), v + math.sin(b) * (ry + s)); p = [f(b0, q), f(b0, k), f(b1, k), f(b1, q)]; F, B = [P(z, h) for z in p], [P(z, -h) for z in p]; big = (F[0] + F[2]) / 2
        for t, w in ((F, big + N), (B, big - N * 2 * h - N), ([F[0], F[3], B[3], B[0]], ce), ([F[1], F[2], B[2], B[1]], big * 2 - ce)): T += [[t[0], t[1], t[2]], [t[0], t[2], t[3]]]; L += [w, w]
    C.tri(_oriente(T, L), mat, None, c)
def nervure(C, a, b, z, f, h=.16, l=.24, mat='bloc', n=16, t0=-1., t1=1., c='menu', dessus=0.):
    """A rib of a vault between two points of the floor plan: elliptic, springing at z, rise f, h: its height under the curve, l: its width; t0 t1: the part that is still there."""
    a, b = V(*a, 0), V(*b, 0); L = (b - a).length; X = np.array((b - a) / L); N = np.array([X[1], -X[0], 0]); o = np.array(a); t = np.sin(np.linspace(math.asin(t0), math.asin(t1), n + 1)); y = np.sqrt(np.maximum(0, 1 - t * t)); w = L / 2; P = lambda u, v, s: o + X * u + np.array([0, 0, v]) + N * s * l / 2; hi = [(w + w * p, z + f * q) for p, q in zip(t, y)]; lo = [(w + (w - h) * p, z + (f - h) * q) for p, q in zip(t, y)]; T, D = [], []; ce = P(w, z - .4, 0)
    libre = t0 > -1 or t1 < 1
    for i in range(n):
        for s in (1, -1): q = [P(*lo[i], s), P(*lo[i + 1], s), P(*hi[i + 1], s), P(*hi[i], s)]; T += [[q[0], q[1], q[2]], [q[0], q[2], q[3]]]; D += [q[0] + N * s * 9] * 2
        q = [P(*lo[i], -1), P(*lo[i + 1], -1), P(*lo[i + 1], 1), P(*lo[i], 1)]; T += [[q[0], q[1], q[2]], [q[0], q[2], q[3]]]; D += [ce] * 2
        if libre: q = [P(*hi[i], -1), P(*hi[i + 1], -1), P(*hi[i + 1], 1), P(*hi[i], 1)]; T += [[q[0], q[1], q[2]], [q[0], q[2], q[3]]]; D += [q[0] * 2 - ce] * 2
    for i, k, s in ((0, t0 > -1, -1), (n, t1 < 1, 1)):
        if k: q = [P(*lo[i], -1), P(*lo[i], 1), P(*hi[i], 1), P(*hi[i], -1)]; T += [[q[0], q[1], q[2]], [q[0], q[2], q[3]]]; D += [q[0] + X * s * 9] * 2
    C.tri(_oriente(T, D), mat, None, c)
def rideau(C, a, b, z, n, l=1.1, mat='lierre', t=(.40, .62)):
    """Ivy that hangs like a curtain between two points: n strings, l: how low they go."""
    if mat not in MAT: lierre_matiere()
    R = C.R; a, b = V(*a, z), V(*b, z); d = (b - a); N = V(-d.y, d.x, 0).normalized()
    for _ in range(n):
        p = a.lerp(b, R.random()) + N * R.uniform(-.12, .12); q = l * R.uniform(.35, 1.); h = 0.
        while h < q:
            k = R.uniform(*t); i = R.randrange(4); g = R.uniform(0, 180); X = V(math.cos(rad(g)), math.sin(rad(g)), 0); Y = (V(0, 0, -1) + X * R.uniform(-.2, .2)).normalized(); C.carte_feuille(p + V(R.uniform(-.05, .05), R.uniform(-.05, .05), .1 - h), X, Y, k, k, ((i % 2) * .5 + .004, (i // 2) * .5 + .004, (i % 2) * .5 + .496, (i // 2) * .5 + .496), mat); h += k * .62
def jumelles(C, x, y, z, h, r=.105, axe=0., mat='bloc', e=.25, casse=None, n=8):
    """Two slender columns side by side (axe: direction of the pair, degrees) under one head."""
    d = V(math.cos(rad(axe)), math.sin(rad(axe)), 0); k = V(-d.y, d.x, 0); R_ = C.R; b = rect(-e / 2 - r * 1.65, -r * 1.65, e / 2 + r * 1.65, r * 1.65)
    C.plaque((x, y, z + .035), d, k, b, .07, mat, c='menu', dur=False)
    for i, s in enumerate((-1, 1)):
        p = V(x, y, 0) + d * (s * e / 2); cs = casse[i] if casse else None
        if cs: C.tour(p.x, p.y, z + .06, [(r * 1.5, 0), (r * 1.5, .04), (r * 1.2, .09), (r, .13), (r, cs), (r * .55, cs + .06), (0, cs - .01)], mat, n, c='menu', dur=False)
        else: C.tour(p.x, p.y, z + .06, [(r * 1.5, 0), (r * 1.5, .04), (r * 1.2, .09), (r, .13), (r * .96, h - .38), (r * 1.16, h - .36), (r * 1.16, h - .33), (r, h - .31), (r * 1.25, h - .22), (r * 1.55, h - .15)], mat, n, c='menu', dur=False)
    if not casse: C.plaque((x, y, z + h - .05), d, k, rect(-e / 2 - r * 1.8, -r * 1.75, e / 2 + r * 1.8, r * 1.75), .10, mat, c='menu', dur=False)
    H = max(casse) if casse else h; boite(C, x, y, z, e + r * 2.6, r * 2.4, H, axe)
def boite(C, x, y, z, lx, ly, h, tour=0.):
    """Stops bodies like a box, not seen."""
    q = np.array([(i, j, k) for k in (0, 1) for j in (-.5, .5) for i in (-.5, .5)], np.float64) * [lx, ly, h]; a = rad(tour); M = np.array([[math.cos(a), -math.sin(a), 0], [math.sin(a), math.cos(a), 0], [0, 0, 1]]); q = q @ M.T + [x, y, z]
    C.dur([q[list(k_)] for a_, b_, c_, d_ in ((0, 2, 3, 1), (4, 5, 7, 6), (0, 1, 5, 4), (2, 6, 7, 3), (0, 4, 6, 2), (1, 3, 7, 5)) for k_ in ((a_, b_, c_), (a_, c_, d_))])
def pierres(C, M, cote, n, mat=None, zone=None, t=(.22, .46), sail=.05):
    """Stones that stand a little out of a wall: it is no longer flat."""
    P = (M['poly'] if zone is None else M['poly'].intersection(zone)).buffer(-.10); sg = 1 if cote == 'd' else -1; mat = mat or M['mat']; R = C.R
    if P.is_empty: return
    x0, y0, x1, y1 = P.bounds; k = 0; f = 0; X = M['X']; a = math.degrees(math.atan2(X.y, X.x))
    while k < n and f < n * 8:
        f += 1; u, v = R.uniform(x0, x1), R.uniform(y0, y1)
        if not P.contains(Point(u, v)): continue
        l, h, e = R.uniform(*t), R.uniform(.11, .22), R.uniform(.4, 1.2) * sail; p = M['o'] + X * u + V(0, 0, v) + M['N'] * sg * (M['ep'] / 2 + e / 2 - .02); C.bloc(p, (l, e + .04, h), mat, tour=a + R.uniform(-3, 3), penche=R.uniform(-2, 2), irr=.10); k += 1
def tronc(C, pts, rs, mat, n=12, m=1.2, dur=True, bosses=.06, c='gros', bout=True):
    """A trunk or a branch through points, its radius given at each: one skin without a seam."""
    P = [V(p) for p in pts]; N = len(P); T = [(P[min(i + 1, N - 1)] - P[max(i - 1, 0)]).normalized() for i in range(N)]; w = T[0].cross(V(0, 0, 1)); w = V(1, 0, 0) if w.length < 1e-3 else w.normalized(); A, U = [], []; L = 0.; per = max(1, round(2 * pi * max(rs) / m * 1.2)) if m else 1
    for i in range(N):
        w = (w - T[i] * w.dot(T[i])).normalized(); u = w.cross(T[i]); L += (P[i] - P[i - 1]).length if i else 0; row, ur = [], []
        for j in range(n + 1): a = 2 * pi * (j % n) / n; q = rs[i] * (1 + bosses * math.sin(a * 3 + i * 1.7) + bosses * .7 * math.sin(a * 5 - i * 2.3)); row.append(np.array(P[i] + w * math.cos(a) * q + u * math.sin(a) * q)); ur.append((j / n * per, L / m))
        A.append(row); U.append(ur)
    A, U = np.array(A), np.array(U); f = lambda Q: np.concatenate([np.stack([Q[:-1, :-1], Q[:-1, 1:], Q[1:, 1:]], 2).reshape(-1, 3, Q.shape[-1]), np.stack([Q[:-1, :-1], Q[1:, 1:], Q[1:, :-1]], 2).reshape(-1, 3, Q.shape[-1])]); C.tri(f(A)[:, ::-1], mat, f(U)[:, ::-1], c, dur)
    if bout:
        for i, s in ((0, 1), (-1, -1)): o = np.array(P[i]); C.tri([[o, A[i][j + (s > 0)], A[i][j + (s < 0)]] for j in range(n)], mat, None, c)
def roue(C, x, y, z, r=.55, l=.07, tour=0., couche=0., bois='bois', fer='rouille', n=10):
    """A cart wheel with spokes. tour: around the vertical, couche: leaning (90 = flat on the ground)."""
    M = Matrix.Translation((x, y, z)) @ Matrix.Rotation(rad(tour), 4, 'Z') @ Matrix.Rotation(rad(couche), 4, 'X'); K = 20; f = lambda a, q, e: M @ V(math.cos(a) * q, e, math.sin(a) * q)
    for (r0, r1, m, w) in ((r - .085, r - .012, bois, l), (r - .012, r, fer, l * 1.05)):
        T = []
        for i in range(K):
            a, b = 2 * pi * i / K, 2 * pi * (i + 1) / K; e = w / 2; q = [f(a, r0, -e), f(b, r0, -e), f(b, r1, -e), f(a, r1, -e), f(a, r0, e), f(b, r0, e), f(b, r1, e), f(a, r1, e)]
            T += [[q[0], q[1], q[2]], [q[0], q[2], q[3]], [q[4], q[6], q[5]], [q[4], q[7], q[6]], [q[3], q[2], q[6]], [q[3], q[6], q[7]], [q[0], q[5], q[1]], [q[0], q[4], q[5]]]
        C.tri([[tuple(p) for p in t] for t in T], m, None, 'menu')
    for i in range(n): a = 2 * pi * i / n; C.poutre(f(a, .08, 0), f(a, r - .05, 0), .05, .04, bois, 'menu')
    C.poutre(f(0, 0, -l * 1.4), f(0, 0, l * 1.4), .17, .17, bois, 'menu', roule=20); C.poutre(f(0, 0, -l * 1.5), f(0, 0, l * 1.5), .17, .17, bois, 'menu', roule=65)
def bati(C, P, F, mat, c='gros', dur=True, m=None):
    """Points and faces (each a list of point numbers, seen from outside turning to the left)."""
    P = [np.array(p, np.float64) for p in P]; T = [[P[f[0]], P[f[i]], P[f[i + 1]]] for f in F for i in range(1, len(f) - 1)]; C.tri(T, mat, None, c, dur, m)
def pave(C, x, y, z, lx, ly, h, mat, tour=0., irr=0., c='gros', dur=True, haut=None, penche=0.):
    """A block with a size (a stone, a bench, a tomb), its corners a little worn; haut: material of its top."""
    R = C.R; a = Matrix.Rotation(rad(tour), 3, 'Z') @ Matrix.Rotation(rad(penche), 3, 'X'); q = [np.array(a @ V((i * lx / 2 + R.uniform(-irr, irr)), (j * ly / 2 + R.uniform(-irr, irr)), k * h + (R.uniform(-irr, irr) if k else 0))) + np.array([x, y, z]) for k in (0, 1) for j in (-1, 1) for i in (-1, 1)]
    g = lambda F: [[q[f[0]], q[f[1]], q[f[2]]] if k == 0 else [q[f[0]], q[f[2]], q[f[3]]] for f in F for k in (0, 1)]; b_ = min(.030, h * .22, lx * .12, ly * .12)
    if b_ < .008: C.tri(g([(0, 1, 5, 4), (2, 6, 7, 3), (0, 4, 6, 2), (1, 3, 7, 5)]), mat, None, c, dur); C.tri(g([(4, 5, 7, 6)]), haut or mat, None, c, dur); return
    if dur: C.dur(g([(0, 1, 5, 4), (2, 6, 7, 3), (0, 4, 6, 2), (1, 3, 7, 5), (4, 5, 7, 6)]))
    ce = sum(q[4:]) / 4; W_ = [q[k] - np.array([0, 0, b_ * R.uniform(.6, 1.3)]) for k in range(4, 8)]; I_ = []                 # a worn edge all round: it takes the light
    for k in range(4, 8): v = q[k] - ce; a1 = np.array(a @ V(1, 0, 0)); a2 = np.array(a @ V(0, 1, 0)); e = b_ * R.uniform(.7, 1.35); I_.append(q[k] - a1 * np.sign(v @ a1) * e - a2 * np.sign(v @ a2) * e)
    p = q[:4] + W_ + I_; g2 = lambda F: [[p[f[0]], p[f[1]], p[f[2]]] if k == 0 else [p[f[0]], p[f[2]], p[f[3]]] for f in F for k in (0, 1)]
    C.tri(g2([(0, 1, 5, 4), (2, 6, 7, 3), (0, 4, 6, 2), (1, 3, 7, 5), (4, 5, 9, 8), (6, 10, 11, 7), (4, 8, 10, 6), (5, 7, 11, 9)]), mat, None, c); C.tri(g2([(8, 9, 11, 10)]), haut or mat, None, c)
# ---------- lighter: pictures and torn edges ----------
def image_l(n, suf, taille, q, gris=None):
    """A picture of a texture, lighter than the standard one (made once)."""
    o = f"esct_{n}{'_g%d' % (gris * 10) if gris else ''}{suf}_{taille}q{q}.webp"; f = f'{IM}/{o}'
    if os.path.exists(f): return o
    b, e = cherche(n); src = f'{b}{suf}{e}'
    if not os.path.exists(src): return None
    i = Image.open(src).convert('RGB').resize((taille, taille), Image.LANCZOS)
    if gris: a = np.asarray(i).astype(np.float32); l = a.mean(2, keepdims=True); i = Image.fromarray(np.clip(a * (1 - gris) + l * gris, 0, 255).astype(np.uint8))
    t = f + f'.{os.getpid()}'; i.save(t, 'WEBP', quality=q, method=5); os.replace(t, f); return o
def mat_l(nom, tex, m, teinte=(1, 1, 1), gris=None, td=1024, qd=74, tn=768, qn=74, arm=True, **k):
    matiere(nom, None, m, teinte, jeu=image_l(tex, '_d', td, qd, gris), relief_jeu=image_l(tex, '_n', tn, qn) if tn else None, arm_jeu=image_l(tex, '_a', 384, 70) if arm else None, **k)
def mat_j(nom, tex, m, teinte=(1, 1, 1), arm=False, relief_de=None, **k):
    """A picture the game already has: costs nothing."""
    matiere(nom, None, m, teinte, jeu=tex + '_d.webp', relief_jeu=(relief_de or tex) + '_n.webp' if relief_de != '' else None, arm_jeu=tex + '_a.webp' if arm else None, **k)
def dechire_large(C, pas=.27, rangs=2):
    """Torn edges with fewer points."""
    import inspect, textwrap, types
    s = textwrap.dedent(inspect.getsource(type(C).plaque)).replace('l.segmentize(.16)', f'l.segmentize({pas})').replace('min(4, round(ep / .16))', f'min({rangs}, round(ep / .16))'); d = {}; exec(compile(s, 'plaque_l', 'exec'), globals(), d); C.plaque = types.MethodType(d['plaque'], C)
def grille(C, x, y, z, l, h, tour=0., mat='rouille', pas=.13, arc_=.35):
    """One leaf of an iron gate, hinged at x y: bars with points, two rails, scrolls left out."""
    d = V(math.cos(rad(tour)), math.sin(rad(tour)), 0); o = V(x, y, z); up = V(0, 0, 1); n = int(l / pas); H = lambda u: h + arc_ * math.sin(pi * .5 * u / l)
    for a, b in ((.18, .18), (h * .52, h * .52), (h * .60, h * .60)): C.poutre(o + up * a, o + d * l + up * b, .035, .05, mat, 'menu')
    for i in range(n + 1):
        u = l * i / n; e = .045 if i in (0, n) else .022; C.poutre(o + d * u + up * .06, o + d * u + up * H(u), e, e, mat, 'menu')
        if 0 < i < n: p = o + d * u + up * H(u); C.poutre(p, p + up * .13, .045, .012, mat, 'menu', roule=0)
    for i in range(6): a, b = l * i / 6, l * (i + 1) / 6; C.poutre(o + d * a + up * (H(a) - .10), o + d * b + up * (H(b) - .10), .03, .045, mat, 'menu')
def enduit_simple(C, tol=.022):
    import inspect, textwrap, types
    s = textwrap.dedent(inspect.getsource(type(C).enduit)).replace("if p.area > .03])", f"if p.area > .03]).simplify({tol})"); d = {}; exec(compile(s, 'enduit_l', 'exec'), globals(), d); C.enduit = types.MethodType(d['enduit'], C)
def berceau(C, x0, y0, x1, y1, z, f, mat, n=16, trous=None, pas=1.0, c='gros', revers=None, lunettes=()):
    """A barrel vault along x whose picture is not stretched (laid along the curve)."""
    w = (y1 - y0) / 2; cy = (y0 + y1) / 2; t = np.sin(np.linspace(-pi / 2, pi / 2, n + 1)); ys = cy + w * t; zs = z + f * np.sqrt(np.maximum(0, 1 - t * t)); L = np.concatenate([[0], np.cumsum(np.hypot(np.diff(ys), np.diff(zs)))]); xs = np.linspace(x0, x1, max(2, int((x1 - x0) / pas)) + 1); T, U = [], []; m = MAT[mat]['m']
    for i in range(len(xs) - 1):
        for j in range(n):
            if trous is not None and trous.contains(Point((xs[i] + xs[i + 1]) / 2, (ys[j] + ys[j + 1]) / 2)): continue
            h_ = lambda a, b: max([zs[b]] + [zl + math.sqrt(max(0., rl * rl - (xs[a] - xl) ** 2)) for xl, zl, rl in lunettes if abs(xs[a] - xl) < rl])      # lunettes: arches that cut into the vault (x, foot, radius)
            p = [(xs[i], ys[j], h_(i, j)), (xs[i + 1], ys[j], h_(i + 1, j)), (xs[i + 1], ys[j + 1], h_(i + 1, j + 1)), (xs[i], ys[j + 1], h_(i, j + 1))]; u = [(xs[i] / m, L[j] / m), (xs[i + 1] / m, L[j] / m), (xs[i + 1] / m, L[j + 1] / m), (xs[i] / m, L[j + 1] / m)]; T += [[p[0], p[2], p[1]], [p[0], p[3], p[2]]]; U += [[u[0], u[2], u[1]], [u[0], u[3], u[2]]]
            if revers is not None and revers.contains(Point((xs[i] + xs[i + 1]) / 2, (ys[j] + ys[j + 1]) / 2)): q = [np.array(k) + [0, 0, .012] for k in p]; T += [[q[0], q[1], q[2]], [q[0], q[2], q[3]]]; U += [[u[0], u[1], u[2]], [u[0], u[2], u[3]]]
    C.tri(T, mat, U, c, True)
def echelle_(C, x, y, z, h, tour=0., penche=12., l=.42, mat='bois'):
    d = V(math.cos(rad(tour)), math.sin(rad(tour)), 0); k = V(-d.y, d.x, 0); up = (V(0, 0, 1) * math.cos(rad(penche)) + k * math.sin(rad(penche))); o = V(x, y, z)
    for s in (-1, 1): C.poutre(o + d * s * l / 2, o + d * s * l * .42 + up * h, .05, .06, mat, 'menu', use=.004)
    for i in range(1, int(h / .29)): C.poutre(o - d * l * .5 + up * i * .29, o + d * l * .5 + up * i * .29, .035, .035, mat, 'menu')
def mur_nu(C, *a, **k):
    """C.mur, but remembers where its two faces are, so that revet() can leave them out under the plaster (else the hidden stone, black in the cooked light, spreads into the holes)."""
    av = {q: len(v) for q, v in C.T.items()}; M = C.mur(*a, **k); M['av'] = av; M['ap'] = {q: len(v) for q, v in C.T.items()}; return M
def revet(C, M, cote, *a, **k):
    """C.enduit on a wall made by mur_nu, and the stone under it taken away. Several coats on the same side: give a list of (args, kwargs)."""
    couches = a[0] if a and isinstance(a[0], list) else [(a, k)]; Q = unary_union([C.enduit(M, cote, *x, **y) for x, y in couches]).buffer(-.05); sg = 1 if cote == 'd' else -1; o, N, X = [np.array(M[q], np.float64) for q in 'oNX']; pl = o + N * sg * M['ep'] / 2; key = None
    for q, v in list(C.T.items()):
        i0, i1 = M['av'].get(q, 0), M['ap'].get(q, 0)
        for i in range(i0, i1):
            P, U = v[i]; d = np.abs((P.reshape(-1, 3) - pl) @ N).max() if len(P) else 9
            if d < 2e-3: key = q; v[i] = (P[:0], U[:0])
    if key is None: return Q
    m = MAT[key[1]]['m']
    for p in polys(M['poly'].difference(Q)):
        if p.area < 2e-3: continue
        t = triangule(p)
        if len(t): t = t if sg > 0 else t[:, ::-1]; C.tri(pl + t[..., :1] * X + np.array([0, 0, 1.]) * t[..., 1:2], key[1], t / m, key[0])
    return Q
def grains(nom='esct_raisin', n=640):
    """Our own picture of black grapes, drawn by code: colour and relief, it repeats."""
    f = f'{IM}/{nom}_d.webp'
    if not os.path.exists(f):
        K = 512; g = np.random.default_rng(4); H = np.zeros((K, K), np.float32); I = np.zeros((K, K), np.float32) - 1; Y, X = np.mgrid[-19:20, -19:20].astype(np.float32); pts = g.uniform(0, K, (n, 2))
        for _ in range(40):                                  # they push each other apart
            d = pts[:, None] - pts[None]; d -= np.round(d / K) * K; r = np.linalg.norm(d, axis=2) + np.eye(n) * 99; w = np.clip(23 - r, 0, 9)[..., None] * d / r[..., None]; pts = (pts + w.sum(1) * .25) % K
        for k, (y, x) in enumerate(pts):
            r = g.uniform(11.5, 15.5); z = g.uniform(0, 7); y0, x0 = int(y), int(x); h = np.sqrt(np.maximum(0, r * r - (Y - (y - y0)) ** 2 - (X - (x - x0)) ** 2)); iy, ix = (np.arange(y0 - 19, y0 + 20) % K), (np.arange(x0 - 19, x0 + 20) % K); q = np.ix_(iy, ix); v = np.where(h > 0, h + z, 0); m = v > H[q]; a = H[q]; a[m] = v[m]; H[q] = a; b = I[q]; b[m] = k; I[q] = b
        t = g.random(n + 1); c0 = np.array([[34, 18, 46], [46, 20, 48], [26, 18, 42], [62, 24, 44], [40, 30, 62]], np.float32); C_ = c0[(t * 5).astype(int).clip(0, 4)]; col = C_[I.astype(int)]; o = np.clip((H - 3) / 14, 0, 1)[..., None]; fl = np.asarray(Image.fromarray((g.random((64, 64)) * 255).astype(np.uint8)).resize((K, K), Image.BICUBIC)).astype(np.float32)[..., None] / 255; col = col * (.25 + .75 * o) * (1 + .5 * fl) + np.array([46, 50, 74]) * np.clip(fl - .45, 0, 1) * o * .9; col = np.where(I[..., None] < 0, 8, col); Image.fromarray(np.clip(col * 1.25, 0, 255).astype(np.uint8)).save(f, 'WEBP', quality=82, method=5)
        gx, gy = np.roll(H, -1, 1) - np.roll(H, 1, 1), np.roll(H, -1, 0) - np.roll(H, 1, 0); nn = np.stack([-gx * .5, gy * .5, np.ones_like(H)], 2); nn /= np.linalg.norm(nn, axis=2, keepdims=True); Image.fromarray(((nn * .5 + .5) * 255).astype(np.uint8)).save(f'{IM}/{nom}_n.webp', 'WEBP', quality=80, method=5)
    return nom + '_d.webp', nom + '_n.webp'

def tonneau(C, x, y, z=0., d=0., couche=False, t=.90, dur=True, n=12, bois='douves', fer='fonte', cercles=((.05, .82), (.24, .955), (.76, .955), (.95, .82))):
    """A barrel of our own: staves with their belly, six hoops, two sunk heads. t: its length; couche: lying, its axis along d + 90 degrees."""
    R = C.R; r = t * .36; pr = [(r * .80, .0), (r * .90, t * .14), (r * .985, t * .34), (r, t * .5), (r * .985, t * .66), (r * .90, t * .86), (r * .80, t), (r * .73, t), (r * .73, t - .035), (0, t - .035)]; k = MAT[bois]['m']; o = R.uniform(0, 5)
    A = np.linspace(0, 2 * pi, n + 1); q = np.array(pr); L = np.concatenate([[0], np.cumsum(np.hypot(*np.diff(q, axis=0).T))]); P = np.stack([np.cos(A)[None] * q[:, :1], np.sin(A)[None] * q[:, :1], np.repeat(q[:, 1:], n + 1, 1)], 2); U = np.stack([np.repeat((np.arange(n + 1) / n * 2 * pi * r / k * 1.35 + o)[None], len(q), 0), np.repeat(L[:, None] / k * .9, n + 1, 1)], 2)
    f = lambda Q: np.concatenate([np.stack([Q[:-1, :-1], Q[:-1, 1:], Q[1:, 1:]], 2).reshape(-1, 3, Q.shape[-1]), np.stack([Q[:-1, :-1], Q[1:, 1:], Q[1:, :-1]], 2).reshape(-1, 3, Q.shape[-1])]); T, V_ = [f(P)], [f(U)]
    if couche: b = np.array([[0, 0, .035]] * 1 + [[math.cos(a) * r * .80, math.sin(a) * r * .80, .012] for a in A]); T.append(np.array([[b[0], b[i + 2], b[i + 1]] for i in range(n)])); V_.append(T[-1][..., :2] / k + o)
    H = []
    for h, e in cercles:
        a0, a1 = r * e + .004, r * e + .012; p = np.array([(a0 - .006, t * h - .027), (a1, t * h), (a0 - .006, t * h + .027)]); H.append(f(np.stack([np.cos(A)[None] * p[:, :1], np.sin(A)[None] * p[:, :1], np.repeat(p[:, 1:], n + 1, 1)], 2)))
    M = np.array(Matrix.Rotation(rad(d), 3, 'Z') @ (Matrix.Rotation(rad(90), 3, 'X') @ Matrix.Rotation(rad(R.uniform(0, 360)), 3, 'Z') if couche else Matrix.Rotation(rad(R.uniform(0, 360)), 3, 'Z'))); c = np.array([0, 0, t / 2 if couche else 0]); w = np.array([x, y, z + (r if couche else 0)]); g = lambda Q: (Q - c) @ M.T + w
    C.tri(g(np.concatenate(T)), bois, np.concatenate(V_), 'menu'); C.tri(g(np.concatenate(H)), fer, None, 'menu')
    if dur: boite(C, x, y, z, r * 1.7 if couche else r * 1.85, t if couche else r * 1.85, r * 2 if couche else t, d)
def buches(C, x, y, z, l=3., h=1.05, d=0., prof=.75, ecorce='bois', coupe='planches', dur=True):
    """Fire wood stacked between two stakes: l along d."""
    R = C.R; M = np.array(Matrix.Rotation(rad(d), 3, 'Z')); w = np.array([x, y, z]); n = 7; T, B, U, AX, BX = [], [], [], [], []; k = 0; v = .09; g = lambda p: np.array(p) @ M.T + w; m = MAT[ecorce]['m']
    while v < h:
        u = -l / 2 + (.09 if k % 2 else .0) + R.uniform(0, .05)
        while u < l / 2:
            r = R.uniform(.062, .098); a0 = R.uniform(0, 6); e = [R.uniform(-.05, .05) for _ in range(2)]; c = [[(u + math.cos(a0 + 2 * pi * i / n) * r * (1 + .12 * math.sin(i * 2.1 + a0)), s * prof / 2 + e[j], v + math.sin(a0 + 2 * pi * i / n) * r) for i in range(n)] for j, s in enumerate((-1, 1))]; o = R.uniform(0, 5)
            for i in range(n): j = (i + 1) % n; T += [[g(c[0][i]), g(c[0][j]), g(c[1][j])], [g(c[0][i]), g(c[1][j]), g(c[1][i])]]; AX += [g((u, 0, v))] * 2; q0, q1 = i / n * .5 + o, (i + 1) / n * .5 + o; U += [[(0, q0), (0, q1), (prof / m, q1)], [(0, q0), (prof / m, q1), (prof / m, q0)]]
            for j in (0, 1): B += [[g(c[j][0]), g(c[j][i]), g(c[j][i + 1])] for i in range(1, n - 1)]; BX += [g((u, 0, v))] * (n - 2)
            u += r * 2 + .012
        v += .145; k += 1
    def dehors(T, ce, U=None):
        T = np.array(T); n_ = np.cross(T[:, 1] - T[:, 0], T[:, 2] - T[:, 0]); w_ = (n_ * (T.mean(1) - np.array(ce))).sum(1) < 0; T[w_] = T[w_][:, ::-1]
        if U is None: return T, None
        U = np.array(U); U[w_] = U[w_][:, ::-1]; return T, U
    T, U = dehors(T, AX, U); C.tri(T, ecorce, U, 'menu'); C.tri(dehors(B, BX)[0], coupe, None, 'menu')
    for s in (-1, 1): p = V(*g((s * (l / 2 + .10), 0, 0))); C.poutre(p, p + V(0, 0, h + .22), .075, .075, ecorce, 'menu', use=.005)
    if dur: boite(C, x, y, z, l + .2, prof, h + .02, d)

def gisant(C, x, y, z=0., tour=0., l=1.9, w=.8, mat='bloc', dur=True):
    """A stone coffin: plinth, chest with a sunk panel on each side, a coped lid with a cross in relief. Its long side along y."""
    M = Matrix.Rotation(rad(tour), 3, 'Z'); P = lambda u, v, h: V(x, y, z) + M @ V(u, v, h); X, Y = M @ V(1, 0, 0), M @ V(0, 1, 0)
    pave(C, x, y, z, w + .10, l + .10, .14, mat, tour, .010, dur=False); pave(C, x, y, z + .14, w - .06, l - .06, .52, mat, tour, .006, dur=False)
    for s in (-1, 1):
        fr = rect(-l / 2 + .05, .17, l / 2 - .05, .64).difference(unary_union([rect(-l / 2 + .05 + i * (l - .1) / 3 + .055, .225, -l / 2 + .05 + (i + 1) * (l - .1) / 3 - .055, .585) for i in range(3)])); C.plaque(P(s * (w / 2 - .02), 0, 0), Y * s, (0, 0, 1), fr, .05, mat, '', mat, 'menu', False)
    h0, h1, a, b = .66, .76, w / 2 + .04, l / 2 + .04; hh = .95; q = [P(-a, -b, h0), P(a, -b, h0), P(a, b, h0), P(-a, b, h0), P(-a, -b, h1), P(a, -b, h1), P(a, b, h1), P(-a, b, h1), P(-.05, -b + .22, hh), P(.05, -b + .22, hh), P(.05, b - .22, hh), P(-.05, b - .22, hh)]; q = [tuple(k) for k in q]
    F = [(0, 1, 5, 4), (1, 2, 6, 5), (2, 3, 7, 6), (3, 0, 4, 7), (4, 5, 9, 8), (5, 6, 10, 9), (6, 7, 11, 10), (7, 4, 8, 11), (8, 9, 10, 11)]; C.tri([[q[f[0]], q[f[1]], q[f[2]]] if k == 0 else [q[f[0]], q[f[2]], q[f[3]]] for f in F for k in (0, 1)], mat, None, 'gros')
    C.plaque(P(0, 0, hh + .012), X, Y, unary_union([rect(-.045, -b + .24, .045, b - .24), rect(-.21, b - .72, .21, b - .62)]), .05, mat, '', mat, 'menu', False)
    if dur: boite(C, x, y, z, w + .06, l + .06, .92, tour)
def chapiteau(C, x, y, z, r=.42, h=.62, tour=0., couche=False, mat='bloc', dur=True):
    """A carved head of a column left on the ground: drum, bell with eight leaves that curl, square slab."""
    M = np.array(Matrix.Rotation(rad(tour), 3, 'Z') @ (Matrix.Rotation(rad(97), 3, 'X') if couche else Matrix.Rotation(rad(3), 3, 'X'))); o = np.array([x, y, z + (r * 1.12 if couche else 0)]); g = lambda p: np.asarray(p, np.float64) @ M.T + o
    N = 16; A = np.linspace(0, 2 * pi, N + 1); q = np.array([(r * .80, 0), (r * .80, h * .16), (r * .88, h * .19), (r * .88, h * .24), (r * .78, h * .28), (r * .84, h * .55), (r * 1.06, h * .78), (r * 1.12, h * .80)]); T = []
    P = np.stack([np.cos(A)[None] * q[:, :1], np.sin(A)[None] * q[:, :1], np.repeat(q[:, 1:], N + 1, 1)], 2); T.append(np.concatenate([np.stack([P[:-1, :-1], P[:-1, 1:], P[1:, 1:]], 2).reshape(-1, 3, 3), np.stack([P[:-1, :-1], P[1:, 1:], P[1:, :-1]], 2).reshape(-1, 3, 3)])); T.append(np.array([[(0, 0, 0), P[0, i + 1], P[0, i]] for i in range(N)]))
    for k in range(8):                                       # leaves
        a = k * pi / 4 + pi / 8; ca, sa = math.cos(a), math.sin(a); f = lambda u, d, v: (ca * d - sa * u, sa * d + ca * u, v); w = r * .27; L = [(w * .9, r * .82, h * .28), (w, r * .95, h * .50), (w * .8, r * 1.13, h * .70), (w * .42, r * 1.24, h * .73), (.02, r * 1.20, h * .64)]
        for (w0, d0, v0), (w1, d1, v1) in zip(L, L[1:]): q0, q1, q2, q3, m0, m1 = f(-w0, d0, v0), f(w0, d0, v0), f(w1, d1, v1), f(-w1, d1, v1), f(0, d0 + .035, v0), f(0, d1 + .035, v1); T.append(np.array([[q0, m0, m1], [q0, m1, q3], [m0, q1, q2], [m0, q2, m1]]))
    C.tri(g(np.concatenate(T)), mat, None, 'menu'); s = r * 1.16; b = np.array([(i * s, j * s, h * v) for v in (.80, 1.) for j in (-1, 1) for i in (-1, 1)]); C.tri(g(np.array([b[list(k)] for f_ in ((0, 2, 3, 1), (4, 5, 7, 6), (0, 1, 5, 4), (2, 6, 7, 3), (0, 4, 6, 2), (1, 3, 7, 5)) for k in ((f_[0], f_[1], f_[2]), (f_[0], f_[2], f_[3]))])), mat, None, 'menu')
    if dur: boite(C, x, y, z, r * 2.2, r * 2.2 if not couche else h, h if not couche else r * 2.2, tour)
