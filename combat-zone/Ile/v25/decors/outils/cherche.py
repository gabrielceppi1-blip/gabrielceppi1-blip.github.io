"""Looks for a flat and free rectangle near a place. Trees, bushes and stones may be taken away (they are listed)."""
from carte import *
BIG = ("sapin", "arbre_", "buisson", "rocher", "bois_mort", "bois_arbre", "stere")
def rayon(n): a = AS.get(n); return 0 if a is None else max(abs(v) for v in a[2][:2] + a[3][:2])
def boite(q, n):
    """Corners of an object on the map."""
    a = AS.get(n); x0, y0, x1, y1 = (a[2][0], a[2][1], a[3][0], a[3][1]) if a else (-.5, -.5, .5, .5); c, s, k = math.cos(math.radians(q[3])), math.sin(math.radians(q[3])), q[4] if len(q) > 4 else 1
    return [(q[0] + (u * c - v * s) * k, q[1] + (u * s + v * c) * k) for u, v in ((x0, y0), (x1, y0), (x1, y1), (x0, y1))]
TOUT = [(n, i, q, rayon(n)) for n, L in INST.items() for i, q in enumerate(L) if not n.startswith(("voie", "viaduc", "tunnel"))]; _T = np.array([(q[0], q[1], r) for n, i, q, r in TOUT])
def sat(A, B):
    for P in (A, B):
        for i in range(4):
            ax = np.array((P[(i + 1) % 4][1] - P[i][1], P[i][0] - P[(i + 1) % 4][0])); a, b = [ax @ np.array(p) for p in A], [ax @ np.array(p) for p in B]
            if max(a) < min(b) or max(b) < min(a): return False
    return True
def dedans(x, y, w, h, a, marge=0.):
    c, s = math.cos(math.radians(a)), math.sin(math.radians(a)); R = [(x + u * c - v * s, y + u * s + v * c) for u, v in ((-w / 2 - marge, -h / 2 - marge), (w / 2 + marge, -h / 2 - marge), (w / 2 + marge, h / 2 + marge), (-w / 2 - marge, h / 2 + marge))]; out = []
    for i in np.where(np.hypot(_T[:, 0] - x, _T[:, 1] - y) < math.hypot(w, h) / 2 + marge + np.minimum(_T[:, 2], 40))[0]:
        n, k, q, r = TOUT[i]
        if n.startswith(("sapin", "arbre_")): B_ = [(q[0] + u, q[1] + v) for u, v in ((-.5, -.5), (.5, -.5), (.5, .5), (-.5, .5))]
        else: B_ = boite(q, n)
        if sat(R, B_): out.append((n, k, q))
    return out
def cherche(x, y, w, h, rmax=40, angles=None, ignore=(), dz=.8, croute=3.6, n=3, pas=2., bonus=None):
    L = []
    for u in np.arange(-rmax, rmax + .1, pas):
        for v in np.arange(-rmax, rmax + .1, pas):
            if math.hypot(u, v) > rmax: continue
            X, Y = x + u, y + v
            if route(X, Y) < min(w, h) / 2 + croute or rail(X, Y) < min(w, h) / 2 + 4: continue
            for a in (angles if angles is not None else range(0, 180, 15)):
                z0, z1, zc = plat(X, Y, w, h, a)
                if z1 - z0 > dz or zc < .6: continue
                c, s = math.cos(math.radians(a)), math.sin(math.radians(a))
                if min(route(X + p * c - q * s, Y + p * s + q * c) for p in (-w / 2, 0, w / 2) for q in (-h / 2, 0, h / 2)) < croute: continue
                D_ = dedans(X, Y, w, h, a, .3); dur = [d for d in D_ if not d[0].startswith(BIG) and d[0] not in ignore]
                if dur: continue
                L.append((math.hypot(u, v) * .12 + (z1 - z0) * 6 + len(D_) * .8 + (bonus(X, Y, a) if bonus else 0), round(X, 1), round(Y, 1), a, round(z0, 2), round(z1, 2), len(D_)))
    L.sort(); out = []
    for q in L:
        if all(math.hypot(q[1] - p[1], q[2] - p[2]) > 8 for p in out): out.append(q)
        if len(out) == n: break
    return out
