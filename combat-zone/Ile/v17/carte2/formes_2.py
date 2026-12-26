"""A small workshop for objects made of flat faces, without Blender: the same pieces as outils.py (poly, box, bar, rail, hull), written in the pack format of the game.
The materials are those the game already has, called by their names: a new object weighs only its shape."""
import json, math
import numpy as np
V = lambda *a: np.array(a, float)
def T(p): m = np.eye(4); m[:3, 3] = p; return m
def turn(a): c, s = math.cos(math.radians(a)), math.sin(math.radians(a)); m = np.eye(4); m[:2, :2] = ((c, -s), (s, c)); return m
def tilt(a): c, s = math.cos(math.radians(a)), math.sin(math.radians(a)); m = np.eye(4); m[1:3, 1:3] = ((c, -s), (s, c)); return m
ASSETS = {}
class Asset:
    def __init__(s, name): s.name, s.g, s.col, s.M = name, {}, [], np.eye(4); ASSETS[name] = s
    def at(s, p): return s.M[:3, :3] @ np.asarray(p, float) + s.M[:3, 3]
    def tri(s, P, m, layers="near far", col=True, N=None, U=None, metres=3.):
        """Loose triangles (n, 3, 3) with their own directions."""
        P = np.asarray(P, float).reshape(-1, 3); Q = P @ s.M[:3, :3].T + s.M[:3, 3]; t = Q.reshape(-1, 3, 3); f = np.cross(t[:, 1] - t[:, 0], t[:, 2] - t[:, 0]); f /= np.maximum(np.linalg.norm(f, axis=1, keepdims=True), 1e-9)
        N = np.repeat(f, 3, 0) if N is None else np.asarray(N, float).reshape(-1, 3) @ s.M[:3, :3].T
        if U is None: a = abs(N); k = a.argmax(1); U = np.where((k == 0)[:, None], P[:, [1, 2]], np.where((k == 1)[:, None], P[:, [0, 2]], P[:, [0, 1]])) / metres
        for l in layers.split(): s.g.setdefault((l, m), []).append((Q, N, np.asarray(U, float).reshape(-1, 2)))
        if col: s.col += list(t)
    def poly(s, pts, m, metres=3., layers="near far", col=True, uv=None, two=False):
        """A flat face, corners in order; the texture follows its first edge."""
        p = [np.asarray(q, float) for q in pts]; e = p[1] - p[0]; k = 2; n = np.cross(e, p[2] - p[0])
        while np.linalg.norm(n) < 1e-9 and k < len(p) - 1: k += 1; n = np.cross(e, p[k] - p[0])
        if np.linalg.norm(n) < 1e-9: return
        n /= np.linalg.norm(n); u = e / max(np.linalg.norm(e), 1e-9); v = np.cross(n, u); uv = uv or [(q @ u / metres, q @ v / metres) for q in p]
        for g in ((1, -1) if two else (1,)):
            i = [i for k in range(1, len(p) - 1) for i in ((0, k, k + 1) if g > 0 else (0, k + 1, k))]; s.tri([p[j] for j in i], m, layers, False, [n * g] * len(i), [uv[j] for j in i])
        if col:
            q = [s.at(c) for c in p]; s.col += [np.array((q[0], q[k], q[k + 1])) for k in range(1, len(q) - 1)]
    def box(s, a, b, m, metres=3., faces="snwetb", layers="near far", col=True):
        (x0, y0, z0), (x1, y1, z1) = [min(p) for p in zip(a, b)], [max(p) for p in zip(a, b)]
        F = dict(s=[(x0, y0, z0), (x1, y0, z0), (x1, y0, z1), (x0, y0, z1)], n=[(x1, y1, z0), (x0, y1, z0), (x0, y1, z1), (x1, y1, z1)], w=[(x0, y1, z0), (x0, y0, z0), (x0, y0, z1), (x0, y1, z1)], e=[(x1, y0, z0), (x1, y1, z0), (x1, y1, z1), (x1, y0, z1)], t=[(x0, y0, z1), (x1, y0, z1), (x1, y1, z1), (x0, y1, z1)], b=[(x0, y1, z0), (x1, y1, z0), (x1, y0, z0), (x0, y0, z0)])
        for k in faces: s.poly(F[k], m, metres, layers, col)
    def beam(s, a, b, w, h, m, layers="near far", col=False, metres=2., ends=True):
        """A beam between two points, w wide, h high."""
        a, b = np.asarray(a, float), np.asarray(b, float); u = (b - a) / np.linalg.norm(b - a); r = np.cross(u, (0, 0, 1) if abs(u[2]) < .95 else (1, 0, 0)); r /= np.linalg.norm(r); t = np.cross(r, u); c = [r * w / 2 + t * h / 2, -r * w / 2 + t * h / 2, -r * w / 2 - t * h / 2, r * w / 2 - t * h / 2]
        for i in range(4): p, q = c[i], c[(i + 1) % 4]; s.poly([a + p, a + q, b + q, b + p][::-1], m, metres, layers, col)
        if ends: s.poly([a + k for k in c], m, metres, layers, col); s.poly([b + k for k in c][::-1], m, metres, layers, col)
    def bar(s, a, b, r, m, layers="near far", col=False, metres=1.5): s.beam(a, b, 2 * r, 2 * r, m, layers, col, metres, False)
    def rail(s, a, b, h=1.05, m="Acier sombre", col=True, layers="near", step=1.8):
        a, b = np.asarray(a, float), np.asarray(b, float); up = V(0, 0, 1)
        for k in (h, h * .52): s.bar(a + up * k, b + up * k, .022, m, "near far" if k == h else layers)
        n = max(1, int(np.linalg.norm(b - a) / step)); [s.bar(a + (b - a) * i / n, a + (b - a) * i / n + up * h, .022, m, layers) for i in range(n + 1)]
        if col: q = [s.at(p) for p in (a, b, b + up * h, a + up * h)]; s.col += [np.array((q[0], q[1], q[2])), np.array((q[0], q[2], q[3])), np.array((q[0], q[2], q[1])), np.array((q[0], q[3], q[2]))]
    def hull(s, a, b):
        """Collision only."""
        x0, y0, z0 = a; x1, y1, z1 = b; v = [s.at(c) for c in ((x0, y0, z0), (x1, y0, z0), (x1, y1, z0), (x0, y1, z0), (x0, y0, z1), (x1, y0, z1), (x1, y1, z1), (x0, y1, z1))]
        for q in ((0, 3, 2, 1), (4, 5, 6, 7), (0, 1, 5, 4), (1, 2, 6, 5), (2, 3, 7, 6), (3, 0, 4, 7)): s.col += [np.array((v[q[0]], v[q[1]], v[q[2]])), np.array((v[q[0]], v[q[2]], v[q[3]]))]
    def tube(s, a, b, r, m, n=16, r1=None, layers="near far", col=True, metres=3., caps="ab", smooth=True):
        """A cylinder or a cone between two points."""
        a, b = np.asarray(a, float), np.asarray(b, float); r1 = r if r1 is None else r1; L = np.linalg.norm(b - a); u = (b - a) / L; e = np.cross(u, (0, 0, 1) if abs(u[2]) < .95 else (1, 0, 0)); e /= np.linalg.norm(e); f = np.cross(u, e); C = [(math.cos(2 * math.pi * i / n), math.sin(2 * math.pi * i / n)) for i in range(n + 1)]; P, N, U = [], [], []
        for i in range(n):
            (c0, s0), (c1, s1) = C[i], C[i + 1]; d0, d1 = e * c0 + f * s0, e * c1 + f * s1; q = [a + d0 * r, a + d1 * r, b + d1 * r1, b + d0 * r1]; k = 2 * math.pi * max(r, r1) / n / metres; t = [(i * k, 0), ((i + 1) * k, 0), ((i + 1) * k, L / metres), (i * k, L / metres)]; m0, m1 = (d0, d1) if smooth else ((d0 + d1) / np.linalg.norm(d0 + d1),) * 2
            for j in (0, 1, 2, 0, 2, 3): P.append(q[j]); N.append((m0, m1, m1, m0)[j]); U.append(t[j])
        s.tri(P, m, layers, col, N, U)
        if "a" in caps: s.poly([a + (e * c + f * k) * r for c, k in C[:-1]][::-1], m, metres, layers, col)
        if "b" in caps and r1 > .01: s.poly([b + (e * c + f * k) * r1 for c, k in C[:-1]], m, metres, layers, col)
    def ball(s, c, r, m, n=2, layers="near far", col=True, low=-2., metres=3.):
        """A sphere of flat panels, like the dome of a radar; nothing under the height low."""
        g = (1 + 5 ** .5) / 2; v = [V(*p) / math.hypot(1, g) for p in ((-1, g, 0), (1, g, 0), (-1, -g, 0), (1, -g, 0), (0, -1, g), (0, 1, g), (0, -1, -g), (0, 1, -g), (g, 0, -1), (g, 0, 1), (-g, 0, -1), (-g, 0, 1))]
        F = [[v[i] for i in f] for f in ((0, 11, 5), (0, 5, 1), (0, 1, 7), (0, 7, 10), (0, 10, 11), (1, 5, 9), (5, 11, 4), (11, 10, 2), (10, 7, 6), (7, 1, 8), (3, 9, 4), (3, 4, 2), (3, 2, 6), (3, 6, 8), (3, 8, 9), (4, 9, 5), (2, 4, 11), (6, 2, 10), (8, 6, 7), (9, 8, 1))]
        for _ in range(n): F = [t for a, b, d in F for x, y, z in [[(a + b) / 2, (b + d) / 2, (d + a) / 2]] for t in ([a, x / np.linalg.norm(x), z / np.linalg.norm(z)], [b, y / np.linalg.norm(y), x / np.linalg.norm(x)], [d, z / np.linalg.norm(z), y / np.linalg.norm(y)], [x / np.linalg.norm(x), y / np.linalg.norm(y), z / np.linalg.norm(z)])]
        c = np.asarray(c, float); s.tri([c + p * r for t in F if max(p[2] for p in t) * r > low for p in t], m, layers, col, metres=metres)
    def stairs(s, a, b, w, m="Caillebotis", side="Acier sombre", rails="lr", layers="near", n=None):
        """Steps from a (foot, middle) to b (top, middle), w wide, with their two sides; one walks on a smooth slope."""
        a, b = np.asarray(a, float), np.asarray(b, float); h = b - a; d = np.array((h[0], h[1], 0.)); L = np.linalg.norm(d); d /= L; r = np.array((d[1], -d[0], 0.)); n = n or max(2, int(round(h[2] / .21)))
        for i in range(n):
            t0, t1 = i / n, (i + 1) / n; p, q = a + d * L * t0, a + d * L * t1; z = a[2] + h[2] * t1; c = [p + r * w / 2, q + r * w / 2, q - r * w / 2, p - r * w / 2]; c = [np.array((k[0], k[1], z)) for k in c]; s.poly(c, m, 1.2, layers, False)
            if m != "Caillebotis": lo = [np.array((k[0], k[1], z - h[2] / n)) for k in (c[3], c[0])]; s.poly([lo[0], lo[1], c[0], c[3]], m, 1.2, layers, False)
            else: s.poly([c[3] - V(0, 0, .05), c[0] - V(0, 0, .05), c[0], c[3]], m, 1.2, layers, False)
        for e in (-1, 1): s.beam(a + r * e * w / 2 + V(0, 0, .02), b + r * e * w / 2 + V(0, 0, .02), .05, .26, side, "near far")
        q = [s.at(p) for p in (a + r * w / 2, b + r * w / 2, b - r * w / 2, a - r * w / 2)]; s.col += [np.array((q[0], q[1], q[2])), np.array((q[0], q[2], q[3])), np.array((q[0], q[2], q[1])), np.array((q[0], q[3], q[2]))]
        for k, e in (("l", -1), ("r", 1)):
            if k in rails: s.rail(a + r * e * w / 2, b + r * e * w / 2, m=side)
blob = bytearray()
def store(a):
    while len(blob) % 4: blob.append(0)
    k = len(blob); blob.extend(a.tobytes()); return k
def pack_part(m, P, N, U):
    P, N, U = [np.asarray(v, np.float32) for v in (P, N, U)]; q = np.concatenate([np.round(P, 3), np.round(N, 1), np.round(U, 3)], 1); _, first, inv = np.unique(q, axis=0, return_index=True, return_inverse=True); inv = inv.ravel(); c = P[first]; u = U[first].copy(); u[:, 1] = 1 - u[:, 1]
    mn, mx = c.min(0), c.max(0); sz = np.maximum(mx - mn, 1e-5); ps = np.zeros((len(c), 4), np.uint16); ps[:, :3] = np.round((c - mn) / sz * 65535); nn = np.zeros((len(c), 4), np.int8); nn[:, :3] = np.round(N[first] * 127); ix = inv.astype(np.uint32 if len(c) > 65535 else np.uint16)
    return dict(m=m, n=len(c), i=len(ix), w=int(ix.dtype == np.uint32), p=store(ps), r=store(nn), u=store(u), x=store(ix), mn=[float(v) for v in mn], sz=[float(v) for v in sz])
def write(path, mats={}):
    """Everything of this run in one pair of files."""
    out = {}
    for k, a in ASSETS.items():
        parts = {}
        for (l, m), v in a.g.items(): parts.setdefault(l, []).append(pack_part(m, *[np.concatenate([x[i] for x in v]) for i in range(3)]))
        C = np.array(a.col, np.float32).reshape(-1, 9); e = C.reshape(-1, 3, 3); C = C[np.linalg.norm(np.cross(e[:, 1] - e[:, 0], e[:, 2] - e[:, 0]), axis=1) > 1e-6] if len(C) else C
        out[k] = dict(parts=parts, col=dict(n=len(C), p=store(C)), lamps=[]); print("OBJET", k, {l: sum(p["i"] // 3 for p in v) for l, v in parts.items()}, "matieres", {l: len(v) for l, v in parts.items()}, "col", len(C))
    json.dump(dict(assets=out, mats=mats), open(path + ".json", "w"), separators=(",", ":")); open(path + ".bin", "wb").write(blob); print("octets", len(blob))
