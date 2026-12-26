"""The railway of the second map and what it crosses (see voie.py); a road that passes under the viaduct is no crossing."""
import json, math
import numpy as np
HALF = 3.3                                        # half a road, as it is drawn
DECK = 2.02                                       # half the wooden deck, across the rails
TOP = .325                                        # the deck above the level of the track; the rails end at .33
def S(x, a, b): t = np.clip((x - a) / (b - a), 0, 1); return t * t * (3 - 2 * t)
class Track:
    def __init__(s, J):
        s.R = np.array(J["rail"]); s.d = np.r_[0, np.cumsum(np.hypot(*np.diff(s.R[:, :2], axis=0).T))]; s.roads = [np.array(r) for r in J["roads"]]; s.cross = s.crossings()
    def at(s, k): return np.array([np.interp(k, s.d, s.R[:, i]) for i in range(3)])
    def side(s, k): a, b = s.at(k - .8), s.at(k + .8); t = (b - a)[:2]; t /= np.linalg.norm(t); return np.array((-t[1], t[0], 0))
    def crossings(s):
        """[x, y, place along the track, direction of the road, height, number of the road, place along the road]: exactly where the two axes meet."""
        out = []
        for n, r in enumerate(s.roads):
            q = np.r_[0, np.cumsum(np.hypot(*np.diff(r[:, :2], axis=0).T))]
            for i in range(len(r) - 1):
                k = np.hypot(*(s.R[:, :2] - r[i, :2]).T)
                if k.min() > 4: continue
                for j in range(max(0, k.argmin() - 3), min(len(s.R) - 1, k.argmin() + 4)):
                    p, u, a, v = r[i, :2], r[i + 1, :2] - r[i, :2], s.R[j, :2], s.R[j + 1, :2] - s.R[j, :2]; D = u[0] * v[1] - u[1] * v[0]
                    if abs(D) < 1e-9: continue
                    t, w = ((a - p)[0] * v[1] - (a - p)[1] * v[0]) / D, ((a - p)[0] * u[1] - (a - p)[1] * u[0]) / D
                    if 0 <= t < 1 and 0 <= w < 1:
                        k = float(s.d[j] + w * (s.d[j + 1] - s.d[j])); c = p + u * t
                        if abs(float(s.at(k)[2]) - float(r[i, 2] + (r[i + 1, 2] - r[i, 2]) * t)) > 2.5: continue
                        c = p + u * t; o = r[min(i + 3, len(r) - 1), :2] - r[max(i - 2, 0), :2]
                        out.append((float(c[0]), float(c[1]), k, math.degrees(math.atan2(o[1], o[0])), float(s.at(k)[2]), n, float(q[i] + t * (q[i + 1] - q[i]))))
        return out
    def from_track(s, x, y):
        """Distance to the axis of the track, and its height there."""
        k = np.hypot(s.R[:, 0] - x, s.R[:, 1] - y); i = int(k.argmin()); best = (1e9, 0, 0)
        for j in (i - 1, i):
            if 0 <= j < len(s.R) - 1:
                a, v = s.R[j], s.R[j + 1] - s.R[j]; t = min(1, max(0, ((x - a[0]) * v[0] + (y - a[1]) * v[1]) / (v[0] ** 2 + v[1] ** 2))); d = math.hypot(x - a[0] - v[0] * t, y - a[1] - v[1] * t)
                if d < best[0]: best = (d, a[2] + v[2] * t, s.d[j] + t * (s.d[j + 1] - s.d[j]))
        return best
    def from_road(s, c, x, y):
        """Signed distance to the axis of the road of a crossing, and the place along it."""
        r = s.roads[c[5]]; k = np.hypot(r[:, 0] - x, r[:, 1] - y); i = int(k.argmin()); best = (1e9, 0, 0)
        for j in (i - 1, i):
            if 0 <= j < len(r) - 1:
                a, v = r[j], r[j + 1] - r[j]; l = math.hypot(v[0], v[1]); t = ((x - a[0]) * v[0] + (y - a[1]) * v[1]) / l ** 2; t = min(1, max(0, t)); d = math.hypot(x - a[0] - v[0] * t, y - a[1] - v[1] * t)
                if d < abs(best[0]): best = (math.copysign(d, v[0] * (y - a[1]) - v[1] * (x - a[0])), j + t, a[2] + v[2] * t)
        return best
    def edges(s, c, off, half=HALF):
        """Where the line of the track moved by off meets the two edges of the road: two places along the track."""
        out = []
        for e in (-1, 1):
            f = lambda k: s.from_road(c, *(s.at(k) + s.side(k) * off)[:2])[0] - e * half
            K = np.arange(c[2] - 9, c[2] + 9.01, .25); F = [f(k) for k in K]; best = None
            for a, b, u, v in zip(K, K[1:], F, F[1:]):
                if u * v <= 0:
                    for _ in range(18):
                        m = (a + b) / 2
                        if f(a) * f(m) <= 0: b = m
                        else: a = m
                    if best is None or abs(a - c[2]) < abs(best - c[2]): best = a
            out.append(best)
        return sorted(out)
    def ballast(s, k):
        """How much the gravel rises to fill the edge of a deck."""
        up = 0
        for c in s.cross:
            if abs(k - c[2]) < 14: a, b = [f(v) for f, v in zip((min, max), zip(*[s.edges(c, o) for o in (-DECK, 0, DECK)]))]; up = max(up, float(1 - S(max(a - k, k - b, 0.), .5, 3.6)))
        return up
    def slope(s, z, zr, d):
        """Height of a road near the track: flat on the crossing, then down in a few metres."""
        return z + (zr + TOP - .03 - z) * float(1 - S(d, 3., 9.))
    def roads_up(s):
        """The roads with their small humps: [[x, y, z]…] for all, and the points moved."""
        out = [r.copy() for r in s.roads]
        for c in s.cross:
            r = out[c[5]]
            for i in range(len(r)):
                if math.hypot(r[i, 0] - c[0], r[i, 1] - c[1]) < 16:
                    d, zr, _ = s.from_track(*r[i, :2]); r[i, 2] = s.slope(r[i, 2], zr, d) - (.005 + c[5] * .004) * float(1 - S(d, 3., 9.))
        return [r.round(3).tolist() for r in out]
    def ground_up(s, H, up):
        """The earth follows the humps of the roads, and stays under the track."""
        H = H.copy(); h = (H.shape[0] - 1) // 2
        for c in s.cross:
            r = np.array(up[c[5]])
            for i in range(int(h - c[1]) - 16, int(h - c[1]) + 18):
                for j in range(int(c[0] + h) - 16, int(c[0] + h) + 18):
                    x, y = j - h, h - i; rd, p, _ = s.from_road(c, x, y); td, zr, _ = s.from_track(x, y)
                    if abs(rd) > 7 or p <= 0 or p >= len(r) - 1.001: continue
                    q = int(p); z = r[q, 2] + (r[q + 1, 2] - r[q, 2]) * (p - q) - .075; old = s.from_road(c, x, y)[2]
                    if z + .075 - old < .005: continue
                    H[i, j] = max(H[i, j], H[i, j] + (z - H[i, j]) * float((1 - S(abs(rd), 4.4, 7.)) * S(td, 2.5, 3.5)))
        return H
    def bridge(s, ground, J):
        """From one bank to the other: the first and the last place where the earth is well under the track."""
        L = [k for k in np.arange(60, s.d[-1] - 60, .25) if ground(*s.at(k)[:2]) < s.at(k)[2] - .45]; return (L[0], L[-1]) if L else None
def signals(T, clear=lambda x, y: True):
    """The lights: on the right of the driver, before the track, turned to him. [x, y, degrees]"""
    out = []
    for c in T.cross:
        r = np.array(T.roads[c[5]]); q = np.r_[0, np.cumsum(np.hypot(*np.diff(r[:, :2], axis=0).T))]
        for e in (1, -1):                                   # e: the way he drives along the road
            best = None
            for lat in (4.35, 4.7, 5.1):
                for back in np.arange(3, 12, .25):
                    k = c[6] - e * back; p = np.array([np.interp(k, q, r[:, i]) for i in (0, 1)]); a, b = [np.array([np.interp(k + u, q, r[:, i]) for i in (0, 1)]) for u in (-1, 1)]; t = (b - a) / np.linalg.norm(b - a) * e; x, y = p + np.array((t[1], -t[0])) * lat; d = T.from_track(x, y)[0]
                    if d < 3.9 or min(abs(T.from_road(c, x, y)[0]), 99) < 4.2 or not clear(x, y): continue
                    w = d + (lat - 4.35) * 1.5
                    if best is None or w < best[0]: best = (w, float(x), float(y), math.degrees(math.atan2(t[1], t[0])) - 90)
            if best: out.append(best[1:])
            else: print("PAS DE FEU", c[:2], e)
    return out
