"""Walls one does not see: what stops the body inside the rooms with nothing drawn close to it. And the other way round, what is drawn big and stops nobody. python3 invisibles.py <kind>…"""
import sys, traceback; sys.path.insert(0, "/tmp/claude-0/s/676820219990/scratchpad/v18/outils")
import maisons as _m, numpy as np
V = .12
def sample(T, step):
    out = []
    for t in T:
        a, b, c = t; e = max(np.linalg.norm(b - a), np.linalg.norm(c - a), np.linalg.norm(c - b)); n = min(400, max(1, int(np.ceil(e / step)))); u, v = np.meshgrid(np.arange(n + 1) / n, np.arange(n + 1) / n); k = u + v <= 1.0001; out.append(a + u[k][:, None] * (b - a) + v[k][:, None] * (c - a))
    return np.concatenate(out) if out else np.zeros((0, 3))
old = _m.Maison.fini
def fini(self, lum=None):
    import io, contextlib
    with contextlib.redirect_stdout(io.StringIO()): old(self, lum)
    lo = np.array([min(r["x0"] for r in self.rooms), min(r["y0"] for r in self.rooms), min(r["z"] for r in self.rooms)]) - 1.; hi = np.array([max(r["x1"] for r in self.rooms), max(r["y1"] for r in self.rooms), max(r["z"] + r["h"] for r in self.rooms)]) + 1.
    key = lambda P: (lambda i: i[:, 0] * 4000003 + i[:, 1] * 2003 + i[:, 2])(np.floor((P - lo) / V).astype(np.int64) + 5)
    vis = [t[..., :3] for (l, m), t in self.L.items() if l in ("near", "meuble", "in", "abri") and len(t)] + [np.array([[q[0], q[1], q[2]], [q[0], q[2], q[3]]], float) for m, q, uv, n in self.quads]
    for it in self.items:
        for m, P, N, X in _m.pose(it): vis.append(P[X])
    T = np.concatenate(vis); T = T[((T.max(1) > lo) & (T.min(1) < hi)).all(1)]; P = sample(T, V * .8); P = P[((P > lo) & (P < hi)).all(1)]; S = np.unique(key(P)); D = np.unique(np.concatenate([S + a * 4000003 + b * 2003 + c for a in (-1, 0, 1) for b in (-1, 0, 1) for c in (-1, 0, 1)]))
    C = self.col[..., :3]
    if self.extra:                                          # not the furniture: a table stops the body between its legs too
        f = lambda T: [tuple(v) for v in np.round(T.reshape(len(T), 9), 2).tolist()]; E = set(f(np.concatenate(self.extra)[..., :3])); C = C[[q not in E for q in f(C)]]
    C = C[((C.max(1) > lo) & (C.min(1) < hi)).all(1)]; n = np.cross(C[:, 1] - C[:, 0], C[:, 2] - C[:, 0]); n /= np.maximum(np.linalg.norm(n, axis=1, keepdims=True), 1e-9); st = np.abs(n[:, 2]) < .6; Q = sample(C[st], .11); I = np.zeros(len(Q), bool)
    for r in self.rooms: I |= (Q[:, 0] > r["x0"] + .1) & (Q[:, 0] < r["x1"] - .1) & (Q[:, 1] > r["y0"] + .1) & (Q[:, 1] < r["y1"] - .1) & (Q[:, 2] > r["z"] + .3) & (Q[:, 2] < r["z"] + 1.7)
    Q = Q[I]; bad = Q[~np.isin(key(Q), D)]; txt = ""
    if len(bad):
        g = np.round(bad / .6).astype(int); u, i, c = np.unique(g, axis=0, return_inverse=True, return_counts=True); o = np.argsort(-c)[:7]; txt = " ".join(f"({bad[i.ravel() == k].mean(0)[0]:.1f} {bad[i.ravel() == k].mean(0)[1]:.1f} {bad[i.ravel() == k].mean(0)[2]:.1f})x{c[k]}" for k in o if c[k] > 3)
    print(f"{self.kind}: {len(bad)} points sur {len(Q)} où l'on bute sans rien voir {txt}")
_m.Maison.fini = fini
for _k in sys.argv[1:]:
    try: exec(open(f"/tmp/claude-0/s/676820219990/scratchpad/v18/plans/{_k}.py").read(), {"__name__": "__main__"})
    except Exception as e: print(_k, "ERREUR", type(e).__name__, str(e)[:120])
