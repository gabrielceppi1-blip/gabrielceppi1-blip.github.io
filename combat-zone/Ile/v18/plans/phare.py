import sys; sys.path.insert(0, "/tmp/claude-0/s/676820219990/scratchpad/v18/outils")
from maisons import *
# ----- small helpers (same block in every plan of this series) -----
def boite(M, x, y, w, d, an, lo, hi, nom, col=True):
    """What one bumps into: a box turned by an (radians), w and d are half sizes."""
    M.hulls.append((x, y, w, d, an, lo, hi, nom, bool(col)))
    if not col: return
    q = [np.array([x, y, 0]) + turn(np.array([i * w * .94, j * d * .94, 0.]), an) for i, j in ((-1, -1), (1, -1), (1, 1), (-1, 1))]; up = np.array([0, 0, 1.])
    for i in range(4): M.poly([q[i] + up * (lo + .02), q[(i + 1) % 4] + up * (lo + .02), q[(i + 1) % 4] + up * hi, q[i] + up * hi], "Noir", "", True)
    M.poly([p + up * hi for p in q], "Noir", "", True)
def pose(M, nom, x, y, a=0, z=0., s=1., col=True, r=None):
    """A model the game already has (tractor, bale of hay, forge…), set down as a piece of furniture."""
    A, _, b = source(nom); r = r or M.r; an = math.radians(a); s = np.array((s, s, s) if np.isscalar(s) else s, float); o = np.array([x, y, r["z"] + z]); lo, hi = np.full(3, 1e9), np.full(3, -1e9)
    for p in A["parts"]["near"]:
        T = corners(p, b); T[..., :3] *= s; lo, hi = np.minimum(lo, T[..., :3].min((0, 1))), np.maximum(hi, T[..., :3].max((0, 1))); T[..., :3] = turn(T[..., :3], an) + o; T[..., 3:6] = turn(T[..., 3:6], an); M.tri("meuble", p["m"], T)
    c = turn(np.array([(lo[0] + hi[0]) / 2, (lo[1] + hi[1]) / 2, 0.]), an); boite(M, x + c[0], y + c[1], (hi[0] - lo[0]) / 2, (hi[1] - lo[1]) / 2, an, o[2] + lo[2], o[2] + hi[2], nom, col)
def face(M, pts, m, vers, layer="in", col=True):
    """A flat face seen from the side it looks to (vers)."""
    q = np.array(pts, float); n = np.cross(q[1] - q[0], q[2] - q[0]); q = q if n @ np.array(vers, float) > 0 else q[::-1]; M.poly(q, m, layer, col)
FIN = 1.                                                          # how round the turned shapes are
def tour(M, prof, m, o, axe=(0, 0, 1), n=20, k=None, a0=0., a1=360., col=False, layer="meuble"):
    """A turned shape (wheel, drum, pipe, millstone): prof = [(radius, place along the axis)…], seen from outside when the profile goes along the axis."""
    n = max(6, round(n * FIN)); w = np.array(axe, float); w /= np.linalg.norm(w); u = np.cross(w, (0, 0, 1) if abs(w[2]) < .9 else (1, 0, 0)); u /= np.linalg.norm(u); v = np.cross(w, u); o = np.array(o, float); k = k or metres(m); t = np.radians(np.linspace(a0, a1, n + 1)); R = np.outer(np.cos(t), u) + np.outer(np.sin(t), v); L = []; s = 0.
    for (r0, h0), (r1, h1) in zip(prof, prof[1:]):
        d = math.hypot(r1 - r0, h1 - h0)
        if d < 1e-6: continue
        nr, nh = (h1 - h0) / d, -(r1 - r0) / d; r = max(r0, r1, .02)
        for i in range(n):
            P = [np.concatenate([o + R[j] * q + w * h, R[j] * nr + w * nh, [t[j] * r / k, (s + e) / k]]) for j, q, h, e in ((i, r0, h0, 0), (i + 1, r0, h0, 0), (i + 1, r1, h1, d), (i, r1, h1, d))]; L.append((P[0], P[1], P[2])); L.append((P[0], P[2], P[3]))
        s += d
    T = np.array(L); c = np.cross(T[:, 1, :3] - T[:, 0, :3], T[:, 2, :3] - T[:, 0, :3]); ok = np.linalg.norm(c, axis=1) > 1e-9; T, c = T[ok], c[ok]; f = (c * T[:, :, 3:6].mean(1)).sum(1) < 0; T[f] = T[f][:, ::-1]; M.tri(layer, m, T)
    if col: M.extra.append(T)
def tuyau(M, pts, r, m, n=8, layer="meuble"):
    """A pipe along points."""
    for a, b in zip(pts, pts[1:]): d = np.subtract(b, a); tour(M, [(r, -r * .3), (r, np.linalg.norm(d) + r * .3)], m, a, d, n, layer=layer)
def porte_int(M, side, c0, c1, a, b, z, h=2.05, style="panneaux", bois="Porte peinte", cadre="Bois peint", son="bois"):
    """A door that turns between two rooms; side: the side one comes from."""
    M.passage("x" if side in "sn" else "y", c0, c1, a, b, z=z, h=h, bois=cadre); c = (min if side in "sw" else max)(c0, c1); F = M.local(side, c); W, H, T = b - a - .006, h - .012, .045; n = f"porte_{M.kind}_{len(M.portes)}"; M.assets[n] = M.feuille(style, W, H, T, bois, None, None, -1); t = b - .003 if side in "se" else a + .003; X, Y, _ = F(t, .03 + T / 2, 0)
    M.portes.append(dict(x=round(X, 3), y=round(Y, 3), z=round(z + .006, 3), a=ANG[side], w=round(W, 3), h=round(H, 3), s=-1, o=95, m=n, t=son, d=[round(v, 2) for v in F((a + b) / 2, 0, 0)[:2]], v=side)); M.sweep.append((X, Y, W, ANG[side], -1, z))
def porte_fermee(M, side, c, a, b, z, h=2.05, style="panneaux", bois="Porte peinte", cadre="Bois peint"):
    """A door that stays shut, on the wall 'side' of a room (c: that wall)."""
    L = M.feuille(style, b - a, h, .045, bois, None, None, 1); an = math.radians(dict(n=0, s=180, w=90, e=270)[side]); o = np.array(dict(n=(a, c - .03, z), s=(b, c + .03, z), w=(c + .03, a, z), e=(c - .03, b, z))[side], float)
    for (l, m), T in L.items(): T = T.copy(); T[..., :3] = turn(T[..., :3], an) + o; T[..., 3:6] = turn(T[..., 3:6], an); M.tri("meuble", m, T)
    d = dict(n=(0, -1), s=(0, 1), w=(1, 0), e=(-1, 0))[side]
    for p, q, lo, hi in ((a - .09, a, z, z + h + .09), (b, b + .09, z, z + h + .09), (a, b, z + h, z + h + .09)): M.box((p, c, lo) if side in "sn" else (c, p, lo), (q, c + d[1] * .07, hi) if side in "sn" else (c + d[0] * .07, q, hi), cadre, layer="meuble", col=False)
def groupe(M, x, y, a, f, nom, w, d, h, z=None, col=True):
    """Something built by f around (0, 0, 0), set down turned by a degrees; w, d, h: what one bumps into."""
    z = M.r["z"] if z is None else z; L, X, M.L, M.extra = M.L, M.extra, {}, []; f(); N, M.L, M.extra = M.L, L, X; an = math.radians(a)
    for (l, m), T in N.items(): T = T.copy(); T[..., :3] = turn(T[..., :3], an) + np.array([x, y, z]); T[..., 3:6] = turn(T[..., 3:6], an); M.tri(l, m, T)
    boite(M, x, y, w / 2, d / 2, an, z, z + h, nom, col)
def roue(M, o, axe, R, m="Acier sombre", rayons=6, jante=.09, larg=.10, n=24, moyeu=.10):
    """A wheel with spokes."""
    e = larg / 2; tour(M, [(R - jante, -e), (R, -e), (R, e), (R - jante, e), (R - jante, -e)], m, o, axe, n); tour(M, [(0, -e * 1.3), (moyeu, -e * 1.3), (moyeu, e * 1.3), (0, e * 1.3)], m, o, axe, 12); w = np.array(axe, float); w /= np.linalg.norm(w); u = np.cross(w, (0, 0, 1) if abs(w[2]) < .9 else (1, 0, 0)); u /= np.linalg.norm(u); v = np.cross(w, u); o = np.array(o, float)
    for i in range(rayons): t = 2 * math.pi * i / rayons; q = u * math.cos(t) + v * math.sin(t); M.bar(o + q * moyeu * .8, o + q * (R - jante * .6), max(.012, R * .035), m, "meuble")
# ----- the lighthouse: the keeper's round room, a stone stair along the wall, the watch room and its balcony -----
FIN = .9
M = Maison('phare')
C, Z, T, H = -.72, 2.95, 15.22, 18.75                             # axis (0, C), keeper's floor, watch floor, its ceiling
ETAGES = ((Z, 7.0, 3.25, 'Mur blanc'), (7.0, 10.9, 3.09, 'Mur blanc'), (10.9, T, 2.93, 'Mur blanc'), (T, H, 2.66, 'Planches blanches'))
ap = lambda z: next((a for z0, z1, a, m in ETAGES if z < z1 - 1e-6), 2.66)
pt = lambda r, t, z: (r * math.cos(math.radians(t)), C + r * math.sin(math.radians(t)), z)
K = math.cos(math.radians(15))
R = [M.piece(-a, C - a, a, C + a, z=z0, h=z1 - z0, sol='', plafond='', sans='snew', vide=False, plinthe='', nom=n) for (z0, z1, a, m), n in zip(ETAGES, ('salle du gardien', 'tour 1', 'tour 2', 'salle de veille'))]
R[1]['tremie'] = R[2]['tremie'] = (-9, -9, 9, 9)                  # nothing to stand on there
_b = M.butin
M.butin = lambda *a: [p for p in _b(*a) if (r := math.hypot(p[0], p[1] - C)) < (2.45 if p[2] < 5 else 1.95) and not (p[2] < 5 and r > 1.45 and (math.degrees(math.atan2(p[1] - C, p[0])) % 360 > 285 or math.degrees(math.atan2(p[1] - C, p[0])) % 360 < 25)) and not (p[2] > 5 and r > 1.3 and 235 < math.degrees(math.atan2(p[1] - C, p[0])) % 360)]
# doors and windows
D = dict(style='vitree', bois='Bois peint', battants=2, cadre='Bois peint', tableau='Pierre de taille')
M.porte('s', 0., 1.52, 2.14, z=Z, **D); M.porte('n', 0., 1.52, 2.14, z=Z, **D); M.porte('w', C, 1.40, 1.92, z=T, **D); M.porte('n', 0., 1.40, 1.92, z=T, **D)
F = dict(cadre='Bois peint', tableau='Pierre de taille')
M.fenetre('w', C - .76, C + .76, 3.55, 5.08, croisillons=1, **F)
for s, u in (('s', 0.), ('n', 0.), ('e', C), ('w', C)): M.fenetre(s, u - .60, u + .60, 8.06, 9.40, croisillons=1, **F); M.fenetre(s, u - .43, u + .43, 11.44, 12.44, croisillons=1, vantaux=2, **F)
for s, u in (('s', 0.), ('e', C)): M.fenetre(s, u - .74, u + .74, 15.75, 17.05, croisillons=1, **F)
# round walls: twelve faces to a storey
for (z0, z1, a, m) in ETAGES:
    w = a * math.tan(math.radians(15))
    for i in range(12):
        t = 30 * i; c, s = math.cos(math.radians(t)), math.sin(math.radians(t)); P = lambda u, z: (a * c - s * u, C + a * s + c * u, z); H_ = []
        if t % 90 == 0:
            sd = {0: 'e', 90: 'n', 180: 'w', 270: 's'}[t]
            for o in M.open:
                if o['side'] == sd and z0 - .1 < (o['lo'] + o['hi']) / 2 < z1: q = [(o['a'] - (0 if sd in 'sn' else C)) * (1 if sd in 'se' else -1), (o['b'] - (0 if sd in 'sn' else C)) * (1 if sd in 'se' else -1)]; H_.append((min(q), o['lo'] - (.02 if abs(o['lo'] - z0) < .03 else 0), max(q), o['hi']))
        for u, lo, v, hi in holes((-w, z0, w, z1), H_): face(M, [P(u, lo), P(v, lo), P(v, hi), P(u, hi)], m, (-c, -s, 0))
for (z0, z1, a, m), (_, _, b, _) in zip(ETAGES, ETAGES[1:]):       # ledge where the wall draws in, with its moulding
    for i in range(12): t = 30 * i - 15; M.poly([pt(a / K, t, z1), pt(b / K, t, z1), pt(b / K, t + 30, z1), pt(a / K, t + 30, z1)], 'Pierre de taille', 'meuble', False, two=True); face(M, [pt(b / K - .05, t, z1 - .10), pt(b / K - .05, t + 30, z1 - .10), pt(b / K - .05, t + 30, z1 + .06), pt(b / K - .05, t, z1 + .06)], 'Pierre de taille', tuple(-np.array(pt(1, t + 15, 0)) + np.array([0, C, 0])), 'meuble', False) if z1 < T - .1 else None
# floors: kites from the middle
def disque(z, r, m, up, t0=15, n=6):
    for i in range(n): t = t0 + 60 * i; face(M, [(0, C, z), pt(r / K, t, z), pt(r / K, t + 30, z), pt(r / K, t + 60, z)], m, (0, 0, up))
ri = 1.80; disque(Z, 3.25, 'Carreaux', 1); disque(T, 2.66, 'Plancher sombre', 1, 15, 4); disque(T - .16, 2.93, 'Plafond bois', -1, 15, 4); disque(H, 2.66, 'Plafond bois', -1)
for z, m, up in ((T, 'Plancher sombre', 1), (T - .16, 'Plafond bois', -1)): face(M, [(0, C, z), pt(ri / K, 255, z), pt(ri / K, 285, z), pt(ri / K, 315, z)], m, (0, 0, up)); face(M, [(0, C, z), pt(ri / K, 315, z), pt(ri / K, 344.5, z), pt(.01, 344.5, z)], m, (0, 0, up))
bord = lambda a, b: M.poly([(*a[:2], T - .16), (*b[:2], T - .16), (*b[:2], T), (*a[:2], T)], 'Bois sombre', 'meuble', False, two=True)
for a, b in ((255, 285), (285, 315), (315, 345)): bord(pt(ri / K, a, 0), pt(ri / K, b, 0)); M.garde_corps(pt(ri / K - .04, a, T), pt(ri / K - .04, b, T), .95, 'Fer')
bord(pt(ri / K, 255, 0), pt(2.93 / K, 255, 0)); bord(pt(ri / K, 345, 0), pt(2.93 / K, 345, 0)); M.garde_corps(pt(ri / K, 254, T), pt(2.6, 254, T), .95, 'Fer')
# the stair
S0, S1, N = 303., 705., 64; dt, dz = (S1 - S0) / N, (T - Z) / N; ri = 1.86; PT = 'Pierre de taille'
for i in range(N):
    a, b, z = S0 + dt * i, S0 + dt * (i + 1), Z + dz * (i + 1); ro = ap(z) + .02; q = lambda r, t, zz: pt(r, t, zz)
    M.poly([q(ri, a - .3, z), q(ro, a - .3, z), q(ro, b, z), q(ri, b, z)], PT, 'meuble', False); M.poly([q(ri, a, z - dz - .02), q(ro, a, z - dz - .02), q(ro, a, z), q(ri, a, z)][::-1], PT, 'meuble', False, two=True)
    M.poly([q(ri, a, z - dz - .16), q(ri, b, z - .16), q(ro, b, z - .16), q(ro, a, z - dz - .16)], PT, 'meuble', False, two=True); M.poly([q(ri, a, z - dz - .16), q(ri, b, z - .16), q(ri, b, z + .015), q(ri, a, z + .015)], PT, 'meuble', False, two=True)
    if i % 2 == 0:
        e = S0 + dt * (i + 2); y0, y1 = z - dz, z + dz; p = pt(ri + .05, a + dt * .5, z); n = pt(ri + .05, a + dt * 2.5, z + 2 * dz); M.bar(p, (p[0], p[1], p[2] + .95), .013, 'Fer', 'meuble'); M.bar((p[0], p[1], p[2] + .95), (n[0], n[1], min(n[2], T + .0) + .95), .022, 'Fer', 'meuble')
        M.poly([pt(ri, a - (4 if i == 0 else 0), y0 - (.1 if i == 0 else 0)), pt(ro, a - (4 if i == 0 else 0), y0 - (.1 if i == 0 else 0)), pt(ro, e, y1), pt(ri, e, y1)], 'Noir', '', True); M.poly([pt(ri, a, y0 - .2), pt(ri, e, y1 - .2), pt(ri, e, y1 + 1.), pt(ri, a, y0 + 1.)], 'Noir', '', True, two=True)
for i in range(0, 8): a, b = S0 + dt * i, S0 + dt * (i + 1); M.poly([pt(ri, a, Z), pt(ri, b, Z), pt(ri, b, Z + dz * (i + 1) - .1), pt(ri, a, Z + max(.0, dz * i - .1))], 'Bois clair', 'meuble', True, two=True)       # cupboard under the first steps
b = S0 + dt * 8; M.poly([pt(ri, b, Z), pt(3.3, b, Z), pt(3.3, b, Z + dz * 8 - .1), pt(ri, b, Z + dz * 8 - .1)], 'Bois clair', 'meuble', True, two=True)
# ----- furniture against a round wall -----
def rond(n, t, z=None, s=1., e=.03, r=None, d=0, **k):
    r = r or M.r; a = r['x1']; B = meubles()[0][n]['box']; q = a - B[4] * (s if np.isscalar(s) else s[1]) - e; M.meuble(n, q * math.cos(math.radians(t)), C + q * math.sin(math.radians(t)), t - 90 + d, z, s, r=r, **k)
M.r = R[0]
rond('table_f', 180, s=(1.2, 1, .95)); rond('poste_radio', 173, z=.76, e=.12, col=False); rond('lampe_bureau', 192, z=.76, e=.1, s=.8, col=False); M.meuble('chaise_c', -1.75, C - .1, 268)
rond('biblio_a', 150, s=(1, .75, 1)); rond('livres_a', 152, z=.98, e=.12, col=False); rond('livres_a', 149, z=1.36, e=.12, col=False, s=.9); rond('poele_masse', 121, s=.88); rond('cuisine_blanche', 61); rond('bouilloire', 52, z=.98, e=.2, col=False); rond('vivres', 66, z=.98, e=.25, col=False); rond('divan', 22.5, e=.14, s=.9)
rond('commode_a', 210); rond('buste', 208, z=1.21, e=.12, col=False); rond('malle', 240, e=.05); rond('portemanteau', 240, z=1.6); rond('cadre_a', 30, z=1.6, col=False); rond('cadre_b', 210, z=1.85, col=False, s=.8)
M.meuble('tapis_13', .1, C + .1, 20, s=.92); M.meuble('table_b', .15, C + .25, 0); M.meuble('chaise_c', .95, C + .75, 295); M.meuble('chaise_c', -.35, C + .95, 30); M.meuble('service_the', .15, C + .25, 40, z=.78, s=.8, col=False)
M.lampe('lustre_c', .1, C, r=dict(R[2], h=T - .16 - R[2]['z']), long=9.0)
for t, z in ((30, 9.2), (150, 9.6), (300, 7.3), (240, 13.6), (60, 13.4)): r = ap(z); M.bar(pt(r, t, z), pt(r - .28, t, z), .012, 'Fer', 'meuble'); M.meuble('lanterne', *pt(r - .26, t, 0)[:2], t, z=z - .30 - Z, col=False); M.lamps.append([*pt(r - .45, t, 0)[:2], z])
M.lamps.append([-1.6, C + .6, Z + 2.3])
# watch room: telescope, charts, radio
M.r = R[3]
rond('table_g', 45, s=(1.2, 1, 1.4)); rond('poste_radio', 45, z=.74, e=.02, col=False, s=.9); rond('caisse_mil', 135, s=.62, e=.02); rond('fauteuil_b', 210, e=.05, s=.9); rond('malle', 15, s=.85, d=0) if 0 else None; M.meuble('tapis_16', .1, C + .35, 15, s=.62); rond('horloge_mur', 60, z=1.95, col=False); rond('cadre_a', 120, z=1.55, col=False)
P0 = np.array([-.55, C + .55, T]); p1 = P0 + (0, 0, 1.12)
for t in (30, 150, 270): M.bar(p1, P0 + (.42 * math.cos(math.radians(t)), .42 * math.sin(math.radians(t)), 0), .016, 'Bois sombre', 'meuble')
v = np.array([-.94, .22, .16]); v /= np.linalg.norm(v); tour(M, [(0, 0), (.028, 0), (.028, .30), (.042, .32), (.042, .78), (.055, .80), (.055, .92), (0, .92)], 'Laiton', p1 - v * .42 + (0, 0, .04), v, 14); boite(M, P0[0], P0[1], .22, .22, 0, T, T + 1.2, 'longue-vue')
M.lampe('plafonnier', .2, C + .2, s=.8)
if len(sys.argv) > 1:
    from collections import Counter
    J = meubles()[0]; Q = Counter(it[0][2:] for it in M.items); print(sorted(((sum(p['n'] for p in J[n]['parts']) // 3 * k, n, k) for n, k in Q.items()), reverse=True)[:24])
M.fini()
