"""The shell of a hall: walls, frame of steel, trusses, roof with its skylights, gutters. One description for the warehouses, the hangars, the factory."""
from kiti import *
class Halle:
    """k: x0,y0,x1,y1 (walls, outside), z0 floor, he eaves, hr ridge, axe of the ridge, portes [(side,u0,u1,h,kind,…)], fen [(side,u0,u1,z0,z1,nx,ny)], lignes: places of the frames along the ridge."""
    def __init__(s, B, **k):
        s.B = B; s.k = k; s.__dict__.update(dict(axe="x", z0=.1, bas=-1.9, ep=.28, ov=.42, og=.35, t=0, ti=CREME, mur="tole", portes=[], fen=[], soub=.75, tp=SOMBRE, tc=GRIS, jours=[], acier=SOMBRE, lignes=[]), **k)
        s.xm, s.ym = (s.x0 + s.x1) / 2, (s.y0 + s.y1) / 2; s.dm = (s.y1 - s.y0) / 2 if s.axe == "x" else (s.x1 - s.x0) / 2; s.pte = (s.hr - s.he) / (s.dm + s.ov)
        s.F = dict(s=R((0, s.y0, 0), (1, 0, 0), (0, 0, 1)), n=R((0, s.y1, 0), (-1, 0, 0), (0, 0, 1)), e=R((s.x1, 0, 0), (0, 1, 0), (0, 0, 1)), w=R((s.x0, 0, 0), (0, -1, 0), (0, 0, 1)))
        B.dedans.append((s.x0 + .02, s.y0 + .02, s.x1 - .02, s.y1 - .02, s.z0 - .4, s.hr + .2))
    def lo(s, c, a, b): return (a, b) if c in "se" else (-b, -a)
    def bout(s, c): return s.lo(c, *((s.x0, s.x1) if c in "sn" else (s.y0, s.y1)))
    def sous(s, c):
        """Height under the roof along a side, on the plane of the wall."""
        if (c in "ew") == (s.axe == "x"): m = s.ym if s.axe == "x" else s.xm; m = m if c in "se" else -m; return lambda a: s.he + s.pte * (s.dm + s.ov - abs(a - m)) - .06
        return s.he + s.pte * s.ov - .06
    def trous(s, c):
        o = [(*s.lo(c, p[1], p[2]), s.z0 - .02 if p[3] else 0, s.z0 + p[3]) for p in s.portes if p[0] == c]; return o + [(*s.lo(c, f[1], f[2]), f[3], f[4]) for f in s.fen if f[0] == c]
    def murs(s):
        B = s.B
        for c in "snew":
            r = s.F[c]; a0, a1 = s.bout(c); h = s.sous(c); T = s.trous(c); H = h if callable(h) else (lambda a, v=h: v); pg = [q for q in T if q[2] < s.z0 + .1]
            if s.mur == "tole":
                zs = s.z0 + s.soub; B.nappe(r, a0, a1, s.bas, zs, BE, 0, "plat", [(q[0], q[1], s.z0, q[3]) for q in pg], dz=.05, rangs=(s.bas, 0, .35, .7), pas=1.); B.nappe(r, a0, a1, s.z0, zs, BE, 0, "plat", [(q[0], q[1], s.z0, q[3]) for q in pg], dz=-.16, envers=True, rangs=(0, .5), pas=1.4)
                for u0, u1 in s.pleins(a0, a1, pg): B.boite(r, u0, u1, zs - .03, zs, -.16, .07, BE, "Yy" if s.B.pres else "Y")
                T2 = [(q[0], q[1], max(q[2], zs - .01) if q[2] > s.z0 + .1 else zs - .01, q[3]) for q in T]; B.nappe(r, a0, a1, zs, h, TO, s.t, "tole", T2, dz=.0, rangs=(zs, zs + .8)); B.loin or B.nappe(r, a0, a1, zs, h, TO, s.ti, "tole", T2, dz=-.012, envers=True, rangs=(zs,))
                ep = .16; s.lisses(r, a0, a1, zs, H, T)
            else:
                m, mi = dict(brique=(BR, BR), claire=(BC, BC), beton=(BE, BE), use=(BU, BU))[s.mur]; ep = s.ep; B.nappe(r, a0, a1, s.bas, h, m, 0, "plat", T, rangs=(s.bas, 0, .3, .8, 1.6, 2.8, 4.2, 6., 8., 10.), pas=.9); B.loin or B.nappe(r, a0, a1, s.z0, h, mi, 0, "plat", T, dz=-ep, envers=True, rangs=(0, 1., 2.4, 4.2, 6.5, 9), pas=1.3)
                B.nappe(r, a0, a1, s.bas, s.z0 + .28, BE, 0, "plat", [(q[0], q[1], s.z0, q[3]) for q in pg], dz=.06, rangs=(s.bas, 0, .2), pas=1.2); [B.boite(r, u0, u1, s.z0 + .24, s.z0 + .28, -.01, .06, BE, "Y") for u0, u1 in s.pleins(a0, a1, pg)]
                if B.pres or B.moyen:
                    for q in T: B.tableau(r, *q, ep, m, 0, q[2] > s.z0 + .1); l = BE; q[2] > s.z0 + .1 and B.boite(r, q[0] - .16, q[1] + .16, q[3], q[3] + .24, -.03, .035, l, "xXyYZ")
                    for q in pg: B.ipe(r.p(q[0] - .25, q[3] + .13, .02), r.p(q[1] + .25, q[3] + .13, .02), r.y, .26, .12, PE, s.acier); [B.boite(r, u - .09, u + .09, s.z0, q[3], -ep, .05, PE, "xXyYZ", s.acier) if q[1] - q[0] > 2.2 else None for u in (q[0], q[1])]
            if s.mur != "tole" and not B.loin:
                for u in s.piles(c, a0, a1): B.boite(r, u - .24, u + .24, s.bas, H(u) - .30, 0, .11, BE if s.mur in ("beton", "use") else m, "xXyYZ" if B.pres else "xXZ"); B.pres and B.boite(r, u - .27, u + .27, H(u) - .42, H(u) - .30, -.01, .15, BE, "xXyYZ")
                if not callable(h): B.boite(r, a0, a1, h - .30, h - .02, 0, .05, BE, "yZ")
            for q in s.pleins(a0, a1, pg): B.bloc(r, q[0], q[1], s.bas, H((q[0] + q[1]) / 2) if not callable(h) else s.he, -ep, .05, "xXyYZz")
            for q in pg: B.bloc(r, q[0], q[1], q[3], s.he, -ep, .05)
            if callable(h): m = (a0 + a1) / 2; B.bute([r.p(a0, s.he, 0), r.p(a1, s.he, 0), r.p(m, s.hr, 0)]); B.bute([r.p(a0, s.he, -ep), r.p(m, s.hr, -ep), r.p(a1, s.he, -ep)])
            for f in s.fen:
                if f[0] == c: B.fenetre(r, *s.lo(c, f[1], f[2]), f[3], f[4], *(f[5:7] or (4, 2)), t=s.tp, prof=.08 if s.mur == "tole" else .16, casse=s.k.get("casse", .12), appui=PE if s.mur == "tole" else BE); s.mur == "tole" and B.cadre(r, *s.lo(c, f[1], f[2]), f[3], f[4], .07, .045, PE, s.tc)
            # corners
            for u in (a0, a1): B.boite(r, u - (.02 if u == a0 else .16), u + (.16 if u == a0 else .02), s.z0 + (s.soub if s.mur == "tole" else 0), H(u), -.02, .05, PE if s.mur == "tole" else BE, "xXyYZ", s.tc) if s.mur == "tole" else None
    def piles(s, c, a0, a1):
        """Where the piers of the masonry stand: at the corners and on the lines of the frames, clear of the openings and of what is fixed there."""
        if c in "sn" and s.axe == "x" or c in "ew" and s.axe == "y": U = [u if c in "se" else -u for u in s.lignes]
        else: U = [a0 + .26, a1 - .26, *([(a0 + a1) / 2] if a1 - a0 < 20 else [a0 + (a1 - a0) * k / 4 for k in (1, 2, 3)])]
        T = s.trous(c) + [(*s.lo(c, p[1] - 2.3 * (p[2] - p[1] > 2.2), p[2] + 2.3 * (p[2] - p[1] > 2.2)), 0, p[3]) for p in s.portes if p[0] == c]; return [u for u in (min(max(u, a0 + .26), a1 - .26) for u in U) if all(u + .5 < q[0] or u - .5 > q[1] for q in T)]
    def pleins(s, a0, a1, pg):
        X = sorted([a0, *[v for q in pg for v in q[:2]], a1]); return [(X[i], X[i + 1]) for i in range(0, len(X), 2) if X[i + 1] - X[i] > .02]
    def lisses(s, r, a0, a1, zs, H, T):
        """Rails of steel behind the sheets."""
        if not s.B.pres: return
        for z in np.arange(zs + 1.15, max(H(a0), H(a1), H((a0 + a1) / 2)) - .3, 1.75):
            X = [a0 + .1, a1 - .1]; 
            if H((a0 + a1) / 2) > H(a0) + .5 and z > H(a0) - .1: d = (z - H(a0) + .2) / s.pte; X = [a0 + d, a1 - d]
            cut = sorted((q[0] - .1, q[1] + .1) for q in T if q[2] - .1 < z < q[3] + .1); u = X[0]
            for c0, c1 in cut + [(X[1], X[1])]:
                if c0 - u > .3: s.B.profil(r.p(u, z, -.085), r.p(c0, z, -.085), r.y, [(-.045, -.07), (.045, -.07), (.045, -.05), (-.03, -.05), (-.03, .05), (.045, .05), (.045, .07), (-.045, .07)], PE, s.acier)
                u = max(u, c1)
    def toit(s, mat=ON, t=0, under=True):
        """Two slopes in waves, openings of the skylights, ridge, eaves, gutters. jours: [(slope, u0, u1, d0, d1)] slope 's' or 'n', d along the slope from the eave."""
        B = s.B; L = (s.dm + s.ov) * math.hypot(1, s.pte); c = 1 / math.hypot(1, s.pte); k = s.pte * c; g0, g1 = (s.x0 - s.og, s.x1 + s.og) if s.axe == "x" else (s.y0 - s.og, s.y1 + s.og)
        for q in "sn":
            if s.axe == "x": r = R((0, s.y0 - s.ov, s.he), (1, 0, 0), (0, c, k)) if q == "s" else R((0, s.y1 + s.ov, s.he), (-1, 0, 0), (0, -c, k))
            else: r = R((s.x1 + s.ov, 0, s.he), (0, 1, 0), (-c, 0, k)) if q == "s" else R((s.x0 - s.ov, 0, s.he), (0, -1, 0), (c, 0, k))
            a0, a1 = (g0, g1) if q == "s" else (-g1, -g0); T = [((u0, u1) if q == "s" else (-u1, -u0)) + (d0, d1) for w, u0, u1, d0, d1 in s.jours if w == q]
            ra = tuple(np.linspace(0, L, max(2, round(L / 5.)) + 1)); B.nappe(r, a0, a1, 0, L, mat, t, "onde", T, rangs=ra); B.loin or B.nappe(r, a0, a1, 0, L, mat, t, "plat", T, dz=-.018, envers=True, rangs=ra, pas=1.3); B.bute([r.p(a0, 0), r.p(a1, 0), r.p(a1, L), r.p(a0, L)]); B.bute([r.p(a0, L, -.05), r.p(a1, L, -.05), r.p(a1, 0, -.05), r.p(a0, 0, -.05)])
            # gutter, brackets, ridge, barge boards
            if not B.loin: up = r.z; B.tube([r.p(a0, -.05, -.05), r.p(a1, -.05, -.05)], .085, ON, 8, t, a0=math.pi / 2, a1=1.5 * math.pi, ref=(0, 0, 1)); B.tube([r.p(a0, -.05, -.05), r.p(a1, -.05, -.05)][::-1], .078, ON, 8, t, a0=math.pi / 2, a1=1.5 * math.pi, ref=(0, 0, 1)) if B.pres else None
            B.boite(r, a0, a1, L - .24, L + .02, .012, .032, mat, "xXyYZ", t); 
            for u in (a0, a1): B.boite(r, u - .02 if u == a0 else u - .03, u + .03 if u == a0 else u + .02, -.02, L, -.16, .045, PE, "xXyYZz", s.tc)
            if B.pres:
                for i in range(1, int(L / 1.35) + 1):                    # purlins
                    y = min(L - .25, i * 1.35 - .9); cut = sorted((v[0] - .05, v[1] + .05) for v in T if v[2] - .08 < y < v[3] + .08); u = a0 + .12
                    for c0, c1 in cut + [(a1 - .12, a1)]:
                        if c0 - u > .3: B.profil(r.p(u, y, -.10), r.p(c0, y, -.10), r.z, [(-.04, -.07), (.04, -.07), (.04, -.055), (-.025, -.055), (-.025, .055), (.04, .055), (.04, .07), (-.04, .07)], PE, s.acier)
                        u = max(u, c1)
                for u in (a0 + .5, a1 - .5): p = r.p(u, -.05, -.13); w = N3(V3(r.p(0, 5, 0)[0] - r.p(0, 0, 0)[0], r.p(0, 5, 0)[1] - r.p(0, 0, 0)[1], 0)); d = s.ov - .02; B.tuyau([p, p - V3(0, 0, .16), p + w * d - V3(0, 0, .5), V3(*(p + w * d)[:2], .35), V3(*(p + w * d * .7)[:2], .18)], .05, ON, t, 8, .09, brides=False)
            for u0, u1, d0, d1 in T: s.verriere(r, u0, u1, d0, d1)
        if B.loin: return
        ax = (lambda u, d, z: (u, d, z)) if s.axe == "x" else (lambda u, d, z: (d, u, z)); B.tube([ax(g0, s.ym if s.axe == "x" else s.xm, s.hr + .0), ax(g1, s.ym if s.axe == "x" else s.xm, s.hr + .0)], .10, mat, 8, t, a0=-math.pi / 2, a1=math.pi / 2, ref=(0, 0, 1))
    def verriere(s, r, u0, u1, d0, d1):
        """A skylight: raised frame, bars, wired glass, some panes gone."""
        B = s.B; n = max(1, round((u1 - u0) / .62)); q = B.loc(r.p(u0, d0)); w = .05
        if B.loin: B.face(r, [(u0, d0, .05), (u1, d0, .05), (u1, d1, .05), (u0, d1, .05)], "ind_noir"); return
        for a in ((u0 - w, u1 + w, d0 - w, d0), (u0 - w, u1 + w, d1, d1 + w), (u0 - w, u0, d0, d1), (u1, u1 + w, d0, d1)): B.boite(r, *a, -.10, .10, PE, "xXyYzZ", s.tc)
        for i in range(n + 1):
            u = u0 + (u1 - u0) * i / n
            if 0 < i < n and B.pres: B.boite(r, u - .018, u + .018, d0, d1, .03, .085, PE, "xXzZ", s.tc)
            if i < n and (B.moyen or q.random() > .10): B.face(r, [(u + .018, d0, .075), (u + (u1 - u0) / n - .018, d0, .075), (u + (u1 - u0) / n - .018, d1, .075), (u + .018, d1, .075)], VE)
    def portiques(s, h=.26, poteaux=True, bas=None, y_in=.20, hauteur=1.15, t=None, sauf=()):
        """Frames: columns against the long walls and a truss with its gussets. hauteur: depth of the truss at the column."""
        B = s.B; t = s.acier if t is None else t
        if B.loin: return
        a, b = (s.y0, s.y1) if s.axe == "x" else (s.x0, s.x1); P = (lambda u, d, z: V3(u, d, z)) if s.axe == "x" else (lambda u, d, z: V3(d, u, z)); m = (a + b) / 2; zt = lambda d: s.he + s.pte * (s.dm + s.ov - abs(d - m)) - .24; ax = "y" if s.axe == "x" else "x"
        i0 = (s.ep if s.mur != "tole" else .16) + h / 2 + .01; zb = zt(a + i0) - .12 if hauteur is None else s.he - hauteur * .5
        for u in s.lignes:
            A, C = a + i0, b - i0
            if poteaux:
                for d in (A, C):
                    if (u, d < m) in sauf: continue
                    x, y = P(u, d, 0)[:2]; B.poteau(x, y, s.z0, zt(d) - .02, ax, h, .17, t)
            up = V3(0, 0, 1); nx = P(1, 0, 0)
            for e in (-1, 1): d0 = A if e < 0 else C; B.barre(P(u, d0, zt(d0)), P(u, m, zt(m)), up, .13, .13, PE, t)
            B.barre(P(u, A, zb), P(u, C, zb), up, .12, .10, PE, t)
            n = max(2, round((m - A) / 1.95)); pts = [A + (m - A) * i / n for i in range(n + 1)]
            for e in (0, 1):
                f = (lambda d: d) if e == 0 else (lambda d: 2 * m - d)
                for i in range(n):
                    d0, d1 = f(pts[i]), f(pts[i + 1]); B.corn(P(u, d1, zb), P(u, d1, zt(d1)), nx, .065, PE, t) if (i < n - 1 or e == 0) else None; B.corn(P(u, d0, zt(d0)) if i % 2 else P(u, d0, zb), P(u, d1, zb) if i % 2 else P(u, d1, zt(d1)), nx, .06, PE, t)
                    if B.pres:
                        for z in ((zt(d1), zb)): p = P(u, d1, z); r = R(p + nx * .07, P(0, 1, 0), up, nx); B.boite(r, -.16, .16, -.13, .13, -.012, 0, PE, "xXyYzZ", t)
            if poteaux and B.pres:                       # knee braces
                for d, e in ((A, 1), (C, -1)):
                    if (u, d < m) not in sauf: B.corn(P(u, d + e * .1, zb - 1.0), P(u, d + e * 1.0, zb), nx, .07, PE, t)
        # wind bracing between two frames, under the roof
        if B.pres and len(s.lignes) > 1:
            for u0, u1 in ((s.lignes[0], s.lignes[1]), (s.lignes[-2], s.lignes[-1])):
                for e in (-1, 1): d0, d1 = (a + i0, m) if e < 0 else (b - i0, m); B.tube([P(u0, d0, zt(d0) - .05), P(u1, d1, zt(d1) - .05)], .011, PE, 4, t); B.tube([P(u1, d0, zt(d0) - .05), P(u0, d1, zt(d1) - .05)], .011, PE, 4, t)
    def sol(s, mat=DA):
        B = s.B; B.dalle(s.x0 + .02, s.y0 + .02, s.x1 - .02, s.y1 - .02, s.z0, mat)
        for c in "snew":
            r = s.F[c]
            for p in s.portes:
                if p[0] == c: a0, a1 = s.lo(c, p[1], p[2]); B.boite(r, a0, a1, -.4, s.z0, -.10, .34, BE, "xXYZ"); B.bloc(r, a0, a1, -.4, s.z0, -.1, .34, "YZxX"); a1 - a0 > 2 and B.boite(r, a0, a1, s.z0 - .015, s.z0 + .006, -.02, .03, FE, "YZ")
