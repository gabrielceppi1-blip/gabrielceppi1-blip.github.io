"""What is hung on, planted by or fallen from a house: ivy, flowers, wood piles, turrets, rubble, pumps, signs on a post. Each works as d['plus'] = [f(...)] of libre26 (s, B, C, near) or straight on a Bati."""
import math, random
import numpy as np
from base import R, SOL
from kit import mur, tuiles, enseigne, fenetre, nappe
from ruines import tas, poutre
BP = "kit_bois_peint"
def feuille(B, p, n, u, k, t):
    """One leaf (one side only, as on the trees): four corners, a little folded, seen from outside."""
    v = np.cross(n, u); a, b, c, d = p - u * k * .55, p + v * k * .42 + n * k * .18, p + u * k * .6, p - v * k * .42 + n * k * .18
    B.tri(BP, [a, d, c, b] if np.dot(np.cross(d - a, c - a), n) > 0 else [a, b, c, d], n, [(0, 0), (.1, .05), (.2, 0), (.1, -.05)], t)
def lierre(side, x, w, h, graine=1, dens=1., tons=(7, 7, 1, 7, 4)):
    """Ivy climbing on a front from the ground: x along the house, w wide, h high."""
    def f(s, B, C, near):
        r = C.F[side]; x0 = s.face(side, x); g = random.Random(f"{s.nom}{side}{x}{graine}"); L = C.lg[side] / 2 - .05; H = C.H[side]; pts = []
        for b in range(max(3, round(w * 1.6))):
            u, v = x0 + g.uniform(-w / 2, w / 2) * .7, -.1; a = g.uniform(-.25, .25); top = h * g.uniform(.55, 1.); br = [(u, v)]
            while v < top: a = max(-.9, min(.9, a + g.uniform(-.45, .45))); u += math.sin(a) * .16; v += math.cos(a) * .16; u = max(-L, min(L, u)); br.append((u, v))
            br = [q for q in br if q[1] < C.haut(side, q[0]) - .1]
            if near and len(br) > 3 and not B.moyen: B.tube([r.p(p, q, .02) for p, q in br[::3]], .012, "kit_poutre", 4)
            for p, q in br:
                for _ in range(round(5 * dens)): pts.append((p + g.gauss(0, .17), q + g.gauss(0, .13), g.uniform(.03, .11), g.uniform(.11, .2), g.uniform(-.9, .9), tons[g.randrange(len(tons))], g.uniform(-.35, .35)))
        pas, k = (1, 1.) if not (B.loin or B.moyen) else (5, 2.2) if B.moyen else (24, 4.6)
        for p, q, z, e, a, t, i in pts[::pas]:
            if q < .02 or abs(p) > L + .1 or q > C.haut(side, p) or any(c[0] - .02 < p < c[2] + .02 and c[1] < q < c[3] for c in H): continue
            n = r.z + r.x * i + r.y * .25; n = n / np.linalg.norm(n); u = -r.y * math.cos(a) + r.x * math.sin(a); u = u - n * (u @ n); feuille(B, r.p(p, q, z), n, u / np.linalg.norm(u), e * k, t)
    return f
def touffe(B, p, l, prof, h, g, tons, n=16, n2=9, z=(0, 0, 1), x=(1, 0, 0), vert=(7, 7, 1)):
    """Leaves and flowers over a small rectangle l x prof standing at p."""
    x, z = np.array(x, float), np.array(z, float); y = np.cross(z, x)
    if B.loin: return
    if B.moyen: n, n2 = max(2, n // 6), max(2, n2 // 3)
    e = 2.1 if B.moyen else 1.
    for i in range(n + n2):
        fl = i >= n; q = p + x * g.uniform(-l / 2, l / 2) + y * g.uniform(-prof / 2, prof / 2) + z * h * (g.uniform(.65, 1.15) if fl else g.uniform(.1, .8)); a = g.uniform(0, 6.28); d = np.array([math.cos(a), math.sin(a), 0.]); m = z * (1.2 if fl else .5) + d * .8 + (-y) * .5; m /= np.linalg.norm(m); u = np.cross(m, d + z * .3); u /= np.linalg.norm(u); feuille(B, q, m, u, (g.uniform(.09, .13) if fl else g.uniform(.13, .22)) * e, tons[i % len(tons)] if fl else vert[i % len(vert)])
def jardinieres(*tons):
    """Flowers in the boxes of the windows."""
    def f(s, B, C, near):
        for side, x, y, w in s.jard: r = C.F[side]; touffe(B, r.p(x, y + .17, .085), w - .1, .12, .2, random.Random(f"{side}{x:.2f}{y:.2f}"), tons, 12, 10, r.y, r.x)
    return f
def massif(side, x0, x1, *tons, prof=.6, pierre="kit_moellon"):
    """A flower bed at the foot of a front, its edge of stones."""
    def f(s, B, C, near):
        r = C.F[side]; a, b = sorted((s.face(side, x0), s.face(side, x1))); g = random.Random(f"{side}{x0}")
        B.boite(r, a, b, -.3, .2, prof - .12, prof, pierre, "xXYZ", 0, "x", .02); B.boite(r, a, a + .12, -.3, .2, .02, prof - .1, pierre, "xXYZ"); B.boite(r, b - .12, b, -.3, .2, .02, prof - .1, pierre, "xXYZ"); B.boite(r, a + .1, b - .1, 0, .13, .02, prof - .1, "kit_poutre", "Y"); n = max(1, round((b - a) / .8))
        for i in range(n): touffe(B, r.p(a + (b - a) * (i + .5) / n, .12, prof / 2 - .03), (b - a) / n, prof - .25, .42, g, tons, 18, 9, r.y, r.x)
    return f
def bois_fendu(side, x, w=2.4, h=1.1):
    """A pile of cut logs against a wall."""
    def f(s, B, C, near): r = C.F[side]; buches(B, r.a(s.face(side, x), 0, .05), w, h)
    return f
def buches(B, r, w, h, prof=.42):
    B.bloc(r, -w / 2, w / 2, 0, h, 0, prof + .04)
    if B.loin: return B.boite(r, -w / 2, w / 2, 0, h, 0, prof, "kit_poutre", "xXYZ")
    g = random.Random(5); e = .17 if not B.moyen else .36
    for j in range(max(1, int(h / (e * .9)))):
        for i in range(int(w / e) - j % 2): a = g.uniform(.4, .52) * e; B.tube([r.p(-w / 2 + e * (i + .5 + .5 * (j % 2)), e * .5 + j * e * .88, .0), r.p(-w / 2 + e * (i + .5 + .5 * (j % 2)), e * .5 + j * e * .88, prof + g.uniform(-.05, .05))], a, "kit_poutre", 7 if not B.moyen else 8, 0, True)
        if B.moyen: B.boite(r, -w / 2 + .1, w / 2 - .1, 0, h * .9, 0, prof * .9, "kit_poutre", "xXYZ"); 
def banc(side, x, t=4):
    def f(s, B, C, near):
        r = C.F[side].a(s.face(side, x), 0, .06); B.bloc(r, -.8, .8, 0, .46, 0, .42)
        for v in (-.62, .62): B.boite(r, v - .05, v + .05, -.1, .42, .02, .4, BP, "xXZ", t, "y", .01)
        for k in range(3): B.boite(r, -.8, .8, .42, .46, .02 + .13 * k, .13 + .13 * k, BP, "xXyYZ", t, "x", .008)
        for k in range(2): B.boite(r, -.8, .8, .62 + .15 * k, .72 + .15 * k, .0, .035, BP, "xXyYZ", t, "x", .008)
    return f
def tourelle(cx, cy, ray, h, mat, t=0, toit="kit_ardoise", n=10, pente=1.5, tb=0, bandeau="kit_pierre_taille", bas=-1.4, fen=((1, 1.2), (1, 4.2)), tv=None):
    """A round tower with its pointed roof, against a corner (shut)."""
    def f(s, B, C, near):
        k = n if not B.loin else 6; l = 2 * ray * math.tan(math.pi / k); Z = s.s0 + h
        for i in range(k):
            a = 2 * math.pi * (i + .5) / k; z = np.array([math.cos(a), math.sin(a), 0]); x = np.array([-math.sin(a), math.cos(a), 0]); r = R((cx + z[0] * ray, cy + z[1] * ray, 0), x, (0, 0, 1), z); T = []
            dehors = not (s.x0 - .3 < cx + z[0] * (ray + .6) < s.x1 + .3 and s.y0 - .3 < cy + z[1] * (ray + .6) < s.y1 + .3)
            if dehors and i % 2 == 0 and l > .7:
                for _, y in fen:
                    if s.s0 + y + 1.1 < Z - .3: T.append(fenetre(B, r, 0, s.s0 + y, .5, 1.1, dict(mur=mat, t=t, tour="bloc", bars=2, tb=tb, tv=tv or 1, tpo=1, toit=toit, tt=0, tp=0, pierre=bandeau, leger=1, genre=i % 5), False))
            mur(B, r, -l / 2, l / 2, bas, Z, mat, t, T); B.bute(r.P(np.array([(-l / 2, bas, 0), (l / 2, bas, 0), (l / 2, Z, 0), (-l / 2, Z, 0)], float)))
            B.boite(r, -l / 2 - .02, l / 2 + .02, Z - .2, Z, 0, .08, bandeau, "yYZ", 0, "x"); e = .32; L = ray + e; H_ = L * pente; q = math.hypot(H_, L); w = 2 * L * math.tan(math.pi / k) / 2; u = (r.y * H_ - z * L) / q
            tuiles(B, R(r.p(0, Z - .02 - e * pente * .0, e), x, u), [(-w, 0), (w, 0), (0, q)], toit); B.face(r, [(-w, Z - .02, e), (-w * ray / L, Z - .02, 0), (w * ray / L, Z - .02, 0), (w, Z - .02, e)][::-1], BP, tb)
        zt = Z + (ray + .32) * pente; B.tour((cx, cy, zt - .12), [(.12, 0), (.05, .15), (.09, .28), (.0, .40)], "kit_zinc", 8); B.loin or B.tube([(cx, cy, zt + .2), (cx, cy, zt + .95)], .014, "kit_fer", 4)
    return f
def gravats(*L, mat="kit_moellon"):
    """Heaps outside: (x, y, rx, ry, h)."""
    def f(s, B, C, near): [tas(B, (x, y, 0), rx, ry, h, (mat, "kit_moellon"), 34, 5) for x, y, rx, ry, h in L]
    return f
def poutres(*L):
    def f(s, B, C, near): [poutre(B, a, b) for a, b in L]
    return f
def grenier_ouvert(s, B, C, near):
    """Under a broken roof: the boards of the loft, a few rafters."""
    r = SOL.a(0, 0, C.HA + .03); nappe(B, r, [(s.x0 + .1, s.y0 + .1), (s.x1 - .1, s.y0 + .1), (s.x1 - .1, s.y1 - .1), (s.x0 + .1, s.y1 - .1)], 0, "kit_planches")
    for side in (C.A, C.Bs):                                 # the underside of the slopes: through a hole one sees boards, not the sky
        r, k, c = C.pente(side); w = C.lg[side] / 2 + .1; run = (C.runA if side == C.A else C.runB); nappe(B, r, [(-w, 0), (w, 0), (w, run / c), (-w, run / c)], -.07, "kit_planches", False, 2.)
def totem(x, y, num, h=5.2, w=3., t=0, angle=0.):
    """A sign on two posts by the road, seen from both sides."""
    def f(s, B, C, near):
        q = R((x, y, 0), (math.cos(angle), math.sin(angle), 0), (0, 0, 1)); b = w * .25
        for v in (-w * .3, w * .3): B.boite(q, v - .07, v + .07, -.6, h - .1, -.07, .07, BP, "xXzZ", t, "y"); B.bloc(q, v - .09, v + .09, 0, h, -.09, .09)
        B.boite(q, -w / 2 - .1, w / 2 + .1, h - b * .62, h + .02, -.05, .05, BP, "xXyYzZ", t, "x", .02)
        for g in (0, math.pi): enseigne(B, q.ry(g).a(0, 0, .02), 0, h - b * .56, num, w, w * .125, False)
        B.boite(q, -w / 2 - .22, w / 2 + .22, h + .02, h + .12, -.16, .16, "kit_zinc", "xXyYzZ")
    return f
def pompes(x, y, w=6.4, d=4.4, h=3.5, t=3, t2=0, num=None):
    """A canopy over two pumps in front of a road station."""
    def f(s, B, C, near):
        q = R((x, y, 0), (1, 0, 0), (0, 0, 1)); B.boite(q, -w / 2, w / 2, h, h + .42, -d / 2, d / 2, BP, "xXyYzZ", t2, "x", .02); B.boite(q, -w / 2 - .02, w / 2 + .02, h + .05, h + .19, -d / 2 - .02, d / 2 + .02, BP, "xXzZ", t, "x"); B.boite(q, -w / 2 - .06, w / 2 + .06, h + .42, h + .48, -d / 2 - .06, d / 2 + .06, "kit_zinc", "xXyYzZ")
        for v in (-w * .36, w * .36): B.boite(q, v - .12, v + .12, -.4, h, -.12, .12, BP, "xXzZ", t2, "y", .03); B.boite(q, v - .13, v + .13, -.1, .5, -.13, .13, BP, "xXzZY", t, "y", .03); B.bloc(q, v - .12, v + .12, 0, h, -.12, .12)
        B.boite(q, -w * .27, w * .27, -.3, .16, -.45, .45, "kit_pierre_seuil", "xXYzZ", 0, "x", .02); B.bloc(q, -w * .27, w * .27, 0, .16, -.45, .45)
        for v in (-.95, .95):
            p = q.a(v, .16, 0); B.bloc(p, -.32, .32, 0, 1.75, -.24, .24); B.boite(p, -.32, .32, 0, 1.35, -.24, .24, BP, "xXYzZ", t, "y", .03); B.boite(p, -.28, .28, 1.35, 1.75, -.2, .2, BP, "xXYzZ", t2, "y", .03)
            for g in (0, math.pi): z = p.ry(g); B.boite(z, -.2, .2, 1.0, 1.24, .24, .25, "kit_zinc", "Z"); B.boite(z, -.22, .22, .3, .85, .24, .255, BP, "xXyYZ", 12, "y", .01)
            B.loin or B.tube([p.p(.32, 1.0, 0), p.p(.52, .75, .05), p.p(.5, .3, .1), p.p(.36, .62, .12)], .02, "kit_fer", 6)
    return f
def etal(side, x, w=3.2, t=11, tons=(11, 12, 3)):
    """A stall of fruit crates under a striped blind."""
    from corps import marquise_toile
    def f(s, B, C, near):
        r = C.F[side].a(s.face(side, x), 0, .0); marquise_toile(B, r, -w / 2, w / 2, 2.55, 1.5, t); g = random.Random(3); n = int(w / .62); B.bloc(r, -w / 2, w / 2, 0, .8, .12, .95)
        for i in range(n):
            q = r.a(-w / 2 + w * (i + .5) / n, 0, .5); q = R(q.o, q.x, q.y, q.z); B.boite(q, -.27, .27, 0, .55, -.34, .34, "kit_planches", "xXZ", 0, "x"); B.boite(q, -.28, .28, .55, .72, -.36, .40, "kit_planches", "xXyYZ", 0, "x", .008)
            if B.loin: continue
            for _ in range(16 if not B.moyen else 4): e = .045 if not B.moyen else .1; o = q.p(g.uniform(-.21, .21), .72, g.uniform(-.28, .3)); B.tour(o, [(0, e * 1.3), (e * .8, e), (e, 0)][::-1], BP, 6, tons[i % len(tons)])
    return f
def facade(X, side="s"):
    """Flat pillars of cut stone up a noble front, and its gable with a round window over the door."""
    from corps import pilastre
    def f(s, B, C, near):
        ht = s.zs[-1] - .12; [pilastre(C, side, x, .5, -.2, ht, .12, "kit_pierre_taille") for x in X if not any(h[0] - .3 < x < h[2] + .3 for h in C.H[side])]
        r = C.F[side]; y = C.he(side) + .02; w, h, p = 2.5, 1.75, .24; B.face(r, [(-w, y, p), (w, y, p), (0, y + h, p)], "kit_crepi", s.d.get("tl", 0)); q = math.hypot(w, h)
        if not B.loin: B.tour(r.p(0, y + .62, p + .0), [(.0, .0)], "kit_fer", 3) if 0 else B.tri(BP, [r.p(math.cos(a) * .3, y + .62 + math.sin(a) * .3, p + .03) for a in np.linspace(0, 2 * math.pi, 13)[:-1]], r.z, [(math.cos(a) * .3 + .3, math.sin(a) * .3 + .3) for a in np.linspace(0, 2 * math.pi, 13)[:-1]], 10); B.tube([r.p(math.cos(a) * .33, y + .62 + math.sin(a) * .33, p + .02) for a in np.linspace(0, 2 * math.pi, 13)], .05, "kit_pierre_taille", 6)
        B.boite(r, -w - .1, w + .1, y - .16, y + .06, 0, p + .1, "kit_pierre_taille", "xXyYZ", 0, "x", .02)
        for g in (-1, 1): u = (r.x * -g * w + r.y * h) / q; k = R(r.p(g * w, y, 0), u, np.cross(r.z, u) if g < 0 else np.cross(u, r.z) * -1); k = R(k.o, u, np.cross(r.z, u), r.z); lo, hi = ((0, .16) if g < 0 else (-.16, 0)); B.boite(k, -.12, q + .06, lo, hi, 0, p + .12, "kit_pierre_taille", "xXyYZ", 0, "x", .02)
        yl = h / 1; L = 2.2 if near or B.moyen else 2.2; k_ = C.tan(side); d = h / k_
        for g in (-1, 1): B.face(r, ([(g * w, y + .1, p), (0, y + h + .1, p), (0, y + h + .1, -d - .1), (g * w, y + .1, -.02)])[::-g], "kit_zinc")
    return f
def toile(t, prof=1.15, blanc=0):
    """A striped blind under the sign of a shop."""
    def f(s, B, C, near):
        dv = s.d["devanture"]; r = C.F[dv["cote"]]; x0, x1 = sorted((s.face(dv["cote"], dv["de"]), s.face(dv["cote"], dv["a"]))); y = s.s0 + min(2.72, s.hs[0] - .42) - .10; n = max(4, round((x1 - x0) / .34)); w = (x1 - x0) / n; dy = -.36; n = n if not B.loin else 1; w = (x1 - x0) / n
        for i in range(n):
            a, b = x0 + w * i, x0 + w * (i + 1); tt = t if i % 2 or B.loin else blanc; q = [(a, y + dy, prof), (b, y + dy, prof), (b, y, .14), (a, y, .14)]; e = [(a, y + dy - .15, prof), (b, y + dy - .15, prof), (b, y + dy, prof), (a, y + dy, prof)] if not near else [(a, y + dy - .11, prof), ((a + b) / 2, y + dy - .17, prof), (b, y + dy - .11, prof), (b, y + dy, prof), (a, y + dy, prof)]
            for p in (q, e): B.face(r, p, BP, tt); B.face(r, p[::-1], BP, tt)
        B.tube([r.p(x0, y + dy, prof), r.p(x1, y + dy, prof)], .016, "kit_fer", 6); B.loin or [B.tube([r.p(x, y - .5, .12), r.p(x, y + dy, prof - .02)], .012, "kit_fer", 5) for x in (x0 + .05, x1 - .05)]
    return f
def faitage(mat):
    """Closes the slit under the ridge tiles of a long low roof."""
    def f(s, B, C, near):
        if B.loin: return
        x = C.axe == "x"; r = R((C.cx, C.cy, C.Z), (1, 0, 0) if x else (0, 1, 0), (0, 0, 1)); L = C.L / 2 + C.og - .05; B.boite(r, -L, L, -.12, .22, -.05, .05, mat, "xXzZY", 0, "x")
    return f
