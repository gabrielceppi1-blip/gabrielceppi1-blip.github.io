"""The four small shops, whole buildings of ours: python3 boutiques.py <epicerie|cafe|boulangerie|quincaillerie> [faux|vite] [samples]"""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import magasin as M; from magasin import *; from mlib import *; import sortie as SO
# name -> width, depth, side of the wall picture, sign, tint of the plaster, tint of the woodwork, awning, where the door is
B = dict(epicerie=dict(W=13., D=11., mur="mp_epicerie", nom="e_epicerie", crepi=2, bois=3, store=("rouge", "creme"), porte=-4.4), cafe=dict(W=11., D=10., mur="mp_cafe", nom="e_cafe", crepi=6, bois=6, store=("bleu", "creme"), porte=3.4), boulangerie=dict(W=10.4, D=9.6, mur="mp_boulange", nom="e_boulange", crepi=1, bois=10, store=("creme", "bleu"), porte=2.9), quincaillerie=dict(W=15., D=9.4, mur="mp_quinca", nom="e_quinca", crepi=11, bois=7, store=("vert", "creme"), porte=0.))
S0 = .15; HP = 3.0; EP = .32
class Boutique:
    def __init__(s, nom):
        q = B[nom]; s.__dict__.update(q); s.F = F = M.F = Forme(sum(map(ord, nom))); M.r = F.r; M.PLACES = []; s.x0, s.x1, s.y0, s.y1 = -s.W / 2 + EP, s.W / 2 - EP, -s.D / 2 + EP, s.D / 2 - EP; s.yc = s.y0 + (s.y1 - s.y0) * .64; s.sols = []; s.lampes = []; s.feux = []
        s.vit = [(a, b) for a, b in s.baies()]; s.pc = (s.x1 - 1.5, s.x1 - .5) if s.porte < 0 else (s.x0 + .5, s.x0 + 1.5); s.pa = -s.x1 + .8 if s.porte < 0 else s.x1 - 1.7
    def baies(s):
        """The shop windows, left and right of the door."""
        g, d = s.porte - .85, s.porte + .85; L = []
        if g - (-s.W / 2 + .7) > 1.2: L.append((-s.W / 2 + .7, g))
        if (s.W / 2 - .7) - d > 1.2: L.append((d, s.W / 2 - .7))
        return L
    def dehors(s):
        F, W, D = s.F, s.W, s.D; p0, p1 = s.porte - .52, s.porte + .52; T = [(p0 + W / 2, -.02, p1 + W / 2, 2.45)] + [(a + W / 2, .62, b + W / 2, 2.45) for a, b in s.vit]; he = 5.9; et = [(-W / 2 + W * (k + .5) / n) for n in (max(2, round(W / 3.4)),) for k in range(n)]; f1 = [(x - .48 + W / 2, 3.95, x + .48 + W / 2, 5.25) for x in et]; pa = s.pa
        def mur(o, ax, n, L, trs): i0 = {m: len(F.T.get(("near", m), [])) for m in ("kit_crepi",)}; exterieur(o, ax, n, L, trs, he); [t.__setitem__((..., 11), s.crepi) for t in F.T[("near", "kit_crepi")][i0["kit_crepi"]:]]
        mur((-W / 2, -D / 2, 0), (1, 0, 0), (0, -1, 0), W, T + f1); mur((W / 2, -D / 2, 0), (0, 1, 0), (1, 0, 0), D, []); mur((W / 2, D / 2, 0), (-1, 0, 0), (0, 1, 0), W, [(W / 2 - pa - 1., -.02, W / 2 - pa, 2.2)]); mur((-W / 2, D / 2, 0), (0, -1, 0), (-1, 0, 0), D, [])
        F.couche = "near"
        for i, x in enumerate(et):                           # windows of the floor above, with their shutters
            y = -D / 2 + .16; F.quad("kit_vitre", [(x - .48, y, 3.95), (x + .48, y, 3.95), (x + .48, y, 5.25), (x - .48, y, 5.25)], None, (i + 1, .96 / 4 * 255, 1.3 / 4 * 255), uv=[(0, 0), (.96, 0), (.96, 1.3), (0, 1.3)]); F.T[("near", "kit_vitre")][-1][..., 11] = i % 5
            for lo, hi in (((x - .50, y - .16, 3.93), (x - .42, y + .02, 5.27)), ((x + .42, y - .16, 3.93), (x + .50, y + .02, 5.27)), ((x - .5, y - .16, 5.19), (x + .5, y + .02, 5.27)), ((x - .5, y - .16, 3.93), (x + .5, y + .02, 4.0)), ((x - .025, y - .05, 4.), (x + .025, y + .01, 5.2)), ((x - .44, y - .05, 4.78), (x + .44, y + .01, 4.82))): kit("kit_bois_peint", lo, hi, "xXyYZz", 8, .62, 0)
            kit("kit_pierre_seuil", (x - .6, y - .26, 3.86), (x + .6, y + .02, 3.94), "xXyYZz")
            for q in (-1, 1): a = x + q * .74; [kit("kit_bois_peint", (a - .235, -D / 2 - .055, 3.92 + k * .66), (a + .235, -D / 2 - .012, 3.92 + k * .66 + .62), "xXyYZz", s.bois, .62, 10) for k in range(2)]; [kit("kit_fer", (a - .235, -D / 2 - .066, z), (a + .235, -D / 2 - .054, z + .035), "yYZz") for z in (4.12, 5.02)]
        for q in (-1, 1):                                    # corner stones
            for k in range(11): l = .42 if k % 2 else .28; x = q * W / 2; kit("kit_pierre_taille", (min(x, x - q * l) - (.03 if q < 0 else 0), -D / 2 - .035, -.2 + k * .56), (max(x, x - q * l) + (.03 if q > 0 else 0), -D / 2 + .1, -.2 + k * .56 + .54), "xXyZz", 0, 2.)
        # the shop front: painted wood, sign, striped awning
        a0, a1 = min(s.vit[0][0], p0) - .28, max(s.vit[-1][1], p1) + .28; y = -D / 2; w = lambda lo, hi, f="xXyYZz", t=s.bois: kit("kit_bois_peint", lo, hi, f, t, .62, 15); w((a0, y - .12, 2.45), (a1, y + .02, 3.02)); w((a0 - .06, y - .20, 3.02), (a1 + .06, y + .02, 3.10)); F.couche = "near"; F.quad("mag_fiche", [(a0 + .1, y - .126, 2.50), (a1 - .1, y - .126, 2.50), (a1 - .1, y - .126, 2.98), (a0 + .1, y - .126, 2.98)] if a1 - a0 < 5.4 else [((a0 + a1) / 2 - 2.55, y - .126, 2.50), ((a0 + a1) / 2 + 2.55, y - .126, 2.50), ((a0 + a1) / 2 + 2.55, y - .126, 2.98), ((a0 + a1) / 2 - 2.55, y - .126, 2.98)], FICHE[s.nom], (120, 0, 15))
        for x in [a0 + .12, p0 - .09, p1 + .09, a1 - .12]: w((x - .12, y - .10, 0), (x + .12, y + .02, 2.45)); w((x - .15, y - .13, 0), (x + .15, y + .02, .22))
        for a, b in s.vit:
            w((a, y - .06, 0), (b, y + .02, .58), "yZ"); n = max(2, round((b - a) / .8)); [w((a + (b - a) * (k + .5) / n - .29, y - .085, .10), (a + (b - a) * (k + .5) / n + .29, y - .05, .50), "xXyZ") for k in range(n)]; w((a, y - .12, .57), (b, y + .22, .64)); w((a, y + .06, 2.36), (b, y + .14, 2.45)); w((a, y + .06, .62), (a + .06, y + .14, 2.45)); w((b - .06, y + .06, .62), (b, y + .14, 2.45)); F.couche = "near"; m = max(1, round((b - a) / 1.9))
            for k in range(1, m): x = a + (b - a) * k / m; w((x - .025, y + .06, .62), (x + .025, y + .14, 2.45))
            F.couche = "near"; F.quad("Vitrage glass", [(a, y + .10, .62), (b, y + .10, .62), (b, y + .10, 2.45), (a, y + .10, 2.45)], (0, 0, 1, 1), (10, 0, 0)); F.bute((a, y + .06, .55), (b, y + .14, 2.45), "yYxX"); n = max(4, round((b - a + .5) / .42)); c0, c1 = s.store
            for k in range(n):                               # awning
                u0, u1 = a - .25 + (b - a + .5) * k / n, a - .25 + (b - a + .5) * (k + 1) / n; R = F.coupe(FICHE[c0 if k % 2 else c1], .3, .3, 1); q = [(u0, y - 1.12, 2.04), (u1, y - 1.12, 2.04), (u1, y - .13, 2.44), (u0, y - .13, 2.44)]; F.quad("mag_fiche", q, R, (220, 0, 30)); F.quad("mag_fiche", [(x_, y_, z_ - .012) for x_, y_, z_ in (q[1], q[0], q[3], q[2])], R, (220, 0, 50)); F.quad("mag_fiche", [(u0, y - 1.12, 1.88), (u1, y - 1.12, 1.88), (u1, y - 1.12, 2.04), (u0, y - 1.12, 2.04)], R, (220, 0, 30)); F.quad("mag_fiche", [(u1, y - 1.115, 1.88), (u0, y - 1.115, 1.88), (u0, y - 1.115, 2.04), (u1, y - 1.115, 2.04)], R, (220, 0, 40))
            [F.tube([(x, y - .10, 1.72), (x, y - 1.10, 2.03)], .012, "noir", 5, (120, 160, 20)) for x in (a - .2, b + .2)]
        tz = lambda x0, x1, z0, z1, y0, y1: F.boite((x0, y0, z0), (x1, y1, z1), "creme", "", ())
        # roof: tiles, two slopes, overhang, gutters, chimney
        r_ = .38; pe = .60; zt = lambda yy: he + (D / 2 - abs(yy)) * pe; k = 2.
        for q in (-1, 1):
            nx, ny = max(1, round((W + 2 * r_) / 2.4)), 4; L = math.hypot(1, pe)
            for i in range(nx):
                for j in range(ny):
                    xa, xb = -W / 2 - r_ + (W + 2 * r_) * i / nx, -W / 2 - r_ + (W + 2 * r_) * (i + 1) / nx; ya, yb = (D / 2 + r_) * (1 - j / ny), (D / 2 + r_) * (1 - (j + 1) / ny); p = [(xa, q * ya, zt(ya)), (xb, q * ya, zt(ya)), (xb, q * yb, zt(yb)), (xa, q * yb, zt(yb))]; p = p if q < 0 else [p[1], p[0], p[3], p[2]]; F.quad("kit_tuile", p, None, (60 if j == 0 else 25, 0, 0), uv=[(a[0] / k, -((D / 2 + r_ - abs(a[1])) * L) / k) for a in p]); F.T[("near", "kit_tuile")][-1][..., 11] = 0
            z = zt(D / 2 + r_); q_ = [(-W / 2 - r_, q * (D / 2 + r_), z - .02), (W / 2 + r_, q * (D / 2 + r_), z - .02), (W / 2 + r_, q * D / 2, zt(D / 2) - .02), (-W / 2 - r_, q * D / 2, zt(D / 2) - .02)]; q_ = q_[::-1] if q < 0 else q_; F.quad("kit_planches", q_, None, (20, 0, 60), uv=[(a[0] / 2, a[1] / 2) for a in q_]); F.T[("near", "kit_planches")][-1][..., 11] = 0
            kit("kit_bois_peint", (-W / 2 - r_, min(q * (D / 2 + r_), q * (D / 2 + r_ - .03)), z - .16), (W / 2 + r_, max(q * (D / 2 + r_), q * (D / 2 + r_ - .03)), z + .02), "xXyYz", s.bois, .62); F.couche = "near"; F.tube([(-W / 2 - r_, q * (D / 2 + r_ + .07), z - .03), (W / 2 + r_, q * (D / 2 + r_ + .07), z - .05)], .07, "gris", 7, (110, 160, 40)); F.tube([(W / 2 - .12, q * (D / 2 + r_ + .07), z - .06), (W / 2 - .12, q * (D / 2 + .08), z - .5), (W / 2 - .12, q * (D / 2 + .08), 0)], .045, "gris", 7, (110, 160, 40))
            x = q * W / 2; T3 = [(x, -D / 2, he), (x, D / 2, he), (x, 0, zt(0))]; T3 = T3 if q > 0 else T3[::-1]; F.tri("kit_crepi", T3, (q, 0, 0), [(a[1] / 3, -a[2] / 3) for a in T3], None, (20, 0, 0)); F.T[("near", "kit_crepi")][-1][..., 11] = s.crepi; F.pente([(-W / 2 - r_, q * (D / 2 + r_), zt(D / 2 + r_)), (W / 2 + r_, q * (D / 2 + r_), zt(D / 2 + r_)), (W / 2 + r_, 0, zt(0)), (-W / 2 - r_, 0, zt(0))])
            v = [(x + q * r_, -D / 2 - r_, zt(D / 2 + r_)), (x + q * r_, D / 2 + r_, zt(D / 2 + r_)), (x + q * r_, 0, zt(0))]
        F.tube([(-W / 2 - r_, 0, zt(0) + .02), (W / 2 + r_, 0, zt(0) + .02)], .11, "terre", 7, (225, 0, 90)); cx = W * .28; kit("kit_brique", (cx - .45, .6, he + .6), (cx + .45, 1.4, zt(0) + 1.0), "xXyY", 0, 2., 30); kit("kit_pierre_seuil", (cx - .53, .52, zt(0) + 1.0), (cx + .53, 1.48, zt(0) + 1.1), "xXyYZz"); F.couche = "near"; [F.tour([(.12, 0), (.13, .32), None, (.10, .34)], "terre", 8, (210, 0, 60), o=(cx + e * .22, 1.0, zt(0) + 1.1)) for e in (-1, 1)]
        # steps, lamp, little things of the front
        kit("kit_pierre_seuil", (p0 - .2, y - .55, -.5), (p1 + .2, y + .32, 0), "xXyZ", 0, 1., 60); F.bute((p0 - .2, y - .55, -.5), (p1 + .2, y, 0), "xXyZ"); F.pente([(p0 - .2, y - 1.3, -.28), (p1 + .2, y - 1.3, -.28), (p1 + .2, y - .55, 0), (p0 - .2, y - .55, 0)]); kit("kit_pierre_seuil", (pa - .1, D / 2 - .3, -.5), (pa + 1.1, D / 2 + .5, 0), "xXYZ", 0, 1., 60); F.bute((pa - .1, D / 2, -.5), (pa + 1.1, D / 2 + .5, 0), "xXYZ"); F.pente([(pa + 1.1, D / 2 + 1.3, -.28), (pa - .1, D / 2 + 1.3, -.28), (pa - .1, D / 2 + .5, 0), (pa + 1.1, D / 2 + .5, 0)])
        F.couche = "near"; [F.boite((x - .09, y - .42, 3.32), (x + .09, y - .24, 3.42), "noir", "xXyYZz", (120, 160, 20), 1) or F.tube([(x, y, 3.55), (x, y - .30, 3.62), (x, y - .33, 3.42)], .012, "noir", 5, (120, 160, 20)) or F.quad("mag_lueur", [(x - .07, y - .40, 3.318), (x - .07, y - .26, 3.318), (x + .07, y - .26, 3.318), (x + .07, y - .40, 3.318)], (*FICHE["neon"][:2], .02, .004), (120, 0, 0)) for x in ((a0 + a1) / 2 - 1.6, (a0 + a1) / 2 + 1.6)]
        F.couche = "meuble"
        for a, b, c, d in trous((-W / 2, -.6, W / 2, he), [(p0, -.7, p1, 2.45)] + [(a, .55, b, 2.45) for a, b in s.vit]): F.bute((a, y, b), (c, y + EP, d), "yYxXZz")
        for a, b, c, d in trous((-W / 2, -.6, W / 2, he), [(pa, -.7, pa + 1., 2.2)]): F.bute((a, D / 2 - EP, b), (c, D / 2, d), "yYxXZz")
        F.bute((-W / 2, -D / 2, -.6), (-W / 2 + EP, D / 2, he), "xX"); F.bute((W / 2 - EP, -D / 2, -.6), (W / 2, D / 2, he), "xX"); F.bute((-W / 2, -D / 2, -.3), (W / 2, D / 2, 0), "Z"); F.pente([(-W / 2, D / 2, HP), (W / 2, D / 2, HP), (W / 2, -D / 2, HP), (-W / 2, -D / 2, HP)])
    def dedans(s):
        """Two rooms: the shop, and behind it the store or the kitchen."""
        F, x0, x1, y0, y1, yc = s.F, s.x0, s.x1, s.y0, s.y1, s.yc; w = x1 - x0; c0, c1 = s.pc; p0, p1 = s.porte - .52, s.porte + .52; k = dict(reg=s.mur, dens=20.); T = [(x1 - p1, -.01, x1 - p0, 2.45)] + [(x1 - b, .62, x1 - a, 2.45) for a, b in s.vit]
        pan("s", (x1, y0, 0), (-1, 0, 0), w, HP, T, **k); pan("o", (x0, y0, 0), (0, 1, 0), yc - y0, HP, **k); pan("e", (x1, yc, 0), (0, -1, 0), yc - y0, HP, **k); pan("n", (x0, yc, 0), (1, 0, 0), w, HP, [(c0 - x0, -.01, c1 - x0, 2.2)], **k); k = dict(reg="mp_blanc", dens=16.); ya = yc + .14; pan("rs", (x1, ya, 0), (-1, 0, 0), w, HP, [(x1 - c1, -.01, x1 - c0, 2.2)], **k); pan("ro", (x0, ya, 0), (0, 1, 0), y1 - ya, HP, **k); pan("re", (x1, y1, 0), (0, -1, 0), y1 - ya, HP, **k); pan("rn", (x0, y1, 0), (1, 0, 0), w, HP, [(s.pa - x0, -.01, s.pa + 1. - x0, 2.2)], **k)
        for a, b, c, d in trous((x0, -.1, x1, HP), [(c0, -.2, c1, 2.2)]): F.bute((a, yc, b), (c, ya, d), "yYxXz")
        for x, q in ((c0, 1), (c1, -1)): F.quad("mag_fiche", [(x, yc, 0), (x, ya, 0), (x, ya, 2.2), (x, yc, 2.2)][::q], F.coupe(FICHE["creme"], .14, 1, 2), (160, 0, 20))
        F.quad("mag_fiche", [(c0, ya, 2.2), (c1, ya, 2.2), (c1, yc, 2.2), (c0, yc, 2.2)], F.coupe(FICHE["creme"], 1, .14, 2), (160, 0, 20)); B_ = lambda lo, hi, f="xXyYZz", m="bois": F.boite(lo, hi, m, f, (150, 0, 30), 1.6)
        for y, q in ((yc - .03, 1), (ya + .03, -1)): B_((c0 - .1, min(y, y + q * .03), 0), (c0, max(y, y + q * .03), 2.3)); B_((c1, min(y, y + q * .03), 0), (c1 + .1, max(y, y + q * .03), 2.3)); B_((c0 - .1, min(y, y + q * .03), 2.2), (c1 + .1, max(y, y + q * .03), 2.3))
        if s.nom in ("e_cafe", "e_quinca"):                  # boards
            g = dict(o=F.P((x0 - EP, y0 - EP, 0)), ax=np.array([1., 0, 0]), ay=np.array([0, 1., 0]), w=w + 2 * EP, h=ya - y0 + EP, d=26., id="sol"); n, m = math.ceil((w + 2 * EP) / 1.2), math.ceil((ya - y0 + EP) / 1.2)
            for i in range(n):
                for j in range(m): xa, xb = x0 - EP + (w + 2 * EP) * i / n, x0 - EP + (w + 2 * EP) * (i + 1) / n; ye, yf = y0 - EP + (ya - y0 + EP) * j / m, y0 - EP + (ya - y0 + EP) * (j + 1) / m; F.face("mag_fiche", [(xa, ye, 0), (xb, ye, 0), (xb, yf, 0), (xa, yf, 0)], F.coupe(FICHE["bois"], 1.2, 1.2, 1.5), c=(105, 0, 60)); F.quads[-1]["g"] = g
        else: F.face("mag_sol", [(x0 - EP, y0 - EP, 0), (x1 + EP, y0 - EP, 0), (x1 + EP, ya, 0), (x0 - EP, ya, 0)], uv=[(x / 2.4, -y / 2.4) for x, y in ((x0 - EP, y0 - EP), (x1 + EP, y0 - EP), (x1 + EP, ya), (x0 - EP, ya))], c=(60, 0, 80)); F.quads[-1]["g"] = dict(o=F.P((x0 - EP, y0 - EP, 0)), ax=np.array([1., 0, 0]), ay=np.array([0, 1., 0]), w=w + 2 * EP, h=ya - y0 + EP, d=26., id="sol")
        for (za, zb, ba, uid) in ((y0, yc, False, "pl"), (ya, y1, True, "rpl")):
            g = dict(o=F.P((x0, zb, HP)), ax=np.array([1., 0, 0]), ay=np.array([0, -1., 0]), w=w, h=zb - za, d=14., id=uid); n, m = math.ceil(w / 1.6), math.ceil((zb - za) / 1.6)
            for i in range(n):
                for j in range(m): xa, xb, ye, yf = x0 + w * i / n, x0 + w * (i + 1) / n, za + (zb - za) * j / m, za + (zb - za) * (j + 1) / m; F.face("mag_fiche", [(xa, yf, HP), (xb, yf, HP), (xb, ye, HP), (xa, ye, HP)], F.coupe(FICHE["creme" if not ba else "blanc"], 1.6, 1.6, 2.2), c=(220, 0, 20)); F.quads[-1]["g"] = g
        g = dict(o=F.P((x0 - EP, ya, 0)), ax=np.array([1., 0, 0]), ay=np.array([0, 1., 0]), w=w + 2 * EP, h=y1 - ya + EP, d=18., id="rsol"); n, m = math.ceil((w + 2 * EP) / 1.2), math.ceil((y1 + EP - ya) / 1.2)
        for i in range(n):
            for j in range(m): xa, xb = x0 - EP + (w + 2 * EP) * i / n, x0 - EP + (w + 2 * EP) * (i + 1) / n; ye, yf = ya + (y1 + EP - ya) * j / m, ya + (y1 + EP - ya) * (j + 1) / m; F.face("mag_fiche", [(xa, ye, 0), (xb, ye, 0), (xb, yf, 0), (xa, yf, 0)], F.coupe(FICHE["bois"], 1.2, 1.2, 1.5), c=(180, 0, 70)); F.quads[-1]["g"] = g
        n = max(3, round(w / 1.8)); [B_((x0 + w * (k + .5) / n - .07, y0, HP - .16), (x0 + w * (k + .5) / n + .07, yc, HP), "xXz", "bois") for k in range(n)]      # beams
        for z, y in ((0, y0),): pass
        s.sols = [[x0, y0, x1, yc, S0], [x0, ya, x1, y1, S0]]
    def lampe(s, x, y, z=2.25, c="vert", e=26):
        F = s.F; F.tube([(x, y, HP - .1), (x, y, z + .2)], .007, "noir", 4, (120, 0, 0)); F.tour([(.05, z + .22), (.07, z + .16), (.20, z + .03), (.22, z)], c, 12, (90, 40, 10), o=(x, y, 0)); F.tour([(.21, z + .002), (.06, z + .15)], "blanc", 12, (120, 0, 0), o=(x, y, 0)); F.couche = "near"; F.tour([(.0, z - .02), (.045, z + .01), (.03, z + .09)], (FICHE["neon"][0] + .02, FICHE["neon"][1] + .008, .02, .004), 7, (150, 0, 0), "mag_lueur", o=(x, y, 0)); F.couche = "meuble"; s.lampes.append([x, y, z + S0 - .03, .24, .24, e, (1, .80, .54)])
    def comptoir(s, x0, x1, y, p=.62, h=1.02, panneau="contreplaque"):
        """A counter, its front to the south."""
        F = s.F; F.boite((x0, y, 0), (x1, y + p, h - .05), panneau, "xXy", (150, 0, 30), 1.6); F.boite((x0 - .05, y - .06, h - .05), (x1 + .05, y + p + .04, h), "bois", "xXyYZz", (90, 0, 20), 1.6); F.boite((x0, y - .02, 0), (x1, y + p, .12), "noir", "xXy", (170, 0, 50)); n = max(2, round((x1 - x0) / .7))
        for k in range(n): a = x0 + (x1 - x0) * k / n; F.boite((a + .05, y - .022, .20), (a + (x1 - x0) / n - .05, y, h - .14), "bois", "xXyZz", (140, 0, 20), 1.6)
        F.boite((x0, y + p - .02, .5), (x1, y + p, .53), "bois", "", ()); dur((x0 - .05, y - .06, 0), (x1 + .05, y + p + .04, h))
    def caisse(s, x, y, z, a=0):
        F = s.F
        with F(x, y, z, a): F.boite((-.17, -.19, 0), (.17, .19, .12), "anthracite", "xXyYZ", (110, 40, 10), 1, ch=.01); F.quad("mag_fiche", [(-.14, .16, .125), (.14, .16, .125), (.14, -.02, .175), (-.14, -.02, .175)][::-1], FICHE["touches"], (110, 0, 0)); F.boite((-.10, -.12, .12), (.10, -.06, .30), "noir", "xXyYZ", (90, 0, 5)); F.quad("mag_fiche", [(.09, -.058, .16), (-.09, -.058, .16), (-.09, -.058, .29), (.09, -.058, .29)], FICHE["ecran"], (60, 0, 0))
    def mural(s, x, y, a, n, cats, haut=False, plein=.86, h=2.1, prof=.40, l=1.2):
        """n bays of wall shelves; (x, y) is the left foot against the wall, front turned to a."""
        F = s.F
        with F(x, y, 0, a):
            for k in range(n):
                with F(k * l, -prof, 0): s.rayon_bois(l, cats[k % len(cats)], haut, plein, h, prof)
            for k in range(n + 1): F.boite((k * l - .02, -prof, 0), (k * l + .02, 0, h), "bois", "xXyZ", (150, 0, 25), 1.6)
            F.boite((-.05, -prof - .04, h), (n * l + .05, 0, h + .07), "bois", "xXyYZz", (140, 0, 20), 1.6); dur((-.03, -prof, 0), (n * l + .03, 0, h))
    def rayon_bois(s, L, cats, haut, plein, h, prof):
        F = s.F; Z = [.14, .58, .98, 1.38, 1.74] if haut else [.14, .50, .84, 1.16, 1.46, 1.76]; F.quad("mag_fiche", [(0, prof - .006, .1), (L, prof - .006, .1), (L, prof - .006, h), (0, prof - .006, h)], F.coupe(FICHE["contreplaque"], 1.2, 1.2, 1.6), (160, 0, 40)); F.boite((0, .02, 0), (L, .05, .12), "bois", "y", (170, 0, 60), 1.6)
        for i, z in enumerate(Z): F.boite((0, 0, z - .028), (L, prof, z), "bois", "yZz", (140, 0, 25), 1.6); M.remplir(L - .04, z + .002, (Z + [h])[i + 1] - z, [cats] if isinstance(cats, str) else cats, plein, prof - .05, .03) if cats else None
        [F.quad("mag_fiche", [(x, -.004, z - .05), (x + .09, -.004, z - .05), (x + .09, -.004, z + .004), (x, -.004, z + .004)], [FICHE["prix0"][0] + .007 + .0 * i, FICHE["prix0"][1], .034, FICHE["prix0"][3]], (110, 0, 0)) for i, z in enumerate(Z) for x in (L * .2, L * .66)]
    def table(s, x, y, a=0, n=2, d=.36):
        """A round café table and its chairs."""
        F = s.F
        with F(x, y, 0, a):
            F.tour([(.21, 0), (.20, .03), (.04, .06), (.03, .70)], "noir", 10, (110, 160, 20)); F.tour([(d, .70), (d + .01, .72), (d, .735)], "bois", 16, (80, 0, 15)); F.tri("mag_fiche", [(math.cos(t * .3927) * d, math.sin(t * .3927) * d, .735) for t in range(16)], (0, 0, 1), [(FICHE["bois"][0] + .06 + math.cos(t * .3927) * .05, FICHE["bois"][1] + .06 + math.sin(t * .3927) * .05) for t in range(16)], None, (70, 0, 15)); dur((-d * .8, -d * .8, 0), (d * .8, d * .8, .74))
            for k in range(n):
                b = 360 / n * k + F.r.uniform(-14, 14)
                with F(0, 0, 0, b): 
                    with F(0, -.66, 0, 180): s.chaise()
            F.tour([(.052, .74), (.055, .745), None, (.03, .748), (.038, .80)], "blanc", 9, (50, 0, 0), o=(.12, .06, 0), lid="brun"); F.boite((-.16, .02, .735), (-.09, .07, .79), "rouge", "xXyYZ", (120, 0, 0), 1)
    def chaise(s):
        F = s.F; c = (130, 0, 20); F.tour([(.19, .44), (.20, .46), (.18, .475)], "bois", 10, c, lid=(FICHE["bois"][0] + .02, FICHE["bois"][1] + .02, .08, .08)); [F.tube([(a * .15, b * .15, .45), (a * .19, b * .19, 0)], .014, "brun", 5, c) for a in (-1, 1) for b in (-1, 1)]; F.tube([(-.17, .15, .45), (-.185, .22, .72), (-.10, .25, .88), (.10, .25, .88), (.185, .22, .72), (.17, .15, .45)], .014, "brun", 5, c); F.tube([(-.10, .17, .46), (-.09, .235, .74), (.09, .235, .74), (.10, .17, .46)], .010, "brun", 4, c); dur((-.18, -.18, 0), (.18, .22, .6))
    def tabouret(s, x, y): F = s.F; F.tour([(.19, 0), (.18, .02), (.03, .05), (.026, .70)], "gris", 9, (60, 220, 10), o=(x, y, 0)); F.tour([(.17, .70), (.18, .74), (.17, .78)], "rouge", 12, (110, 0, 15), o=(x, y, 0), lid="rouge"); dur((x - .14, y - .14, 0), (x + .14, y + .14, .78))
    def affiche(s, k, x, y, a, z=1.45, e=.62):
        F = s.F
        with F(x, y, z, a): F.boite((-e / 2 - .02, -.022, -.02), (e / 2 + .02, 0, e * 1.4 + .02), "bois", "xXyZz", (140, 0, 5), 1.6); F.quad("mag_fiche", [(-e / 2, -.024, 0), (e / 2, -.024, 0), (e / 2, -.024, e * 1.4), (-e / 2, -.024, e * 1.4)], FICHE[f"affiche{k}"], (170, 0, 10))
    def usure(s, n=5):
        F = s.F; r_ = F.r; [F.marque(r_.choice(["pas", "roues", "poussiere", "poussiere"]), r_.uniform(s.x0 + 1, s.x1 - 1), r_.uniform(s.y0 + .8, s.yc - .8), r_.uniform(1.6, 2.8), None, r_.uniform(0, 360)) for _ in range(n)]; F.marque("platras", r_.uniform(s.x0 + 1, s.x1 - 1), s.yc - 1.2, 1.3, None, 40)
        for (xa, ya_), (xb, yb), nx, ny in (((s.x0 + .01, s.yc), (s.x0 + .01, s.y0), 1, 0), ((s.x1 - .01, s.y0), (s.x1 - .01, s.yc), -1, 0)): R = TRACES["salete"]; F.quad("mag_traces", [(xa, ya_, 0), (xb, yb, 0), (xb, yb, .3), (xa, ya_, .3)], None, (220, 0, 0), uv=[(R[0], R[1] + R[3]), (R[0] + R[2], R[1] + R[3]), (R[0] + R[2], R[1]), (R[0], R[1])])
    def fond(s):
        """The room behind: shelves, crates, cartons, a sink."""
        F, x0, x1 = s.F, s.x0, s.x1; ya, y1 = s.yc + .14, s.y1; q = -1 if s.pa > 0 else 1; g, d = (x0 + .1, s.pa - .5) if s.pa > 0 else (s.pa + 1.5, x1 - .1); n = max(1, int((d - g) / 1.2)); s.mural(g, y1, 0, min(n, 4), [["conserves", "bocaux"], ["maison"], ["pates", "matin"], None], True, .5); e = x0 + .1 if s.pc[0] > 0 else x1 - .1
        for k in range(4): w, d_, h = F.r.choice([(.6, .4, .38), (.5, .38, .32), (.4, .3, .28)]); x = e + (1 if s.pc[0] > 0 else -1) * (.35 + k * .66); carton(x, ya + .3, 0, F.r.uniform(-8, 8), w, d_, h); F.r.random() < .5 and carton(x, ya + .3, h, F.r.uniform(-14, 14), .4, .3, .28); dur((x - .3, ya + .08, 0), (x + .3, ya + .52, h))
        s.lampe(0, (ya + y1) / 2, 2.3, "gris", 20)
def leaf(b, vitre):
    G = Forme(5); G.couche = "near"; w, h = (1.0, 2.38) if vitre else (.98, 2.14)
    def B_(lo, hi): 
        Q = kit_boite(G, lo, hi, B[b]["bois"])
    B_((0, -.022, 0), (.11, .022, h)); B_((w - .11, -.022, 0), (w, .022, h)); B_((.11, -.022, h - .12), (w - .11, .022, h)); B_((.11, -.022, 0), (w - .11, .022, .16)); B_((.11, -.014, .16), (w - .11, .014, .82)); B_((.11, -.022, .82), (w - .11, .022, .92))
    if vitre: G.quad("Vitrage glass", [(.11, 0, .92), (w - .11, 0, .92), (w - .11, 0, h - .12), (.11, 0, h - .12)], (0, 0, 1, 1), (10, 0, 0)); B_((.11, -.016, 1.62), (w - .11, .016, 1.66)); [G.quad("mag_fiche", q, FICHE["horaires"], (150, 0, 10)) for q in ([(.30, -.004, 1.1), (.58, -.004, 1.1), (.58, -.004, 1.42), (.30, -.004, 1.42)],)]
    else: B_((.11, -.014, .92), (w - .11, .014, h - .12)); 
    for s_ in (-1, 1): G.tube([(w - .055, 0, 1.02), (w - .055, s_ * .05, 1.02), (w - .16, s_ * .055, 1.02)], .010, "jaune", 6, (70, 220, 10)); G.boite((w - .085, min(0, s_ * .026), .93), (w - .025, max(0, s_ * .026), 1.11), "jaune", "xXyYZz", (80, 220, 15), 1)
    return G
def kit_boite(G, lo, hi, t):
    (x0, y0, z0), (x1, y1, z1) = lo, hi; k = .62
    for q, a, b in (([(x0, y0, z0), (x1, y0, z0), (x1, y0, z1), (x0, y0, z1)], 0, 2), ([(x1, y1, z0), (x0, y1, z0), (x0, y1, z1), (x1, y1, z1)], 0, 2), ([(x0, y1, z0), (x0, y0, z0), (x0, y0, z1), (x0, y1, z1)], 1, 2), ([(x1, y0, z0), (x1, y1, z0), (x1, y1, z1), (x1, y0, z1)], 1, 2), ([(x0, y0, z1), (x1, y0, z1), (x1, y1, z1), (x0, y1, z1)], 0, 1), ([(x0, y1, z0), (x1, y1, z0), (x1, y0, z0), (x0, y0, z0)], 0, 1)): G.quad("kit_bois_peint", q, None, (10, 0, 0), uv=[(p[a] / k, -p[b] / k) for p in q]); G.T[("near", "kit_bois_peint")][-1][..., 11] = t
# ==================================================================== who sells what
def epicerie(s):
    F = s.F; x0, x1, y0, yc = s.x0, s.x1, s.y0, s.yc; q = ["food_apple_01", "yellow_onion", "lemon", "sweet_potato", "food_lime_01", "food_pomegranate_01"]
    s.mural(x0, yc, 0, 7, [["conserves"], ["conserves", "petites"], ["bocaux"], ["pates"], ["matin"], ["gouters"], ["vins"]]); s.mural(x1, yc - .1, 270, 4, [["eaux"], ["jus"], ["maison"], ["hygiene"]], True) if False else s.mural(x1, y0 + 4.9, 270, 3, [["eaux"], ["jus"], ["maison", "hygiene"]], True)
    gondole(1.6, -2.6, 3, [["pates"], ["conserves"], ["matin"], ["gouters"]], [["bocaux"], ["conserves"], ["petites"], ["gouters"]], False, False, .84)
    s.comptoir(x0 + .9, x0 + 3.4, y0 + 2.75) if False else None
    with F(x0 + .95, -.35, 0, 90) if False else F(-4.9, .3, 0, 0): s.comptoir(-.9, 1.9, 0); s.caisse(1.2, .30, 1.02, 0); [objet("d_mag_" + n, -.7 + i * .16, .16, 1.022) for i, n in enumerate(("miel", "confit_f", "confit_c", "choco", "choco_l"))]; F.tour([(.10, 1.02), (.11, 1.04), (.11, 1.22), (.07, 1.26)], "bleu", 10, (20, 0, 0), o=(.35, .3, 0), lid="noir"); F.boite((-.35, .12, 1.02), (.05, .5, 1.10), "blanc", "xXyYZ", (90, 0, 5), 1); F.boite((-.32, .16, 1.10), (.02, .46, 1.115), "inox", "xXyYZ", (50, 220, 0), 1)
    for i in range(3):
        with F(-1.9 + i * .72, y0 + .44, .42, 0, 16): cageot(0, 0, 0, 0, q[i])
    F.boite((-2.3, y0 + .12, 0), (-.05, y0 + .76, .40), "bois", "xXyYZ", (170, 0, 40), 1.4); dur((-2.3, y0 + .1, 0), (-.05, y0 + .78, .62))
    for i in range(3):
        with F(3.2 + i * .72, y0 + .44, .42, 0, 16): cageot(0, 0, 0, 0, q[3 + i])
    F.boite((2.8, y0 + .12, 0), (5.05, y0 + .76, .40), "bois", "xXyYZ", (170, 0, 40), 1.4); dur((2.8, y0 + .1, 0), (5.05, y0 + .78, .62))
    s.affiche(0, x0, -2.9, 90); s.affiche(3, x0, -1.9, 90); panier(-2.9, -1.5, 0, 30); [couche(F.r.choice(["tomates", "farf", "canette"]), F.r.uniform(-1.6, .6), F.r.uniform(-1.8, .6), 0, F.r.uniform(0, 360)) for _ in range(9)]; F.marque("sauce", -.4, -.9, .7, None, 40)
    [s.lampe(x, y) for x in (-3.8, 0, 3.8) for y in (-3., .1)]
def cafe(s):
    F = s.F; x0, x1, y0, yc = s.x0, s.x1, s.y0, s.yc
    with F(0, yc - 1.55, 0):
        s.comptoir(x0 + 2.2, x1 - 1.9, 0, .60, 1.10); s.caisse(x1 - 2.5, .30, 1.10)
        with F(-.7, .33, 1.10):                              # the coffee machine
            F.boite((-.42, -.24, .05), (.42, .24, .46), "inox", "xXyYZ", (45, 230, 10), 1.4, ch=.02); F.boite((-.40, .14, .10), (.40, .34, .16), "noir", "xXyYZ", (60, 60, 0), 1) if False else None; [F.tour([(.03, .24), (.035, .30)], "noir", 8, (60, 120, 0), o=(q, .28, 0)) or F.tube([(q, .28, .26), (q, .44, .245)], .014, "noir", 5, (90, 0, 0)) for q in (-.22, .22)]; [F.tour([(.03, .462), (.036, .52)], "blanc", 8, (50, 0, 0), o=(-.34 + i * .085, .05 + (i % 2) * .09, 0), lid="blanc") for i in range(9)]
        [F.tour([(.028, 1.10), (.034, 1.22)], "blanc", 8, (15, 0, 0), o=(1.0 + i * .09, .42, 0)) for i in range(5)]
        F.tour([(.012, 1.10), (.02, 1.12), (.02, 1.42), (.05, 1.47), (.0, 1.50)], "jaune", 8, (50, 230, 0), o=(.45, .30, 0)); [F.tube([(.45, .30, 1.36), (.45 + q * .10, .30, 1.36), (.45 + q * .12, .16, 1.33)], .010, "jaune", 5, (50, 230, 0)) for q in (-1, 1)]
    s.mural(x0 + 2.4, yc, 0, 4, [["vins"], ["bocaux", "matin"], ["vins"], ["vins"]], True, .85, 2.2, .30); [s.tabouret(x, yc - 2.0) for x in (-2.0, -1.1, -.2, 1.5)]
    for x, y, a, n in ((-3.9, -3.2, 20, 2), (-2.1, -3.4, 80, 3), (-.2, -3.0, 10, 2), (1.4, -3.5, 50, 2), (-3.8, -1.0, 40, 3), (4.0, -1.2, 0, 2)): s.table(x, y, a, n)
    with F(4.9, -.0, 0, 0): pass
    F.boite((x0, y0 + 1.6, .0), (x0 + .5, yc - .5, .44), "bois", "XyYZ", (150, 0, 25), 1.6); F.boite((x0, y0 + 1.6, .44), (x0 + .52, yc - .5, .52), "rouge", "XyYZ", (190, 0, 20), 2.4); F.boite((x0, y0 + 1.6, .62), (x0 + .09, yc - .5, 1.12), "rouge", "XyYZ", (190, 0, 20), 2.4); dur((x0, y0 + 1.6, 0), (x0 + .5, yc - .5, .52)); s.affiche(5, x0, -2.0, 90, 1.4, .8); s.affiche(3, x1, -2.6, 270); s.affiche(2, x1, -.4, 270)
    with F(x1, .9, 1.35, 270): F.boite((-.62, -.03, 0), (.62, 0, .92), "bois", "xXyZz", (140, 0, 10), 1.6); F.quad("mag_fiche", [(-.58, -.032, .04), (.58, -.032, .04), (.58, -.032, .88), (-.58, -.032, .88)], FICHE["ardoise"], (210, 0, 0))
    couche("vin_r", 1.9, -2.2, 0, 70); F.marque("flaque_v", 2.2, -2.4, .9, None, 10); F.marque("verre", -.9, -1.9, .7, None, 0); [s.lampe(x, y, 2.1, "rouge", 24) for x in (-3.2, 0, 3.2) for y in (-2.6, .3)]
def boulangerie(s):
    F = s.F; x0, x1, y0, yc = s.x0, s.x1, s.y0, s.yc; r_ = F.r; a, b = x0 + .1, x1 - 1.9; y = yc - 1.75
    F.boite((a, y, 0), (b, y + .8, .55), "contreplaque", "xXyY", (140, 0, 25), 1.6); F.boite((a, y - .02, 0), (b, y + .8, .1), "noir", "xXyY", (170, 0, 50)); F.boite((a - .03, y - .04, .55), (b + .03, y + .84, .60), "bois", "xXyYZ", (90, 0, 15), 1.6); F.quad("Vitrage glass", [(a, y, .60), (b, y, .60), (b, y + .12, 1.24), (a, y + .12, 1.24)], (0, 0, 1, 1), (10, 0, 0)); F.boite((a, y + .08, 1.24), (b, y + .82, 1.27), "inox", "xXyYZz", (60, 220, 10), 2); F.quad("Vitrage glass", [(a + .02, y + .14, .92), (b - .02, y + .14, .92), (b - .02, y + .66, .92), (a + .02, y + .66, .92)], (0, 0, 1, 1), (10, 0, 0)); n = int((b - a) / 1.1)
    for k in range(n + 1): x = a + (b - a) * k / n; [F.boite((min(x, b - .02), y + q, .60), (min(x, b - .02) + .02, y + q + .02, 1.24), "inox", "xXyY", (60, 220, 10), 2) for q in (.11, .78)]
    m = ["croissant", "croissant", "hamburger_buns", "croissant"]
    for k in range(n):
        u = a + (b - a) * k / n; F.boite((u + .05, y + .16, .601), (u + (b - a) / n - .05, y + .74, .61), "paille", "Z", (200, 0, 10), 1.)
        for i in range(4):
            for j in (0, 1):
                with F(u + .20 + i * .23, y + .30 + j * .27, .612, r_.uniform(70, 110)): r_.random() < .88 and F.modele("croissant", e=.95, c=(150, 0, 0))
        with F(u + (b - a) / n / 2, y + .4, .925): F.modele("strawberry_chocolate_cake" if k % 2 else "carrot_cake", c=(90, 0, 0)); F.tour([(.15, -.004), (.15, .004)], "blanc", 14, (60, 0, 0), lid="blanc")
    dur((a - .03, y - .04, 0), (b + .03, y + .84, 1.27)); s.caisse(b - .3, y + .45, 1.27)
    with F(x0 + .1, yc, 0):                                  # bread on the wall
        L = min(5.6, s.pc[0] - x0 - .5) if s.pc[0] > 0 else 5.4; o = 0 if s.pc[0] > 0 else (s.pc[1] - x0 + .2); n = int(L / 1.15); F.boite((o, -.36, 0), (o + n * 1.15, 0, .55), "bois", "xXyZ", (150, 0, 30), 1.6); F.quad("mag_fiche", [(o, -.01, .55), (o + n * 1.15, -.01, .55), (o + n * 1.15, -.01, 2.2), (o, -.01, 2.2)], F.coupe(FICHE["contreplaque"], 2, 1.4, 2), (160, 0, 30))
        for z in (.95, 1.36, 1.77, 2.18): F.boite((o, -.34, z - .025), (o + n * 1.15, 0, z), "bois", "xXyZz", (150, 0, 20), 1.6)
        for k in range(n + 1): F.boite((o + k * 1.15 - .015, -.34, .55), (o + k * 1.15 + .015, 0, 2.18), "bois", "xXy", (150, 0, 20), 1.6)
        for z in (.56, .96, 1.37, 1.78):
            for k in range(n):
                if r_.random() < .14: continue
                x = o + k * 1.15 + .10
                if z in (.56, 1.37):
                    with F(x + .47, -.17, z): F.modele("wicker_basket_01", e=1.2, c=(200, 0, 20))
                    [baguette(x + .22 + i * .085, -.16, z + .22, 90 + r_.uniform(-8, 8), .48, .034, -28 + r_.uniform(-6, 6)) for i in range(6)]
                else: [baguette(x + .13 + i * .25, -.17, z + .06, 90 + r_.uniform(-10, 10), r_.uniform(.22, .30), r_.uniform(.085, .10)) for i in range(4) if r_.random() < .9]
        dur((o, -.36, 0), (o + n * 1.15, 0, 2.2))
    with F(x0, -2.2, 0, 90): F.quad("mag_fiche", [(-.62, -.012, 1.35), (.62, -.012, 1.35), (.62, -.012, 2.2), (-.62, -.012, 2.2)], FICHE["ardoise"], (210, 0, 0))
    s.affiche(2, x1, -2.3, 270); s.table(-2.9, y0 + .9, 0, 2); s.table(-1.1, y0 + .85, 40, 2)
    with F(1.2, y0 + .5, 0): F.boite((-.3, -.25, 0), (.3, .25, .5), "bois", "xXyYZ", (160, 0, 30), 1.4); [F.modele("wicker_basket_01", e=1.3, c=(200, 0, 20)) for _ in (0,)] if False else None; dur((-.3, -.25, 0), (.3, .25, .5))
    with F(1.2, y0 + .5, .5): F.modele("wicker_basket_02", e=1.4, c=(200, 0, 20)); [baguette(-.12 + i * .06, 0, .22, 90, .5, .034, -50 + i * 6) for i in range(5)]
    F.marque("poussiere", -1, -1.2, 2.2, None, 0); [s.lampe(x, y, 2.2, "bleu", 24) for x in (-2.8, .2, 3.0) for y in (-2.9, .1)]
def quincaillerie(s):
    F = s.F; x0, x1, y0, yc = s.x0, s.x1, s.y0, s.yc; r_ = F.r; s.mural(x0, yc, 0, 3, [["maison"], ["maison", "hygiene"], ["betes"]], True); s.mural(x0 + 7.4, yc, 0, 4, [None, None, None, None], True, .9)
    for k in range(4):                                       # drawers of screws and nails
        with F(x0 + 7.4 + k * 1.2, yc - .40, 0):
            for i in range(6):
                for j in range(9): F.boite((.05 + i * .188, -.012, .18 + j * .145), (.05 + i * .188 + .172, .02, .18 + j * .145 + .13), "contreplaque", "xXyZz", (r_.randrange(110, 160), 0, r_.randrange(10, 70)), 2.4); F.boite((.05 + i * .188 + .07, -.032, .18 + j * .145 + .055), (.05 + i * .188 + .10, -.012, .18 + j * .145 + .075), "jaune", "xXyZz", (70, 220, 10), 1)
            for i in range(4): F.tour([(.10, 0), (.12, .02), (.115, .24), None, (.105, .245)], r_.choice(["rouge", "bleu", "vert", "gris", "jaune"]), 10, (90, 60, 20), o=(.16 + i * .28, .18, 1.75), lid="gris")
    with F(-1.0, .25, 0): s.comptoir(-1.7, 1.7, 0); s.caisse(1.2, .3, 1.02); F.boite((-1.5, .08, 1.02), (-.7, .5, 1.06), "caoutchouc", "xXyYZ", (190, 0, 20), 1); outil(F, -1.35, .3, 1.07, 20, 0); outil(F, -1.0, .28, 1.07, -30, 1); F.tour([(.05, 1.02), (.05, 1.12)], "gris", 9, (70, 220, 10), o=(.2, .3, 0), lid="gris")
    for sx, xw, a in ((0, x0, 90), (1, x1, 270)):             # tools on boards along both walls
        with F(xw, -1.9, 0, a):
            F.boite((-1.9, -.03, .95), (1.9, 0, 2.55), "contreplaque", "xXyZz", (170, 0, 30), 1.8)
            for k in range(11): outil(F, -1.7 + k * .34, -.05, 1.75 + r_.uniform(-.1, .2), 90, k + sx * 3, 90)
            F.boite((-1.9, -.5, 0), (1.9, 0, .72), "contreplaque", "xXyZ", (160, 0, 35), 1.6); dur((-1.9, -.5, 0), (1.9, 0, .72))
            for k in range(6): F.tour([(.12, .72), (.15, .74), (.16, 1.0), None, (.145, 1.0), (.13, .80)], r_.choice(["gris", "vert", "gris"]), 11, (100, 160, 20), o=(-1.6 + k * .62, -.27, 0)) if k % 2 else carton(-1.6 + k * .62, -.26, .72, r_.uniform(-6, 6), .4, .32, .26)
    gondole(4.2, -2.9, 2, [["maison"], ["maison"], ["hygiene"], ["maison"]], [["betes"], ["maison"], ["maison"], ["betes"]], True, True, .75)
    for k in range(5):                                       # rolls of rope and pipe in the window
        with F(-5.6 + k * .5, y0 + .42, .0): F.tour([(.19, 0), (.20, .03), None, (.09, .04), (.09, .20), None, (.20, .21), (.19, .24)], "bois", 10, (160, 0, 20), lid="bois"); F.tour([(.16, .045), (.175, .12), (.16, .20)], r_.choice(["orange", "jaune", "bleu", "blanc"]), 10, (200, 0, 20))
    dur((-5.85, y0 + .2, 0), (-3.35, y0 + .64, .24)); [F.tour([(.02, 0), (.02, 1.35)], "bois", 6, (150, 0, 20), o=(2.6 + k * .11, y0 + .25, 0)) for k in range(5)]
    with F(6.3, y0 + .6, 0, 30): F.modele("hand_truck", c=(120, 60, 30)); dur((-.3, -.3, 0), (.3, .3, 1.2))
    [couche("lessive", 1.6, -1.9, 0, 50), couche("javel", 1.9, -2.2, 0, 120)]; [s.lampe(x, y, 2.2, "vert", 27) for x in (-5, -1.7, 1.7, 5) for y in (-2.6, .0)]; F.marque("eau", 2.2, -1.4, 1.2, .7, 20)
def outil(F, x, y, z, a, k, debout=0):
    """A hand tool of our own shape: hammer, saw, spanner, screwdriver, pliers, square. Lying (debout 0) or hung on a board."""
    with F(x, y, z, 0 if debout else a, debout, 0) if debout else F(x, y, z, a):
        c, m = (130, 0, 20), (70, 220, 25); k %= 6; B_ = lambda lo, hi, n, q: F.boite(lo, hi, n, "xXyYZz", q, 1)
        if k == 0: B_((-.015, -.15, 0), (.015, .12, .024), "bois", c); B_((-.055, .12, -.004), (.05, .155, .030), "gris", m)
        elif k == 1: F.tri("mag_fiche", [(-.03, -.12, .008), (.03, -.12, .008), (.012, .28, .008), (-.03, .28, .008)], (0, 0, 1), [(FICHE["inox"][0] + .02, FICHE["inox"][1] + .02), (FICHE["inox"][0] + .05, FICHE["inox"][1] + .02), (FICHE["inox"][0] + .05, FICHE["inox"][1] + .09), (FICHE["inox"][0] + .02, FICHE["inox"][1] + .09)], None, m); B_((-.045, -.22, 0), (.04, -.12, .024), "rouge", c); 
        elif k == 2: B_((-.012, -.11, 0), (.012, .11, .010), "inox", m); [F.tour([(.028, 0), (.028, .012)], "gris", 8, m, o=(0, q, 0), lid="gris") for q in (-.12, .12)]
        elif k == 3: F.tube([(0, -.14, .016), (0, -.02, .016)], .016, "jaune", 7, c, bouts=True); F.tube([(0, -.02, .016), (0, .16, .016)], .005, "gris", 5, m, bouts=True)
        elif k == 4: F.tube([(-.03, -.14, .01), (-.012, 0, .01), (.006, .06, .01)], .010, "bleu", 5, c); F.tube([(.03, -.14, .01), (.012, 0, .01), (-.006, .06, .01)], .010, "bleu", 5, c); B_((-.014, .0, 0), (.014, .08, .018), "gris", m)
        else: B_((-.10, -.12, 0), (-.07, .16, .008), "inox", m); B_((-.07, -.12, 0), (.10, -.09, .014), "bois", c)
def bati(nom):
    s = Boutique(nom); F = s.F
    with F(0, 0, S0): s.dehors(); s.dedans(); globals()[nom](s); s.fond(); s.usure()
    return s
if __name__ == "__main__":
    nom = sys.argv[1]; s = bati(nom); F = s.F; a = "boutique_" + nom; D0 = lambda t, x, y, r_, w, h, d, v: dict(x=x, y=y, z=S0 + .004, a=r_, w=w, h=h, s=1, o=95, m=f"porte_{a}_{t}", t="bois", d=d, v=v, marches=0., av=.0); W, D = s.W, s.D
    BT = [D0("avant", s.porte - .5, -D / 2 + .16, 0, 1.0, 2.38, [s.porte, -D / 2], "s"), D0("arriere", s.pa + .99, D / 2 - .16, 180, .98, 2.14, [s.pa + .5, D / 2], "n")]; blocs = []
    L = dict(sols=s.sols, portes=[[s.porte, -D / 2, "s"], [s.pa + .5, D / 2, "n"]], lamps=[l[:3] for l in s.lampes], plus=dict(battants=BT, pied=[-W / 2, -D / 2, W / 2, D / 2], taille=[-W / 2 - .4, -D / 2 - 1.3, -.6, W / 2 + .4, D / 2 + 1.3, 5.9 + D / 2 * .6 + 1.7]), frigos=[], H=0, ETAT={})
    SO.LOINS = getattr(SO, "LOINS", {}); import loin; loin.B[a] = s; SO.ecrit(a, F, S0, M.PLACES, L, [("avant", leaf(nom, True)), ("arriere", leaf(nom, False))], sys.argv[2:], gain=.62, lampes=s.lampes, ciel=9.)
