"""Big new places of MONTAMBRE 2 (V2.7): what the castle, the stadium and the buildings share, on top of v26/lieux/outils/base26.py (nothing changed there).
Stone walls with arches, polygonal towers, spiral stairs, slate roofs, wooden things, pieces of the game (garni). x east, y north, z up."""
import sys
sys.path.insert(0, "/tmp/claude-0/s/676820219990/scratchpad/v26/lieux/outils")
from base26 import *
import batir as b
MO, PI, AR, SE, TU, HE, HE2, GV, RO, EN, FEU = "ind_moellon", "kit_pierre_taille", "ind_ardoise", "ind_seuil", "ind_tuile", "ind_herbe", "ind_herbe2", "ind_gravier", "ind_roche", "ind_enduit", "ind_feuille_wire"
NEUF = {MO: ("kit_moellon", 2), "ind_pierre": ("kit_pierre_taille", 2), AR: ("kit_ardoise", 2), SE: ("kit_pierre_seuil", 1.4), TU: ("kit_tuile", 2)}
for m, (i, k) in NEUF.items(): b.MATS[m] = dict(couleur=i + "_col.webp", relief=i + "_nor.webp", rugosite_metal=i + "_arm.webp", rugosite=.9, metal=0., verre=False); COTE[m] = k
for m, i, k in ((HE, "nat_sol0", 4), (HE2, "piste_herbe", 4), (GV, "nat_sol7", 4), (RO, "nat_sol6", 5), (FEU, "nat_herbes_feuilles", 1), ("ind_cailloux", "nat_sol8", 3)): b.MATS[m] = dict(couleur=i + ".webp", rugosite=.95, metal=0., verre=False); COTE[m] = k
COTE[PI] = 2; ACTIFS = json.load(open(ICI + "/actifs.json")); _dim = {}
def fini(f):
    """Names of the pictures of stone put in the names of this pack; the ground outside for the shade."""
    def g(B):
        f(B); T = {}
        for (l, m), v in B.T.items(): T.setdefault((l, "ind_pierre" if m == PI else m), []).extend(v)
        for q, v in T.items():                            # faces without surface are thrown away
            A = np.concatenate(v); s_ = np.linalg.norm(np.cross(A[:, 1, :3] - A[:, 0, :3], A[:, 2, :3] - A[:, 0, :3]), axis=1); T[q] = [A[s_ > 2e-6]]
        B.T = {q: v for q, v in T.items() if len(v[0])}
    return g
import inspect, kiti as _k, textwrap
_s = textwrap.dedent(inspect.getsource(_k.Kit.nappe)); _v = "*[v for q in cuts for v in q if bas < v < H]})"; assert _v in _s
_w = "if any(q[0] < v < q[1] for q in cuts): continue"; assert _w in _s
_s = _s.replace(_v, _v[:-2] + ", *[v for q in trous if s.pres and (s.vis or q[0] <= b + .01 and q[1] >= a - .01) for v in (q[2], q[3]) if bas < v < H], *[v for q in s.vis for v in q if bas < v < H]})").replace(_w, _w + "\n            if envers and s.vis and not any(q[0] < v < q[1] for q in s.vis): continue")
_h = "h = haut if callable(haut)"; assert _h in _s; _s = _s.replace(_h, "pas = max(pas, 4.) if s.vis else pas; " + _h, 1); exec(_s, _k.__dict__); Kit.vis = ()                      # vis: heights (low, high) of the storeys one walks in; the inside of the others is not drawn
Kit.nappe = _k.__dict__["nappe"]   # the columns beside an opening are cut at the same heights: no more bands of shade
# ---------- pieces of the game ----------
def dim(n):
    if n not in _dim: ps = ACTIFS[n][0]["parts"]["near"]; _dim[n] = [min(p["mn"][i] for p in ps) for i in range(3)] + [max(p["mn"][i] + p["sz"][i] for p in ps) for i in range(3)]
    return _dim[n]
MEUB = []                                                # every piece of furniture: name, middle, half sizes, angle, against a wall or not
def note(B, nom, x, y, z, a, w, d, mur=True): B.pres and MEUB.append((nom, round(x, 2), round(y, 2), round(z, 2), a, round(w, 2), round(d, 2), mur))
CLAIRS = {f'd_tapis_{a}': f'd_tapis_{b}' for a, b in ((0, 9), (3, 6), (15, 12), (4, 14), (1, 2), (16, 5), (17, 8), (11, 13))}      # the dark red and black rugs turn violet in the light of the sky: the light ones of the same size instead
def garni(B, n, x, y, z=0., a=0, s=1., bute=True, sol=True, mur=True):
    """A piece of furniture of the game; its back is at +y when a = 0."""
    if not B.pres: return
    n = CLAIRS.get(n, n); k = s if isinstance(s, tuple) else (s, s, s); d = dim(n); B.garni.append([n, x, y, z, a, *k])
    if bute: h = max(.3, d[5] * k[2]); r = sols(x, y, z, a); B.bloc(r, d[0] * k[0] + .03, d[3] * k[0] - .03, d[1] * k[1] + .03, d[4] * k[1] - .03, max(0, d[2] * k[2]), h, "xXyYZ"); note(B, n, x, y, z, a, (d[3] - d[0]) * k[0] / 2, (d[4] - d[1]) * k[1] / 2, mur)
# ---------- walls ----------
def arc(B, r, a0, a1, zs, z1, ep, mat, t=0, n=6, front=True, dos=True, mv=PI, l=.26, tv=0, jamb=None, rel=.05):
    """The rounded top of an opening (a0, a1) whose rectangle goes up to z1: spring at zs. Voussoirs and jambs in relief."""
    if B.loin: return
    n = n if B.pres else 3; m, w = (a0 + a1) / 2, (a1 - a0) / 2; h = z1 - zs - .01; A = [math.pi * i / n for i in range(n + 1)]; P = [(m - math.cos(g) * w, zs + math.sin(g) * h) for g in A]
    for p, q in zip(P[:-1], P[1:]):
        B.face(r, [(p[0], p[1]), (q[0], q[1]), (q[0], z1), (p[0], z1)], mat, t); B.face(r, [(p[0], p[1], -ep), (p[0], z1, -ep), (q[0], z1, -ep), (q[0], q[1], -ep)], mat, t); quad(B, [r.p(*p, 0), r.p(*q, 0), r.p(*q, -ep), r.p(*p, -ep)], -r.y if abs(p[0] + q[0] - 2 * m) < .2 else r.x * (m - (p[0] + q[0]) / 2) - r.y * .5, mat, t)
    if not B.pres or not l: return
    for f, on in ((r, front), (R(r.p(0, 0, -ep), -r.x, r.y), dos)):
        if not on: continue
        s_ = 1 if f is r else -1; Q = [(p[0] * s_, p[1]) for p in P][::s_]; c = m * s_; O = [(c - math.cos(g) * (w + l), zs + math.sin(g) * (h + l)) for g in A]
        for i in range(n): B.face(f, [(*Q[i], rel), (*Q[i + 1], rel), (*O[i + 1], rel), (*O[i], rel)], mv, tv, dec=(i * .37, 0)); quad(B, [f.p(*O[i], rel), f.p(*O[i + 1], rel), f.p(*O[i + 1], 0), f.p(*O[i], 0)], f.y + f.x * (O[i][0] - c) * .5, mv, tv)
        zb = jamb if jamb is not None else None
        if zb is not None: [B.boite(f, *q, zb, zs, 0, rel, mv, "xXZ", tv) for q in ((c - w - l, c - w), (c + w, c + w + l))]
def baie(B, r, a0, a1, b0, b1, ep=.05, l=.18, m=PI, t=0, appui=True):
    """A frame of cut stone round a window."""
    if not B.pres: return
    for q in ((a0 - l, a0, b0, b1), (a1, a1 + l, b0, b1), (a0 - l, a1 + l, b1, b1 + l * 1.3)) + (((a0 - l - .05, a1 + l + .05, b0 - .14, b0),) if appui else ()): B.boite(r, *q, 0, ep + (.04 if q[3] == b0 else 0), m, "xXyYZ", t)
def creneaux(B, p0, p1, z, ep=.45, h=1.0, H=1.85, m=MO, me=1.15, cr=.75, base=True, corb=True, sail=0.):
    """A crenellated parapet from p0 to p1 (outside on the right hand), standing on the wall at height z."""
    r, L = repere(p0, p1); n = max(1, round((L - me) / (me + cr))); k = (L - me) / n if n else L; me_ = me
    if base: B.boite(r, 0, L, z - (0 if not corb else .35), z + h, -ep, sail, m, "xXYzZ" if not corb else "xXyYzZ"); B.bloc(r, 0, L, z - .3, z + h, -ep, sail)
    for i in range(n + 1):
        a = i * k; B.boite(r, a, a + me_, z + h, z + H, -ep, sail, m, "xXzZ" if B.pres else "xXYzZ"); B.bloc(r, a, a + me_, z + h, z + H, -ep, sail, "xXYzZ")
        B.pres and B.boite(r, a - .05, a + me_ + .05, z + H, z + H + .12, -ep - .05, sail + .05, SE, "xXyYzZ")
        if i < n and B.pres: B.boite(r, a + me_, a + k, z + h, z + h + .06, -ep - .03, sail + .03, SE, "xXYzZ".replace("xX", ""))
    if corb and B.pres:
        for i in range(int(L / 1.25)): a = (i + .5) * L / int(L / 1.25); B.boite(r, a - .13, a + .13, z - .75, z - .35, 0, sail * .55 + .02, PI, "xXyZ"); 
def facettes(c, ape, n, rot=0.):
    """Corners of the facets of a tower, facet k looking at rot + 360 k / n. Gives {k: (p0, p1)} (outside on the right hand)."""
    R_ = ape / math.cos(math.pi / n); q = lambda g: (c[0] + math.cos(math.radians(g)) * R_, c[1] + math.sin(math.radians(g)) * R_); d = 180. / n; return {k: (q(rot + 360. * k / n - d), q(rot + 360. * k / n + d)) for k in range(n)}
def tour_murs(B, c, ape, ep, z0, z1, n=12, rot=0., ouv={}, sauf=(), me=MO, mi=MO, ti=0, chaine=False, plinthe=None, bandes=()):
    """The walls of a tower with n sides. ouv: {angle: [(width, z0, z1, 'p' door with arch | 'f' window | 's' slit)]}."""
    F = facettes(c, ape, n, rot)
    for k, (p, q) in F.items():
        g = round((rot + 360. * k / n) % 360, 1)
        if g in sauf or k in sauf: continue
        L = math.dist(p, q); O = ouv.get(g, ouv.get(int(g) if g == int(g) else g, [])); T = [(L / 2 - w / 2, L / 2 + w / 2, a, b_) for w, a, b_, _ in O]; r = mur(B, p, q, z0, z1, ep, me, mi, 0, ti, T)
        for (w, a, b_, k_), t in zip(O, T):
            if k_ == "p": arc(B, r, t[0], t[1], b_ - min(.42, w * .4), b_, ep, me, jamb=a); OUV.append((round(w, 2), round(b_ - a, 2)))
            elif k_ == "f": baie(B, r, *t); B.loin or (B.fenetre(r.a(0, 0, -ep * .45), *t, 2, 3, t=SOMBRE, prof=0, casse=0, entr=-1, appui=None, ep=.05), B.bloc(r, *t, -ep * .45 - .02, -ep * .45 + .02, "zZ"))
            elif k_ == "s": B.pres and [B.boite(r, *u, a - .12, b_ + .12, 0, .04, PI, "xXyYZ") for u in ((t[0] - .16, t[0]), (t[1], t[1] + .16))]
        if bandes and B.pres: r2, _ = repere(p, q); e_ = .07 * math.tan(math.pi / n); [B.boite(r2, -e_, L + e_, zz, zz + .22, 0, .07, SE, "yYZ") for zz in bandes]
        if chaine and B.pres: r2, _ = repere(p, q); [B.boite(r2, -.02 if i % 2 else 0, .30 + .16 * (i % 2), zz, min(z1, zz + .48), 0, .03, PI, "xXyYZ") for i, zz in enumerate(np.arange(z0 if plinthe is None else plinthe, z1 - .2, .5)) if i % 2 == 0 or n < 9]
    return F
def couronne(B, c, ape, z, n=12, rot=0., sail=.32, ep=.42, h=.98, H=1.8, cr=.78, sauf=(), m=MO, corb=True):
    """The crown of a tower: corbels, parapet, a gap in the middle of each side."""
    F = facettes(c, ape, n, rot)
    for k, (p, q) in F.items():
        g = round((rot + 360. * k / n) % 360, 1)
        if g in sauf: continue
        r, L = repere(p, q); e = sail * math.tan(math.pi / n); B.boite(r, -e, L + e, z - .30, z + h, sail - ep, sail, m, "yYzZ"); B.bloc(r, -e, L + e, z - .30, z + h, sail - ep, sail, "YyzZ"); a = (L - cr) / 2
        for u0, u1 in ((-e, a), (L - a, L + e)): B.boite(r, u0, u1, z + h, z + H, sail - ep, sail, m, "xXYzZ"); B.bloc(r, u0, u1, z + h, z + H, sail - ep, sail, "xXYzZ"); B.pres and B.boite(r, u0, u1, z + H, z + H + .11, sail - ep - .05, sail + .05, SE, "xXyYzZ")
        if B.pres and corb: [quad(B, [r.p(u + e_, z - .30, 0), r.p(u + e_, z - .30, sail), r.p(u + e_, z - .75, 0)], r.x * (1 if e_ > 0 else -1), PI) for u in np.linspace(L * .12, L * .88, 4) for e_ in (-.11, .11)]; [quad(B, [r.p(u - .11, z - .75, 0), r.p(u + .11, z - .75, 0), r.p(u + .11, z - .30, sail), r.p(u - .11, z - .30, sail)], r.z - r.y, PI) for u in np.linspace(L * .12, L * .88, 4)]
        elif not B.loin: quad(B, [r.p(0, z - .75, 0), r.p(L, z - .75, 0), r.p(L + e, z - .30, sail), r.p(-e, z - .30, sail)], r.z - r.y, m)
def anneau(B, c, ap, z, n=12, rot=0., trou=0., m=SE, ep=.25, mb=None, bute=True, nt=None, bord=False):
    """A floor in a tower, with a round hole in the middle."""
    mb = mb or m; Re = ap / math.cos(math.pi / n); d = 180. / n; A = [math.radians(rot - d + 360. * i / n) for i in range(n + 1)]; p = lambda g, r_, z_: (c[0] + math.cos(g) * r_, c[1] + math.sin(g) * r_, z_)
    for g, k in zip(A[:-1], A[1:]):
        if trou: P = [p(g, trou, z), p(g, Re, z), p(k, Re, z), p(k, trou, z)]
        else: P = [p(g, 0, z), p(g, Re, z), p(k, Re, z)]
        if trou and B.pres: u = (trou + Re) / 2; quad(B, [p(g, trou, z), p(g, u, z), p(k, u, z), p(k, trou, z)], (0, 0, 1), m); quad(B, [p(g, u, z), p(g, Re, z), p(k, Re, z), p(k, u, z)], (0, 0, 1), m)
        else: quad(B, P, (0, 0, 1), m)
        bute and B.bute([tuple(q) for q in P])
        if ep: D = [(q[0], q[1], z - ep) for q in P]; quad(B, D, (0, 0, -1), mb, bute=bute); trou and quad(B, [p(g, trou, z), p(k, trou, z), p(k, trou, z - ep), p(g, trou, z - ep)], (c[0] - P[0][0], c[1] - P[0][1], 0), mb)
def cone_toit(B, c, ape, z, h, n=12, rot=0., deb=.35, m=AR, dessous=True, bute=True, fleche=True):
    """A pointed roof; a slight flare at the eaves."""
    A = facettes(c, ape + deb, n, rot); top = V3(c[0], c[1], z + h)
    for k, (p, q) in A.items():
        P, Q = V3(*p, z), V3(*q, z); f = [.30, .62] if B.pres else []; L = [0.] + f + [1.]
        g = lambda X, u: V3(c[0], c[1], 0) + (X - V3(c[0], c[1], z)) * V3(1, 1, 0) * (1 - u) * (1 - .10 * math.sin(math.pi * u)) + V3(0, 0, z + h * u); no = N3((P + Q) / 2 - V3(c[0], c[1], z)) * h + V3(0, 0, ape)
        for u, v in zip(L[:-1], L[1:]): quad(B, [g(P, u), g(Q, u), g(Q, v), g(P, v)] if v < 1 else [g(P, u), g(Q, u), top], no, m)
        bute and B.bute([tuple(P), tuple(Q), tuple(top)]); dessous and quad(B, [P - V3(0, 0, .02), Q - V3(0, 0, .02), top - V3(0, 0, h * .30)], -no, PL)
        B.pres and B.barre(P, Q, (0, 0, 1), .08, .12, PO, 0, False)
    if fleche and not B.loin: B.tube([top - V3(0, 0, .3), top + V3(0, 0, .25), top + V3(0, 0, 1.3)], [.14, .05, .015], FE, 6)
# ---------- stairs ----------
def colimacon(B, c, r0, r1, L, m=SE, mb=MO, noyau=(0, 1), rampe=None, marche=.18, tn=0, ep=.16):
    """A spiral stair, L: [(angle in degrees, height), …], growing angles; flat between two equal heights. rampe: [(angle, angle)] where the outer edge has a rail."""
    P = lambda g, r_, z: (c[0] + math.cos(math.radians(g)) * r_, c[1] + math.sin(math.radians(g)) * r_, z); K = np.array(L, float); H = lambda g: float(np.interp(g, K[:, 0], K[:, 1])); nn = 8 if B.pres else 5
    B.loin or B.tube([P(0, 0, noyau[0]), P(0, 0, noyau[1])], r0 + .02, PI, nn, tn); rc = max(r0, .46); B.bloc(SOL, c[0] - .30, c[0] + .30, c[1] - .30, c[1] + .30, *noyau, "xXyY")
    for (g0, z0), (g1, z1) in zip(L[:-1], L[1:]):
        pl = abs(z1 - z0) < 1e-6; n = max(1, round((g1 - g0) / 24)) if pl else max(1, round(abs(z1 - z0) / (marche if B.pres else .5)))
        for i in range(n):
            a, b_ = g0 + (g1 - g0) * i / n, g0 + (g1 - g0) * (i + 1) / n; z = z1 if pl else z0 + (z1 - z0) * (i + 1) / n; zp = z if pl else z0 + (z1 - z0) * i / n
            if B.loin: continue
            quad(B, [P(a, r0, z), P(a, r1, z), P(b_, r1, z), P(b_, r0, z)], (0, 0, 1), m); quad(B, [P(a, r0, zp - ep), P(a, r1, zp - ep), P(b_, r1, z - ep), P(b_, r0, z - ep)], (0, 0, -1), mb)
            if not pl: g_ = math.radians(a); quad(B, [P(a, r0, zp - .02), P(a, r1, zp - .02), P(a, r1, z), P(a, r0, z)], (math.sin(g_), -math.cos(g_), 0), m)
            g_ = math.radians((a + b_) / 2); quad(B, [P(a, r1, zp - ep), P(b_, r1, z - ep), P(b_, r1, z), P(a, r1, z)], (math.cos(g_), math.sin(g_), 0), m)
        k = max(1, round((g1 - g0) / 15))
        for i in range(k): a, b_ = g0 + (g1 - g0) * i / k, g0 + (g1 - g0) * (i + 1) / k; za, zb = H(a) if not pl else z0, H(b_) if not pl else z1; Q = [P(a, rc, za), P(a, r1, za), P(b_, r1, zb), P(b_, rc, zb)]; B.bute([Q[0], Q[1], Q[2]]); B.bute([Q[0], Q[2], Q[3]]); D = [(q[0], q[1], q[2] - ep - .05) for q in Q]; B.bute([D[2], D[1], D[0]]); B.bute([D[3], D[2], D[0]])
    for a0, a1 in rampe or ():
        n = max(1, round((a1 - a0) / 15)); G = [a0 + (a1 - a0) * i / n for i in range(n + 1)]; Q = [V3(*P(g, r1 - .04, H(g))) for g in G]; up = V3(0, 0, .98)
        if not B.loin: B.tube([q + up for q in Q], .032, PO, 5); B.pres and [B.tube([q, q + up], .02, FE, 4) for q in Q]; B.pres and B.tube([q + up * .5 for q in Q], .014, FE, 4)
        for p, q in zip(Q[:-1], Q[1:]): B.bute([p, q, q + up, p + up]); B.bute([p + up, q + up, q, p])
def rond_garde(B, c, r_, z, a0, a1, h=.98):
    """A rail round a hole, from the angle a0 to a1."""
    n = max(1, round((a1 - a0) / 20)); Q = [V3(c[0] + math.cos(math.radians(a0 + (a1 - a0) * i / n)) * r_, c[1] + math.sin(math.radians(a0 + (a1 - a0) * i / n)) * r_, z) for i in range(n + 1)]; rambarde(B, Q, h)
def rambarde(B, Q, h=.98, t=0, m=PO, bute=True, pas=1.5):
    """A wooden rail along points."""
    Q = [V3(*q) for q in Q]; up = V3(0, 0, h)
    for p, q in zip(Q[:-1], Q[1:]):
        L = np.linalg.norm(q - p)
        if L < .05: continue
        if not B.loin:
            B.barre(p + up, q + up, (0, 0, 1), .09, .07, m, t, False); B.pres and B.barre(p + up * .52, q + up * .52, (0, 0, 1), .05, .08, m, t, False); k = max(1, round(L / pas)); B.pres and [B.barre(p + (q - p) * i / k, p + (q - p) * i / k + up, (1, 0, 0), .08, .08, m, t, False) for i in range(k + 1)]
        if bute: B.bute([p, q, q + up, p + up]); B.bute([p + up, q + up, q, p])
def marches(B, p0, d, L, H, w, m=SE, mc=MO, plein=True, z0=None, gardes=(0, 0), ep=.22, h_=.18, t=0):
    """A straight flight. p0: middle of the foot; solid down to z0 (stone) or a flight of wood with its underside. gardes: rails left, right."""
    d = N3(V3(d[0], d[1], 0)); g = V3(-d[1], d[0], 0); r = R(p0, d, g); n = max(2, round(H / (h_ if B.pres else .5))); zb = (z0 if z0 is not None else p0[2]) - p0[2]
    if B.loin: quad(B, [r.p(0, -w / 2, 0), r.p(L, -w / 2, H), r.p(L, w / 2, H), r.p(0, w / 2, 0)], (0, 0, 1), m); 
    else:
        for i in range(n):
            x0, x1, z = L * i / n, L * (i + 1) / n, H * (i + 1) / n; zp = H * i / n; quad(B, [r.p(x0, -w / 2, z), r.p(x1, -w / 2, z), r.p(x1, w / 2, z), r.p(x0, w / 2, z)], (0, 0, 1), m, t); quad(B, [r.p(x0, -w / 2, zp), r.p(x0, w / 2, zp), r.p(x0, w / 2, z), r.p(x0, -w / 2, z)], -d, m, t)
            for s_ in (-1, 1): lo0, lo1 = (zb, zb) if plein else (max(zb, zp - ep), max(zb, z - ep)); quad(B, [r.p(x0, s_ * w / 2, lo0), r.p(x1, s_ * w / 2, lo1), r.p(x1, s_ * w / 2, z), r.p(x0, s_ * w / 2, z)], g * s_, mc, t)
        if not plein: quad(B, [r.p(ep * L / H, -w / 2, 0), r.p(L, -w / 2, H - ep), r.p(L, w / 2, H - ep), r.p(ep * L / H, w / 2, 0)], (0, 0, -1), mc, t)
    if plein: quad(B, [r.p(L, -w / 2, zb), r.p(L, w / 2, zb), r.p(L, w / 2, H), r.p(L, -w / 2, H)], d, mc, t, bute=True); [B.bute([r.p(0, s_ * w / 2, zb), r.p(L, s_ * w / 2, zb), r.p(L, s_ * w / 2, H), r.p(0, s_ * w / 2, 0)][::-s_]) for s_ in (-1, 1)]
    else: B.bute([r.p(0, w / 2, -.25), r.p(L, w / 2, H - .25), r.p(L, -w / 2, H - .25), r.p(0, -w / 2, -.25)])
    B.bute([r.p(-.02, -w / 2, 0), r.p(L, -w / 2, H), r.p(L, w / 2, H), r.p(-.02, w / 2, 0)])
    for s_, on in zip((1, -1), gardes): on and rambarde(B, [r.p(.05, s_ * (w / 2 - .06), .05), r.p(L, s_ * (w / 2 - .06), H)], .95)
    RAIDES.append((round(math.degrees(math.atan2(H, L)), 1), w))
def plaque(B, P, z, ep=.2, m=SE, mb=None, bute=True):
    """A flat slab of any convex outline."""
    quad(B, [(*p, z) for p in P], (0, 0, 1), m, bute=bute); ep and quad(B, [(*p, z - ep) for p in P], (0, 0, -1), mb or m, bute=bute)
# ---------- roofs ----------
def toit2(B, x0, x1, y0, y1, he, hf, axe="x", deb=.3, debp=.25, m=AR, ms=PL, bute=True, pas=2.4, faite=True, rives=True):
    """Two slopes over a rectangle; ridge along axe. he: height at the walls, hf: at the ridge."""
    if axe == "x": u0, u1, v0, v1 = x0, x1, y0, y1; f = lambda u, v, z: V3(u, v, z)
    else: u0, u1, v0, v1 = y0, y1, x0, x1; f = lambda u, v, z: V3(v, u, z)
    c = (v0 + v1) / 2; W = (v1 - v0) / 2; k = (hf - he) / W; Lp = (W + deb) * math.hypot(1, k); hb = he - deb * k; U0, U1 = u0 - debp, u1 + debp
    for s_ in (-1, 1):
        e = f(0, 1, 0) * -s_; up = N3(e * 1. + V3(0, 0, k)); x = f(1, 0, 0) * (1 if np.cross(f(1, 0, 0), up)[2] > 0 else -1); o = f(U0 if x @ f(1, 0, 0) > 0 else U1, c + s_ * (W + deb), hb); r = R(o, x, up); L = U1 - U0
        B.nappe(r, 0, L, 0, Lp, m, 0, "plat", rangs=tuple(np.linspace(0, Lp, 3 if B.pres else 2)), pas=pas); B.loin or B.nappe(r, 0, L, 0, Lp, ms, 0, "plat", rangs=(0, Lp / 2), pas=pas, dz=-.14, envers=True)
        if B.pres and rives: B.boite(r, 0, L, -.02, .03, -.15, .03, PO, "xXyZz"); [B.boite(r, *q, 0, Lp, -.16, .04, PO, "xXyZ") for q in ((-.02, .08), (L - .08, L + .02))]
        if bute: B.bute([r.p(0, 0), r.p(L, 0), r.p(L, Lp), r.p(0, Lp)]); B.bute([r.p(0, Lp, -.14), r.p(L, Lp, -.14), r.p(L, 0, -.14), r.p(0, 0, -.14)])
    if faite and not B.loin: a, b_ = f(U0, c, hf + .02), f(U1, c, hf + .02); B.barre(a, b_, (0, 0, 1), .26, .10, SE, 0, True)
def pignon(B, p0, p1, z, h, ep=.5, m=MO, mi=None, bute=True, ti=CREME):
    """The triangle of a gable over a wall p0-p1 (outside on the right hand)."""
    r, L = repere(p0, p1); mi = mi or m; Q = [(0, z), (L, z), (L / 2, z + h)]; H_ = lambda a: z + h * (1 - abs(2 * a / L - 1)) + 1e-4; [B.nappe(r, u, v, z, H_, m_, t_, 'plat', rangs=(z, z + h * .45), pas=1.5, dz=d, envers=e) for u, v in ((0, L / 2), (L / 2, L)) for m_, t_, d, e in (((m, 0, 0., False), (mi, ti, -ep, True)) if not B.loin else ((m, 0, 0., False),))]
    if bute: B.bute([r.p(*q) for q in Q]); B.bute([r.p(*q, -ep) for q in Q][::-1])
    return r
def fermes(B, u, c, W, he, hf, axe="x", s=.17):
    """An open roof truss at the abscissa u: tie beam, rafters, king post, braces."""
    if B.loin: return
    f = (lambda v, z: V3(u, v, z)) if axe == "x" else (lambda v, z: V3(v, u, z)); n = f(0, 0) * 0 + (V3(1, 0, 0) if axe == "x" else V3(0, 1, 0)); q = .22; B.barre(f(c - W, he), f(c + W, he), (0, 0, 1), s, s * 1.3, PO, 0, False); [B.barre(f(c + s_ * W, he - .02), f(c, hf - .28), n, s, s, PO, 0, False) for s_ in (-1, 1)]; B.barre(f(c, he), f(c, hf - .25), n, s, s, PO, 0, False)
    if B.pres: h = (hf - he) * .42; [B.barre(f(c, he + .25), f(c + s_ * W * .5, he + (hf - he) * .5 - .15), n, s * .7, s * .7, PO, 0, False) for s_ in (-1, 1)]
# ---------- light ----------
FLAM = (1.55, 1.12, .62)
def lum(B, x, y, z, f=1., port=8.): B.lampes.append((x, y, z, tuple(v * f for v in FLAM), port, False))
def lanterne(B, x, y, z, haut=None, f=1., port=8.5):
    """An iron lantern on its chain. z: height of the flame."""
    lum(B, x, y, z - .02, f, port)
    if B.loin or B.moyen: return
    haut and B.tube([(x, y, z + .28), (x, y, haut)], .012, FE, 4); B.boite(SOL, x - .10, x + .10, y - .10, y + .10, z - .16, z + .14, LA_, "xXyY"); [B.boite(SOL, x + i * .115 - .012, x + i * .115 + .012, y + j * .115 - .012, y + j * .115 + .012, z - .2, z + .18, FE, "xXyY") for i in (-1, 1) for j in (-1, 1)]; B.boite(SOL, x - .14, x + .14, y - .14, y + .14, z - .22, z - .17, FE, "xXyYzZ"); B.tour((x, y, z + .14), [(.17, 0), (.05, .13), (0, .16)], FE, 4)
def torche(B, r, a, h, f=.9, port=7.5):
    """A torch in its iron ring on a wall."""
    p = r.p(a, h + .25, .26); lum(B, *p, f, port)
    if not B.pres: return
    B.tube([r.p(a, h - .35, .06), r.p(a, h + .12, .20)], [.028, .045], PO, 6); B.boite(r, a - .05, a + .05, h - .22, h - .10, 0, .14, FE, "xXyYZ"); q = r.p(a, h + .12, .20); B.tour(q, [(.055, 0), (.07, .06), (.05, .16), (.0, .30)], LA_, 6)
def lustre(B, x, y, z, haut, rr=.75, f=1.6, port=10.):
    """A wheel of wood with candles."""
    lum(B, x, y, z + .12, f, port)
    if B.loin or B.moyen: return
    A = [math.pi * i / 6 for i in range(13)]; B.tube([(x + math.cos(g) * rr, y + math.sin(g) * rr, z) for g in A], .045, PO, 5); [B.tube([(x - math.cos(g) * rr, y - math.sin(g) * rr, z), (x + math.cos(g) * rr, y + math.sin(g) * rr, z)], .03, PO, 4) for g in (0, math.pi / 2)]; [B.tube([(x + math.cos(g) * rr, y + math.sin(g) * rr, z), (x, y, z + .9)], .008, FE, 3) for g in A[:12:3]]; B.tube([(x, y, z + .9), (x, y, haut)], .012, FE, 4)
    for g in A[:12:2]: p = (x + math.cos(g) * rr, y + math.sin(g) * rr, z + .04); B.tube([p, (p[0], p[1], p[2] + .14)], .022, EN, 5); B.tour((p[0], p[1], p[2] + .14), [(.016, 0), (.02, .03), (0, .09)], LA_, 5)
# ---------- wooden things, drawn light ----------
@M
def banc(B, x, y, z=0., a=0, L=2.1, d=.34, dos=False, h=.45, bute=True, mur=True):
    if B.loin: return
    r = sols(x, y, z, a); B.boite(r, -L / 2, L / 2, -d / 2, d / 2, h - .06, h, PL, "xXyYzZ", fil="x"); [B.boite(r, s_ * (L / 2 - .18) - .04, s_ * (L / 2 - .18) + .04, -d / 2 + .03, d / 2 - .03, 0, h - .06, PO, "xXyY") for s_ in (-1, 1)]
    if dos: B.boite(r, -L / 2, L / 2, d / 2 - .05, d / 2, h, h + .5, PL, "xXyYZ", fil="x")
    if bute: B.bloc(r, -L / 2, L / 2, -d / 2, d / 2, 0, h + (.45 if dos else 0), "xXyYZ"); note(B, "banc", x, y, z, a, L / 2, d / 2, mur)
@M
def grande_table(B, x, y, z=0., a=0, L=3., d=.85, garnie=True, mur=True):
    """A long oak table with trestles, dishes on it."""
    if B.loin: return
    r = sols(x, y, z, a); B.boite(r, -L / 2, L / 2, -d / 2, d / 2, .70, .78, PL, "xXyYzZ", fil="x"); [(B.boite(r, u - .05, u + .05, -d * .36, d * .36, 0, .10, PO, "xXyYZ"), B.boite(r, u - .05, u + .05, -.12, .12, .10, .70, PO, "xXyY")) for u in (-L / 2 + .4, L / 2 - .4)]; B.pres and B.barre(r.p(-L / 2 + .4, 0, .32), r.p(L / 2 - .4, 0, .32), (0, 0, 1), .06, .10, PO, 0, False); B.bloc(r, -L / 2, L / 2, -d / 2, d / 2, 0, .78, "xXyYZ"); note(B, "grande table", x, y, z, a, L / 2, d / 2, mur)
    if garnie and B.pres:
        q = B.loc((x, y, z))
        for i in range(int(L / .62)): u = -L / 2 + .35 + i * .62; B.tour(r.p(u, -.18, .78), [(.05, .0), (.13, .02), (.135, .03), (0, .012)], ON if 0 else SE, 8); q.random() < .7 and B.tour(r.p(u + .2, -.05, .78), [(.035, 0), (.045, .11), (.03, .11), (.025, .03), (0, .03)], ON, 6)
        B.tour(r.p(.1, .12, .78), [(.07, 0), (.11, .08), (.05, .20), (.06, .25), (0, .25)], TU, 8)
@M
def tonneau(B, x, y, z=0., t=0, couche_=False, a=0, k=1., mur=True):
    if B.loin: return
    P_ = [(.24, 0), (.31, .28), (.31, .62), (.24, .9), (.22, .87), (0, .87)]; C = [(.255, .06), (.285, .17)], [(.305, .70), (.262, .84)]
    if couche_:
        g = math.radians(a); d = V3(math.cos(g), math.sin(g), 0); o = V3(x, y, z + .34 * k) - d * .45 * k; B.tube([o + d * h * k for _, h in P_[:4]], [r_ * k for r_, _ in P_[:4]], PL, 10 if B.pres else 6, 0, bouts=True); B.pres and [B.tube([o + d * c[0][1] * k, o + d * c[1][1] * k], [c[0][0] * k + .01, c[1][0] * k + .01], FE, 10) for c in C]; B.bloc(sols(x, y, z, a), -.45 * k, .45 * k, -.31 * k, .31 * k, 0, .66 * k, "xXyYZ"); note(B, "tonneau", x, y, z, a, .45 * k, .31 * k, mur); return
    B.tour((x, y, z), [(r_ * k, h * k) for r_, h in P_], PL, 11 if B.pres else 6, 0); B.pres and [B.tour((x, y, z), [(c[0][0] * k + .008, c[0][1] * k), (c[1][0] * k + .008, c[1][1] * k)], FE, 11) for c in C]; B.bloc(SOL, x - .27 * k, x + .27 * k, y - .27 * k, y + .27 * k, z, z + .88 * k, "xXyYZ"); note(B, "tonneau", x, y, z, 0, .3 * k, .3 * k, mur)
@M
def foin(B, x, y, z=0., a=0, n=1):
    """Bales of straw (sandy ground picture, tinted)."""
    if B.loin: return
    r = sols(x, y, z, a)
    for i in range(n): B.boite(r, -.5 + .06 * (i % 2), .5 + .06 * (i % 2), -.28, .28, i * .45, i * .45 + .44, TI, "xXyYZ", OCRE); B.pres and [B.boite(r, u - .012 + .06 * (i % 2), u + .012 + .06 * (i % 2), -.285, .285, i * .45, i * .45 + .446, PO, "yYZ") for u in (-.25, .25)]
    B.bloc(r, -.5, .5, -.28, .28, 0, n * .45, "xXyYZ"); note(B, "foin", x, y, z, a, .5, .28)
def banniere(B, r, x, y0, y1, w=.8, t=ROUGE, t2=CREME, motif=0, dz=.05):
    """A hanging cloth with a device of our own: chevron, tower, wavy band."""
    if B.loin: return
    a, b_ = x - w / 2, x + w / 2; B.face(r, [(a, y0 + w * .3, dz), (x, y0, dz), (b_, y0 + w * .3, dz), (b_, y1, dz), (a, y1, dz)], TI, t)
    if not B.pres: return
    B.barre(r.p(a - .08, y1, dz), r.p(b_ + .08, y1, dz), r.z, .04, .04, PO, 0, True); e = dz + .006; c = (y0 + y1) / 2 + .1; k = w * .30
    if motif == 0: [B.face(r, P, TI, t2) for P in ([(a, c - k * .4, e), (x, c + k * .6, e), (x, c + k * 1.2, e), (a, c + k * .2, e)], [(x, c + k * .6, e), (b_, c - k * .4, e), (b_, c + k * .2, e), (x, c + k * 1.2, e)])]
    elif motif == 1: [B.face(r, [(x + u0 * k, c + v0 * k, e), (x + u1 * k, c + v0 * k, e), (x + u1 * k, c + v1 * k, e), (x + u0 * k, c + v1 * k, e)], TI, t2) for u0, u1, v0, v1 in ((-.5, -.2, -1.2, -.4), (.2, .5, -1.2, -.4), (-.5, .5, -.4, .7), (-.62, -.3, .7, 1.1), (-.16, .16, .7, 1.1), (.3, .62, .7, 1.1))]
    else: [B.face(r, [(x - w / 2 + w * i / 4, c + .10 * (i % 2) + o, e), (x - w / 2 + w * (i + 1) / 4, c + .10 * ((i + 1) % 2) + o, e), (x - w / 2 + w * (i + 1) / 4, c + .14 + .10 * ((i + 1) % 2) + o, e), (x - w / 2 + w * i / 4, c + .14 + .10 * (i % 2) + o, e)], TI, t2) for i in range(4) for o in (-.25, .1)]
def ecu(B, r, x, y, w=.5, t=BLEU, t2=CREME):
    """A shield with two crossed poles."""
    if not B.pres: return
    [B.barre(r.p(x - s_ * w * .9, y - w * .9, .03), r.p(x + s_ * w * .9, y + w * .9, .03), r.z, .03, .03, PO) for s_ in (-1, 1)]; k = w / 2; P = [(x - k, y + k * .9), (x - k, y - k * .2), (x - k * .6, y - k * .9), (x, y - k * 1.35), (x + k * .6, y - k * .9), (x + k, y - k * .2), (x + k, y + k * .9)]; B.face(r, [(*p, .08) for p in P], PE, t); [quad(B, [r.p(*p, .08), r.p(*q, .08), r.p(*q, .04), r.p(*p, .04)], r.x * ((p[0] + q[0]) / 2 - x) + r.y * ((p[1] + q[1]) / 2 - y), PE, SOMBRE) for p, q in zip(P, P[1:] + P[:1])]; B.face(r, [(x - k * .18, y - k * 1.0, .085), (x + k * .18, y - k * 1.0, .085), (x + k * .18, y + k * .9, .085), (x - k * .18, y + k * .9, .085)], PE, t2)
@M
def cheminee(B, x, y, z, a, w=2.6, d=.95, h=4.6, feu=True):
    """A big stone fireplace: jambs, lintel, hood, logs and fire. Its back at +y."""
    r = sols(x, y, z, a)
    if B.loin: return
    f = R(r.p(0, -d / 2, 0), r.x, (0, 0, 1)); j = .32; [B.boite(r, *q, -d / 2, d / 2, 0, 1.45, PI, "xXy") for q in ((-w / 2, -w / 2 + j), (w / 2 - j, w / 2))]; B.boite(r, -w / 2 - .08, w / 2 + .08, -d / 2 - .10, d / 2, 1.45, 1.82, PI, "xXyzZ"); t = .62
    lo = [(-w / 2, -d / 2), (w / 2, -d / 2), (w / 2, d / 2), (-w / 2, d / 2)]; hi = [(-w * .28, d / 2 - .42), (w * .28, d / 2 - .42), (w * .28, d / 2), (-w * .28, d / 2)]
    for i, n in ((0, -r.y), (1, r.x), (3, -r.x)): p, q, u, v = lo[i], lo[(i + 1) % 4], hi[(i + 1) % 4], hi[i]; quad(B, [r.p(*p, 1.82), r.p(*q, 1.82), r.p(*u, h), r.p(*v, h)], n + r.z * .2, EN, CREME)
    B.boite(r, -w / 2 + j, w / 2 - j, d / 2 - .06, d / 2 - .02, 0, 1.45, BR, "y", SOMBRE); B.boite(r, -w / 2 + j, w / 2 - j, -d / 2 - .25, d / 2, 0, .06, SE, "xXyZ"); B.bloc(r, -w / 2, w / 2, -d / 2, d / 2, 0, h, "xXyZ"); note(B, "cheminee", x, y, z, a, w / 2, d / 2)
    if feu: p = r.p(0, -.15, .45); B.lampes.append((*(p - r.y * (d / 2 + .25)), (2.0, 1.15, .45), 7., False)); B.pres and ([B.tube([r.p(-.45, .05 + s_ * .12, .16), r.p(.45, .05 - s_ * .08, .18 + .1 * (s_ > 0))], .07, PO, 6, bouts=True) for s_ in (-1, 0, 1)], [B.tour(r.p(u, .05, .2), [(.10, 0), (.13, .14), (.06, .34), (0, .5 + .1 * (u == 0))], LA_, 6) for u in (-.24, 0, .25)])
@M
def lit_bois(B, x, y, z=0., a=0, t=ROUGE, L=2.0, w=1.0):
    if B.loin: return
    r = sols(x, y, z, a); B.boite(r, -w / 2, w / 2, -L / 2, L / 2, .18, .36, PL, "xXyYz", fil="y"); B.boite(r, -w / 2 + .04, w / 2 - .04, -L / 2 + .04, L / 2 - .04, .36, .52, TI, "xXyYZ", CREME); B.boite(r, -w / 2 - .01, w / 2 + .01, -L / 2 + .02, L / 2 - .55, .38, .56, TI, "xXyYZ", t); B.boite(r, -w / 2, w / 2, L / 2 - .06, L / 2, 0, .95, PL, "xXyYZ", fil="x"); B.boite(r, -w / 2, w / 2, -L / 2, -L / 2 + .06, 0, .6, PL, "xXyYZ", fil="x"); B.pres and B.boite(r, -w * .32, w * .32, L / 2 - .48, L / 2 - .1, .52, .62, TI, "xXyYZ", CREME); B.bloc(r, -w / 2, w / 2, -L / 2, L / 2, 0, .56, "xXyYZ"); note(B, "lit", x, y, z, a, w / 2, L / 2)
@M
def ratelier(B, x, y, z=0., a=0, L=1.8, n=6):
    """A rack with pikes and staves against a wall (back at +y)."""
    if B.loin: return
    r = sols(x, y, z, a); [B.boite(r, -L / 2, L / 2, -.02, .12, h, h + .08, PO, "xXyYzZ") for h in (.35, 1.25)]; [B.boite(r, s_ * L / 2 - .05, s_ * L / 2 + .05, -.05, .15, 0, 1.45, PO, "xXyYZ") for s_ in (-1, 1)]; B.bloc(r, -L / 2, L / 2, -.18, .15, 0, 1.5, "xXyYZ"); note(B, "ratelier", x, y, z, a, L / 2, .17)
    if B.pres:
        for i in range(n): u = -L / 2 + L * (i + .5) / n; B.tube([r.p(u, -.16, .02), r.p(u, .0, 2.0)], .02, PO, 5); q = r.p(u, .0, 2.0); B.tour(q, [(.03, 0), (.055, .08), (0, .30)], FE, 4)
@M
def trone(B, x, y, z=0., a=0):
    """A high seat of oak with a red cushion."""
    if B.loin: return
    r = sols(x, y, z, a); [B.boite(r, *q, PL, "xXyYZ", fil="z") for q in ((-.42, .42, .28, .36, 0, 1.75), (-.42, -.34, -.32, .28, 0, .82), (.34, .42, -.32, .28, 0, .82), (-.34, .34, -.3, .28, .06, .44))]; B.boite(r, -.32, .32, -.28, .26, .44, .52, TI, "xXyYZ", ROUGE); B.pres and (B.boite(r, -.24, .24, .262, .28, .75, 1.5, TI, "yxXZ", ROUGE), [B.tour(r.p(s_ * .38, .32, 1.75), [(.05, 0), (.07, .06), (0, .16)], PL, 6) for s_ in (-1, 1)]); B.bloc(r, -.42, .42, -.32, .36, 0, 1.75, "xXyYZ"); note(B, "trone", x, y, z, a, .42, .34)
@M
def coffre_bois(B, x, y, z=0., a=0, mur=True):
    """A chest with a rounded lid and iron bands."""
    if B.loin: return
    r = sols(x, y, z, a); w, d, h = .48, .26, .40; B.boite(r, -w, w, -d, d, .04, h, PL, "xXyY", fil="x"); A = [math.pi * i / 5 for i in range(6)]; Q = [(-math.cos(g) * d, h + math.sin(g) * .2) for g in A]
    for p, q in zip(Q[:-1], Q[1:]): quad(B, [r.p(-w, *p), r.p(w, *p), r.p(w, *q), r.p(-w, *q)], r.y * (p[0] + q[0]) + r.z * .3, PL)
    for s_ in (-1, 1): quad(B, [r.p(s_ * w, *q) for q in Q], r.x * s_, PL)
    if B.pres: [(B.boite(r, u - .03, u + .03, -d - .008, d + .008, .04, h, FE, "xXyY"), [quad(B, [r.p(u - .03, p[0] * 1.03, p[1] + .008), r.p(u + .03, p[0] * 1.03, p[1] + .008), r.p(u + .03, q[0] * 1.03, q[1] + .008), r.p(u - .03, q[0] * 1.03, q[1] + .008)], r.y * (p[0] + q[0]) + r.z * .3, FE) for p, q in zip(Q[:-1], Q[1:])]) for u in (-.3, .3)]; B.boite(r, -.05, .05, -d - .03, -d, .3, .44, FE, "xXyYZ", OCRE)
    B.bloc(r, -w, w, -d, d, 0, .58, "xXyYZ"); note(B, "coffre", x, y, z, a, w, d, mur)
def grille(B, r, a0, a1, b0, b1, dz=0., pas=.17, m=FE, bute=True, pointes=False, trav=(.2, 1.1, 1.95)):
    """Bars of iron between two points of a frame."""
    if B.loin: B.face(r, [(a0, b0, dz), (a1, b0, dz), (a1, b1, dz), (a0, b1, dz)], GR); return
    if bute: B.bloc(r, a0, a1, b0, b1, dz - .03, dz + .03, "zZxX")
    if B.moyen: B.face(r, [(a0, b0, dz), (a1, b0, dz), (a1, b1, dz), (a0, b1, dz)], GR); return
    n = max(1, round((a1 - a0) / pas)); h = [b0 + t for t in trav if b0 + t < b1 - .05]
    for i in range(n + 1): u = a0 + (a1 - a0) * i / n; B.barre(r.p(u, b0, dz), r.p(u, b1, dz), r.z, .028, .028, m, 0, False); pointes and B.tour(r.p(u, b1, dz), [(.03, 0), (0, .16)], m, 4)
    for v in h: B.barre(r.p(a0, v, dz), r.p(a1, v, dz), r.y, .035, .045, m, 0, False)
def eboulis(B, x, y, z, L, n=16, s=.5, graine=0, bute=True):
    """Fallen stones: cut blocks lying about."""
    if B.loin: return
    q = random.Random(int(x * 31 + y * 17) + graine)
    for i in range(n if B.pres else n // 3):
        u, v = x + q.uniform(-L[0], L[0]), y + q.uniform(-L[1], L[1]); w = s * q.uniform(.5, 1.1); h = w * q.uniform(.4, .75); zz = z(u, v) if callable(z) else z; r = sols(u, v, zz - .06, q.uniform(0, 180)); r = r.rx(q.uniform(-.3, .3)) if False else r
        f = R(r.o, r.x, N3(r.y + r.z * q.uniform(-.25, .25))); B.boite(f, -w / 2, w / 2, -w * .35, w * .35, 0, h, PI if i % 3 else MO, "xXyYZ"); bute and h > .28 and B.bloc(sols(u, v, zz - .06, math.degrees(math.atan2(r.x[1], r.x[0]))), -w / 2, w / 2, -w * .35, w * .35, 0, h, "xXyYZ")
def saule(B, x, y, z=0., h=7., r_=3.4, graine=1):
    """A weeping willow: trunk, boughs, a ragged crown of leafy cards and long hanging curtains (pictures of tall grass turned upside down)."""
    q = random.Random(graine); T = [V3(x, y, z - .3), V3(x + .12, y, z + h * .22), V3(x - .1, y + .15, z + h * .5)]; B.tube(T, [.42, .30, .24], PO, 8 if B.pres else 5); B.bloc(SOL, x - .27, x + .27, y - .27, y + .27, z, z + h * .5, "xXyY"); c = T[2]
    B.loin or [B.tube([c, c + V3(math.cos(g) * r_ * .4, math.sin(g) * r_ * .4, h * .24), c + V3(math.cos(g) * r_ * .85, math.sin(g) * r_ * .85, h * .22)], [.15, .09, .03], PO, 5) for g in np.linspace(0, 2 * math.pi, 6)[:-1] + .3]
    pt = lambda f, k, g: V3(x + math.cos(g) * r_ * f, y + math.sin(g) * r_ * f, z + h * k); F = ((.255, .488), (.488, .488), (.488, .315), (.255, .315))
    N_ = 26 if B.pres else 12 if B.moyen else 6
    for i in range(N_):                                   # the crown: cards lying on a dome, turned at random
        f = math.sqrt((i + .5) / N_) * .95; g = i * 2.4 + q.uniform(-.2, .2); k = .98 - .26 * f * f + q.uniform(-.035, .035); o = pt(f, k, g); no = N3(V3(math.cos(g) * f * .9, math.sin(g) * f * .9, 1.)); u = N3(np.cross(no, (math.cos(i * 1.7), math.sin(i * 1.7), .1))); v = np.cross(no, u); w = r_ * (.36 if B.pres else .5 if B.moyen else .75) * q.uniform(.85, 1.15); B.tri(FEU, np.array([o - u * w - v * w * .75, o + u * w - v * w * .75, o + u * w + v * w * .75, o - u * w + v * w * .75]), no, np.array(F), 0, [(0, 1, 2), (0, 2, 3)])
    for f, k, l, m in ((.40, .90, .40, 6), (.68, .85, .52, 10), (.88, .78, .58, 13), (1.02, .70, .56, 15)) if B.pres else ((.92, .78, .62, 9),):
        o = q.uniform(0, 1)
        for i in range(m):
            g = 2 * math.pi * (i + o + q.uniform(-.25, .25)) / m; w = math.pi / m * q.uniform(1.1, 1.6); H = h * l * q.uniform(.62, 1.12); kk = k + q.uniform(-.03, .05); a, b_ = pt(f, kk, g - w), pt(f, kk, g + w); e = V3(math.cos(g), math.sin(g), 0) * r_ * q.uniform(.04, .16); zb = max(z + .35, a[2] - H); D = [V3(*p[:2], 0) + e + V3(0, 0, zb) for p in (a, b_)]; u0 = (.758, .758, .258, .508)[q.randrange(4)]; top = .243 - .05 * (u0 > .7)
            B.tri(FEU, np.array([a, b_, D[1], D[0]]), N3(e + V3(0, 0, .8)), np.array([(u0, top), (u0 + .234, top), (u0 + .234, .02), (u0, .02)]), 0, [(0, 1, 2), (0, 2, 3)])
import base as _base
_base.SANS = _base.SANS + (FEU,); b.SANS = _base.SANS
PORTES = []; NIVEAUX = set(); _mur = mur
def mur(B, p0, p1, z0, z1, ep=.2, me=BE, mi=None, te=0, ti=0, trous=(), bute=True, **k):
    """mur() of base26; what stops people is cut anew so that openings may stand one above the other; the openings one walks through are written down for the controls."""
    r = _mur(B, p0, p1, z0, z1, ep, me, mi, te, ti, trous, bute=False, **k); L = math.dist(p0, p1)
    if bute:
        A = sorted({0., L, *[min(max(v, 0.), L) for q in trous for v in q[:2]]}); prev = None; col = []
        for a, b_ in zip(A[:-1], A[1:]):
            if b_ - a < .01: continue
            z = z0; I = []
            for q in sorted([q for q in trous if q[0] < (a + b_) / 2 < q[1]], key=lambda q: q[2]):
                if q[2] > z + .03: I.append((z, q[2]))
                z = max(z, q[3])
            if z1 > z + .02: I.append((z, z1))
            if col and col[-1][2] == I: col[-1][1] = b_
            else: col.append([a, b_, I])
        [B.bloc(r, a, b_, u, v, -ep, 0) for a, b_, I in col for u, v in I]
    if B.pres: [PORTES.append([round(float(v), 2) for v in r.p((q[0] + q[1]) / 2, q[2], -ep / 2)] + [round(q[1] - q[0], 2), round(q[3] - q[2], 2)]) for q in trous if q[3] - q[2] > 1.85 and q[1] - q[0] > .9 and (not NIVEAUX or any(abs(q[2] - n) < .05 for n in NIVEAUX))]
    return r
def contre(c, ap, g, d):
    """Place and angle of a thing of half depth d put with its back against the side of a tower that looks at the angle g."""
    a = math.radians(g); return c[0] + math.cos(a) * (ap - d - .02), c[1] + math.sin(a) * (ap - d - .02), g - 90
def vitrail(B, r, a0, a1, b0, b1, z=-.25, T=(BLEU, CIEL, CREME, ROUGE, JAUNE), graine=0):
    """Coloured panes in lead, own drawing: lozenges."""
    B.bloc(r, a0, a1, b0, b1, z - .02, z + .02, "zZ"); f = R(r.p(0, 0, z), r.x, r.y); g = R(r.p(0, 0, z), -r.x, r.y)
    if not B.pres: B.face(f, [(a0, b0), (a1, b0), (a1, b1), (a0, b1)], PE, CIEL); B.loin or B.face(g, [(-a1, b0), (-a0, b0), (-a0, b1), (-a1, b1)], PE, CIEL); return
    nx, ny = max(2, round((a1 - a0) / .3)), max(2, round((b1 - b0) / .42)); w, h = (a1 - a0) / nx, (b1 - b0) / ny
    for i in range(nx):
        for j in range(ny):
            t = T[(abs(2 * i - nx + 1) + 3 * j + graine) % len(T)]; u, v = a0 + i * w, b0 + j * h; B.face(f, [(u, v), (u + w, v), (u + w, v + h), (u, v + h)], PE, t); B.face(g, [(-u - w, v), (-u, v), (-u, v + h), (-u - w, v + h)], PE, t)
    for i in range(nx + 1): B.boite(f, a0 + i * w - .012, a0 + i * w + .012, b0, b1, -.02, .02, FE, "xXzZ")
    for j in range(ny + 1): B.boite(f, a0, a1, b0 + j * h - .012, b0 + j * h + .012, -.018, .018, FE, "yYzZ")
