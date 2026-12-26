"""Cuts a floor into rooms by rules, places the stairs and the windows, furnishes: nothing by hand. All in the axes of the house (x east, y north, metres)."""
import math, random
OUT = dict(s=(0, -1), n=(0, 1), e=(1, 0), w=(-1, 0)); OPP = dict(s="n", n="s", e="w", w="e")
def croise(a, b, m=0.): return a[0] < b[2] - m and a[2] > b[0] + m and a[1] < b[3] - m and a[3] > b[1] + m
def bord(r, side): return dict(s=r[1], n=r[3], w=r[0], e=r[2])[side]
def zone(side, r, x, w, prof=1.25, m=.12):
    """Free place in front of a door that stands at x in the wall `side` of the rectangle r."""
    a, b = x - w / 2 - m, x + w / 2 + m; return dict(s=(a, r[1], b, r[1] + prof), n=(a, r[3] - prof, b, r[3]), w=(r[0], a, r[0] + prof, b), e=(r[2] - prof, a, r[2], b))[side]
class Etage:
    def __init__(s, rect, z, h, portes=(), escs=(), nb=None, g=None, mini=2.3):
        """rect: inside of the outer walls. portes: [(side, x, w)] true doors. escs: boxes nobody may cut or fill [(box, box of the landing)]."""
        s.r, s.z, s.h, s.portes, s.g = rect, z, h, list(portes), g or random.Random(1); s.bloque = [zone(d, rect, x, w) for d, x, w in portes]; s.escs = list(escs); s.cloisons = []; s.pieces = [rect]; s.passages = []; s.rate = False; A = (rect[2] - rect[0]) * (rect[3] - rect[1]); nb = nb or (1 if A < 26 else 2 if A < 48 else 3 if A < 80 else 4 if A < 120 else 5 if A < 170 else 7)
        while len(s.pieces) < nb:
            for r in sorted(s.pieces, key=lambda r: -(r[2] - r[0]) * (r[3] - r[1])):
                if s.coupe(r, mini): break
            else: break
        s.ouvre()
    def coupe(s, r, mini):
        W, D = r[2] - r[0], r[3] - r[1]; L = []; e = .06
        for ax, a, b in (("x", r[0], r[2]), ("y", r[1], r[3])):
            if b - a < 2 * mini + .12: continue
            for i in range(41):
                c = a + mini + e + (b - a - 2 * mini - 2 * e) * i / 40; q = (c - e, r[1], c + e, r[3]) if ax == "x" else (r[0], c - e, r[2], c + e)
                if any(croise(q, v) for v in s.bloque) or any(croise(q, (v[0] - .02, v[1] - .02, v[2] + .02, v[3] + .02)) for t in s.escs for v in t): continue
                k = (c - a) / (b - a); L.append((abs(k - .5) * 1.2 + (0 if (b - a) == max(W, D) else (max(W, D) / min(W, D) - 1) * .9) + s.g.random() * .55, ax, c))
        if not L: return False
        _, ax, c = min(L); s.pieces.remove(r); s.pieces += [(r[0], r[1], c - e, r[3]), (c + e, r[1], r[2], r[3])] if ax == "x" else [(r[0], r[1], r[2], c - e), (r[0], c + e, r[2], r[3])]; s.cloisons.append((ax, c, r)); return True
    def ouvre(s, w=1.0):
        """A doorway through every partition, where both sides are free."""
        for ax, c, r in s.cloisons:
            hi_, lo_ = (2, 0) if ax == "x" else (3, 1); A = [p for p in s.pieces if abs(p[hi_] - (c - .06)) < .01 and croise(p, r)]; Bb = [p for p in s.pieces if abs(p[lo_] - (c + .06)) < .01 and croise(p, r)]; L = []; lo, hi = (1, 3) if ax == "x" else (0, 2)
            for p in A:
                for q in Bb:
                    a, b = max(p[lo], q[lo], r[lo]), min(p[hi], q[hi], r[hi])
                    if b - a < w + .24: continue
                    for i in range(25):
                        m = a + w / 2 + .12 + (b - a - w - .24) * i / 24; z = (c - 1.05, m - w / 2 - .05, c + 1.05, m + w / 2 + .05) if ax == "x" else (m - w / 2 - .05, c - 1.05, m + w / 2 + .05, c + 1.05)
                        if any(croise(z, v[0]) for v in s.escs): continue
                        L.append((abs(i / 24 - .5) * -.4 + s.g.random() * .5, m, p, q, z))
            if L: _, m, p, q, z = min(L, key=lambda v: v[0]); s.passages.append((ax, c, m - w / 2, m + w / 2, p, q)); s.bloque.append(z)
            else: s.rate = True
    def touche(s, side):
        """Where partitions and stairs touch the outer wall `side`: no window there."""
        k = 0 if side in "sn" else 1; L = []
        for ax, c, r in s.cloisons:
            if (ax == "x") == (k == 0) and abs(bord(r, side) - bord(s.r, side)) < .05: L.append((c - .1, c + .1))
        return L + [(t[0][k], t[0][k + 2]) for t in s.escs if abs(bord(t[0], side) - bord(s.r, side)) < .2]
def escalier(rect, h, portes, g, larg=1.0, k=1.32):
    """The best place for straight stairs along a wall."""
    L = h * k; best = []; x0, y0, x1, y1 = rect; v = larg + .06; blo = [zone(a, rect, x, w, 1.5, .25) for a, x, w in portes]
    for side in "snew":
        ax = 0 if side in "sn" else 1; a, b = (x0, x1) if ax == 0 else (y0, y1); c = bord(rect, side); i = 1 if side in "sw" else -1; tot = L + 2.05
        if b - a < tot: continue
        def bx(p, q): return (min(p, q), min(c, c + i * v), max(p, q), max(c, c + i * v)) if ax == 0 else (min(c, c + i * v), min(p, q), max(c, c + i * v), max(p, q))
        for sens in (1, -1):
            for j in range(7):
                o = a + 1.05 + (b - a - tot) * j / 6 if sens > 0 else b - 1.05 - (b - a - tot) * j / 6; f = o + sens * L; m = c + i * (larg / 2 + .03); box, pied, palier = bx(o, f), bx(o - sens, o), bx(f, f + sens)
                if any(croise(box, q) or croise(pied, q, .3) for q in blo): continue
                vers = ("e" if sens > 0 else "w") if ax == 0 else ("n" if sens > 0 else "s"); best.append((g.random() * .8 + (0 if j in (0, 6) else .5), len(best), dict(x=o if ax == 0 else m, y=m if ax == 0 else o, vers=vers, long=L, h=h, box=box, pied=pied, palier=palier, trou=bx(o + sens * L * max(0, 1 - 2.25 / h), f), mur=side, larg=larg)))
    return min(best, key=lambda t: t[:2])[2] if best else None
def fenetres(a, b, bloc, w, pas, bordure=.75, grille=None):
    """Middles of the windows along a wall from a to b, away from what is in bloc; grille: middles wanted (those of the floor below)."""
    libre = lambda x: x - w / 2 >= a + bordure - 1e-6 and x + w / 2 <= b - bordure + 1e-6 and all(x + w / 2 + .12 <= p or x - w / 2 - .12 >= q for p, q in bloc)
    if grille is None: n = max(1, round((b - a - .8) / pas)); grille = [a + (b - a) / n * (i + .5) for i in range(n)]
    out = []
    for x in grille:
        for d in [0] + [s * k * .08 for k in range(1, 9) for s in (1, -1)]:
            if libre(x + d) and all(abs(x + d - o) > w + .8 for o in out): out.append(round(x + d, 3)); break
    return out
# ---------- furniture ----------
MUR = lambda n: n.startswith(("cadre", "miroir", "horloge_mur", "portemanteau", "pendule", "flechettes"))
class Meubleur:
    """Puts the pieces of V1.8 in a room by rules: against walls, away from doors, windows and stairs, never one in the other."""
    def __init__(s, M, piece, et, fen, g, taille):
        s.M, s.r, s.et, s.g, s.T = M, piece, et, g, taille; r = s.rect = (piece["x0"], piece["y0"], piece["x1"], piece["y1"]); s.pris = [v for v in et.bloque if croise(v, r)] + [q for t in et.escs for q in t if croise(q, r, .02)]; s.meubles = []; s.murs = []; s.log = []
        for ax, c, a, b, p, q in et.passages:
            if p == r or q == r: s.murs.append((("n" if ax == "y" else "e") if p == r else ("s" if ax == "y" else "w"), a - .1, b + .1, 0, 99))
        dans = lambda d, x: abs(bord(et.r, d) - bord(r, d)) < .03 and (r[0] < x < r[2] if d in "sn" else r[1] < x < r[3])
        s.murs += [(d, x - w / 2 - .15, x + w / 2 + .15, 0, 99) for d, x, w in et.portes if dans(d, x)] + [(d, a - .08, b + .08, lo - piece["z"] - .04, hi - piece["z"]) for d, a, b, lo, hi in fen if dans(d, (a + b) / 2)]
    def aire(s): return (s.rect[2] - s.rect[0]) * (s.rect[3] - s.rect[1])
    def libre(s, q, m=0.): r = s.rect; return q[0] >= r[0] - .001 and q[2] <= r[2] + .001 and q[1] >= r[1] - .001 and q[3] <= r[3] + .001 and not any(croise(q, (p[0] - m, p[1] - m, p[2] + m, p[3] + m)) for p in s.pris)
    def mur(s, n, z=None, devant=.55, sc=1., cotes="snew", pres=None, coin=False, col=None, bas_ok=False):
        """Back against a wall, devant metres free in front. Gives (side, t, box, height)."""
        w, d, h = [v * sc for v in s.T(n)]; bas = z or 0.; L = []; r = s.rect; acc = MUR(n)
        if bas + h > s.r["h"] - .03: return None
        for side in cotes:
            a, b = (r[0], r[2]) if side in "sn" else (r[1], r[3]); k = int((b - a - w - .1) / .12)
            for i in range(k + 1):
                t = a + .05 + w / 2 + (b - a - w - .1) * (i / k if k else 0); lo, hi = t - w / 2, t + w / 2
                if any(m[0] == side and lo < m[2] and hi > m[1] and bas < m[4] and bas + h > m[3] + (.12 if bas_ok else 0) for m in s.murs): continue
                D = d + .03; q = dict(s=(lo, r[1], hi, r[1] + D), n=(lo, r[3] - D, hi, r[3]), w=(r[0], lo, r[0] + D, hi), e=(r[2] - D, lo, r[2], hi))[side]
                if acc:
                    if any(c[0] == side and lo < c[2] and hi > c[1] and c[3] > bas for c in s.log) or any(croise(q, v[0]) for v in s.et.escs): continue
                else:
                    if not s.libre(q): continue
                    f = dict(s=(lo + .1, q[3], hi - .1, q[3] + devant), n=(lo + .1, q[1] - devant, hi - .1, q[1]), w=(q[2], lo + .1, q[2] + devant, hi - .1), e=(q[0] - devant, lo + .1, q[0], hi - .1))[side]
                    if any(croise(f, v) for v in s.meubles) or f[0] < r[0] or f[1] < r[1] or f[2] > r[2] or f[3] > r[3]: continue
                e = min(t - w / 2 - a, b - t - w / 2); c_ = ((q[0] + q[2]) / 2, (q[1] + q[3]) / 2); L.append((e * (.5 if coin else .06) + s.g.random() * .8 + (math.dist(c_, pres) * .9 if pres else 0), side, t, q))
        if not L: return None
        _, side, t, q = min(L); s.M.au_mur(n, side, t, z=z, s=sc, r=s.r, col=False if (z or acc) else col)
        if acc or z: s.log.append((side, t - w / 2 - .1, t + w / 2 + .1, bas + h))
        else: s.pris.append((q[0] - .02, q[1] - .02, q[2] + .02, q[3] + .02)); s.meubles.append(q); s.log.append((side, t - w / 2, t + w / 2, h))
        return side, t, q, h
    def sur(s, p, n, dt=0., sc=1.):
        """Something on a piece that stands against a wall."""
        if not p: return
        side, t, q, h = p; d = s.T(n)[1] * sc; D = (q[3] - q[1]) if side in "sn" else (q[2] - q[0])
        if h + s.T(n)[2] * sc < s.r["h"] - .05: s.M.au_mur(n, side, t + dt, z=h, e=max(.03, (D - d) / 2), s=sc, r=s.r, col=False)
    def pose(s, n, x, y, a, z=None, sc=1., col=None): s.M.meuble(n, x, y, a, z=z, s=sc, col=col, r=s.r)
    def centre(s, n, m=.55, sc=1., pres=None):
        """In the open floor, with m metres free around it."""
        w, d, h = [v * sc for v in s.T(n)]; L = []; r = s.rect; o = pres or ((r[0] + r[2]) / 2, (r[1] + r[3]) / 2)
        for a in (0, 90):
            u, v = (w, d) if a == 0 else (d, w)
            for i in range(14):
                for j in range(14):
                    x, y = r[0] + (r[2] - r[0]) * (i + .5) / 14, r[1] + (r[3] - r[1]) * (j + .5) / 14; q = (x - u / 2, y - v / 2, x + u / 2, y + v / 2)
                    if s.libre((q[0] - m, q[1] - m, q[2] + m, q[3] + m)): L.append((math.dist((x, y), o) + s.g.random() * .3, x, y, a, q))
        if not L: return None
        _, x, y, a, q = min(L); s.pose(n, x, y, a, sc=sc); s.pris.append(q); s.meubles.append(q); return x, y, a, q, h
    def table(s, n, chaise, nb=4, m=.75, dessus="bol"):
        p = s.centre(n, m)
        if not p: return None
        x, y, a, q, h = p; w, d, _ = s.T(n); k_ = s.T(chaise)[1] * .22; long_ = w > 1.3; u0 = w * .25 if nb > 2 and long_ else 0; P = [(u0, -d / 2 - k_, 180), (-u0, d / 2 + k_, 0)] + ([(-u0, -d / 2 - k_, 180), (u0, d / 2 + k_, 0)] if long_ else [(-w / 2 - k_, 0, 90), (w / 2 + k_, 0, 270)]); c, k = math.cos(math.radians(a)), math.sin(math.radians(a))
        # every chair looks at the table: a piece looks south at 0, so the one that stands south of it turns to the north
        for u, v, t in P[:nb]: s.pose(chaise, x + u * c - v * k, y + u * k + v * c, (t + a + s.g.uniform(-9, 9)) % 360)
        if dessus: s.pose(dessus, x + s.g.uniform(-.1, .1), y, s.g.randrange(360), z=h, col=False)
        e = s.T(chaise)[1] * .6; s.pris[-1] = (q[0] - e, q[1] - e, q[2] + e, q[3] + e); return p
    def tapis(s, n, x, y, a, sc):
        w, d = s.T(n)[0] * sc, s.T(n)[1] * sc; w, d = (w, d) if a % 180 == 0 else (d, w); r = s.rect
        if w > r[2] - r[0] - .1 or d > r[3] - r[1] - .1: return
        x, y = min(max(x, r[0] + w / 2 + .05), r[2] - w / 2 - .05), min(max(y, r[1] + d / 2 + .05), r[3] - d / 2 - .05)
        if not any(croise((x - w / 2, y - d / 2, x + w / 2, y + d / 2), t[0]) for t in s.et.escs): s.pose(n, x, y, a, sc=(sc, sc, .5), col=False)
    def lampe(s, n):
        r = s.rect; W, D = r[2] - r[0], r[3] - r[1]; sc = min(1., max(.4, (s.r["h"] - 2.02) / s.T(n)[2])); ok = lambda x, y: not any(croise((x - .5, y - .5, x + .5, y + .5), t[0]) for t in s.et.escs)
        for k in ([0] if max(W, D) < 6.2 else [-.25, .25]):
            x, y = (r[0] + r[2]) / 2 + W * k * (W >= D), (r[1] + r[3]) / 2 + D * k * (W < D)
            if not ok(x, y): x, y = next(((r[0] + W * a, r[1] + D * b) for a in (.5, .3, .7, .2, .8) for b in (.5, .3, .7, .2, .8) if ok(r[0] + W * a, r[1] + D * b)), (x, y))
            s.M.lampe(n, x, y, r=s.r, s=sc)
def meuble(F, role):
    """What a room of this kind holds."""
    g = F.g; T = lambda *L: L[g.randrange(len(L))]; A = F.aire(); tap = f"tapis_{g.randrange(18)}"; ts = .62 if F.T(tap)[0] > 2.2 else .82; mil = lambda q: ((q[0] + q[2]) / 2, (q[1] + q[3]) / 2)
    def cadre(k=1): [F.mur(T("cadre_a", "cadre_b"), z=g.uniform(1.35, 1.6)) for _ in range(k)]
    if role == "sejour":
        c = F.mur(T("canape_a", "canape_b", "canape_b", "divan"), devant=1.0)
        if c:
            side, t, q, h = c; d = OUT[OPP[side]]; m = (mil(q)[0] + d[0] * 1.15, mil(q)[1] + d[1] * 1.15); a = 0 if side in "sn" else 90; F.tapis(tap, *m, a, ts); tb = T("table_basse_b", "gueridon", "table_h"); w, e, h2 = F.T(tb); w, e = (w, e) if a == 0 else (e, w); b = (m[0] - w / 2, m[1] - e / 2, m[0] + w / 2, m[1] + e / 2)
            if F.libre(b): F.pose(tb, *m, a); F.pris.append(b); F.meubles.append(b); F.pose(T("bol", "livres_a", "service_the"), *m, g.randrange(360), z=h2, sc=.7, col=False)
        f = F.mur(T("poele", "cheminee_b", "poele", "cheminee_a"), devant=.8); f and F.sur(f, T("pendule", "vase_b", "plante_c")); A > 17 and F.table(T("table_b", "table_e", "table_f"), T("chaise_a", "chaise_b", "chaise_c"), 4 if A > 21 else 2)
        F.mur(T("buffet_a", "biblio_a", "vitrine", "commode_a", "etagere_b"), coin=True); A > 15 and F.mur(T("fauteuil_a", "fauteuil_b", "bascule"), coin=True); A > 13 and F.mur(T("horloge", "lampadaire", "plante_a"), coin=True, devant=.1)
        if A > 20: F.sur(F.mur(T("commode_b", "console", "table_h")), T("radio", "tele_a", "vase_a"))
        cadre(2); F.mur("portemanteau", z=1.55); F.lampe(T("lustre_c", "plafonnier", "lustre_c"))
    elif role == "cuisine":
        F.mur(T("cuisine_blanche", "cuisine_evier", "cuisine_plan"), devant=.8, bas_ok=True); F.mur("gaziniere", devant=.6); F.mur(T("frigo_a", "frigo_b"), coin=True); A > 7 and F.mur(T("cuisine_vaisselier", "cuisine_armoire", "buffet_c"), coin=True); A > 9 and F.table(T("table_f", "table_d", "table_b"), T("chaise_b", "chaise_c", "tabouret_b"), 4 if A > 15 else 2, .6 if A > 12 else .5, T("cruche", "bol", "panier")); A > 11 and F.mur(T("etagere_c", "caisse_a", "tonneau"), coin=True); F.mur("horloge_mur", z=1.85); cadre(1); F.lampe(T("plafonnier", "lampe_indus"))
    elif role in ("chambre", "enfant"):
        l = F.mur(T("lit_a", "lit_b", "lit_gothique") if role == "chambre" and A > 8.5 else T("lit_fer", "divan"), devant=.45 if A < 10 else .6)
        if l: c = F.mur(T("chevet_a", "chevet_b"), devant=.1, pres=mil(l[2])); F.sur(c, T("lampe_tuyau", "reveil", "bougeoir")); d = OUT[OPP[l[0]]]; F.tapis(tap, mil(l[2])[0] + d[0] * .9, mil(l[2])[1] + d[1] * .9, 0 if l[0] in "ew" else 90, ts * .9)
        F.mur(T("armoire_a", "armoire_c", "commode_c") if A > 9 else "commode_c", coin=True); c = F.mur(T("commode_b", "commode_a", "malle"))
        if c: F.sur(c, T("vase_a", "livres_a", "radio")); c[3] < 1. and F.mur("miroir", z=1.3, cotes=c[0], pres=mil(c[2]))
        A > 11 and F.mur(T("bureau_bois", "pupitre", "fauteuil_b", "chaise_a"), coin=True); cadre(1 if A < 12 else 2); F.lampe(T("plafonnier", "lustre_c"))
    elif role == "bain": F.mur("baignoire", devant=.5); F.mur("toilettes", devant=.4); F.mur("lavabo", devant=.5); A > 5 and F.mur("lave_linge", coin=True); F.mur("miroir", z=1.45); F.lampe("plafonnier")
    elif role in ("entree", "palier"):
        c = F.mur(T("console", "commode_b", "banc"), devant=.4); c and c[3] < .97 and F.sur(c, T("vase_a", "plante_c", "bougeoir")); F.mur("portemanteau", z=1.55); F.mur("miroir", z=1.3); A > 6 and F.mur(T("horloge", "plante_a", "armoire_a"), coin=True, devant=.1); A > 9 and F.mur(T("malle", "chaise_a", "biblio_a"), coin=True); A > 12 and F.mur(T("bureau_bois", "fauteuil_a", "lit_fer")); A > 16 and F.mur(T("vitrine", "divan"), coin=True); cadre(2); F.lampe("plafonnier")
    elif role == "bureau":
        b = F.centre("bureau", .75) if A > 13 else None
        if b: x, y, a, q, h = b; c = math.radians(a); F.pose("chaise_d", x - math.sin(c) * .72, y + math.cos(c) * .72, a); F.pose("lampe_bureau", x + math.cos(c) * .6, y + math.sin(c) * .6, a, z=h, sc=.6, col=False); F.pris.append((x - .95, y - .95, x + .95, y + .95))
        else: F.mur("pupitre")
        F.mur("biblio_a", coin=True); F.mur(T("etagere_a", "etagere_b", "commode_c"), coin=True); F.mur(T("fauteuil_a", "chaise_a")); A > 14 and F.mur("vitrine"); F.mur(T("plante_a", "plante_b"), coin=True, devant=.1); cadre(2); F.lampe(T("lustre_c", "plafonnier"))
    elif role in ("atelier", "remise", "grange"):
        L = dict(atelier=["etabli", "servante", "coffre_outils", "perceuse", "rayon_c", "fut", "groupe", "caisse_b", "poubelle", "etabli"], remise=["rayon_a", "caisse_a", "tonneau", "malle", "carton", "rayon_b", "caisse_b", "bidon", "seau"], grange=["tonneau", "caisse_b", "tonneau", "etabli", "rayon_a", "caisse_a", "fut", "seau", "coffre_outils", "tonneau"])[role]
        for n in L[:3 + int(A / 5)]: F.mur(n, coin=True, devant=.5 if n in ("etabli", "servante") else .2)
        A > 24 and F.centre(T("table_e", "chariot") if role == "atelier" else T("chariot", "caisse_mil"), .9); A > 40 and [F.centre(T("caisse_b", "tonneau", "caisse_mil"), .8) for _ in range(2)]; F.lampe("lampe_indus")
    elif role == "cafe":
        F.mur("bar" if A > 26 and F.r["h"] > 2.4 else "buffet_a", devant=.5, coin=True); [F.table(T("table_b", "table_b", "table_f"), T("chaise_a", "chaise_c"), 4 if i < 2 else 2, .62, T("bol", "cruche")) for i in range(int(min(6, A / 9)))]; F.mur("horloge_mur", z=1.9); F.mur(T("poele", "horloge"), coin=True); F.mur("flechettes", z=1.5); cadre(3); F.lampe(T("lustre_c", "plafonnier"))
    elif role == "boutique":
        for n in ["rayon_a", "vitrine", "rayon_b", "rayon_c", "rayon_a", "etagere_a", "rayon_a"][:3 + int(A / 9)]: F.mur(n, devant=.7)
        c = F.centre("table_d", .7); c and F.pose(T("poste_radio", "service_the"), c[0], c[1], 0, z=c[4], sc=.6, col=False); A > 22 and [F.centre(T("rayon_c", "etagere_c", "caisse_a"), .75) for _ in range(int(A / 16))]; F.mur(T("caisse_a", "tonneau", "bac_fleurs"), coin=True, devant=.2); F.mur("horloge_mur", z=1.95); cadre(1); F.lampe("lampe_indus")
    elif role == "classe":
        t = F.mur("tableau_noir", devant=1.6, cotes="we" if F.rect[2] - F.rect[0] > F.rect[3] - F.rect[1] else "sn"); side = t[0] if t else "w"; d = OUT[OPP[side]]; a = dict(w=270, e=90, s=0, n=180)[side]; r = F.rect; n = 0
        for i in range(12):
            for j in range(12):
                x, y = r[0] + .9 + i * 1.35, r[1] + .8 + j * 1.35; q = (x - .45, y - .75, x + .45, y + .75) if side in "sn" else (x - .75, y - .45, x + .75, y + .45); far = dict(w=x - r[0], e=r[2] - x, s=y - r[1], n=r[3] - y)[side]
                if far > 2.1 and n < 12 and F.libre(q, .25): n += 1; F.pose("pupitre", x, y, a); F.pose("chaise_ecole", x + d[0] * .55, y + d[1] * .55, a); F.pris.append(q); F.meubles.append(q)
        F.mur("pupitre"); F.mur("biblio_a", coin=True); F.mur("poele", coin=True); cadre(3); F.mur("portemanteau", z=1.4); F.lampe("plafonnier")
    elif role == "conseil":
        F.table("table_a", "chaise_d", 4, .8, "service_the"); F.mur("vitrine", coin=True); F.mur("biblio_a", coin=True); F.mur("cheminee_b", devant=.8); F.mur(T("horloge", "plante_a"), coin=True, devant=.1); F.sur(F.mur("console"), "buste"); cadre(3); F.lampe("lustre_c")
    elif role == "guichet":
        F.mur("bureau", devant=.8); F.mur("banc"); F.mur("banc"); F.mur("commode_c", coin=True); F.mur("rayon_a", coin=True); F.mur("plante_a", coin=True, devant=.1); F.mur("horloge_mur", z=1.95); cadre(2); F.lampe("plafonnier")
    elif role == "dortoir":
        [F.mur("lit_fer", devant=.5) for _ in range(int(min(6, A / 7)))]; F.mur("poele"); F.mur("malle"); F.mur("casier_a", coin=True); F.table("table_d", "tabouret_b", 2, .5, "lanterne"); F.mur("portemanteau", z=1.5); F.lampe("lampe_indus")
    elif role == "cabane":
        F.mur("poele", coin=True); F.mur(T("lit_fer", "divan"), devant=.5); F.table(T("table_d", "table_f"), T("tabouret_b", "chaise_c"), 2, .5, T("lanterne", "marmite", "bol")); F.mur(T("etagere_c", "rayon_b", "cuisine_armoire"), coin=True); F.mur(T("caisse_a", "malle", "coffre_outils")); F.mur(T("tonneau", "seau", "bidon"), coin=True, devant=.2); A > 20 and F.mur(T("etabli", "cuisine_evier", "bascule")); A > 24 and F.mur(T("rayon_a", "armoire_c")); F.mur("portemanteau", z=1.5); cadre(1); F.lampe(T("lampe_indus", "plafonnier"))
