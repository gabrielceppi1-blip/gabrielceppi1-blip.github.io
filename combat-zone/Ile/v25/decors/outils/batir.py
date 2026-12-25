"""Walls with openings, windows, roller doors, shelves with their products: for the petrol stations and the garage."""
from meubles import *
PZ = json.load(open(ICI + "/outils/produits.json"))
def mur(b, M, x0, x1, z0, z1, ep, trous, dehors, dedans, td=0, ti=0, us=.25, sa=.45, bas=None, pas=.9, col=True, ouvert=()):
    """A wall along x, its outer face at y = 0 seen from -y, thickness ep towards +y. trous: (x0, x1, z0, z1, kind) kind '' only the hole. bas: (material, tint, height) of the lower part outside."""
    with b(M):
        T_ = [t[:4] for t in trous]; xs = sorted({x0, x1} | {x for t in T_ for x in t[:2]}); zs = sorted({z0, z1} | {z for t in T_ for z in t[2:4] if z0 < z < z1} | ({bas[2]} if bas else set()))
        if not b.loin:
            xs = sorted(set(xs) | {round(x0 + (x1 - x0) * i / max(1, round((x1 - x0) / pas)), 4) for i in range(1, max(1, round((x1 - x0) / pas)))}); zs = sorted(set(zs) | {round(z0 + (z1 - z0) * i / max(1, round((z1 - z0) / 1.1)), 4) for i in range(1, max(1, round((z1 - z0) / 1.1)))})
        libre = lambda xa, xb, za, zb: any(t[0] <= xa + 1e-4 and xb <= t[1] + 1e-4 and t[2] <= za + 1e-4 and zb <= t[3] + 1e-4 for t in T_); d0, d1 = (b.r.random() * 3, b.r.random() * 3), (b.r.random() * 3, b.r.random() * 3)
        for xa, xb in zip(xs, xs[1:]):
            for za, zb in zip(zs, zs[1:]):
                if libre(xa, xb, za, zb): continue
                m, t = (bas[0], bas[1]) if bas and zb <= bas[2] + 1e-4 else (dehors, td); b.quad(m, (xa, 0, za), (xb, 0, za), (xb, 0, zb), (xa, 0, zb), t=t, us=min(1, us + max(0, .5 - za) * .6), sa=sa, dec=d0)
                if za > -.2 or zb > .3: b.quad(dedans, (xb, ep, max(za, 0)), (xa, ep, max(za, 0)), (xa, ep, zb), (xb, ep, zb), t=ti, us=us * .7, sa=sa * .7, dec=d1)
        for a, c, d, g in T_:                                    # the thickness of the wall in the openings
            b.quad(dehors, (a, 0, g), (c, 0, g), (c, ep, g), (a, ep, g), t=td, us=us); b.quad(dehors, (a, 0, d), (a, 0, g), (a, ep, g), (a, ep, d), t=td, us=us); b.quad(dehors, (c, 0, g), (c, 0, d), (c, ep, d), (c, ep, g), t=td, us=us)
            if d > z0 + .05: b.quad(dehors, (c, 0, d), (a, 0, d), (a, ep, d), (c, ep, d), t=td, us=us)
        if col:
            X = sorted({x0, x1} | {x for t in T_ for x in t[:2]}); Z = sorted({z0, z1} | {z for t in T_ for z in t[2:4] if z0 < z < z1})
            for za, zb in zip(Z, Z[1:]):
                run = None
                for xa, xb in list(zip(X, X[1:])) + [(None, None)]:
                    plein = xa is not None and not libre(xa, xb, za, zb)
                    if plein: run = (run[0], xb) if run else (xa, xb)
                    elif run: b.bloc(run[0], run[1], 0, ep, za, zb); run = None
def fenetre(b, x0, x1, z0, z1, y=.06, t=GRISF, nx=1, nz=1, casse=0, col=True, ep=.05, m="dec_peint"):
    """Frame and panes of a window; casse: the pane number is broken (teeth remain)."""
    e = .035; [b.box(x - e, x + e, y - ep / 2, y + ep / 2, z0, z1, m, .006, t=t, us=.3, sa=.4) for x in (x0 + e, x1 - e)]; [b.box(x0, x1, y - ep / 2, y + ep / 2, z - e, z + e, m, .006, t=t, us=.3, sa=.4) for z in (z0 + e, z1 - e)]
    for i in range(nx):
        xa, xb = x0 + (x1 - x0) * i / nx, x0 + (x1 - x0) * (i + 1) / nx
        if i: b.box(xa - .02, xa + .02, y - ep / 2, y + ep / 2, z0, z1, m, .004, t=t, us=.3)
        for k in range(nz):
            za, zb = z0 + (z1 - z0) * k / nz, z0 + (z1 - z0) * (k + 1) / nz
            if k and i == 0: b.box(x0, x1, y - ep / 2, y + ep / 2, za - .02, za + .02, m, .004, t=t, us=.3)
            if casse and (i + k * nx) in (casse if isinstance(casse, (tuple, list, set)) else (casse - 1,)):
                r = b.r; w, h = xb - xa, zb - za
                for q in range(12 if not b.loin else 0):
                    s = q % 4; u = r.random(); l = r.uniform(.05, .20) * min(1, min(w, h)); f = r.uniform(.05, .14) * min(1, min(w, h))
                    P = {0: [(xa + u * w - f, za), (xa + u * w + f, za), (xa + u * w + r.uniform(-f, f), za + l)], 1: [(xa + u * w - f, zb), (xa + u * w + r.uniform(-f, f), zb - l), (xa + u * w + f, zb)], 2: [(xa, za + u * h - f), (xa + l, za + u * h), (xa, za + u * h + f)], 3: [(xb, za + u * h - f), (xb, za + u * h + f), (xb - l, za + u * h)]}[s]; b.poly("Vitrage glass", [(x, y, z) for x, z in P])
            else:
                b.quad("Vitrage glass", (xa, y, za), (xb, y, za), (xb, y, zb), (xa, y, zb))
                if col: b.bloc(xa, xb, y - .02, y + .02, za, zb)
def rideau(b, x0, x1, z0, h, ouvert, y=.10, t=GRISC, us=.35):
    """A roller door: the slats hang down to z0 + ouvert, the rest is rolled in its box above."""
    n = int((h - ouvert) / .085)
    prof = []
    if not b.loin:
        for i in range(n): z = z0 + ouvert + i * .085; prof += [(-.0, z), (-.016, z + .02), (-.016, z + .06), (0, z + .08)]
        b.suit([(x, z) for x, z in prof] + [(0, z0 + h)], [(x0 + .03, y, 0), (x1 - .03, y, 0)], "dec_peint", ferme=False, t=t, us=us, sa=.6, lisse=70) if n else None; b.quad("dec_peint", (x1 - .03, y + .012, z0 + ouvert), (x0 + .03, y + .012, z0 + ouvert), (x0 + .03, y + .012, z0 + h), (x1 - .03, y + .012, z0 + h), t=t, us=us)
    else: b.box(x0, x1, y - .01, y + .01, z0 + ouvert, z0 + h, "dec_peint", t=t)
    b.box(x0 + .03, x1 - .03, y - .02, y + .02, z0 + ouvert - .05, z0 + ouvert + .03, "dec_lisse", .008, t=NOIR, us=.4); b.box(x0 - .05, x1 + .05, y + .02, y + .42, z0 + h - .02, z0 + h + .40, "dec_peint", .03, t=t, us=us)
    for x in (x0, x1): b.box(x - .03, x + .05 if x == x0 else x + .03, y - .05, y + .06, z0, z0 + h, "dec_lisse", .006, t=GALVA, us=.5, sa=.5)
    if h - ouvert > .1: b.bloc(x0, x1, y - .03, y + .03, z0 + ouvert, z0 + h)
def produit(b, n, x, y, z, a=0):
    w, d, h, k = PZ[n]; q = PA["pr_" + n]
    with b(T(x, y, z), Rz(a)):
        if k == 0:
            e = .5 if n.startswith("chips") else 1; P = [(-w / 2, -d / 2 * e), (w / 2, -d / 2 * e), (w / 2, d / 2 * e), (-w / 2, d / 2 * e)]; b.poly("dec_panneaux", [(*P[0], 0), (*P[1], 0), (*P[1], h), (*P[0], h)], (0, -1, 0), [(q[0], q[3]), (q[2], q[3]), (q[2], q[1]), (q[0], q[1])], us=0, sa=0); c = ((q[0] + (q[2] - q[0]) * .06), (q[1] + (q[3] - q[1]) * .06))
            for i in (1, 3): p, o = P[i], P[(i + 1) % 4]; b.poly("dec_panneaux", [(*p, 0), (*o, 0), (*o, h), (*p, h)], None, [(q[0] + (q[2] - q[0]) * u, v) for u, v in ((.04, q[3]), (.10, q[3]), (.10, q[1]), (.04, q[1]))], us=0, sa=0)
            b.poly("dec_panneaux", [(*p, h) for p in P], (0, 0, 1), [c] * 4, us=0, sa=0)
        else:
            m = 8 if not b.loin else 4; r = w / 2; h0, h1 = (0, h) if k == 1 else (h * .30, h * .62); A = np.linspace(math.pi, 2 * math.pi, m + 1); b.tri("dec_panneaux", [(r * math.cos(t), r * math.sin(t), z_) for z_ in (h0, h1) for t in A], [(math.cos(t), math.sin(t), 0) for _ in (0, 1) for t in A], [(q[0] + (q[2] - q[0]) * (.25 + .5 * i / m), v) for v in (q[3], q[1]) for i in range(m + 1)], [c for i in range(m) for c in ((i, i + 1, i + m + 2), (i, i + m + 2, i + m + 1))], us=0, sa=0)
            if k == 1: b.tour([(r, h), (r * .9, h + .001), (0, h + .001)], "dec_lisse", 8, t=ACIER)
            else: c = {"eau": CIEL, "eau_p": TURQ, "soda_c": JAUNE, "soda_o": ORANGE, "soda_k": HERBE, "huile": OCRE, "confit_f": ROUGE}.get(n, CIEL); b.tour([(r * .8, 0), (r, .01), (r * .97, h * .3), (r * .97, h * .62), (r * .9, h * .72), (r * .32, h * .90), (r * .32, h * .93)], "dec_lisse", 8, t=c, us=0, sa=0); b.tour([(r * .36, h * .92), (r * .36, h), (0, h)], "dec_lisse", 6, t=BLANC, us=0, sa=0)
def rangee(b, noms, x0, x1, y, z, prof=.30, plein=.8, tourne=0):
    """Products side by side on a shelf, their faces to -y, two deep near the front."""
    if b.loin: return
    x = x0 + .02; r = b.r; i = r.randrange(len(noms))
    while x < x1 - .05:
        n = noms[i % len(noms)]; w, d, h, k = PZ[n]; m = r.randint(2, 5) if w < .12 else r.randint(1, 2)
        for _ in range(m):
            if x + w > x1: break
            if r.random() < plein:
                produit(b, n, x + w / 2, y + d / 2 + r.uniform(0, .02), z, r.uniform(-5, 5))
                if d < prof / 2 and r.random() < plein * .7 and k != 0: produit(b, n, x + w / 2, y + d * 1.6, z, r.uniform(-5, 5))
            x += w + .006
        x += r.uniform(.005, .04); i += 1
def gondole(b, M, L, etages, faces, h=1.55, plein=.8, t=BLANC, col=True):
    """A shelf of a shop, two faces when faces has two lists. L: length along x."""
    with b(M):
        p = .34; n = etages; deux = len(faces) > 1; b.box(-L / 2, L / 2, -p if deux else -p, p if deux else .04, 0, .13, "dec_peint", .01, t=GRISF, us=.3, sa=.5); b.box(-L / 2, L / 2, -.012, .012, .13, h, "dec_peint", .004, t=t, us=.15, sa=.3)
        for x in (-L / 2, L / 2): b.box(x - .02, x + .02, -p + .05 if deux else -p + .05, p - .05 if deux else .03, .13, h + .03, "dec_peint", .006, t=t, us=.25)
        for f, noms in enumerate(faces):
            with b(Rz(180 * f)):
                for k in range(n):
                    z = .14 + (h - .32) * k / max(1, n - 1) if k else .14; b.box(-L / 2 + .02, L / 2 - .02, -p + .02 * k, 0, z - .018, z, "dec_peint", .004, t=t, us=.15, sa=.3); b.box(-L / 2 + .02, L / 2 - .02, -p + .02 * k - .012, -p + .02 * k, z - .035, z + .012, "dec_lisse", .003, t=(ORANGE, BLEU)[f], us=.1); rangee(b, noms[k % len(noms)], -L / 2 + .03, L / 2 - .03, -p + .02 * k + .01, z, .3, plein)
        if col: b.bloc(-L / 2, L / 2, -p, p if deux else .04, 0, h)
def dalle(b, x0, x1, y0, y1, z, m, f=None, pas=.55, bord=.0, us=.2, sa=.4, col=True):
    """A flat ground with stains: f(x, y) gives the wear at a point."""
    nx, ny = max(1, round((x1 - x0) / pas)), max(1, round((y1 - y0) / pas)); k = COTE[m]; b.nappe(lambda u, v: (x0 + (x1 - x0) * u, y0 + (y1 - y0) * v, z), nx, ny, m, uv=lambda u, v: ((x0 + (x1 - x0) * u) / k, -(y0 + (y1 - y0) * v) / k), us=(lambda u, v: min(1, us + f(x0 + (x1 - x0) * u, y0 + (y1 - y0) * v))) if f else us, sa=sa)
    if col: b.bute([(x0, y0, z), (x1, y0, z), (x1, y1, z), (x0, y1, z)])
def compresseur(b, M):
    with b(M): b(T(0, 0, .42), Ry(90)).__enter__(); b.tour([(0, -.55), (.13, -.53), (.20, -.45), (.20, .45), (.13, .53), (0, .55)], "dec_peint", 18, t=BLEU, us=.35, sa=.6); b.__exit__(); b.box(-.30, .12, -.13, .13, .62, .92, "dec_peint", .03, t=NOIR, us=.4, sa=.6); [b.box(-.31, .13, -.135, .135, z, z + .012, "dec_lisse", 0, "xXyY", t=GRISF) for z in (.68, .73, .78, .83)]; b(T(.33, 0, .78), Rx(90)).__enter__(); b.tour([(0, -.14), (.12, -.14), (.12, .14), (0, .14)], "dec_peint", 14, t=GRISF, us=.3); b.__exit__(); b(T(-.10, -.17, .78), Rx(90)).__enter__(); b.tore(.17, .012, "dec_lisse", 18, 5, t=NOIR); b.__exit__(); [b(T(x, 0, .12), Rx(90)).__enter__() or b.tour([(0, -.22), (.12, -.22), (.12, -.17), (0, -.17)], "dec_lisse", 12, t=GOMME) or b.tour([(0, .17), (.12, .17), (.12, .22), (0, .22)], "dec_lisse", 12, t=GOMME) or b.__exit__() for x in (-.38,)]; b.box(.34, .40, -.18, .18, 0, .25, "dec_peint", .01, t=BLEU, us=.4); b.tube(cintre([(.45, 0, .6), (.45, 0, 1.0), (.3, 0, 1.05)], .06), .012, "dec_lisse", 6, t=CUIVRE); b.tube(cintre([(-.55, .1, .4), (-.8, .2, .02), (-1.2, .5, .02), (-1.3, 1.0, .02)], .3), .012, "dec_lisse", 6, t=ROUGE); b.bloc(-.55, .55, -.22, .22, 0, .92)
def casier(b, t=ROUGE):
    """A plastic crate of the grocer: grids on the sides."""
    w, d, h = .26, .17, .27; b.box(-w, w, -d, d, 0, .015, "dec_lisse", 0, "zZ", t=t, us=.3, sa=.4)
    for z in (.02, .10, .18, .255): b.box(-w, w, -d, d, z - .012, z + .015, "dec_lisse", 0, "xXyY", t=t, us=.3, sa=.3); b.poly("dec_lisse", [(-w + .012, d - .012, z - .012), (-w + .012, d - .012, z + .015), (w - .012, d - .012, z + .015), (w - .012, d - .012, z - .012)], (0, -1, 0), t=t); b.poly("dec_lisse", [(-w + .012, -d + .012, z - .012), (w - .012, -d + .012, z - .012), (w - .012, -d + .012, z + .015), (-w + .012, -d + .012, z + .015)], (0, 1, 0), t=t)
    for x in np.linspace(-w, w, 7): [b.box(x - .008, x + .008, y - .005, y + .005, .02, .26, "dec_lisse", 0, "xXyY", t=t, us=.3) for y in (-d + .006, d - .006)]
    for y in np.linspace(-d, d, 5): [b.box(x - .005, x + .005, y - .008, y + .008, .02, .26, "dec_lisse", 0, "xXyY", t=t, us=.3) for x in (-w + .006, w - .006)]
def bouteille(b, t=BLEU): b.tour([(.13, 0), (.155, .02), (.17, .05), (.17, .40), (.15, .46), (.10, .49)], "dec_peint", 14, t=t, us=.3, sa=.4); b.tour([(.10, .49), (.11, .50), (.11, .60), (.10, .60)], "dec_peint", 12, 30, 330, t=t, us=.4); b.tour([(.035, .48), (.03, .56), (0, .57)], "dec_lisse", 8, t=CUIVRE)
