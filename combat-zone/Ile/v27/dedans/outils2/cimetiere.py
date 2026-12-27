"""The churchyard beside the castle: stone wall with iron railings, two gates, gravel walks in a cross, graves of ten shapes, four vaults (two open), a small chapel one enters, willows. Ground at 0. Names are not written: only dates and devices of our own."""
from base27 import *
W, H = 15., 12.5
def tombe(B, x, y, a, k, q):
    """k: 0 rounded stele, 1 square stele, 2 cross, 3 slab with cross, 4 obelisk, 5 table tomb, 6 pair of steles, 7 broken, 8 low kerb with flowers, 9 small iron cross."""
    if B.loin: return B.boite(sols(x, y, 0, a), -.35, .35, .55, .75, 0, .95, SE, "xXyYZ") if k < 5 else None
    r = sols(x, y, 0, a); m = (SE, PI, MO, SE)[q.randrange(4)]; m = SE if k in (0, 2, 7, 6) else m; f = R(r.p(0, .62, 0), r.x, (0, 0, 1)); p = B.pres; h = q.uniform(.85, 1.15); i_ = q.uniform(-.05, .05); f = f.rz(i_) if p else f
    def stele(u, w, h, rond=True):
        n = 5 if p else 2; A = [math.pi * i / n for i in range(n + 1)]; P = [(u - w, 0), (u + w, 0)] + ([(u + w * math.cos(g), h - w * .55 + w * .55 * math.sin(g)) for g in A] if rond else [(u + w, h), (u - w, h)]); B.face(f, [(*v, .08) for v in P], m); B.face(f, [(*v, -.08) for v in P][::-1], m); [quad(B, [f.p(*v, .08), f.p(*w_, .08), f.p(*w_, -.08), f.p(*v, -.08)], f.x * ((v[0] + w_[0]) / 2 - u) + f.y * ((v[1] + w_[1]) / 2 - h * .5), m) for v, w_ in zip(P[1:], P[2:] + P[:1])]
        if p: B.boite(f, u - w * .62, u + w * .62, h * .42, h * .44, .08, .087, PE, "Z", SOMBRE); B.boite(f, u - w * .4, u + w * .4, h * .32, h * .34, .08, .087, PE, "Z", SOMBRE); [B.boite(f, u - e, u + e, h * v0, h * v1, .08, .095, m, "xXyYZ") for e, v0, v1 in ((.02, .54, .78), (.085, .66, .70))]
        B.boite(f, u - w - .08, u + w + .08, -.02, .10, -.16, .16, SE, "xXyYZ")
    dalle = lambda L=1.0, z=.14: (B.boite(r, -.42, .42, -L, .46, 0, z, SE if k != 3 else PI, "xXyYZ"), p and [B.boite(r, *b_, z, z + .02, SE, "xXyYZ") for b_ in ((-.05, .05, -L + .2, .2), (-.22, .22, -.3, -.2))] if k == 3 else None)
    if k == 0: stele(0, .32, h); B.pres and q.random() < .5 and dalle()
    elif k == 1: stele(0, .36, h * .85, False); dalle(.95, .10)
    elif k in (2, 3):
        dalle(1., .16); B.boite(f, -.24, .24, 0, .2, -.16, .16, SE, "xXyYZ"); [B.boite(f, *b_, -.07, .07, SE, "xXyYZz") for b_ in ((-.075, .075, .2, 1.45 if k == 2 else 1.05), (-.34, .34, 1.0 if k == 2 else .72, 1.15 if k == 2 else .85))]
    elif k == 4: B.boite(f, -.36, .36, 0, .32, -.3, .3, SE, "xXyYzZ"); B.boite(f, -.27, .27, .32, .55, -.22, .22, SE, "xXyYzZ"); [quad(B, [f.p(s0 * .2, .55, t0 * .17), f.p(s1 * .2, .55, t1 * .17), f.p(s1 * .12, 1.9, t1 * .1), f.p(s0 * .12, 1.9, t0 * .1)], f.x * (s0 + s1) + f.z * (t0 + t1), PI) for s0, t0, s1, t1 in ((-1, 1, 1, 1), (1, 1, 1, -1), (1, -1, -1, -1), (-1, -1, -1, 1))]; [quad(B, [f.p(s0 * .12, 1.9, t0 * .1), f.p(s1 * .12, 1.9, t1 * .1), f.p(0, 2.1, 0)], f.x * (s0 + s1) + f.z * (t0 + t1) + f.y, PI) for s0, t0, s1, t1 in ((-1, 1, 1, 1), (1, 1, 1, -1), (1, -1, -1, -1), (-1, -1, -1, 1))]
    elif k == 5: [B.boite(r, *b_, 0, .62, PI, "xXyY") for b_ in ((-.4, .4, -1., .5),)]; B.boite(r, -.5, .5, -1.1, .6, .62, .74, SE, "xXyYzZ")
    elif k == 6: stele(-.36, .27, h * .9); stele(.36, .27, h * .86)
    elif k == 7: B.boite(f, -.32, .32, 0, h * .42, -.08, .08, SE, "xXyYZz"); p and B.boite(R(r.p(.1, -.2, .04), N3(r.x + r.y * .3), N3(r.y - r.x * .3 + r.z * .08)), -.3, .3, -.3, .28, 0, .13, SE, "xXyYZ")
    elif k == 8: [B.boite(r, *b_, 0, .16, SE, "xXyYZ") for b_ in ((-.46, .46, -1.05, -.95), (-.46, .46, .42, .52), (-.46, -.36, -.95, .42), (.36, .46, -.95, .42))]; quad(B, [r.p(-.36, -.95, .09), r.p(.36, -.95, .09), r.p(.36, .42, .09), r.p(-.36, .42, .09)], (0, 0, 1), GV); stele(0, .26, .7)
    else: p and [B.barre(f.p(0, 0, 0), f.p(0, 1.25, 0), f.x, .05, .05, FE), B.barre(f.p(-.32, .88, 0), f.p(.32, .88, 0), f.y, .05, .05, FE)]; B.boite(f, -.2, .2, 0, .16, -.14, .14, SE, "xXyYZz")
    if p and q.random() < .45: c = r.p(q.uniform(-.25, .25), q.uniform(-.5, .2), .14 if k in (1, 2, 3) else .02); B.tour(c, [(.07, 0), (.10, .14), (.08, .15), (0, .13)], TU, 6); [B.tri(FEU, np.array([c + d * -.16 + V3(0, 0, .08), c + d * .16 + V3(0, 0, .08), c + d * .16 + V3(0, 0, .46), c + d * -.16 + V3(0, 0, .46)]), N3(np.cross(d, (0, 0, 1))), np.array([(.27, .22), (.47, .22), (.47, .02), (.27, .02)]), 0, [(0, 1, 2), (0, 2, 3)]) for d in (r.x, r.y)]
    B.bloc(R(r.p(0, .62, 0), r.x, r.y), -.34, .34, -.14, .14, 0, {7: .45, 8: .68, 9: .2, 1: .85}.get(k, .95), "xXyYZ") if k not in (5,) else B.bloc(r, -.5, .5, -1.1, .6, 0, .74, "xXyYZ")
def caveau(B, x, y, a, w=2.6, d=2.6, h=2.6, ouvert=False, t=0):
    """A family vault: pilasters, pediment, iron door; open ones have a bench and shelves."""
    r = sols(x, y, 0, a); c = lambda u, v: tuple(r.p(u, v)[:2]); C = [c(-w / 2, -d / 2), c(w / 2, -d / 2), c(w / 2, d / 2), c(-w / 2, d / 2)]; m = PI if t == 0 else SE
    for i in range(4):
        T = [(w / 2 - .56, w / 2 + .56, .06, 2.2)] if i == 0 else []; g = mur(B, C[i], C[(i + 1) % 4], -.4, h, .26, m, SE, trous=T)
        if i == 0:
            arc(B, g, *T[0][:2], 1.8, 2.2, .26, m, jamb=.06, l=.18); f = g
            if not ouvert: grille(B, g, T[0][0], T[0][1], .06, 2.2, -.13, .12); B.loin or B.face(R(g.p(0, 0, -.2), g.x, g.y), [(T[0][0], .06), (T[0][1], .06), (T[0][1], 2.2), (T[0][0], 2.2)], PE, VERT)
            else: q = R(g.p(T[0][1] + .02, 0, .02), N3(g.x * -.12 + g.z), g.y); grille(B, q, 0, 1.08, .1, 2.15, 0, .12)
    B.loin or [B.boite(f, u - .16, u + .16, -.1, h, 0, .12, SE, "xXyZ") for u in (.2, w - .2)]; B.boite(r, -w / 2 - .18, w / 2 + .18, -d / 2 - .18, d / 2 + .18, h, h + .22, SE, "xXyYzZ"); B.bloc(r, -w / 2 - .1, w / 2 + .1, -d / 2 - .1, d / 2 + .1, h, h + .22)
    for s_ in (-1, 1): quad(B, [r.p(s_ * (w / 2 + .18), -d / 2 - .18, h + .22), r.p(s_ * (w / 2 + .18), d / 2 + .18, h + .22), r.p(0, d / 2 + .18, h + .95), r.p(0, -d / 2 - .18, h + .95)], r.x * s_ + r.z * 1.5, AR, bute=True); quad(B, [r.p(-w / 2 - .18, s_ * (d / 2 + .16), h + .22), r.p(w / 2 + .18, s_ * (d / 2 + .16), h + .22), r.p(0, s_ * (d / 2 + .16), h + .95)], r.y * s_, m)
    B.loin or [B.boite(f, w / 2 - e, w / 2 + e, h + u0, h + u1, .06, .14, SE, "xXyYzZ") for e, u0, u1 in ((.06, .9, 1.65), (.24, 1.25, 1.37))]
    if ouvert: q = [r.p(-w / 2 + .26, -d / 2 + .26), r.p(w / 2 - .26, d / 2 - .26)]; plancher(B, min(q[0][0], q[1][0]), max(q[0][0], q[1][0]), min(q[0][1], q[1][1]), max(q[0][1], q[1][1]), .06, 0, SE, bords=""); B.dedans.append((min(q[0][0], q[1][0]), min(q[0][1], q[1][1]), max(q[0][0], q[1][0]), max(q[0][1], q[1][1]), 0, h)); lum(B, *r.p(0, .2, 1.9), 1., 5); p = r.p(0, d / 2 - .26 - .24); B.boite(sols(*p[:2], 0, a), -w / 2 + .3, w / 2 - .3, -.22, .22, .06, .62, SE, "xXyZ"); B.bloc(sols(*p[:2], 0, a), -w / 2 + .3, w / 2 - .3, -.22, .22, 0, .62, "xXyYZ")
def cloture_c(B, P, h=.75, H=1.95, ferme=True):
    """Low wall with an iron railing above, pillars at the ends."""
    for a, b_ in zip(P[:-1], P[1:]):
        r, L = repere(a, b_); B.boite(r, 0, L, -.4, h, -.36, 0, MO, "xXzZ"); B.boite(r, -.02, L + .02, h, h + .1, -.41, .05, SE, "xXyYzZ"); B.bloc(r, 0, L, -.4, h + .1, -.36, 0, "xXzZY"); B.bloc(r, 0, L, h, H, -.21, -.15, "xXzZY"); n = max(1, round(L / 3.2))
        for i in range(n):
            u0, u1 = L * i / n + .18, L * (i + 1) / n - .18; grille(B, r, u0, u1, h + .1, H, -.18, .2 if B.pres else 1, bute=False, pointes=False, trav=(.12, .95)) if not B.loin else B.face(r, [(u0, h, -.18), (u1, h, -.18), (u1, H, -.18), (u0, H, -.18)], GR)
        for i in range(n + 1): u = L * i / n; pilier(B, r.p(u, 0, -.18), .22, H + .1)
def pilier(B, p, e, h):
    B.boite(SOL, p[0] - e, p[0] + e, p[1] - e, p[1] + e, -.4, h, PI, "xXyY"); B.boite(SOL, p[0] - e - .06, p[0] + e + .06, p[1] - e - .06, p[1] + e + .06, h, h + .12, SE, "xXyYzZ"); B.bloc(SOL, p[0] - e, p[0] + e, p[1] - e, p[1] + e, -.4, h + .12, "xXyYZ")
def cimetiere(B):
    q = random.Random(11); g0 = 1.5; NIVEAUX.update((.06, .12))
    # ---- ground, walks
    B.dalle(-W, -H, W, H, .0, HE2, 3., bute=True); w = 1.15
    if not B.loin: [quad(B, [(a, c, .015), (b_, c, .015), (b_, d, .015), (a, d, .015)], (0, 0, 1), GV) for a, b_, c, d in ((-w, w, -H - .6, 6.2), (-W - .6, -w, -1.2 - w, -1.2 + w), (w, W + .4, -1.2 - w, -1.2 + w), (-W + .6, W - .6, 6.2, 8.2))]
    # ---- the wall: gate south, gate west (towards the castle: east), a gap in the north-east corner
    cloture_c(B, [(1.75, -H), (W, -H), (W, -1.2 - 1.3)]); cloture_c(B, [(W, -1.2 + 1.3), (W, 9.4)]); cloture_c(B, [(11.6, H), (-W, H), (-W, -H), (-1.75, -H)]); eboulis(B, 13.6, 11., 0, (1.4, 1.2), 14, .55, 4)
    for s_ in (-1, 1): pilier(B, (s_ * 1.75, -H + .18), .34, 2.6); B.loin or B.tour((s_ * 1.75, -H + .18, 2.72), [(.10, 0), (.24, .16), (.24, .3), (.0, .52)], SE, 8); r = R((s_ * 1.42, -H + .18, 0), (s_ * .10, -.995, 0), (0, 0, 1)); grille(B, r, 0, 1.3, .06, 2.0, 0, .14, trav=(.08, .9, 1.7))
    if not B.loin:                                       # iron arch over the gate
        A = [math.pi * i / 10 for i in range(11)]; [B.tube([(-math.cos(g) * k, -H + .18, 2.72 + math.sin(g) * k * .55) for g in A], .025, FE, 5) for k in (1.5, 1.72)]; B.pres and [B.tube([(-math.cos(g) * 1.5, -H + .18, 2.72 + math.sin(g) * .825), (-math.cos(g) * 1.72, -H + .18, 2.72 + math.sin(g) * .946)], .014, FE, 4) for g in A]
    # ---- the graves, in rows on both sides of the walks
    for j, y in enumerate((-10.6, -8.1, -5.6, 1.6, 4.1)):
        for i, x in enumerate((-13.2, -11.5, -9.8, -8.1, -6.4, -4.7, -3.0, 3.0, 4.7, 6.4, 8.1, 9.8, 11.5, 13.2)):
            if q.random() < .10 or (abs(x) > 9 and y in (1.6, 4.1) and x < 0) or (x, y) in ((3.0, -10.6),): continue
            tombe(B, x + q.uniform(-.12, .12), y + q.uniform(-.12, .12), (0 if y < -3 else 0) + q.uniform(-3, 3), q.choice((0, 0, 1, 2, 2, 3, 4, 5, 6, 7, 8, 9, 0, 3)), q)
    # ---- vaults along the west side, chapel to the north
    caveau(B, -10.2, 3.6, 0, 2.9, 2.9, 2.8, True, 0); caveau(B, -13.2, 3.7, 0, 2.3, 2.5, 2.5, False, 1); caveau(B, 6.2, 10.2, 0, 2.9, 2.8, 2.8, True, 1); caveau(B, 9.6, 10.4, 0, 2.4, 2.5, 2.5, False, 0)
    x0, x1, y0, y1, e, he, hf = -3.1, 3.1, 7.6 + .4, H - .36 - .2, .4, 3.5, 6.2; f0 = .12
    for k, p, p2, T in (("s", (x0, y0), (x1, y0), [(2.35, 3.85, f0, f0 + 2.6)]), ("e", (x1, y0), (x1, y1), [(1.4, 2.2, 1.3, 2.9)]), ("n", (x1, y1), (x0, y1), []), ("w", (x0, y1), (x0, y0), [(y1 - 10.6, y1 - 9.5, f0, f0 + 2.2)])):
        r = mur(B, p, p2, -.4, he, e, MO if k != "s" else PI, EN, 0, CREME, T); [arc(B, r, t[0], t[1], t[3] - (.7 if t[1] - t[0] > 1.3 else .4), t[3], e, MO if k != "s" else PI, jamb=t[2], l=.2) for t in T]; k == "e" and vitrail(B, r, *T[0], z=-.2)
    pignon(B, (x0, y0), (x1, y0), he, hf - he, e, PI, EN); pignon(B, (x1, y1), (x0, y1), he, hf - he, e, MO, EN); toit2(B, x0, x1, y0, y1, he, hf, "y", deb=.25); plancher(B, x0 + e, x1 - e, y0, y1 - e, f0, .1, SE, bords="y"); B.dedans.append((x0 + e, y0 + e, x1 - e, y1 - e, 0, 5.4)); fermes(B, (y0 + y1) / 2, 0, 2.5, he, hf - .3, "y", .14); lanterne(B, 0, 9.8, 3.0, 5.2, 2.6, 8)
    B.loin or [B.boite(SOL, *b_, PI, "xXyYzZ") for b_ in ((-.07, .07, y0 - .02, y0 + .12, hf, hf + 1.1), (-.32, .32, y0 - .02, y0 + .12, hf + .62, hf + .76))]; garni(B, "d_autel", 0, y1 - e - .34, f0, 0, .85); [banc(B, s_ * 1.75, 8.95 + .55 * 0, f0, 90 if s_ < 0 else -90, 1.0, .34) for s_ in (1,)]
    # ---- willows, benches, watering place
    for x, y, h, k in ((-12.4, 8.6, 7.6, 1), (12.6, 3.2, 7.0, 2), (-6.4, 10.2, 6.4, 5)): saule(B, x, y, 0, h, h * .48, k)
    for x, y, a in ((-7.6, 5.75, 0), (4.6, 5.7, 0), (13.9, -4.6, -90)): banc(B, x, y, 0, a, 1.9, .42, dos=True, mur=False)
    B.boite(SOL, 1.5, 2.6, -11.6, -10.9, 0, .7, PI, "xXyY"); B.boite(SOL, 1.44, 2.66, -11.66, -10.84, .7, .78, SE, "xXyYZ"); B.bloc(SOL, 1.44, 2.66, -11.66, -10.84, 0, .78, "xXyYZ")
BUT = [(-10.2, 3.2, .06), (6.2, 9.8, .06), (0, 10.4, .12), (-1.8, 9.2, .12), (-7.4, 5.0, 0), (4.8, 6.6, 0), (12.8, -4.6, 0), (-12.6, 6.9, 0), (1.9, -9.9, 0), (-13.9, -9.4, 0), (12.9, 10.4, 0), (8.0, 11.2, 0)]
PIECES = dict(cimetiere=dict(vieux="chapelle", f=cimetiere, pied=(-W, -H, W, H), butin=[list(p) for p in BUT]))
