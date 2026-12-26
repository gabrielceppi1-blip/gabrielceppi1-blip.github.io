"""The industrial kit: ribbed sheets in true relief, brick and concrete walls with their openings, steel beams, roof trusses, windows, doors, stairs, catwalks, pipes, lamps, signs. All our own design."""
from base import *
VE, SI, GR, FI, LA_ = "ind_verre_wire glass", "ind_signes", "ind_grille_wire", "ind_filet_wire", "ind_lampe"
TO, PE, ON, PQ, BE, BU, DA, LM, TI, BR, BC, PL, PO, BO, FE = "ind_tole", "ind_peint", "ind_ondulee", "ind_plaques", "ind_beton", "ind_beton_use", "ind_dalle", "ind_larmee", "ind_toile", "ind_brique", "ind_brique_claire", "ind_planches", "ind_poutre", "ind_bois", "ind_fer"
JAUNE, VERT, ROUGE, BLEU, GRIS, SOMBRE, OLIVE, CREME, ORANGE, CIEL, MACHINE, BRUN, NOIR, OCRE, BORDEAUX = range(1, 16)
Z = json.load(open(ICI + "/outils/signes.json")); N3 = lambda v: v / (np.linalg.norm(v) or 1)
V3 = lambda *a: np.array(a, float)
def rep(p, x, y): return R(p, x, y)
class Kit(Bati):
    det = 1.
    @property
    def pres(s): return not s.loin and not s.moyen
    # ---- a wall or a slope of roof, in relief, with its openings
    def nappe(s, r, a0, a1, bas, haut, mat, t=0, prof="plat", trous=(), rangs=(0, .35, 1.1, 2.4, 4., 6., 8., 10., 13., 17., 22., 30.), dz=0., envers=False, pas=1.3, dec=(0, 0), amp=None, fin=3):
        """r: frame (x along, y up, z out). haut: height or function of a. prof: tole (28.6 cm ribs, 3.5 cm deep), onde (16.7 cm waves), plat."""
        h = haut if callable(haut) else (lambda a: haut); trous = [q for q in trous if q[1] > a0 and q[0] < a1]
        if not s.pres: prof = "plat"; pas = max(pas, 3. if s.moyen else 99.); rangs = (rangs[0], rangs[2], rangs[-1]) if s.moyen and len(rangs) > 2 else (rangs[0],)
        A = {round(a0, 4), round(a1, 4)}; [A.update((round(max(a0, q[0]), 4), round(min(a1, q[1]), 4))) for q in trous]
        if prof == "tole": p = 2 / 7; e = amp or .035; c = .047; k0 = int((a0 - c) / p) - 1; [A.add(round(x, 4)) for k in range(k0, k0 + int((a1 - a0) / p) + 4) for o in (-.085, -.035, .035, .085) for x in [c + k * p + o] if a0 < x < a1]; zf = lambda a: -e * min(1., max(0., (.085 - abs((a - c + p / 2) % p - p / 2)) / .05))
        elif prof == "onde": p = 1 / 6; e = amp or .016; [A.add(round(k * p / fin, 4)) for k in range(int(a0 / p * fin) - 1, int(a1 / p * fin) + 2) if a0 < k * p / fin < a1]; zf = lambda a: e * math.cos(2 * math.pi * a / p)
        else: n = max(1, round((a1 - a0) / pas)); [A.add(round(a0 + (a1 - a0) * i / n, 4)) for i in range(n)]; zf = lambda a: 0.
        A = sorted(A); P, N, U, X = [], [], [], []; k = COTE.get(mat, 1); sg = -1 if envers else 1
        nx = lambda a: N3(V3(2 * math.pi * 6 * .016 * math.sin(2 * math.pi * a * 6), 0, 1)) if prof == "onde" else None
        B0 = [b for b in rangs if b > bas + .05]
        for i in range(len(A) - 1):
            a, b = A[i], A[i + 1]
            if b - a < 1e-4: continue
            m = (a + b) / 2; H = max(h(a), h(b)); cuts = [(q[2], q[3]) for q in trous if q[0] < m < q[1]]; E = sorted({bas, H, *[v for v in B0 if v < H - .05], *[v for q in cuts for v in q if bas < v < H]})
            za, zb = zf(a), zf(b); na = nx(a) if prof == "onde" else N3(V3(-(zb - za), 0, b - a)); nb = nx(b) if prof == "onde" else na
            for j in range(len(E) - 1):
                lo, hi = E[j], E[j + 1]; v = (lo + hi) / 2
                if any(q[0] < v < q[1] for q in cuts): continue
                q = [(a, min(lo, h(a)), za), (b, min(lo, h(b)), zb), (b, min(hi, h(b)), zb), (a, min(hi, h(a)), za)]
                if q[0][1] >= q[3][1] - 1e-6 and q[1][1] >= q[2][1] - 1e-6: continue
                o = len(P); P += [r.p(x, y, z + dz) for x, y, z in q]; N += [sg * (r.x * w[0] + r.z * w[2]) for w in (na, nb, nb, na)]; U += [((x + dec[0]) / k, -(y + dec[1]) / k) for x, y, z in q]; X += [(o, o + 2, o + 1), (o, o + 3, o + 2)] if envers else [(o, o + 1, o + 2), (o, o + 2, o + 3)]
        if P: s.tri(mat, np.array(P), np.array(N), np.array(U), t, X)
    # ---- steel
    def profil(s, p0, p1, up, poly, mat, t=0, bouts=False):
        """A section (points turning left when seen from the end p1) drawn along a line."""
        p0, p1 = V3(*p0), V3(*p1); d = p1 - p0; L = np.linalg.norm(d); d = d / L; up = N3(V3(*up) - d * (V3(*up) @ d)); x = np.cross(up, d); k = COTE.get(mat, 1); Q = np.array(poly, float); n = len(Q); P, N, U, X = [], [], [], []; w = 0
        for i in range(n):
            a, b = Q[i], Q[(i + 1) % n]; e = b - a; l = math.hypot(*e); m = (x * e[1] - up * e[0]) / l; o = len(P); c = [p0 + x * a[0] + up * a[1], p0 + x * b[0] + up * b[1]]
            P += [c[0], c[1], c[1] + d * L, c[0] + d * L]; N += [m] * 4; U += [(w / k, 0), ((w + l) / k, 0), ((w + l) / k, L / k), (w / k, L / k)]; w += l
            X += [(o, o + 1, o + 2), (o, o + 2, o + 3)] if np.dot(np.cross(P[o + 1] - P[o], P[o + 2] - P[o]), m) > 0 else [(o, o + 2, o + 1), (o, o + 3, o + 2)]
        s.tri(mat, np.array(P), np.array(N), np.array(U), t, X)
        if bouts and s.pres:
            for q, g in ((p1, d), (p0, -d)): xs = [min(a[0] for a in Q), max(a[0] for a in Q)]; ys = [min(a[1] for a in Q), max(a[1] for a in Q)]; s.face(R(q, x, up), [(xs[0], ys[0]), (xs[1], ys[0]), (xs[1], ys[1]), (xs[0], ys[1])][::1 if np.dot(np.cross(x, up), g) > 0 else -1], mat, t)
    def barre(s, p0, p1, up, w, h, mat, t=0, bouts=True): s.profil(p0, p1, up, [(-w / 2, -h / 2), (w / 2, -h / 2), (w / 2, h / 2), (-w / 2, h / 2)], mat, t, bouts)
    def bute_barre(s, p0, p1, e=.06):
        """What stops people along a slanting bar."""
        p0, p1 = V3(*p0), V3(*p1); d = N3(p1 - p0); u = N3(np.cross(d, (0, 0, 1) if abs(d[2]) < .95 else (1, 0, 0))) * e; v = np.cross(d, u); c = [u + v, -u + v, -u - v, u - v]
        for i in range(4): a, b = c[i], c[(i + 1) % 4]; s.bute([p0 + a, p0 + b, p1 + b, p1 + a]); s.bute([p1 + a, p1 + b, p0 + b, p0 + a])
    def ipe(s, p0, p1, up, h=.24, b=.14, mat=PE, t=0, ep=.02):
        if s.loin: return s.barre(p0, p1, up, b, h, mat, t, False)
        if s.moyen: return s.barre(p0, p1, up, b, h, mat, t, False) if h > .15 else None
        e, f = ep / 2, ep * 1.2; x, y = b / 2, h / 2; s.profil(p0, p1, up, [(-x, -y), (x, -y), (x, -y + f), (e, -y + f), (e, y - f), (x, y - f), (x, y), (-x, y), (-x, y - f), (-e, y - f), (-e, -y + f), (-x, -y + f)], mat, t, True)
    def corn(s, p0, p1, up, a=.07, mat=PE, t=0, ep=.010):
        if not s.pres:
            if a > .085: s.barre(p0, p1, up, a, a, mat, t, False)
            return
        s.profil(p0, p1, up, [(0, 0), (a, 0), (a, ep), (ep, ep), (ep, a), (0, a)], mat, t)
    def boulon(s, p, n, d=.028, mat=PE, t=0):
        if not s.pres: return
        n = N3(V3(*n)); u = N3(np.cross(n, (0, 0, 1) if abs(n[2]) < .9 else (1, 0, 0))); v = np.cross(n, u); p = V3(*p); A = [k * math.pi / 3 for k in range(6)]; r = [p + (u * math.cos(a) + v * math.sin(a)) * d for a in A]; c = [q + n * d * .8 for q in r]
        P, N, X = [], [], []
        for i in range(6): j = (i + 1) % 6; o = len(P); m = N3(r[i] + r[j] - 2 * p); P += [r[i], r[j], c[j], c[i]]; N += [m] * 4; X += [(o, o + 1, o + 2), (o, o + 2, o + 3)]
        o = len(P); P += c; N += [n] * 6; X += [(o, o + i, o + i + 1) for i in range(1, 5)]; s.tri(mat, np.array(P), np.array(N), np.zeros((len(P), 2)) + np.array([[.3, .3]]), t, X)
    def platine(s, r, w, h, ep=.018, mat=PE, t=0, bo=((-1, -1), (1, -1), (1, 1), (-1, 1)), m=.05):
        """A plate lying on the plane of r, with its bolts."""
        if not s.pres: return
        s.boite(r, -w / 2, w / 2, -h / 2, h / 2, 0, ep, mat, "xXyYZ", t); [s.boulon(r.p(i * (w / 2 - m), j * (h / 2 - m), ep), r.z, .016, mat, t) for i, j in bo]
    def poteau(s, x, y, z0, z1, axe="x", h=.26, b=.18, t=0, bute=True):
        """An upright I beam on its foot plate. axe: the way its web looks."""
        u = (1, 0, 0) if axe == "x" else (0, 1, 0); s.ipe((x, y, z0), (x, y, z1), u, h, b, PE, t); s.platine(R((x, y, z0), (1, 0, 0), (0, 1, 0)), .42, .42, .02, PE, t)
        w, d = (h / 2, b / 2) if axe == "x" else (b / 2, h / 2)
        if bute: s.bloc(SOL, x - w, x + w, y - d, y + d, z0, z1, "xXyY")
    # ---- flat things
    def signe(s, r, k, x0, x1, y0, y1, dz=.004, mat=SI, tour=0, t=0, coupe=None):
        if s.loin and (x1 - x0) * (y1 - y0) < 1.5: return
        if s.moyen and (x1 - x0) * (y1 - y0) < .35: return
        a, b, w, h = Z[k]; u0, v0, u1, v1 = (a + .5) / 2048, (b + .5) / 2048, (a + w - .5) / 2048, (b + h - .5) / 2048
        if coupe: u1 = u0 + (u1 - u0) * coupe
        q = [(u0, v1), (u1, v1), (u1, v0), (u0, v0)]; q = q[tour:] + q[:tour]; s.face(r, [(x0, y0, dz), (x1, y0, dz), (x1, y1, dz), (x0, y1, dz)], mat, t, uv=np.array(q))
    def panneau(s, r, k, x, y, w, t=GRIS, ep=.03, pose=True):
        """A sign on its plate, x,y: its middle."""
        a, b, pw, ph = Z[k]; h = w * ph / pw; s.boite(r, x - w / 2, x + w / 2, y - h / 2, y + h / 2, 0, ep, PE, "xXyYZ" if pose else "xXyYzZ", t); s.signe(r, k, x - w / 2 + .01, x + w / 2 - .01, y - h / 2 + .01, y + h / 2 - .01, ep + .003)
        if w > 1.5: [s.boulon(r.p(x + i * (w / 2 - .06), y + j * (h / 2 - .06), ep), r.z, .012, PE, t) for i in (-1, 1) for j in (-1, 1)]
    def au_sol(s, k, x, y, w, l, a=0., z=0., dz=.004, mat=SI):
        """A mark on the ground, w along its own x, a in degrees."""
        g = math.radians(a); s.signe(R((x, y, z), (math.cos(g), math.sin(g), 0), (-math.sin(g), math.cos(g), 0)), k, -w / 2, w / 2, -l / 2, l / 2, dz, mat)
    def ligne(s, x0, y0, x1, y1, z, l=.10, k="blanc"):
        L = math.hypot(x1 - x0, y1 - y0); n = max(1, round(L / 2.4)); a = math.degrees(math.atan2(y1 - y0, x1 - x0))
        for i in range(n): f = (i + .5) / n; s.au_sol(k, x0 + (x1 - x0) * f, y0 + (y1 - y0) * f, L / n + .005, l, a, z)
    def dalle(s, x0, y0, x1, y1, z, mat=DA, pas=1.1, bute=True, trous=()):
        s.nappe(R((0, 0, z), (1, 0, 0), (0, 1, 0)), x0, x1, y0, y1, mat, 0, "plat", trous, rangs=tuple(np.linspace(y0, y1, max(2, round((y1 - y0) / pas) + 1))) if s.pres else (y0,), pas=pas)
        if bute: s.bute([(x0, y0, z), (x1, y0, z), (x1, y1, z), (x0, y1, z)])
    # ---- windows and doors
    def fenetre(s, r, a0, a1, b0, b1, nx=4, ny=2, t=SOMBRE, prof=.10, casse=.10, entr=None, appui=BE, ep=.07):
        """Steel window with small wired panes, a few broken, one leaf tilted open. r: the outer plane of the wall."""
        if s.loin: s.face(r, [(a0, b0, .02), (a1, b0, .02), (a1, b1, .02), (a0, b1, .02)], "ind_noir"); return
        q = s.loc(r.p(a0, b0)); f = r.a(0, 0, -prof); m = .05
        for x0, x1, y0, y1 in ((a0, a1, b0, b0 + m), (a0, a1, b1 - m, b1), (a0, a0 + m, b0 + m, b1 - m), (a1 - m, a1, b0 + m, b1 - m)): s.boite(f, x0, x1, y0, y1, -ep / 2, ep / 2, PE, "xXyYzZ", t)
        X = [a0 + m + (a1 - a0 - 2 * m) * i / nx for i in range(nx + 1)]; Y = [b0 + m + (b1 - b0 - 2 * m) * j / ny for j in range(ny + 1)]; g = .013
        if s.pres:
            for x in X[1:-1]: s.boite(f, x - g, x + g, Y[0], Y[-1], -.022, .022, PE, "xXzZ", t)
            for y in Y[1:-1]: s.boite(f, X[0], X[-1], y - g, y + g, -.018, .018, PE, "yYzZ", t)
        ouv = entr if entr is not None else (q.randrange(nx) if q.random() < .45 and ny > 1 else -1)
        if s.moyen: s.face(f, [(X[0], Y[0]), (X[-1], Y[0]), (X[-1], Y[-1]), (X[0], Y[-1])], VE); return
        for i in range(nx):
            for j in range(ny):
                x0, x1, y0, y1 = X[i] + g, X[i + 1] - g, Y[j] + g, Y[j + 1] - g; u = q.random()
                if u < casse * .45:                          # broken: points of glass stay in the frame
                    for k in range(3): c = q.uniform(x0, x1); l = q.uniform(.06, .16); s.face(f, [(c - l * .6, y0), (c + l * .5, y0), (c + l * .1, y0 + l * 1.4)] if k else [(x0, y1 - l), (x0 + l, y1), (x0, y1)], VE)
                elif u < casse * .7: s.boite(f, x0 - .03, x1 + .03, y0 - .02, y1 + .02, .024, .036, PL, "xXyYzZ", fil="x")
                elif i == ouv and j == ny - 1: h = f.a(0, y1, 0).rx(-.42); s.face(h, [(x0, y0 - y1, 0), (x1, y0 - y1, 0), (x1, 0, 0), (x0, 0, 0)], VE); [s.boite(h, *b, -.012, .012, PE, "xXyYzZ", t) for b in ((x0, x1, y0 - y1, y0 - y1 + .02), (x0, x0 + .02, y0 - y1, 0), (x1 - .02, x1, y0 - y1, 0))]
                else: s.face(f, [(x0, y0), (x1, y0), (x1, y1), (x0, y1)], VE)
        if appui: s.boite(r, a0 - .08, a1 + .08, b0 - .09, b0, -.02, .09, appui, "xXyYZ"); s.coule(r, a0 - .05, a1 + .05, b0 - 1.6, b0 - .09)
    def coule(s, r, a0, a1, zb, zh, f=.9):
        P = np.array([r.p(a0, 0, -.2), r.p(a1, 0, .15)]); s.coul.append((P[:, 0].min(), P[:, 1].min(), P[:, 0].max(), P[:, 1].max(), zb, zh, f))
    def cadre(s, r, a0, a1, b0, b1, l=.10, ep=.05, mat=PE, t=0, bas=False, d=0.):
        """Flashing round an opening, on the plane of r."""
        for x0, x1, y0, y1 in ((a0 - l, a0, b0, b1 + l), (a1, a1 + l, b0, b1 + l), (a0, a1, b1, b1 + l)) + (((a0 - l, a1 + l, b0 - l, b0),) if bas else ()): s.boite(r, x0, x1, y0, y1, d - .02, d + ep, mat, "xXyYZ", t)
    def tableau(s, r, a0, a1, b0, b1, ep, mat, t=0, seuil=True):
        """The thickness of the wall seen in an opening."""
        for q in ([(a0, b0, 0), (a0, b0, -ep), (a0, b1, -ep), (a0, b1, 0)], [(a1, b0, -ep), (a1, b0, 0), (a1, b1, 0), (a1, b1, -ep)], [(a0, b1, 0), (a0, b1, -ep), (a1, b1, -ep), (a1, b1, 0)]) + (([(a0, b0, -ep), (a0, b0, 0), (a1, b0, 0), (a1, b0, -ep)],) if seuil else ()): s.face(r, q[::-1], mat, t)
    def vantail(s, r, x0, x1, y0, y1, mat=TO, t=0, tc=SOMBRE, z=.06, bute=True, croix=True, raie=True):
        """A big sliding leaf on the plane z of r: frame, ribbed sheet, brace, black and yellow foot."""
        ep = .07; w = .09
        for a in ((x0, x1, y0, y0 + w), (x0, x1, y1 - w, y1), (x0, x0 + w, y0 + w, y1 - w), (x1 - w, x1, y0 + w, y1 - w)) + (((x0 + w, x1 - w, (y0 + y1) / 2 - .04, (y0 + y1) / 2 + .04),) if s.pres else ()): s.boite(r, *a, z, z + ep, PE, "xXyYzZ", tc)
        s.nappe(r, x0 + w, x1 - w, y0 + w, y1 - w, mat, t, "tole", dz=z + .055, amp=.02, rangs=(y0, y0 + 1.1, y0 + 2.6, y0 + 5)); s.nappe(r, x0 + w, x1 - w, y0 + w, y1 - w, mat, t, "plat", dz=z + .012, envers=True, rangs=(y0, y0 + 1.1, y0 + 2.6, y0 + 5))
        if croix and s.pres: m = (y0 + y1) / 2; s.barre(r.p(x0 + w, y0 + w, z + ep), r.p(x1 - w, m, z + ep), r.z, .06, .012, PE, tc, False); s.barre(r.p(x0 + w, y1 - w, z + ep), r.p(x1 - w, m, z + ep), r.z, .06, .012, PE, tc, False)
        if raie: n = max(1, round((x1 - x0) / 1.6)); [s.signe(r, "raies", x0 + (x1 - x0) * i / n, x0 + (x1 - x0) * (i + 1) / n, y0 + .02, y0 + .20, z + ep + .004) for i in range(n)]
        s.boite(r, x1 - .28, x1 - .24, y0 + 1.0, y0 + 1.35, z + ep, z + ep + .05, FE, "xXyYZ")
        if bute: s.bloc(r, x0, x1, y0, y1, z, z + ep)
    def rail_porte(s, r, x0, x1, y, z=.10, t=SOMBRE):
        s.barre(r.p(x0, y, z), r.p(x1, y, z), r.y, .10, .09, PE, t); n = max(2, round((x1 - x0) / 1.4))
        if s.pres: [s.boite(r, x0 + (x1 - x0) * i / n - .03, x0 + (x1 - x0) * i / n + .03, y - .02, y + .14, -.02, z + .02, PE, "xXyYZ", t) for i in range(n + 1)]
        s.boite(r, x0 - .05, x1 + .05, y + .10, y + .115, 0, z + .14, ON, "xXyYzZ") if s.pres else None
    def porte(s, r, a0, a1, b0, b1, t=ROUGE, ouvre=100, cote=1, ep=.28, hublot=True, bute=True, cadre=True):
        """A steel door standing open, hinged on the side `cote` (1: right), its frame and its leaf."""
        if cadre: s.cadre(r, a0, a1, b0, b1, .07, .04, PE, SOMBRE)
        w, h = a1 - a0, b1 - b0
        if s.loin: return
        g = math.radians(ouvre); f = R(r.p(a1 if cote > 0 else a0, b0 + .02, .02), r.x * -cote, r.y, r.z * 1); c, k = math.cos(g), math.sin(g); X = f.x * c + r.z * k; Zz = np.cross(X, r.y); f = R(f.o, X, r.y, Zz); L = w - .03; H = h - .04; e = .05
        s.boite(f, 0, L, 0, H, -e / 2, e / 2, PE, "xXyYzZ", t)
        if s.pres:
            for d in (1, -1):
                q = f if d > 0 else R(f.p(L, 0, 0), -f.x, f.y, -f.z)
                for y0, y1 in ((.12, .75), (.85, H * .60)): s.boite(q, .14, L - .14, y0, y1, e / 2, e / 2 + .012, PE, "xXyYZ", t)
                s.boite(q, (L - .16 if d > 0 else .06), (L - .06 if d > 0 else .16), 1.0, 1.05, e / 2, e / 2 + .07, FE, "xXyYZ")
                hublot and s.boite(q, L / 2 - .17, L / 2 + .17, H * .66, H * .90, e / 2, e / 2 + .015, VE if 0 else FE, "xXyYZ")
        if bute: s.bloc(f, 0, L, 0, H, -e / 2, e / 2)
    # ---- stairs, rails, catwalks
    def garde(s, P, h=1.08, t=JAUNE, z=None, bute=True, pas=1.65, plinthe=True):
        """A railing along points (x, y, z)."""
        P = [V3(*p) for p in P]; up = V3(0, 0, h); n = 5
        for a, b in zip(P[:-1], P[1:]):
            L = np.linalg.norm(b - a)
            if L < .05: continue
            if not s.loin: s.tube([a + up, b + up], .024, PE, n, t); s.pres and s.tube([a + up * .55, b + up * .55], .016, PE, 5, t)
            else: s.barre(a + up, b + up, (0, 0, 1), .05, .05, PE, t, False)
            k = max(1, round(L / pas))
            for i in range(k + 1): p = a + (b - a) * i / k; s.pres and s.tube([p, p + up], .021, PE, 5, t)
            if plinthe and s.pres and abs(b[2] - a[2]) < .05: s.barre((a + b) / 2 * 0 + a + V3(0, 0, .07), b + V3(0, 0, .07), (0, 0, 1), .008, .13, PE, t, False)
            if bute: d = (b - a) / L; e = np.cross(d, (0, 0, 1.)); e = N3(e) * .03; [s.bute([a + e * g, b + e * g, b + e * g + up, a + e * g + up][::g]) for g in (1, -1)]
    def escalier(s, p0, d, L, H, w, t=JAUNE, ts=SOMBRE, marche=.19, gardes=(1, 1), dessous=True):
        """Steel stairs. p0: middle of the foot, d: (dx,dy) the way one climbs, L along the ground, H height, w width. gardes: rails (left, right)."""
        d = V3(d[0], d[1], 0); g = V3(-d[1], d[0], 0); p0 = V3(*p0); n = max(2, round(H / marche)); up = V3(0, 0, 1); S_ = d * L + up * H; dl = N3(S_); nn = N3(np.cross(g, S_)) * (1 if np.cross(g, S_)[2] > 0 else -1)
        r = R(p0, d, g)                                      # x: forward, y: to the left, z: up
        for e in (-1, 1): a = p0 + g * e * (w / 2 - .03) + up * -.02; s.barre(a, a + S_, nn, .05, .24, PE, ts)
        for i in range(n):
            z = H * (i + 1) / n; x = L * i / n
            if s.loin: break
            if s.moyen and i % 2: continue
            s.boite(r, x, x + L / n + .03, -w / 2 + .05, w / 2 - .05, z - .035, z, LM, "xXyYzZ" if s.pres else "xZ")
        if s.loin: s.face(R(p0, d, g), [(0, -w / 2, 0), (L, -w / 2, H), (L, w / 2, H), (0, w / 2, 0)], LM)
        s.bute([r.p(-.02, -w / 2, 0), r.p(L, -w / 2, H), r.p(L, w / 2, H), r.p(-.02, w / 2, 0)]); s.bute([r.p(-.02, w / 2, -.2), r.p(L, w / 2, H - .2), r.p(L, -w / 2, H - .2), r.p(-.02, -w / 2, -.2)])
        for e, on in zip((1, -1), gardes):
            a = p0 + g * e * (w / 2 - .03)
            if on: s.garde([a, a + S_], 1.02, t, pas=1.2, plinthe=False)
        if dessous:                                          # under the low part: closed by a grating, nobody gets wedged there
            q = min(1., 1.95 / H); xm = L * q; zm = H * q
            for e in (1, -1):
                f = R(p0 + g * e * (w / 2 - .05), d, up); pts = [(L * .10, 0), (xm, 0), (xm, zm - .20), (L * .10, H * .10 - .18 if H * .10 > .2 else .02)]; s.loin or s.face(f, pts[::1 if e < 0 else -1], GR); s.bute([f.p(*a) for a in pts])
            f = R(p0 + d * xm, g, up); s.loin or s.face(f, [(-w / 2 + .05, 0), (w / 2 - .05, 0), (w / 2 - .05, zm - .2), (-w / 2 + .05, zm - .2)], GR); s.bloc(f, -w / 2 + .05, w / 2 - .05, 0, zm - .2, -.03, .03)
    def tablier(s, x0, y0, x1, y1, z, mat=GR, ep=.14, t=SOMBRE, sous=True):
        """The deck of a catwalk or of a mezzanine: grating or chequer plate on a frame of channels."""
        r = R((0, 0, z), (1, 0, 0), (0, 1, 0))
        if mat == GR and s.pres: s.nappe(r, x0, x1, y0, y1, GR, 0, "plat", rangs=tuple(np.linspace(y0, y1, max(2, round((y1 - y0) / 1.3) + 1))), pas=1.3)
        else: s.nappe(r, x0, x1, y0, y1, mat if mat != GR else LM, 0, "plat", rangs=tuple(np.linspace(y0, y1, max(2, round((y1 - y0) / 1.3) + 1))), pas=1.3); s.nappe(r, x0, x1, y0, y1, PE, t, "plat", dz=-.03, envers=True, pas=2.5)
        for a, b in (((x0, y0), (x1, y0)), ((x1, y0), (x1, y1)), ((x1, y1), (x0, y1)), ((x0, y1), (x0, y0))): s.barre((*a, z - ep / 2 + .01), (*b, z - ep / 2 + .01), (0, 0, 1), .06, ep, PE, t)
        lx, ly = x1 - x0, y1 - y0
        if s.pres:
            n = max(1, round(max(lx, ly) / 1.6))
            for i in range(1, n): f = i / n; (s.barre((x0 + lx * f, y0, z - .10), (x0 + lx * f, y1, z - .10), (0, 0, 1), .05, .10, PE, t, False) if lx > ly else s.barre((x0, y0 + ly * f, z - .10), (x1, y0 + ly * f, z - .10), (0, 0, 1), .05, .10, PE, t, False))
        s.bute([(x0, y0, z), (x1, y0, z), (x1, y1, z), (x0, y1, z)]); s.bute([(x0, y1, z - ep), (x1, y1, z - ep), (x1, y0, z - ep), (x0, y0, z - ep)]); s.bloc(SOL, x0, x1, y0, y1, z - ep, z, "xXyY")
    # ---- pipes, lamps, ropes
    def tuyau(s, P, rad, mat=PE, t=0, n=10, coude=None, brides=True, bute=False):
        """A pipe with round elbows and flanges."""
        P = [V3(*p) for p in P]; c = coude or rad * 2.2; Q = [P[0]]
        for a, b, d in zip(P[:-2], P[1:-1], P[2:]):
            u, v = N3(a - b), N3(d - b); m = 1 if s.moyen or s.loin else 4
            for i in range(m + 1): f = i / m; Q.append((b + u * c) * (1 - f) ** 2 + b * 2 * f * (1 - f) + (b + v * c) * f * f)
        Q.append(P[-1]); s.tube(Q, rad, mat, n, t)
        if brides and s.pres:
            for a, b in zip(P[:-1], P[1:]):
                L = np.linalg.norm(b - a); d = (b - a) / L; k = max(1, int(L / 3.2))
                for i in range(k): p = a + d * (c + .1 + (L - 2 * c - .2) * (i + .5) / k); s.tube([p - d * .025, p + d * .025], rad * 1.42, mat, n, t); [s.tube([p + d * e, p + d * (e * .99)], [rad * 1.42, rad], mat, n, t) for e in (.025, -.025)]
        if bute:
            for a, b in zip(P[:-1], P[1:]): lo, hi = np.minimum(a, b) - rad * .8, np.maximum(a, b) + rad * .8; s.bloc(SOL, lo[0], hi[0], lo[1], hi[1], lo[2], hi[2])
    def lampe(s, x, y, haut, z, t=VERT, f=2.6, r=.30, port=13., col=(1., .78, .50)):
        """A factory lamp hanging: cable, shade, bulb; its light is kept on what stands round."""
        s.lampes.append((x, y, z - .16, tuple(c * f for c in col), port, True))
        if s.loin: return
        if s.pres: s.tube([(x, y, haut), (x, y, z + .16)], .009, PE, 4, NOIR)
        s.tour((x, y, z), [(r, -.06), (r * .97, -.02), (r * .52, .10), (.07, .16), (.05, .27), (0, .28)], PE, 12, t); s.tour((x, y, z), [(0, .06), (r * .48, .07), (r * .93, -.03), (r, -.06)], PE, 12, 0) if s.pres else None; s.tour((x, y, z - .02), [(0, -.085), (.05, -.06), (.062, -.01), (.03, .05), (0, .06)], LA_, 8)
    def hublot(s, r, a, b, t=SOMBRE, f=.9, col=(1., .76, .46), dehors=True):
        """A round lamp in its cage against a wall."""
        p = r.p(a, b, .16 if not dehors else .34); f *= .22 if dehors else 1.; s.lampes.append((*p, tuple(c * f for c in col), 8. if not dehors else 5., False))
        if s.loin: return
        q = R(r.p(a, b, 0), r.x, r.z, r.y); n = r.z; c = r.p(a, b, 0); s.tube([c, c + n * .05], .11, PE, 10, t); s.tube([c + n * .05, c + n * .11, c + n * .15], [.085, .07, .02], LA_, 10)
        if s.pres: [s.tube([c + n * .05 + (r.x * math.cos(k) + r.y * math.sin(k)) * .10, c + n * .13 + (r.x * math.cos(k) + r.y * math.sin(k)) * .075, c + n * .165], .006, PE, 4, t) for k in (0, 1.57, 3.14, 4.71)]
    def cable(s, a, b, mou=.3, rad=.012, t=NOIR):
        if not s.pres: return
        a, b = V3(*a), V3(*b); s.tube([a + (b - a) * f - V3(0, 0, mou * 4 * f * (1 - f)) for f in np.linspace(0, 1, 9)], rad, PE, 4, t)
