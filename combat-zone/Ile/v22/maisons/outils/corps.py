"""The body of a house: four fronts, a roof of any slopes (gables, hips, half hips, uneven sides), and what hangs on it."""
from kit import *
AX = dict(s=((0, -1), (1, 0)), e=((1, 0), (0, 1)), n=((0, 1), (-1, 0)), w=((-1, 0), (0, -1)))
class Corps:
    def __init__(s, B, W, D, axe="x", HA=5.6, HB=None, faite=None, pente=.85, ry=0., ov=.45, og=.35, croupes=None, mur="kit_moellon", t=0, toit="kit_tuile", tt=0, pierre="kit_pierre_taille", tp=0, tb=8, tv=1, tpo=3, sag=.06, usure=1., cx=0., cy=0., g=None, bas=-.5, plat=False):
        """W along x, D along y. axe: 'x' the ridge follows the street (sides s and n are the gutters), 'y' a gable looks at the street. croupes: {side: (height where the hip starts, its run)}."""
        s.B, s.W, s.D, s.axe, s.HA, s.ov, s.og = B, W, D, axe, HA, ov, og; s.HB = HB or HA; s.cx, s.cy = cx, cy; s.mur_, s.t, s.toit_, s.tt, s.pierre, s.tp, s.tb, s.tv, s.tpo = mur, t, toit, tt, pierre, tp, tb, tv, tpo; s.sag, s.usure, s.bas, s.plat = sag, usure, bas, plat; s.g = g or random.Random(1)
        s.L, s.P = (W, D) if axe == "x" else (D, W); s.A, s.Bs = ("s", "n") if axe == "x" else ("w", "e"); s.G = ("e", "w") if axe == "x" else ("s", "n"); s.runA, s.runB = s.P / 2 + ry, s.P / 2 - ry; s.Z = faite or s.HA + s.runA * pente; s.croupes = croupes or {}; s.H = dict(s=[], e=[], n=[], w=[]); s.evite = {}; s.lift = .20; s.murs_ = dict(); s.ouvert = dict(s=[], e=[], n=[], w=[])
        s.F = {k: R((cx + (W / 2 * v[0][0]), cy + D / 2 * v[0][1], 0), (*v[1], 0), (0, 0, 1)) for k, v in AX.items()}; s.lg = dict(s=W, n=W, e=D, w=D); s.o = dict(mur=mur, t=t, pierre=pierre, tp=tp, tb=tb, tv=tv, tpo=tpo, toit=toit, tt=tt)
    def opt(s, **k): return {**s.o, **k}
    def fen(s, side, x, y, w=.95, h=1.35, vrai=False, **k): H = fenetre(s.B, s.F[side], x, y, w, h, s.opt(**k), vrai); s.H[side].append(H); return H
    def por(s, side, x, seuil=.32, w=1.1, h=2.2, vrai=False, battants=1, **k): H = porte(s.B, s.F[side], x, seuil, w, h, s.opt(**k), vrai, battants); s.H[side].append(H); s.ouvert[side].append((H, vrai)); return H
    def tan(s, side): return (s.Z - s.HA) / s.runA if side == s.A else (s.Z - s.HB) / s.runB
    def he(s, side): return s.HA if side == s.A else s.HB
    def ovh(s, side):
        """How far the roof goes past the wall on a gable or hip side."""
        if side in s.croupes and s.croupes[side][0] <= s.HA + .3: return s.tan(s.A) * s.ov * s.croupes[side][1] / (s.Z - s.croupes[side][0])
        return s.og
    def pente(s, side):
        """The frame of a slope: X along the gutter, Y up, origin over the wall."""
        f = s.F[side]; k = s.tan(side) if side in (s.A, s.Bs) else (s.Z - s.croupes[side][0]) / s.croupes[side][1]; h = s.he(side) if side in (s.A, s.Bs) else s.croupes[side][0]; c = 1 / math.hypot(1, k); return R(f.p(0, h + s.lift, 0), f.x, -f.z * c + f.y * (k * c)), k, c
    def pignon(s, side, dz=0.):
        """What limits a gable wall: list of half planes in its frame."""
        L = []; f = s.F[side]
        for q in (s.A, s.Bs): sg = 1 if f.x @ s.F[q].z > 0 else -1; k = s.tan(q); L.append((sg * k, 1, s.he(q) + k * s.P / 2 + dz))
        if side in s.croupes: L.append((0, 1, s.croupes[side][0] + dz))
        return L
    def haut(s, side, x=0.):
        """How high the wall goes at x."""
        return s.he(side) if side in (s.A, s.Bs) else min((c - a * x) / b for a, b, c in s.pignon(side))
    def murs(s, etage=None):
        """etage: (height, material, tint): above it the wall changes its material."""
        B = s.B
        for side, f in s.F.items():
            w = s.lg[side] / 2; pl = s.pignon(side, .12) if side in s.G and not s.plat else []; top = (s.he(side) + .12) if side in (s.A, s.Bs) else s.Z + .12; top = s.HA if s.plat else top; m, t = s.murs_.get(side, (s.mur_, s.t))
            if etage and etage[0] < top - .05: mur(B, f, -w, w, s.bas, etage[0], m, t, s.H[side], pl); mur(B, f, -w, w, etage[0], top, etage[1], etage[2], s.H[side], pl)
            else: mur(B, f, -w, w, s.bas, top, m, t, s.H[side], pl)
            # what stops people: the wall, with holes only where a true door is
            trous = [h for h, v in s.ouvert[side] if v]; P = [(-w, s.bas, w, top)]
            for a, b, c, d in trous: P = [q for x0, y0, x1, y1 in P for q in (((x0, y0, a, y1), (c, y0, x1, y1), (max(a, x0), d, min(c, x1), y1), (max(a, x0), y0, min(c, x1), b)) if a < x1 and c > x0 and b < y1 and d > y0 else ((x0, y0, x1, y1),)) if q[2] - q[0] > .01 and q[3] - q[1] > .01]
            for x0, y0, x1, y1 in P:
                q = [(x0, y0), (x1, y0), (x1, y1), (x0, y1)]
                for p in pl: q = coupe(q, *p) if q else q
                if len(q) > 2: B.bute(f.P(np.array([(*v, 0) for v in q])))
        a, b = (s.cx - s.W / 2 - .01, s.cy - s.D / 2 - .01), (s.cx + s.W / 2 + .01, s.cy + s.D / 2 + .01); return s
    def coins(s, mat=None, t=None, haut=None, h=.31, **k):
        for side, f in s.F.items():
            w = s.lg[side] / 2
            for g in (1, -1): x = -w * g; top = haut or min(s.haut(side, -w) if not s.plat else s.HA, s.haut(side, w) if not s.plat else s.HA) + .1; coin(s.B, f, x, g, -.05, top, mat or s.pierre, s.tp if t is None else t, h=h, **k)
        return s
    def soubassement(s, h=.5, mat=None, t=0, e=.05, evite=True):
        """A plinth around the foot, cut where the doors are."""
        for side, f in s.F.items():
            w = s.lg[side] / 2 + e; L = [(-w, w)]
            for (a, b, c, d), v in s.ouvert[side]: L = [q for x0, x1 in L for q in ((x0, min(x1, a - .02)), (max(x0, c + .02), x1)) if q[1] - q[0] > .05] if a < w else L
            for a, b, c, d in s.H[side]:
                if b < h: L = [q for x0, x1 in L for q in ((x0, min(x1, a - .02)), (max(x0, c + .02), x1)) if q[1] - q[0] > .05]
            for x0, x1 in L:
                n = max(1, round((x1 - x0) / .8)) if not s.B.loin else 1
                for i in range(n): a, b = x0 + (x1 - x0) * i / n, x0 + (x1 - x0) * (i + 1) / n; mm = mat or s.pierre; s.B.face(f, [(a, s.bas, e), (b, s.bas, e), (b, h - .03, e), (a, h - .03, e)], mm, t); s.B.face(f, [(a, h - .03, e), (b, h - .03, e), (b, h, .0), (a, h, .0)], mm, t)
                for x, g in ((x0, 1), (x1, -1)): q = [(x, s.bas, 0), (x, s.bas, e), (x, h - .03, e), (x, h, 0)]; s.B.face(f, q if g > 0 else q[::-1], mat or s.pierre, t)
        return s
    def flechi(s):
        sag, he, Z, L, ax, c = s.sag, min(s.HA, s.HB), s.Z + s.lift, s.L / 2 + s.og, 0 if s.axe == "x" else 1, (s.cx, s.cy); k = (s.W * 7.3 + s.D * 3.1) % 6
        def f(P):
            P = P.copy(); u = np.clip((P[:, ax] - c[ax]) / L, -1, 1); h = np.clip((P[:, 2] - he) / (Z - he), 0, 1.1); P[:, 2] -= sag * (1 - u * u) * h + sag * .22 * np.sin(u * 5.1 + k) * (1 - u ** 4) * h; return P
        return f
    def lucarne(s, side, x, y, w=.85, h=1.05, **k):
        p, _, _ = s.pente(side); s.evite.setdefault(side, []).append(lucarne(s.B, s.F[side], p, x, y, w, h, s.opt(**k))); return s
    def toit(s, gout=True, chevrons=.62, descentes=None, casse=0, rive="kit_bois_peint", pannes=True):
        B = s.B; B.dep = s.flechi() if not B.loin else None; Lx = s.L / 2 + s.og; polys = {}
        for side in (s.A, s.Bs, *s.croupes):
            r, k, c = s.pente(side); f = s.F[side]; pr = side in (s.A, s.Bs); run = (s.runA if side == s.A else s.runB) if pr else s.croupes[side][1]; ov = s.ov / c if pr else s.ovh(side) / c; h0 = s.he(side) if pr else s.croupes[side][0]; X = Lx if pr else s.P / 2 + s.ov; X0, X1 = X, X; sn = k * c
            if pr:
                for e in s.G:
                    if f.x @ s.F[e].z > 0: X1 = s.L / 2 + s.ovh(e)
                    else: X0 = s.L / 2 + s.ovh(e)
            else: X0 = X1 = s.P / 2 + s.ov + .5
            q = [(-X0, -ov), (X1, -ov), (X1, run / c), (-X0, run / c)]
            if pr:
                for e in s.croupes: sg = 1 if f.x @ s.F[e].z > 0 else -1; th = (s.Z - s.croupes[e][0]) / s.croupes[e][1]; q = coupe(q, sg * th, sn, s.croupes[e][0] - h0 + th * s.L / 2)
            else:
                for e in (s.A, s.Bs): sg = 1 if f.x @ s.F[e].z > 0 else -1; q = coupe(q, sg * s.tan(e), sn, s.he(e) - h0 + s.tan(e) * s.P / 2)
            polys[side] = q; ev = s.evite.get(side); tr = getattr(s, "trou_toit", None); f_ = (lambda a, b, r=r, ev=ev or [], side=side: any(e(r.p(a, b)) for e in ev) or bool(tr and tr(side, a, b))) if ev or tr else None
            if tr and (B.loin or B.moyen):                   # from far: squares of roof, the open ones left out
                xs, ys = [p[0] for p in q], [p[1] for p in q]; n1, n2 = max(2, round((max(xs) - min(xs)) / (2.4 if B.loin else 1.2))), max(2, round((max(ys) - min(ys)) / (2.4 if B.loin else 1.2)))
                for i in range(n1):
                    for j in range(n2):
                        a, b, c_, d = min(xs) + (max(xs) - min(xs)) * i / n1, min(xs) + (max(xs) - min(xs)) * (i + 1) / n1, min(ys) + (max(ys) - min(ys)) * j / n2, min(ys) + (max(ys) - min(ys)) * (j + 1) / n2; w_ = list(q)
                        if tr(side, (a + b) / 2, (c_ + d) / 2): continue
                        for h_ in ((1, 0, b), (-1, 0, -a), (0, 1, d), (0, -1, -c_)): w_ = coupe(w_, *h_) if w_ else w_
                        if len(w_) > 2: B.face(r, [(*v, .04) for v in w_], s.toit_, s.tt); B.face(r, [(*v, -.05) for v in w_][::-1], "kit_planches", 0, "x")
            else: tuiles(B, r, q, s.toit_, s.usure, s.tt, f_)
            B.dep = None; B.bute(r.P([(*p, .03) for p in q])); B.dep = s.flechi() if not B.loin else None
            if not tr:
                if not B.loin: nappe(B, r, q, -.012, "kit_planches")
                nappe(B, r, q, -.065, "kit_planches", False)
            else:
                xs, ys = [p[0] for p in q], [p[1] for p in q]; ligne = lambda k, v: [p[k] for p in coupe(coupe(q, *((1, 0, v + .03) if k else (0, 1, v + .03))), *((-1, 0, -v + .03) if k else (0, -1, -v + .03)))]
                for x in np.arange(min(xs) + .15, max(xs) - .05, 1.3 if B.loin else .65):
                    l_ = ligne(1, x); l_ and B.boite(r, x - .045, x + .045, min(l_) + .03, max(l_) - .02, -.17, -.045, "kit_poutre", "xXzZyY" if not B.loin else "Zz", 0, "y")
                for y in np.arange(min(ys) + .2, max(ys) - .1, 99 if B.loin or B.moyen else .36):
                    l_ = ligne(0, y)
                    if l_ and B.r.random() < .86: a, b = min(l_) + .05, max(l_) - .05; m_ = (a + b) / 2 + B.r.uniform(-1, 1); [B.boite(r, u, v, y - .02, y + .02, -.045, -.018, "kit_planches", "yYZz", 0, "x") for u, v in ((a, m_ - B.r.uniform(0, .5)), (m_, b)) if v - u > .3 and B.r.random() < .9]
            y0 = -ov
            if B.moyen: xs = [p[0] for p in q if p[1] < y0 + .02]; B.boite(r, min(xs), max(xs), y0 - .012, y0 + .012, -.17, .012, "kit_planches", "yz", 0, "x")
            elif not B.loin:                                 # the ends of the rafters, seen from below
                xa, xb = min(p[0] for p in q if p[1] < y0 + .02), max(p[0] for p in q if p[1] < y0 + .02); n = max(2, round((xb - xa - .3) / chevrons))
                for i in range(n + 1): x = xa + .15 + (xb - xa - .3) * i / n; ym = [p[1] for p in coupe(coupe(q, 1, 0, x + .04), -1, 0, -x + .04)]; ym = min(.30, max(ym) - .06) if ym else -9; ym > y0 + .1 and B.boite(r, x - .038, x + .038, y0 + .03, ym, -.175, -.066, "kit_poutre", "xXyz", 0, "y")
                B.boite(r, xa, xb, y0 - .012, y0 + .012, -.17, .012, "kit_planches", "yzYZxX", 0, "x")
            else: B.boite(r, *[g(p[0] for p in q if p[1] < y0 + .02) for g in (min, max)], y0, y0 + .02, -.17, .0, "kit_planches", "y")
            if pr:
                for g in (-1, 1):                            # board along the edge of a gable
                    ge = [e for e in s.G if (f.x @ s.F[e].z > 0) == (g > 0)][0]; e = [] if ge in s.croupes and s.croupes[ge][0] <= s.HA + .3 else [p[1] for p in q if abs(p[0] - Lx * g) < .02]
                    if len(e) > 1 and max(e) - min(e) > .3:
                        n = 1 if B.loin else 2 if B.moyen else 5; a, b = min(e), max(e)
                        for i in range(n): B.boite(r, *((Lx - .03, Lx) if g > 0 else (-Lx, -Lx + .03)), a + (b - a) * i / n, a + (b - a) * (i + 1) / n, -.21, .02, rive, "xXzZ" if not B.loin else "xX", s.tb, "y")
                        if s.toit_ in ("kit_tuile", "kit_tuile_vieille") and not B.loin and not B.moyen:
                            n = int((b - a) / .36)
                            for i in range(n): p, z = r.p(Lx * g - .03 * g, a + (b - a) * i / n - .02, .035), r.p(Lx * g - .03 * g, a + (b - a) * (i + 1) / n, .025); B.tube([p, z], [.095, .082], s.toit_, 8, s.tt, True, -math.pi, math.pi, r.z)
        # ridge and hips
        rf = s.F[s.A]; hz = s.Z + s.lift; pm = rf.o - rf.z * s.runA; a, b = -Lx, Lx
        for e in s.croupes:
            if rf.x @ s.F[e].z > 0: b = s.L / 2 - s.croupes[e][1]
            else: a = -s.L / 2 + s.croupes[e][1]
        A_, B_ = [pm + rf.x * v + np.array([0, 0, hz + .02]) for v in (a, b)]; np.linalg.norm(B_ - A_) > .15 and faitiere(B, A_, B_, s.toit_, s.tt)
        for e in s.croupes:
            top = B_ if rf.x @ s.F[e].z > 0 else A_; r, _, c = s.pente(e); q = polys[e]
            for g in (-1, 1):
                L = sorted([p for p in q], key=lambda p: (p[1], -g * p[0])); lo = max((p for p in q if p[1] < min(v[1] for v in q) + .02), key=lambda p: g * p[0]); hi = [p for p in q if g * p[0] >= g * lo[0] - .02 and p[1] > lo[1] + .05]; pt = min(hi, key=lambda p: p[1]) if hi and abs(min(hi, key=lambda p: p[1])[0] - lo[0]) < .03 else lo
                faitiere(B, r.p(*pt, .02), top, s.toit_, s.tt, .105)
        B.dep = None
        if pannes and not B.loin and s.og > .2:              # beams that carry the edge
            for side in s.G:
                if side in s.croupes and s.croupes[side][0] < s.Z - (s.Z - s.HA) * .7: continue
                f = s.F[side]
                for q in (s.A, s.Bs):
                    sg = 1 if f.x @ s.F[q].z > 0 else -1; k = s.tan(q); run = s.runA if q == s.A else s.runB
                    for u in (.02, .5): x = sg * (s.P / 2 - run * u); y = s.he(q) + k * run * u + s.lift - .19 / math.cos(math.atan(k)); (side in s.croupes and y > s.croupes[side][0]) or B.boite(f, x - .08, x + .08, y - .20, y, -.02, s.og - .04, "kit_poutre", "xXyYZ", 0, "z", .015)
                if side not in s.croupes: x = (1 if f.x @ s.F[s.A].z > 0 else -1) * (s.P / 2 - s.runA); B.boite(f, x - .09, x + .09, s.Z + s.lift - .42, s.Z + s.lift - .17, -.02, s.og - .04, "kit_poutre", "xXyYZ", 0, "z", .015)
        if gout:
            for side in (s.A, s.Bs, *[e for e in s.croupes if s.croupes[e][0] <= s.HA + .3]):
                r, k, c = s.pente(side); f = s.F[side]; pr = side in (s.A, s.Bs); X = Lx if pr else s.P / 2 + s.ov; q = polys[side]; lo = [p[0] for p in q if p[1] < min(v[1] for v in q) + .02]; e = s.ov if pr else s.ovh(side); y = (s.he(side) if pr else s.croupes[side][0]) + s.lift - k * e - .06; gouttiere(B, f.p(min(lo) + .02, y, e + .055), f.p(max(lo) - .02, y, e + .055)); dd = (descentes or {}).get(side, [1])
                for g in dd: descente(B, f, (s.lg[side] / 2 - .22) * g, y + .02, e + .055, casse=casse == side)
        return s
    def chem(s, u, ry=0., h=1.1, w=.8, d=.5, mat=None, t=0, pots=2):
        """A stack through the roof. u: along the ridge, ry: how far from the ridge (towards the street < 0)."""
        f = s.F[s.A]; p = f.o - f.z * (s.runA + ry * (1 if ry else 0)) + f.x * u; k = s.tan(s.A if ry < 0 else s.Bs); z = s.Z - abs(ry) * k; W, D = (w, d) if s.axe == "x" else (d, w); cheminee(s.B, p[0], p[1], z - .35, s.Z + s.lift + h, d if s.axe == "x" else w, w if s.axe == "x" else d, mat or s.mur_, t, pots); s.B.bloc(R((p[0], p[1], 0), (1, 0, 0), (0, 0, 1)), -.3, .3, z, s.Z + h, -.3, .3); return s
# ---------- pieces of the other families ----------
def devanture(C, side, x0, x1, s0, h, xd, wd=1.04, vrai=False, num=0, t=1, tpo=None, store=None):
    """A shop front of painted wood: base with panels, tall panes, a band for the sign. xd: middle of the door."""
    B, r = C.B, C.F[side]; m = "kit_bois_peint"; H = (x0, s0, x1, s0 + h); C.H[side].append(H); D = (xd - wd / 2, s0, xd + wd / 2, s0 + 2.24); C.ouvert[side].append((D, vrai)); z = .10; vm = "Vitrage glass" if vrai else "kit_vitre"; dos = "xXyYzZ" if vrai else "xXyYZ"
    b = lambda a, c, d, e, f, g, fil="y", ch=0., ff=dos, tt=t: B.boite(r, a, c, d, e, f, g, m, ff, tt, fil, ch)
    if B.loin:
        b(x0 - .14, x1 + .14, s0 + h - .08, s0 + h + .56, 0, z + .1); b(x0, x1, -.2, s0 + .55, 0, .04, ff="Z"); vitre(B, r, x0, x1, s0 + .55, s0 + h - .08, .03, 80); b(*D[::2], s0, D[3], 0, .05, ff="Z", tt=tpo or t); return H
    tableau(B, r, H, C.mur_, C.t, EP)
    for a, c in ((x0 - .14, x0 + .09), (x1 - .09, x1 + .14)):
        b(a, c, -.1, s0 + h, -.04, z, ch=.008); b(a + .045, c - .045, s0 + .62, s0 + h - .18, z, z + .014, ch=.012); b(a + .045, c - .045, .10, s0 + .46, z, z + .014, ch=.012); b(a - .02, c + .02, -.1, .08 + s0 * .2, z, z + .03, ch=.01); b(a - .025, c + .025, s0 + h - .13, s0 + h - .05, z, z + .035, "x", .012)
    # the band and its cornice
    yb = s0 + h - .08; b(x0 - .14, x1 + .14, yb, yb + .56, 0, z + .03, "x", .006, "xXyYZ"); b(x0 - .20, x1 + .20, yb + .56, yb + .62, 0, z + .14, "x", .02, "xXyYZ"); b(x0 - .24, x1 + .24, yb + .62, yb + .66, 0, z + .19, "x", .01, "xXyYZ"); B.boite(r, x0 - .25, x1 + .25, yb + .66, yb + .675, 0, z + .20, "kit_zinc", "xXyYZ"); coule(B, r, x0 - .2, x1 + .2, yb + .56, .6, .6)
    w = min(x1 - x0 - .3, 3.4); enseigne(B, r.a(0, 0, z + .03 - .05 + .012), (x0 + x1) / 2, yb + .05, num, w, w * .125, False) if w * .125 < .46 else enseigne(B, r.a(0, 0, z - .008), (x0 + x1) / 2, yb + .06, num, 3.4, .425, False)
    ytr = s0 + h - .62; F = z - .055
    for a, c in ((x0 + .09, D[0]), (D[2], x1 - .09)):
        if c - a < .3: b(a, c, -.1, yb, -.04, z - .03); continue
        b(a, c, -.12, s0 + .52, -.05, F, "x"); n = max(1, round((c - a) / .85))
        for i in range(n): e, f = a + (c - a) * i / n, a + (c - a) * (i + 1) / n; b(e + .07, f - .07, .10 + s0 * .3, s0 + .44, F, F + .02, ch=.018, ff="xXyYZ")
        b(a - .0, c, s0 + .52, s0 + .58, -.06, F + .07, "x", .012); b(a, c, yb - .06, yb, -.03, F, "x"); b(a, c, ytr, ytr + .055, -.03, F, "x", .008); b(a, a + .05, s0 + .58, yb - .06, -.03, F, ch=.008); b(c - .05, c, s0 + .58, yb - .06, -.03, F, ch=.008); n = max(1, round((c - a) / 1.25)); vitre(B, r, a + .02, c - .02, s0 + .56, yb - .03, -.005, 80, mat=vm)
        for i in range(1, n): e = a + (c - a) * i / n; b(e - .022, e + .022, s0 + .58, yb - .06, -.03, F, ch=.008)
        n = max(2, round((c - a) / .42))
        for i in range(1, n): e = a + (c - a) * i / n; b(e - .012, e + .012, ytr + .055, yb - .06, -.02, F - .02)
        B.bloc(r, a, c, s0 - .1, s0 + .55, -.05, F) if vrai else None
    # the door, set back between two cheeks
    k = -.22
    for a, g in ((D[0], 1), (D[2], -1)): b(*sorted((a, a - g * .05)), s0, yb, k, F, ch=.008)
    b(D[0], D[2], D[3], D[3] + .06, k - .03, k + .05, "x", .008); vitre(B, r, D[0], D[2], D[3] + .06, yb, k + .01, 40, mat=vm); b(D[0], D[2], yb - .03, yb, k, F, "x", 0, "yzZ")
    if not vrai: panneau(B, r.a(D[0] + .004, s0 + .012, k), wd - .008, D[3] - s0 - .015, "vitree", tpo or t)
    B.boite(r, D[0] - .06, D[2] + .06, s0 - .5, s0 + .002, k - .2 if vrai else k - .06, .16, "kit_pierre_seuil", "xXYZ", 0, "x", .0); s0 > .2 and marches(B, r.a(0, 0, .0), xd, wd + .5, s0 - .004)
    if store: marquise_toile(B, r, x0 - .1, x1 + .1, yb + .74, 1.35, store)
    return H
def marquise_toile(B, r, x0, x1, y, prof, t):
    """A cloth blind, let down, with its two arms and a cut edge."""
    n = max(4, round((x1 - x0) / .32)); w = (x1 - x0) / n; dy = -.62; m = "kit_crepi"
    for i in range(n):
        a, b = x0 + w * i, x0 + w * (i + 1); tt = t if i % 2 else 8; p = [(a, y, .06), (b, y, .06), (b, y + dy * .5 - .035, prof * .5), (a, y + dy * .5 - .035, prof * .5)]; q = [(a, y + dy * .5 - .035, prof * .5), (b, y + dy * .5 - .035, prof * .5), (b, y + dy, prof), (a, y + dy, prof)]
        for s in (p, q): B.face(r, s[::-1], m, tt, uv=[(v[0] / 3, v[2] / 3) for v in s[::-1]]); B.face(r, [(*v[:2], v[2]) for v in s], m, tt, uv=[(v[0] / 3, v[2] / 3) for v in s])
        e = [(a, y + dy, prof), (b, y + dy, prof), (b, y + dy - .14, prof + .01), ((a + b) / 2, y + dy - .20, prof + .012), (a, y + dy - .14, prof + .01)]; B.face(r, e[::-1], m, tt); B.face(r, e, m, tt)
    B.tube([r.p(x0, y + dy, prof), r.p(x1, y + dy, prof)], .018, "kit_fer", 6, 0, True); B.boite(r, x0, x1, y - .06, y + .05, 0, .09, "kit_zinc", "xXyYZ")
    for x in (x0 + .06, x1 - .06): B.tube([r.p(x, y - .55, .02), r.p(x, y - .62, prof * .5), r.p(x, y + dy - .01, prof)], .012, "kit_fer", 5)
def corniche(C, y, mat=None, t=0, s=.16, sides="snew", modillons=.55):
    B = C.B; mat = mat or C.pierre; B.simple = y > 5.
    for side in sides:
        f = C.F[side]; w = C.lg[side] / 2
        if B.loin or B.moyen: B.boite(f, -w - s, w + s, y, y + .22, 0, s, mat, "xXyYZ", t); continue
        for a, b, e in ((0, .08, s * .45), (.08, .17, s * .8), (.17, .24, s + .04)): B.boite(f, -w - e, w + e, y + a, y + b, 0, e, mat, "xXyYZ", t, "x", .02)
        if modillons:
            n = round(2 * w / modillons)
            for i in range(n + 1): x = -w + .08 + (2 * w - .16) * i / n; B.boite(f, x - .055, x + .055, y - .15, y, 0, s * .75, mat, "xXyZ", t, "x", .03)
    B.simple = False
def bande(C, y, h=.14, s=.05, mat=None, t=0, sides="snew", moulure=True):
    for side in sides: w = C.lg[side] / 2 + s; bandeau(C.B, C.F[side], -w, w, y, h, s, mat or C.pierre, t, moulure)
def pilastre(C, side, x, w, y0, y1, s=.12, mat=None, t=0, tete=True):
    B, f = C.B, C.F[side]; n = 1 if B.loin else max(1, round((y1 - y0) / .8)); m = mat or C.mur_
    for i in range(n): B.boite(f, x - w / 2, x + w / 2, y0 + (y1 - y0) * i / n, y0 + (y1 - y0) * (i + 1) / n, 0, s, m, "xXZ", t, None, 0, (0, 0))
    B.face(f, [(x - w / 2, y1, 0), (x - w / 2, y1, s), (x + w / 2, y1, s), (x + w / 2, y1, 0)], m, t)
    if tete and not B.loin: B.boite(f, x - w / 2 - .05, x + w / 2 + .05, y1 - .02, y1 + .10, 0, s + .06, C.pierre, "xXyYZ", 0, "x", .02); B.boite(f, x - w / 2 - .05, x + w / 2 + .05, -.3, .42, 0, s + .05, C.pierre, "xXyYZ", 0, "x", .025)
def verriere(C, side, x, y, w, h, arc_=.22, vrai=False, brique="kit_brique", tbr=0):
    """A tall workshop window of thin iron bars under a low arch."""
    B, r = C.B, C.F[side]; H = (x - w / 2, y, x + w / 2, y + h); C.H[side].append(H); a, b, c, d = H
    if B.loin or B.moyen: vitre(B, r, a, c, b, d, .02, 120); B.boite(r, a - .14, c + .14, d, d + .42, 0, .03, brique, "Z", tbr); B.boite(r, a - .08, c + .08, b - .09, b, 0, .08, C.pierre, "YZ"); [B.boite(r, v - .02, v + .02, b, d, 0, .03, "kit_fer", "Z") for v in (a + w * .33, a + w * .67)]; return H
    tableau(B, r, H, C.mur_, C.t, .22); arc_ and arc(B, r, H, arc_, C.mur_, C.t, .22); q = r.a(0, 0, -.17); vitre(B, q, a, c, b, d, 0, 120); k = .022; nx, ny = max(2, round(w / .42)), max(3, round(h / .40)); bx = lambda *v: B.boite(q, *v, "kit_fer", "xXyYZ")
    for u, v in ((a, a + .05), (c - .05, c)): bx(u, v, b, d, -.02, .035)
    for u, v in ((b, b + .05), (d - .05 - arc_ * .3, d)): bx(a, c, u, v, -.02, .035)
    for i in range(1, nx): e = a + w * i / nx; g = 2.2 if i % 2 == 0 and nx > 3 else 1; bx(e - k * g / 2, e + k * g / 2, b, d, -.01, .014 * g)
    for i in range(1, ny): e = b + h * i / ny; bx(a, c, e - k / 2, e + k / 2, -.01, .012)
    B.boite(r, a - .08, c + .08, b - .09, b + .01, -.0, .09, C.pierre, "xXyYZ", 0, "x", .015); B.face(r, [(a, b + .01, 0), (c, b + .01, 0), (c, b + .03, -.2), (a, b + .03, -.2)], C.pierre); coule(B, r, a, c, b - .08, 1.6, 1.)
    R_ = (w * w / 4 + (arc_ or .05) ** 2) / (2 * (arc_ or .05)); n_ = int((w + .3) / .078)
    for row in (0, 1):
        for i in range(n_ + 1): p = i / n_ - .5; an = p * (w + .24) / R_; rr = R_ + .23 * row; B.boite(R(r.p(x + math.sin(an) * rr, d - R_ + math.cos(an) * rr, 0), r.x, r.y, r.z).rz(-an), -.034, .034, -.002, .215, -.01, .018 + B.r.random() * .012 + .012 * row, brique, "Z", tbr, "y", .006, None, .04)
    return H
def grande_porte(C, side, x, w, h, t=1, genre="coulisse", s0=.05):
    """The big door of a barn or a workshop, on its rail in front of the wall."""
    B, r = C.B, C.F[side]
    if B.loin or B.moyen: return panneau(B, r.a(x - w / 2, 0, .08), w, h, "", t)
    B.boite(r, x - w / 2 - .12, x + w * .95, h + .14, h + .20, .03, .10, "kit_fer", "xXyYZ"); n = 2 if w > 2.4 else 1; ww = w / n
    for i in range(n):
        q = r.a(x - w / 2 + ww * i + (.012 if i else 0), s0, .10); m = "kit_bois_peint"; k = max(4, round(ww / .19))
        for j in range(k): B.boite(q, ww * j / k + .003, ww * (j + 1) / k - .003, 0, h, 0, .034 + B.r.uniform(-.003, .003), m, "xXyYZ", t, "y", .006)
        for y in (.06, h * .5 - .08, h - .22): B.boite(q, .02, ww - .03, y, y + .16, .034, .062, m, "xXyYZ", t, "x", .008)
        for y0, y1 in ((.22, h * .5 - .08), (h * .5 + .08, h - .22)):
            L = math.hypot(ww - .2, y1 - y0); X = (q.x * (ww - .2) + q.y * (y1 - y0)) / L; s_ = R(q.p(.1, y0, .034), X, np.cross(q.z, X), q.z); B.boite(s_, .05, L - .05, -.06, .06, 0, .024, m, "xXyYZ", t, "x", .006)
        for z in (.25, ww - .25): B.boite(q, z - .03, z + .03, h - .3, h + .13, .062, .072, "kit_fer", "xXyYZ"); B.tube([q.p(z, h + .13, -.0), q.p(z, h + .13, .05)], .055, "kit_fer", 10, 0, True)
        B.boite(q, (ww - .16) if i == 0 else .10, (ww - .13) if i == 0 else .13, .95, 1.25, .062, .10, "kit_fer", "xXyYZ")
    B.bloc(r, x - w / 2, x + w / 2, 0, h, 0, .15)
def appentis(C, side, x0, x1, hh, prof, bas=2.15, toit=None):
    """A lean-to on posts, with the winter's wood under it."""
    B, f = C.B, C.F[side]; toit = toit or C.toit_; k = (hh - bas) / prof; c = 1 / math.hypot(1, k); r = R(f.p(0, bas + .1, prof), f.x, -f.z * c + f.y * (k * c)); L = prof / c; tuiles(B, r, [(x0 - .2, -.3), (x1 + .2, -.3), (x1 + .2, L), (x0 - .2, L)], toit, 1.4, C.tt); B.face(r, [(*p, -.05) for p in [(x0 - .2, -.3), (x1 + .2, -.3), (x1 + .2, L), (x0 - .2, L)]][::-1], "kit_planches", 0, "y")
    n = max(1, round((x1 - x0) / 2.4))
    for i in range(n + 1):
        x = x0 + .1 + (x1 - x0 - .2) * i / n; B.boite(f, x - .075, x + .075, -.4, bas - .16, prof - .16, prof - .01, "kit_poutre", "xXzZ", 0, "y", .012); B.bloc(f, x - .08, x + .08, -.3, bas, prof - .17, prof)
        if not B.loin:
            for g in (-1, 1):
                if (g < 0 and i == 0) or (g > 0 and i == n): continue
                q = R(f.p(x, bas - .75, prof - .085), (f.x * g * .7 + f.y * .7) / .99, (f.y * .7 - f.x * g * .7) / .99); q = R(q.o, q.x, np.cross(f.z, q.x), f.z); B.boite(q, 0, .8, -.04, .04, -.04, .04, "kit_poutre", "yYzZ", 0, "x")
    B.boite(f, x0, x1, bas - .18, bas - .0, prof - .17, prof + .0, "kit_poutre", "xXyYzZ", 0, "x", .012)
    if B.loin or B.moyen: return B.boite(f, x0 + .3, x1 - .5, 0, 1.3, 0, .5, "kit_poutre", "xXYZ")
    for i in range(max(2, round((x1 - x0) / .7))): x = x0 + .1 + (x1 - x0 - .2) * i / max(1, round((x1 - x0) / .7) - 1); B.boite(r, x - .04, x + .04, -.26, L, -.16, -.05, "kit_poutre", "xXyz", 0, "y")
    a, b = x0 + .4, x1 - .6; y = .08
    for j in range(8):                                       # split logs, their ends towards us
        x = a + (j % 2) * .08 + B.r.random() * .04
        while x < b:
            d = B.r.uniform(.065, .10); m = B.r.randrange(3, 7); z = .42 + B.r.uniform(-.04, .05); o = f.p(x + d, y + d * .8, .02); A = [(math.cos(2 * math.pi * i / m + j) * d, math.sin(2 * math.pi * i / m + j) * d) for i in range(m)]; q = R(o, f.x, f.y, f.z); B.face(q, [(*p, z) for p in A], "kit_poutre")
            for i in range(m): p, s = A[i], A[(i + 1) % m]; B.face(q, [(*p, z), (*p, .1), (*s, .1), (*s, z)], "kit_poutre", 0, "y")
            x += d * 2 + .008
        y += .15
    B.bloc(f, a, b, 0, 1.3, 0, .5)
def rambarde_plate(C, haut, mat=None, t=0):
    """A flat roof behind its low wall: coping stones, inner faces, sheet of zinc."""
    B = C.B; y = C.HA; w, d = C.W / 2, C.D / 2; e = .30
    for side, f in C.F.items():
        l = C.lg[side] / 2; B.boite(f, -l - .06, l + .06, y, y + .10, -e - .05, .08, mat or C.pierre, "xXyYzZ" if not B.loin else "xXYZ", t, "x", .02); B.loin or B.face(f, [(l - e, y - haut, -e), (-l + e, y - haut, -e), (-l + e, y, -e), (l - e, y, -e)], C.mur_, C.t)
    r = R((C.cx, C.cy, y - haut), (1, 0, 0), (0, 1, 0)); B.face(r, [(-w, -d), (w, -d), (w, d), (-w, d)], "kit_zinc"); B.bute(r.P([(-w, -d, 0), (w, -d, 0), (w, d, 0), (-w, d, 0)]))
