"""Broken houses: walls with torn tops, heaps of stones, burnt roofs. Our own design."""
from libre import *
def bruit1(x, g): return .5 + .28 * math.sin(x * 1.13 + g) + .16 * math.sin(x * 2.7 + g * 2.1) + .06 * math.sin(x * 6.1 + g * .7)
def mur_casse(B, r, x0, x1, bas, haut, e, dehors, dedans, t, trous=(), pas=.42):
    """A wall e thick whose top is torn: haut(x) gives its height. It stops people as it is seen."""
    if B.loin: pas = max(1.6, (x1 - x0) / 7)
    if B.moyen: pas = max(.8, (x1 - x0) / 16)
    X = sorted({round(v, 3) for v in [x0, x1, *[c for h in trous for c in (h[0], h[2]) if x0 < c < x1], *np.linspace(x0, x1, max(2, round((x1 - x0) / pas)) + 1)[1:-1]]}); X = [v for i, v in enumerate(X) if i == 0 or v - X[i - 1] > .06]; H = []
    for a, b in zip(X, X[1:]): H.append(max(bas + .1, round(haut((a + b) / 2) / .24) * .24))
    for i, (a, b, h) in enumerate(zip(X, X[1:], H)):
        m = (a + b) / 2; P = [(bas, h)]
        for q in trous:
            if q[0] - .01 < m < q[2] + .01: P = [(bas, min(q[1], h))] + ([(q[3], h)] if h > q[3] + .1 else [])
        for lo, hi in P:
            if hi - lo < .04: continue
            n = 1 if B.loin else max(1, round((hi - lo) / (.7 if not B.moyen else 2.2))); L = [lo + (hi - lo) * k / n for k in range(n + 1)]
            for u, v in zip(L, L[1:]): B.face(r, [(a, u, 0), (b, u, 0), (b, v, 0), (a, v, 0)], dehors, t); B.face(r, [(b, u, -e), (a, u, -e), (a, v, -e), (b, v, -e)], dedans, t)
            B.face(r, [(a, hi, 0), (b, hi, 0), (b, hi, -e), (a, hi, -e)], "kit_moellon"); lo > bas + .1 and B.face(r, [(a, lo, -e), (b, lo, -e), (b, lo, 0), (a, lo, 0)], "kit_moellon")
            for k, x, g in ((i - 1, a, -1), (i + 1, b, 1)):
                vo = H[k] if 0 <= k < len(H) else bas; ouvert = any(q[0] - .01 < (X[k] + X[k + 1]) / 2 < q[2] + .01 for q in trous) if 0 <= k < len(H) else 0; z0 = max(lo, min(vo, hi)) if not ouvert or any(q[0] - .01 < m < q[2] + .01 for q in trous) else lo
                if hi - z0 > .03: q = [(x, z0, 0), (x, z0, -e), (x, hi, -e), (x, hi, 0)]; B.face(r, q if g > 0 else q[::-1], "kit_moellon")
            B.bloc(r, a, b, lo, hi, -e, 0, "xXYZz")
            if not B.loin and not B.moyen and hi == h and B.r.random() < .7: w = B.r.uniform(.16, .3); B.boite(r.a(B.r.uniform(a, b), hi + .05, -e * B.r.uniform(.3, .7)).ry(B.r.uniform(-.5, .5)).rz(B.r.uniform(-.15, .15)), -w / 2, w / 2, -.07, .07, -w * .4, w * .4, "kit_moellon", ch=.02)
def tas(B, o, rx, ry, h, mat=("kit_moellon",), n=46, planche=5):
    """A heap of what fell: stones, bricks, broken boards. One can climb on it, not walk through it."""
    o = np.array(o, float); K = 8; A = [(math.cos(k * 2 * math.pi / K), math.sin(k * 2 * math.pi / K)) for k in range(K)]; P1 = [o + [c * rx, s * ry, -.05] for c, s in A]; P2 = [o + [c * rx * .45, s * ry * .45, h * .85] for c, s in A]
    for k in range(K): j = (k + 1) % K; B.bute([P1[k], P1[j], P2[j], P2[k]])
    B.bute(P2)
    for k in range(K): j = (k + 1) % K; r = SOL; B.face(r, [P1[k], P1[j], P2[j] * [1, 1, .9], P2[k] * [1, 1, .9]], mat[0]); 
    B.face(SOL, [p * [1, 1, .9] for p in P2], mat[0])
    if B.loin: return
    for i in range(n if not B.moyen else n // 4):
        a, d = B.r.random() * 6.28, math.sqrt(B.r.random()); x, y = math.cos(a) * d * rx, math.sin(a) * d * ry; z = h * .85 * min(1, (1 - d) / .55); s = B.r.uniform(.07, .17) * (1.4 if d < .5 else 1); q = R(o + [x, y, z + s * .25], (1, 0, 0), (0, 0, 1)).ry(B.r.random() * 6).rz(B.r.uniform(-.6, .6)).rx(B.r.uniform(-.5, .5)); B.boite(q, -s * 1.2, s * 1.2, -s * .7, s * .7, -s, s, mat[i % len(mat)], ch=.02)
    for i in range(planche if not B.moyen else 0): a = B.r.random() * 6.28; l = B.r.uniform(.5, 1.3); q = R(o + [math.cos(a) * rx * .4, math.sin(a) * ry * .4, h * B.r.uniform(.4, .9)], (1, 0, 0), (0, 0, 1)).ry(B.r.random() * 6).rz(B.r.uniform(-.5, .7)); B.boite(q, -l, l, -.02, .02, -.07, .07, "kit_planches" if i % 2 else "kit_poutre", fil="x")
def poutre(B, a, b, s=.10, mat="kit_poutre", dur=True):
    a, b = np.array(a, float), np.array(b, float); L = np.linalg.norm(b - a); x = (b - a) / L; y = np.cross((0, 0, 1.), x) if abs(x[2]) < .95 else np.array([0, 1., 0]); y /= np.linalg.norm(y); r = R(a, x, y); B.boite(r, 0, L, -s, s, -s * 1.1, s * 1.1, mat, "xXyYzZ", 0, "x", .012); dur and B.bloc(r, 0, L, -s, s, -s, s)
def ruine(s, B, C, near):
    """The part without a roof, beside the part that still stands: d['ruine'] = (x0, y0, x1, y1, side where the house stands)."""
    d = s.d["ruine"]; x0, y0, x1, y1 = d["pied"]; cx, cy = (x0 + x1) / 2, (y0 + y1) / 2; e = .4; M = s.d["murs"][0]; W, D = x1 - x0, y1 - y0; F = dict(s=R((cx, y0, 0), (1, 0, 0), (0, 0, 1)), n=R((cx, y1, 0), (-1, 0, 0), (0, 0, 1)), e=R((x1, cy, 0), (0, 1, 0), (0, 0, 1)), w=R((x0, cy, 0), (0, -1, 0), (0, 0, 1))); g = d.get("g", 1.); H = d.get("h", 3.6); s0 = s.s0; plein = d["contre"]
    for k, side in enumerate("snew"):
        if side == plein: continue
        l = (W if side in "sn" else D) / 2; f = F[side]; tr = [(x - w / 2, a, x + w / 2, b) for sd, x, w, a, b in d["trous"] if sd == side]; prox = lambda x: dict(e=x if side == "s" else -x, w=-x if side == "s" else x, n=x if side == "e" else -x, s=-x if side == "e" else x).get(plein, 0) / max(l, .1)
        mur_casse(B, f, -l, l, s.d.get("bas", -1.4), lambda x: max(.5, H * (.42 + .75 * bruit1(x, g + k * 1.9)) + prox(x) * H * .22), e, M[1], d.get("dedans", "kit_crepi_use"), M[2], tr)
        for a, b, c, z in tr:
            if b < s0 + .2: B.boite(f, a - .03, c + .03, s0 - .12, s0 + .01, -e, .06, "kit_pierre_seuil", "xXyYZ", 0, "x"); s0 > .06 and marches(B, f, (a + c) / 2, c - a + .4, s0, sous=3)
            else: B.boite(f, a - .08, c + .08, b - .08, b + .01, -e, .08, C.pierre, "xXyYZ", 0, "x", .012); near and B.boite(f, a, a + .06, b, z, -.24, -.17, "kit_bois_peint", "xXyYZz", s.d.get("tb", 8), "y")
    q = SOL.a(0, 0, s0); nx, ny = max(1, round(W / 1.)), max(1, round(D / 1.))
    for i in range(nx if not B.loin else 1):
        for j in range(ny if not B.loin else 1): a, b, c, z = x0 + W * i / (nx if not B.loin else 1), x0 + W * (i + 1) / (nx if not B.loin else 1), y0 + D * j / (ny if not B.loin else 1), y0 + D * (j + 1) / (ny if not B.loin else 1); B.face(q, [(a, c), (b, c), (b, z), (a, z)], "kit_pierre_seuil" if (i * 7 + j * 3) % 5 else "kit_planches")
    B.bute([(x0, y0, s0), (x1, y0, s0), (x1, y1, s0), (x0, y1, s0)])
    for o, rx, ry, h in d.get("tas", []): tas(B, (o[0], o[1], s0), rx, ry, h, (M[1] if M[1] in ("kit_moellon", "kit_brique", "kit_brique_claire") else "kit_moellon", "kit_moellon"))
    for a, b in d.get("poutres", []): poutre(B, a, b)
def braises(s, B, C, near):
    """What the fire left: soot over the holes of the walls, a black roof."""
    for side in "snew":
        f = C.F[side]
        for a, b, c, z in C.H[side]: p, q = f.p(a - .35, 0, -.5), f.p(c + .35, 0, .3); B.suie.append((min(p[0], q[0]), min(p[1], q[1]), max(p[0], q[0]), max(p[1], q[1]), z - .35, z + 1.7, 1.35))
    B.suie.append((s.x0 - 2, s.y0 - 2, s.x1 + 2, s.y1 + 2, C.HA - .1, C.Z + 9, 1.25)); r = SOL.a(0, 0, C.HA + .02); nappe(B, r, [(s.x0 + .1, s.y0 + .1), (s.x1 - .1, s.y0 + .1), (s.x1 - .1, s.y1 - .1), (s.x0 + .1, s.y1 - .1)], 0, "kit_planches")
def trous_toit(seuil, g=1., cote=None):
    def f(side, x, y): return (.5 + .32 * math.sin(x * .83 + g) * math.cos(y * .9 + g * 2) + .22 * math.sin(x * 2.1 + y * 1.6 + g * 3) + .10 * math.sin(x * 5.3 - y * 4.1)) > seuil
    return f
