"""Paths of gravel from the places to the nearest road, laid on the true ground. Written by pose.py (log/allees.json), built here."""
import sys; sys.path.insert(0, __file__.rsplit("/", 1)[0])
from meubles import *
from carte import sol as SL
def allee(P, w):
    def f(b):
        x0, y0 = P[0]; z0 = SL(x0, y0); Q = [np.array(P[0], float)]
        for p in P[1:]:
            p = np.array(p, float); L = np.linalg.norm(p - Q[-1]); n = max(1, int(L / (.7 if not b.loin else 2.5))); a = Q[-1]; Q += [a + (p - a) * i / n for i in range(1, n + 1)]
        Q = np.array(Q); T_ = np.gradient(Q, axis=0); T_ /= np.maximum(np.linalg.norm(T_, axis=1, keepdims=True), 1e-9); N = np.stack([-T_[:, 1], T_[:, 0]], 1); d = np.r_[0, np.cumsum(np.linalg.norm(np.diff(Q, axis=0), axis=1))]; r = b.r; V, U, S_ = [], [], []; m = 5
        for i, p in enumerate(Q):
            e = w * (1 + .10 * math.sin(d[i] * .9) + .07 * math.sin(d[i] * 2.3 + 1)) / 2
            for k, u in enumerate((-1.25, -.8, 0, .8, 1.25)): q = p + N[i] * e * u; V.append((q[0] - x0, q[1] - y0, SL(*q) - z0 + (.055, .065, .055, .065, .055)[k] - (.075 if k in (0, 4) else 0))); U.append((u * e / 3, d[i] / 3)); S_.append(.9 if k in (0, 4) else .45)
        n = len(Q); X = [t for i in range(n - 1) for k in range(m - 1) for t in ((i * m + k + 1, i * m + k, (i + 1) * m + k), (i * m + k + 1, (i + 1) * m + k, (i + 1) * m + k + 1))]; b.tri("dec_ballast", V, (0, 0, 1), U, X, STRAT, S_, 0)
        L = []
        for _ in range(int(d[-1] * 1.6) if not b.loin else 0): i = r.randrange(n); s = r.choice((-1, 1)); q = Q[i] + N[i] * s * (w / 2 + r.uniform(-.05, .30)); L.append((q[0] - x0, q[1] - y0, SL(*q) - z0 + .01, r.uniform(.35, .8), r.choice(("herbe", "herbe", "pissenlit", "herbe", "dock"))))
        herbes(b, L); cailloux(b, [((q := Q[r.randrange(n)] + N[0] * r.uniform(-w / 2, w / 2))[0] - x0, q[1] - y0, SL(*q) - z0 + .06, r.uniform(.015, .04)) for _ in range(int(d[-1] * 1.2))], "dec_ballast")
    return f
if __name__ == "__main__":
    P = Paquet()
    for n, (pts, w) in json.load(open(ICI + "/log/allees.json")).items(): P.ajoute(n, allee(pts, w), 5, sol=False, porte=.6, seuil=.5)
    P.ecrit("plus_allees")
