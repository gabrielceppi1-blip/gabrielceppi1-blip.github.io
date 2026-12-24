"""Tower cranes, the crusher of the quarry, the old cargo at the quay."""
from halles import *
from objets import *
from bases import P
def treillis(B, a, b, u, v, w, h, pas, t, a1=.12, a2=.07, tri=False):
    """A lattice boom from a to b: section w along u, h along v (tri: three chords, the top one alone)."""
    a, b, u, v = (V3(*q) for q in (a, b, u, v)); d = N3(b - a); L = np.linalg.norm(b - a); n = max(1, round(L / pas)) if B.pres else max(1, round(L / (pas * 2.2)))
    C = [a + u * w / 2, a - u * w / 2, a + v * h] if tri else [a + u * w / 2, a - u * w / 2, a - u * w / 2 + v * h, a + u * w / 2 + v * h]
    [B.barre(c, c + d * L, v if abs(v @ d) < .9 else u, a1, a1, PE, t, False) for c in C]
    if B.loin: return
    k = len(C)
    for i in range(n):
        s0, s1 = L * i / n, L * (i + 1) / n
        for j in range(k):
            p, q = C[j], C[(j + 1) % k]; m = N3(np.cross(q - p, d)); B.barre(p + d * s0, q + d * s1, m, a2, a2, PE, t, False) if (i + j) % 2 else B.barre(q + d * s0, p + d * s1, m, a2, a2, PE, t, False)
            if B.pres: B.barre(p + d * s1, q + d * s1, m, a2, a2, PE, t, False)
def grue_tour(B, n=14, top=21., t=JAUNE, tm=JAUNE):
    """Mast of four angles with a stair in n flights (1.475 m each, as before), deck, cab, long jib over the north, counterweights to the south."""
    w = 2.1; z0 = .36; dz = (top - z0) / n; s2 = SOMBRE
    B.boite(SOL, -3.4, 3.4, -3.4, 3.4, -1.5, .35, BE, "xXyYZ"); B.bloc(SOL, -3.4, 3.4, -3.4, 3.4, -1.5, .35, "xXyYZ")
    r = R((-.35, -6.25, -1.1), (1, 0, 0), N3(V3(0, 2.85, 1.45))); l = math.hypot(2.85, 1.45); B.boite(r, -1.5, 1.5, 0, l, -.12, 0, LM, "xXyYZz"); B.bute([r.p(-1.5, 0), r.p(1.5, 0), r.p(1.5, l), r.p(-1.5, l)]); B.loin or [B.barre((x, -3.4, .1), (x, -5.6, -1.4), (0, 0, 1), .10, .16, PE, s2) for x in (-1.7, 1.0)]
    for x in (-w, w):
        for y in (-w, w): B.boite(SOL, x - .45, x + .45, y - .45, y + .45, .35, .62, PE, "xXyYZ", tm); B.barre((x, y, .35), (x, y, top + 5.2), (1, 0, 0), .20, .20, PE, tm, False); B.bloc(SOL, x - .12, x + .12, y - .12, y + .12, .35, top + 5., "xXyY"); B.pres and [B.boite(SOL, x - .16, x + .16, y - .16, y + .16, z - .12, z + .12, PE, "xXyYzZ", tm) for z in np.arange(z0 + dz * 2, top, dz * 2)]
    m = n if B.pres else n // 2 if B.moyen else n // 5 + 1
    for i in range(m):
        a, b = z0 + (top - z0) * i / m, z0 + (top - z0) * (i + 1) / m
        for k, (p, q) in enumerate((((-w, -w), (w, -w)), ((w, -w), (w, w)), ((w, w), (-w, w)), ((-w, w), (-w, -w)))):
            if i == 0 and k == 0: B.barre((p[0], p[1], b), (q[0], q[1], b), (0, 0, 1), .09, .09, PE, tm, False); continue
            u, v = (p, q) if (i + k) % 2 else (q, p); B.barre((*u, a), (*v, b), (0, 0, 1), .09, .09, PE, tm, False); B.barre((p[0], p[1], b), (q[0], q[1], b), (0, 0, 1), .09, .09, PE, tm, False)
    # the faces of the mast keep people in (one sees the bars): the way in is on the south
    for r_, u0, u1 in ((R((0, -w, 0), (1, 0, 0), (0, 0, 1)), -w, w), (R((0, w, 0), (-1, 0, 0), (0, 0, 1)), -w, w), (R((w, 0, 0), (0, 1, 0), (0, 0, 1)), -w, w), (R((-w, 0, 0), (0, -1, 0), (0, 0, 1)), -w, w)):
        s_ = r_.o[1] < -1; B.bloc(r_, u0, u1, z0 + (2.3 if s_ else 0), top - .1, -.04, .04, "zZ" ); s_ and B.bloc(r_, 1.25, u1, z0, z0 + 2.3, -.04, .04)
    for i in range(n):
        z = z0 + dz * i; A = i % 2 == 0; x = -1.15 if A else .95; B.loin or B.escalier((x, -1.05 if A else 1.05, z), (0, 1) if A else (0, -1), 2.05, dz, 1.35, JAUNE, s2, marche=.20, gardes=(0, 1) if A else (0, 1), dessous=False)
        if B.loin: B.bute([]) if 0 else None; continue
        zl = z + dz
        if i < n - 1: y0, y1 = (1.0, 2.05) if A else (-2.05, -1.0); B.tablier(-2.05, y0, 2.05, y1, zl, GR, .08, s2)
    B.dalle(-2.05, -2.05, 2.05, 2.05, .355, LM, 2., False)
    # deck round the head
    H = top
    for x0, x1, y0, y1 in ((-4.2, 4.2, -4.2, -1.0), (-4.2, 4.2, 2.1, 4.2), (-4.2, -2.1, -1.0, 2.1), (2.1, 4.2, -1.0, 2.1)): B.tablier(x0, y0, x1, y1, H, GR if B.pres else LM, .10, tm)
    B.garde([(-4.15, -4.15, H), (4.15, -4.15, H), (4.15, 4.15, H), (-4.15, 4.15, H), (-4.15, -4.15, H)], 1.08, t); B.garde([(-2.1, -1.0, H), (-2.1, 2.1, H), (2.1, 2.1, H), (2.1, -1.0, H), (1.75, -1.0, H)], 1.05, t); B.garde([(-2.1, -1.0, H), (.2, -1.0, H)], 1.05, t)
    B.loin or [B.barre((x * 2.1, y * 2.1, H - 1.7), (x * 4.1, y * 4.1, H - .1), (0, 0, 1), .12, .12, PE, tm, False) for x in (-1, 1) for y in (-1, 1)]
    # cab of glass
    c = (2.2, 4.1, -1.4, 1.2); z = H + .10; B.boite(SOL, *c, H, H + .12, PE, "xXyYzZ", s2); B.boite(SOL, *c, H + 2.2, H + 2.4, PE, "xXyYzZ", CREME); B.bloc(SOL, *c, H, H + 2.4, "xXyYzZ")
    for r_, a0, a1 in ((R((0, c[2], 0), (1, 0, 0), (0, 0, 1)), c[0], c[1]), (R((0, c[3], 0), (-1, 0, 0), (0, 0, 1)), -c[1], -c[0]), (R((c[1], 0, 0), (0, 1, 0), (0, 0, 1)), c[2], c[3]), (R((c[0], 0, 0), (0, -1, 0), (0, 0, 1)), -c[3], -c[2])): B.boite(r_, a0, a1, H + .1, H + .85, -.05, 0, PE, "xXyYzZ", CREME); [B.boite(r_, u - .04, u + .04, H + .85, H + 2.2, -.06, 0, PE, "xXzZ", s2) for u in (a0 + .04, a1 - .04)]; B.face(r_, [(a0, H + .85, -.03), (a1, H + .85, -.03), (a1, H + 2.2, -.03), (a0, H + 2.2, -.03)], VE if not B.loin else "ind_noir")
    # head, jib, counter-jib, stays, trolley, hook, weights
    zj = H + 4.45; B.boite(SOL, -2.3, 2.3, -2.3, 2.3, zj - .1, zj + .05, PE, "xXyYzZ", tm); B.bloc(SOL, -2.3, 2.3, -2.3, 2.3, zj - .1, zj + .05); treillis(B, (0, 2.0, zj + .1), (0, 30., zj + .1), (1, 0, 0), (0, 0, 1), 1.5, 1.45, 1.5, t, .13, .07, True); B.barre((-.7, -2.2, zj + .15), (-.7, -11., zj + .15), (0, 0, 1), .16, .28, PE, t); B.barre((.7, -2.2, zj + .15), (.7, -11., zj + .15), (0, 0, 1), .16, .28, PE, t); B.loin or B.nappe(R((0, 0, zj + .30), (1, 0, 0), (0, 1, 0)), -.8, .8, -11., -2.2, GR, 0, "plat", pas=1.6, rangs=tuple(np.linspace(-11, -2.2, 6))); B.bloc(SOL, -.8, .8, -11., -2.2, zj, zj + .3); B.bloc(SOL, -.8, .8, 2.2, 30., zj, zj + 1.4)
    for x in (-1, 1): [B.barre((x * 1.2, y, zj), (0, .2, zj + 4.9), (0, 1, 0), .15, .15, PE, tm, False) for y in (-1.8, 2.0)]
    P_ = (0, .2, zj + 4.9); B.boite(SOL, -.3, .3, -.1, .5, zj + 4.7, zj + 5.05, PE, "xXyYzZ", tm); B.loin or ([B.tube([P_, (0, y, zj + 1.5)], .03, PE, 5, s2) for y in (12., 23.5)], [B.tube([P_, (x, -10.2, zj + .3)], .03, PE, 5, s2) for x in (-.7, .7)], B.tour((0, .2, zj + 5.05), [(.07, 0), (.07, .12), (0, .18)], LA_, 8))
    B.boite(SOL, -1.2, 1.2, -11., -8.7, zj - 2.3, zj + .6, BU, "xXyYzZ"); B.pres and [B.boite(SOL, -1.22, 1.22, -10.4 + k * .46, -10.38 + k * .46, zj - 2.3, zj + .62, "ind_noir", "xXZ") for k in range(4)]; B.bloc(SOL, -1.2, 1.2, -11., -8.7, zj - 2.3, zj + .6); B.boite(SOL, -.55, .55, -7.2, -5.2, zj + .3, zj + 1.25, PE, "xXyYZ", MACHINE); B.loin or B.tube([(-.5, -4.6, zj + .75), (.5, -4.6, zj + .75)], .34, FE, 14, bouts=True)
    if not B.loin:
        yt = 20.7; B.boite(SOL, -.85, .85, yt - .7, yt + .7, zj - .18, zj + .02, PE, "xXyYzZ", ROUGE); zc = max(9.0, H * .55); [B.tube([(x, yt, zj - .1), (x * .6, yt, zc + .9)], .016, FE, 4) for x in (-.16, .16)]; B.boite(SOL, -.22, .22, yt - .12, yt + .12, zc + .35, zc + .95, PE, "xXyYzZ", t); A_ = np.linspace(-1.9, 2.6, 12); B.tube([(.13 * math.sin(a_), yt, zc + .16 - .13 * math.cos(a_)) for a_ in A_], np.linspace(.045, .02, 12), FE, 6)
        for r_ in (R((0, -w - .11, 0), (1, 0, 0), (0, 0, 1)), R((w + .11, 0, 0), (0, 1, 0), (0, 0, 1))): B.panneau(r_, "corvanne", 0, H * .62, 4.0, SOMBRE, .03, False)
        B.panneau(R((0, -3.42, 0), (1, 0, 0), (0, 0, 1)), "charge", 2.4, -.3 + .0, .55, GRIS, .02); B.panneau(R((2.2, -2.22, 0), (1, 0, 0), (0, 0, 1)), "casque", 0, 1.9, .5, GRIS, .02, False) if 0 else None
def concasseur(B):
    """The crusher of the quarry: hopper on its frame, conveyor that comes up from the heap, screens."""
    [B.poteau(x, y, -.4, 3.4, "x", .24, .18, JAUNE) for x in (-1.0, 1.0) for y in (-.85, .85)]; [B.boite(SOL, x - .35, x + .35, y - .35, y + .35, -.6, .1, BE, "xXyYZ") for x in (-1.0, 1.0) for y in (-.85, .85)]; [B.barre((x, -.85, z), (x, .85, z), (0, 0, 1), .12, .18, PE, JAUNE) for x in (-1., 1.) for z in (1.6, 3.3)]; [B.barre((-1., y, z), (1., y, z), (0, 0, 1), .12, .18, PE, JAUNE) for y in (-.85, .85) for z in (1.6, 3.3)]; [B.barre((-1., y, .3), (1., y, 1.5), (0, 1, 0), .07, .07, PE, JAUNE) for y in (-.85, .85)]
    B.boite(SOL, -.8, .8, -.7, .7, 1.7, 2.9, PE, "xXyYzZ", JAUNE); B.loin or (B.tube([(-.2, -.95, 2.3), (-.2, -.72, 2.3)], .52, PE, 18, SOMBRE, bouts=True), B.tube([(-.2, .72, 2.3), (-.2, .95, 2.3)], .52, PE, 18, SOMBRE, bouts=True), B.signe(R((0, -.71, 0), (1, 0, 0), (0, 0, 1)), "raies", -.75, .75, 2.65, 2.84, .004))
    for sx, sy, A in ((1, 0, 1), (-1, 0, 1), (0, 1, 1), (0, -1, 1)):            # hopper: four leaning plates, both faces
        d = V3(sx, sy, 0); u = V3(-sy, sx, 0); q = [d * .75 - u * .75 + V3(0, 0, 3.4), d * .75 + u * .75 + V3(0, 0, 3.4), d * 2.1 + u * 2.1 + V3(0, 0, 6.2), d * 2.1 - u * 2.1 + V3(0, 0, 6.2)]; nn = N3(np.cross(q[1] - q[0], q[3] - q[0])); uv = np.array([(-.3, -1.3), (.3, -1.3), (.84, 0), (-.84, 0)]); nn = nn if nn @ d > 0 else -nn; B.tri(PQ, np.array(q), nn, uv); B.tri(PQ, np.array(q[::-1]) - d * .04, -nn, uv[::-1]); B.bute(q); B.bute(q[::-1]); B.barre(q[3], q[2], (0, 0, 1), .12, .14, PE, JAUNE); B.pres and [B.barre(q[0] + (q[1] - q[0]) * f + d * .05, q[3] + (q[2] - q[3]) * f + d * .05, d, .08, .08, PE, JAUNE, False) for f in (.02, .5, .98)]
    B.boite(SOL, -1.2, 1.2, -1.2, 1.2, 4.6, 4.7, "sol_asphalte" if 0 else BU, "Z")
    a, b = V3(-13.2, 0, .55), V3(-1.4, 0, 7.0); d = N3(b - a); up = N3(np.cross((0, 1, 0), d) * -1); up = up if up[2] > 0 else -up; L = np.linalg.norm(b - a); r = R(a, d, (0, 1, 0)); r.z = up
    for y in (-.46, .46): B.barre(a + V3(0, y, 0), b + V3(0, y, 0), up, .09, .22, PE, JAUNE); B.pres and [B.tube([a + d * s + V3(0, y, 0), a + d * s + V3(0, y, 0) - up * .5], .02, PE, 5, JAUNE) for s in ()]
    B.boite(r, 0, L, -.40, .40, .08, .11, TI, "xXyYzZ", NOIR); B.pres and [B.tube([a + d * s + V3(0, -.42, 0) + up * .04, a + d * s + V3(0, .42, 0) + up * .04], .04, FE, 7) for s in np.arange(.3, L, 1.0)]; [B.tube([p + V3(0, -.45, .06), p + V3(0, .45, .06)], .16, PE, 12, SOMBRE, bouts=True) for p in (a, b)]; B.pres and [B.boite(r.a(s, B.r.uniform(-.2, .2), .16).rz(B.r.uniform(0, 3)), -.10, .10, -.08, .08, -.06, .07, BU) for s in np.arange(.8, L - .5, .45)]
    for x in (-10.4, -7.0, -3.9): z = .55 + (x + 13.2) / 11.8 * 6.45 - .15; [B.barre((x, y * 1.3, -.4), (x, y * .5, z), (1, 0, 0), .10, .12, PE, JAUNE) for y in (-1, 1)]; B.barre((x, -.9, z * .45), (x, .9, z * .45), (0, 0, 1), .07, .07, PE, JAUNE); [B.bute_barre((x, y * 1.3, -.4), (x, y * .5, z)) for y in (-1, 1)]
    B.bute([a + V3(0, -.5, .1), b + V3(0, -.5, .1), b + V3(0, .5, .1), a + V3(0, .5, .1)]); B.bute([a + V3(0, .5, -.15), b + V3(0, .5, -.15), b + V3(0, -.5, -.15), a + V3(0, -.5, -.15)]); B.tour((-13.3, 0, -.4), [(1.4, 0), (.95, .45), (.35, 1.0), (0, 1.12)], BU, 12); B.bloc(SOL, -14.1, -12.5, -.75, .75, -.4, .5, "xXyYZ"); B.boite(SOL, -.72, .72, -.62, .62, .0, .9, PQ, "xXyYZ"); B.bloc(SOL, -1.1, 1.1, -.95, .95, 0, 6.2, "xXyY")
    B.loin or armoire_elec(B, 2.1, 0, 0, -90, .9, 1.5, .35, couche="near")
PIECES = dict(grue_basse_ind=P("grue_basse", lambda B: grue_tour(B, 14, 21., ROUGE, JAUNE), (-3.4, -3.4, 3.4, 3.4)), grue_haute_ind=P("grue_haute", lambda B: grue_tour(B, 20, 30., JAUNE, JAUNE), (-3.4, -3.4, 3.4, 3.4)), concasseur_ind=P("concasseur", concasseur, (-13.6, -2.2, 2.6, 2.2)))
