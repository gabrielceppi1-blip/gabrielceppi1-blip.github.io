"""MONTAMBRE 2, second lot of places (V2.7): what the village, the houses with a garden, the station, the big buildings, the farms, the lake and the snow share.
On top of base27.py and immeubles.py (copies of v27/lieux/outils): openings dressed by kind, rooms furnished by program with the true furniture of the game, eight pale colours more, one new picture (kit_affiches27). x east, y north, z up, front to the south."""
import sys, os, json, math, random, numpy as np
import base27, immeubles as im
from immeubles import *
ICI2 = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ROSE, PAILLE, AZUR, AMANDE, BLANC, PECHE, LILAS, SABLE, BOISC, TERRE, NEIGE, FRAIS, TOMATE, MARINE, LAITON, TURQ = range(16, 32); VITRE = 32        # to be added to the palette of the game (17 more entries)
AF, E1, E2_, TB = "ind_affiches27", "kit_enseigne", "kit_enseigne26", "ind_tableaux"
for m, i in ((AF, "kit_affiches27_col"), (E1, "kit_enseigne_col"), (E2_, "kit_enseigne26_col"), (TB, "esct_palace_tableaux_d")): b.MATS[m] = dict(couleur=i + ".webp", rugosite=.8, metal=0., verre=False); COTE[m] = 1
b.MATS["ind_tuile2"] = dict(couleur="kit_tuile_vieille_col.webp", relief="kit_tuile_vieille_nor.webp", rugosite_metal="kit_tuile_vieille_arm.webp", rugosite=.9, metal=0., verre=False); COTE["ind_tuile2"] = 2; TU2 = "ind_tuile2"
LEGER = [False]                                         # small houses: drawn toilets, light chairs
CEL = json.load(open(ICI2 + "/outils/affiches27.json")); FEN = []; SALLES = []; ERR = []
def vide(): FEN.clear(); SALLES.clear(); ERR.clear(); NIVEAUX.clear()
# ---------- pictures ----------
def image(B, r, k, x0, x1, y0, y1, dz=.02):
    """A cell of a picture on a plane. k: name in kit_affiches27, ('e1'|'e2', column, row) of the shop signs, ('ic1'|'ic2', n) their round marks, ('t', n) a painting of the palace."""
    if isinstance(k, str): m = AF; a, c, w, h = CEL[k]; u = [v / 2048 for v in (a + 3, c + 3, a + w - 3, c + h - 3)]
    elif k[0] in ("e1", "e2"): m = E1 if k[0] == "e1" else E2_; u = [k[1] / 2 + .003, k[2] / 8 + .003, k[1] / 2 + .497, k[2] / 8 + .122]
    elif k[0] in ("ic1", "ic2"): m = E1 if k[0] == "ic1" else E2_; u = [k[1] / 4 + .004, .754, k[1] / 4 + .246, .996]
    else: m = TB; u = [k[1] % 2 / 2 + .01, k[1] // 2 / 2 + .01, k[1] % 2 / 2 + .49, k[1] // 2 / 2 + .49]
    B.face(r, [(x0, y0, dz), (x1, y0, dz), (x1, y1, dz), (x0, y1, dz)], m, 0, uv=np.array([(u[0], u[3]), (u[2], u[3]), (u[2], u[1]), (u[0], u[1])]))
def enseigne(B, r, k, x, y, w, h=None, t=BRUN, ep=.06):
    """A sign on its board, x, y: its middle."""
    h = h or w * 121 / 1024 if isinstance(k, str) else h or w / 4
    if B.loin: return image(B, r, k, x - w / 2, x + w / 2, y - h / 2, y + h / 2, ep)
    B.boite(r, x - w / 2 - .04, x + w / 2 + .04, y - h / 2 - .04, y + h / 2 + .04, 0, ep, PE, "xXyYZ", t); image(B, r, k, x - w / 2, x + w / 2, y - h / 2, y + h / 2, ep + .006)
def cadre(B, r, k, x, y, w, h, t=BRUN):
    if not B.pres: return
    B.boite(r, x - w / 2, x + w / 2, y - h / 2, y + h / 2, 0, .03, PE, "xXyY", t); [B.face(r, [(*q[0], .03), (*q[1], .03), (*q[2], .03), (*q[3], .03)], PE, t) for q in (((x - w / 2, y - h / 2), (x + w / 2, y - h / 2), (x + w / 2, y - h / 2 + .05), (x - w / 2, y - h / 2 + .05)), ((x - w / 2, y + h / 2 - .05), (x + w / 2, y + h / 2 - .05), (x + w / 2, y + h / 2), (x - w / 2, y + h / 2)), ((x - w / 2, y - h / 2), (x - w / 2 + .05, y - h / 2), (x - w / 2 + .05, y + h / 2), (x - w / 2, y + h / 2)), ((x + w / 2 - .05, y - h / 2), (x + w / 2, y - h / 2), (x + w / 2, y + h / 2), (x + w / 2 - .05, y + h / 2)))]
    image(B, r, k, x - w / 2 + .05, x + w / 2 - .05, y - h / 2 + .05, y + h / 2 - .05, .024)
# ---------- walls ----------
def retient(r, trous, z=None):
    """Writes openings down for the furniture: middle, sill, head, direction of the wall, width."""
    for q in trous: p = r.p((q[0] + q[1]) / 2, 0); FEN.append((p[0], p[1], q[2], q[3], r.x[0], r.x[1], q[1] - q[0]))
def vol(B, r, t, c, l=None):
    a0, a1, b0, b1 = t; l = l or min(.55, (a1 - a0) / 2)
    for q in ((a0 - l - .05, a0 - .05), (a1 + .05, a1 + l + .05)):
        if B.loin or B.moyen: B.face(r, [(q[0], b0, .05), (q[1], b0, .05), (q[1], b1, .05), (q[0], b1, .05)], BO, c)
        else: B.boite(r, *q, b0, b1, .01, .05, BO, "xXyYZ", c); [B.boite(r, q[0] + .03, q[1] - .03, z, z + .07, .05, .068, BO, "yYZ", c) for z in (b0 + .18, (b0 + b1) / 2, b1 - .25)]
def fleurs(B, r, x, y, w, t=BRUN, c=None, g=0):
    """A flower box hooked under a sill."""
    if B.loin: return
    B.boite(r, x - w / 2, x + w / 2, y - .22, y - .02, .06, .28, PE, "xXyZ" if B.pres else "xXZ", t); q = B.loc(r.p(x, y)); n = max(2, round(w / .22)); c = c or (TOMATE, ROSE, BLANC, JAUNE)
    if not B.pres: return B.boite(r, x - w / 2, x + w / 2, y - .04, y + .16, .04, .30, PE, "xXYZ", FRAIS)
    for i in range(n): u = x - w / 2 + w * (i + .5) / n; e = .11; p = r.p(u, y - .04, .17); B.tour(p, [(e, 0), (e * 1.2, .09), (.02, .19)], PE, 6, FRAIS); B.tour(p + r.x * q.uniform(-.05, .05) + r.z * .05, [(.06, .13), (.055, .19), (0, .21)], PE, 5, c[(i + g) % len(c)])
def jambe(B, r, t, tc, bas=False, m=EN, l=.12, ep=.04): B.pres and baie(B, r, *t, ep=ep, l=l, m=m, t=tc, appui=t[2] > .3 or bas)
VI = GRIS                                               # what a pane looks like from afar
def habille(B, r, t, k, o, ep):
    """The things of an opening. k: f window, F window shut behind curtains, v shop window, p door standing open, P shut door, q glass door, b glass door of a balcony, g garage door rolled up, o nothing."""
    a0, a1, b0, b1 = t; tc = o.get("tc", BLANC); lin = o.get("lin"); lu = o.get("lum", 0)
    if not B.pres:                                       # one plain plate, the same colour from the middle and the far distance
        e = .02 if B.loin else -.10; Q = [(a0, b0, e), (a1, b0, e), (a1, b1, e), (a0, b1, e)]
        if o.get("clos"): B.face(r, Q, BO, o.get("volet", BRUN))
        else: B.face(r, Q, *((PE, o.get("vl", VI if k == "F" else VITRE)) if k in "fFvbq" else (BO, o.get("tp", BRUN)) if k == "P" else (PE, o.get("vl", OCRE))))
    elif k in "fFv":
        if o.get("clos"): B.boite(r, a0, a1, b0, b1, -.08, -.03, BO, "Zz", o.get("volet", BRUN)); B.bloc(r, *t, -.1, -.02, "zZ"); [B.boite(r, u - .012, u + .012, b0, b1, -.03, -.022, BO, "xXZ", NOIR) for u in ((a0 + a1) / 2,)]; [B.boite(r, a0 + .04, a1 - .04, z, z + .08, -.03, -.01, BO, "yYZ", o.get("volet", BRUN)) for z in (b0 + .2, b1 - .28)]
        else: vitre(B, r, t, k == "F", tc, o.get("nv", 1 if a1 - a0 < 1.9 else 2), o.get("fond", CREME)); k == "v" and B.pres and B.boite(r, a0 - .06, a1 + .06, b0 - .1, b0, 0, .08, PE, "xXYZ", tc)
        if B.pres and k == "F" and lu: B.lampes.append((*r.p((a0 + a1) / 2, (b0 + b1) / 2 + .2, -.2), (2.4 * lu, 1.6 * lu, .8 * lu), 1.6, False))
    elif k in "pP":
        B.cadre(r, *t, .09, .04, PE, tc)
        if k == "p": B.porte(r, *t, o.get("tp", BRUN), o.get("ouvre", 172), o.get("cote", 1), hublot=False, cadre=False)
        else: B.boite(r, a0, a1, b0, b1, -.12, -.06, BO, "Zz", o.get("tp", BRUN)); B.bloc(r, *t, -.14, -.04, "zZ"); B.pres and [B.boite(r, u, v, b0 + h0 * (b1 - b0), b0 + h1 * (b1 - b0), -.06, -.035, BO, "xXyYZ", o.get("tp", BRUN)) for u, v in ((a0 + .12, (a0 + a1) / 2 - .05), ((a0 + a1) / 2 + .05, a1 - .12)) for h0, h1 in ((.08, .40), (.46, .90))] and B.boite(r, a1 - .16, a1 - .08, b0 + .95, b0 + 1.1, -.06, .0, FE, "xXyYZ")
    elif k in "qb":
        B.cadre(r, *t, .07, .04, PE, tc); s_ = o.get("cote", 1); u = a1 - .02 if s_ > 0 else a0 + .02; w = min(1.05, (a1 - a0) / (2 if a1 - a0 > 1.6 else 1) - .03); f = R(r.p(u, 0, -ep), r.x * -.12 * s_ - r.z, r.y); B.pres and (B.face(f, [(0, b0 + .02), (w, b0 + .02), (w, b1 - .04), (0, b1 - .04)], VE), [B.boite(f, *q, -.02, .02, PE, "xXyYzZ", tc) for q in ((0, .06, b0 + .02, b1 - .04), (w - .06, w, b0 + .02, b1 - .04), (.06, w - .06, b0 + .02, b0 + .2), (.06, w - .06, b1 - .12, b1 - .04))])
    elif k == "g": B.cadre(r, *t, .10, .04, PE, tc); f = R(r.p(a0, b1 - .1, -ep - .1), r.x, -r.z); B.boite(f, 0, a1 - a0, 0, 2.1, -.03, .03, PE, "xXyYzZ" if B.pres else "zZ", o.get("tp", BLANC)); B.pres and [B.boite(f, .02, a1 - a0 - .02, h - .01, h + .01, -.042, -.03, PE, "yYz", GRIS) for h in (.52, 1.04, 1.56)]
    if k in "fFb" and o.get("volet") is not None and not o.get("clos"): vol(B, r, t, o["volet"])
    if o.get("jambe") is not None: jambe(B, r, t, o["jambe"], m=o.get("jm", EN))
    if o.get("fleurs"): fleurs(B, r, (a0 + a1) / 2, b0, a1 - a0, g=int(a0 * 7))
    if lin and not B.loin: B.boite(r, a0 - .2, a1 + .2, b1 + .02, b1 + .1, 0, .3, PE, "xXyYZ", lin)
def murs4(B, x0, x1, y0, y1, z0, z1, T, ep=.28, m=EN, te=0, mi=EN, ti=0, sauf="", mt=None, note_=True, prof="plat"):
    """Four walls. T: [(side, a, b, sill, head, kind, things), …] in true x or y."""
    g = {}
    for s_, p, q, f in (("s", (x0, y0), (x1, y0), lambda v: v - x0), ("e", (x1, y0), (x1, y1), lambda v: v - y0), ("n", (x1, y1), (x0, y1), lambda v: x1 - v), ("w", (x0, y1), (x0, y0), lambda v: y1 - v)):
        if s_ in sauf: continue
        L = [((*sorted((f(o[1]), f(o[2]))), o[3], o[4]), o[5], (o[6] if len(o) > 6 else {})) for o in T if o[0] == s_]; tr = [l[0] for l in L]
        r = mur(B, p, q, z0, z1, ep, m, mi, te, ti, () if B.loin else tr, prof=prof, **(dict(mt=mt) if mt else {}));
        retient(r, tr); g[s_] = r
        for t, k, o in L: habille(B, r, t, k, o, ep)
    return g
def cloison(B, axe, v, a0, a1, z0, z1, portes=(), ep=.10, m=EN, t=0, tc=BLANC, H=2.1, t2=None):
    """A partition, its doorways given by their middle (1.1 m) or (a, b)."""
    if not B.pres: return
    P = [((q - .55, q + .55) if not isinstance(q, tuple) else q[:2]) for q in portes]; T = [(p[0] - a0, p[1] - a0, z0, z0 + H) for p in P]; r = mur(B, *(((v, a0), (v, a1)) if axe == "x" else ((a0, v), (a1, v))), z0, z1, ep, m, m, t, t if t2 is None else t2, T, mt=PE); retient(R(r.p(0, 0, -ep / 2), r.x, r.y), T); [(B.cadre(r, *q, .06, .02, PE, tc), B.cadre(R(r.p(0, 0, -ep), -r.x, r.y), -q[1], -q[0], q[2], q[3], .06, .02, PE, tc)) for q in T]; return r
def escalier(B, x, y, z, d, L, H, w=1.1, m=PL, mc=PO, bas=False, gardes=(0, 0)):
    """An inside flight; bas: solid down to its floor (nothing under it)."""
    marches(B, (x, y, z), d, L, H, w, m, mc, plein=bas, z0=z if bas else None, gardes=gardes)
def toit(B, x0, x1, y0, y1, he, hf, axe="x", deb=.35, debp=.0, m=TU, me=EN, te=0, pign=True, goutt=GRIS, ep=.28):
    toit2(B, x0, x1, y0, y1, he, hf, axe, deb, debp, m=m, ms=PL if B.pres else m)
    if pign: [pignon(B, *q, he, hf - he, ep, me, me if not B.pres else EN) if te == 0 else pig(B, q, he, hf - he, ep, me, te) for q in ((((x1, y0), (x1, y1)), ((x0, y1), (x0, y0))) if axe == "x" else (((x0, y0), (x1, y0)), ((x1, y1), (x0, y1))))]
    if goutt is not None and B.pres:
        W = (y1 - y0) / 2 if axe == "x" else (x1 - x0) / 2; hb = he - deb * (hf - he) / W - .05
        for s_ in (-1, 1): a = (lambda u: (u, (y0 if s_ < 0 else y1) + s_ * (deb + .05), hb)) if axe == "x" else (lambda u: ((x0 if s_ < 0 else x1) + s_ * (deb + .05), u, hb)); u0, u1 = (x0, x1) if axe == "x" else (y0, y1); B.tube([a(u0 - debp), a(u1 + debp)], .06, PE, 5, goutt)
def pig(B, q, z, h, ep, m, te):
    r, L = repere(*q); H_ = lambda a: z + h * (1 - abs(2 * a / L - 1)) + 1e-4; [B.nappe(r, u, v, z, H_, m, te, "plat", rangs=(z, z + h * .45), pas=1.5) for u, v in ((0, L / 2), (L / 2, L))]; Q = [(0, z), (L, z), (L / 2, z + h)]; B.bute([r.p(*p) for p in Q]); B.bute([r.p(*p, -ep) for p in Q][::-1]); B.loin or B.face(r, [(*p, -ep) for p in Q[::-1]], EN, 0)
def descente(B, x, y, z0, z1, t=GRIS): B.pres and (B.tube([(x, y, z0), (x, y, z1)], .045, PE, 5, t))
def applique(B, r, x, y, f=.8):
    """A lantern on a front, lit in the evening."""
    p = r.p(x, y, .22); B.lampes.append((*(p + r.z * .15), (1.5 * f, 1.1 * f, .62 * f), 5., False)); B.pres and (B.boite(r, x - .03, x + .03, y + .1, y + .16, 0, .22, FE, "xXyYZ"), B.boite(r, x - .08, x + .08, y - .14, y + .08, .14, .30, LA_, "xXyZ"), B.boite(r, x - .10, x + .10, y + .08, y + .11, .12, .32, FE, "xXyYZ"))
# ---------- rooms ----------
TOURNE = dict(n=0, s=180, e=-90, w=90)
class Salle:
    """A rectangular room. Furniture stands against the walls where nothing hinders: away from doors, tall things away from windows, never one in the other, and one always walks from door to door."""
    def __init__(s, B, L, x0, y0, x1, y1, z, h, graine=0, lampe_=1.15, plinthe=BLANC, murs="nsew", pris=()):
        s.B, s.L, s.x0, s.y0, s.x1, s.y1, s.z, s.h, s.murs = B, L, x0, y0, x1, y1, z, h, murs; s.q = random.Random(int((x0 * 13 + y0 * 71 + z * 131) * 10) + graine); s.pris = [tuple(p) for p in pris]; s.haut = [2.2] * len(s.pris); s.cad = {c: [] for c in "nsew"}; s.port, s.fen, s.hp = [], [], []; s.nb = 0
        if not B.pres: s.vu = False; return
        s.vu = True; SALLES.append(s)
        for fx, fy, f0, f1, ux, uy, w in FEN:
            c = None
            if abs(ux) > .7 and x0 + .05 < fx + w / 2 and fx - w / 2 < x1 - .05: c = "s" if abs(fy - y0) < .36 else "n" if abs(fy - y1) < .36 else None; a = fx
            elif abs(uy) > .7 and y0 + .05 < fy + w / 2 and fy - w / 2 < y1 - .05: c = "w" if abs(fx - x0) < .36 else "e" if abs(fx - x1) < .36 else None; a = fy
            if c is None or f1 < z + .2 or f0 > z + h: continue
            if f0 < z + .3: s.port.append((c, a, w)); s.hp.append(f1 - z); s.cad[c].append((a - w / 2 - .1, a + w / 2 + .1)); s.pris.append(s._r(c, a, w / 2 + .14, 1.0)); s.haut.append(-1)
            else: s.fen.append((c, a, w, f0 - z, f1 - z)); s.cad[c].append((a - w / 2 - .1, a + w / 2 + .1))
        if lampe_:
            n, m = max(1, round((x1 - x0) / 4.6)), max(1, round((y1 - y0) / 4.6)); [lampe(B, x0 + (x1 - x0) * (i + .5) / n, y0 + (y1 - y0) * (k + .5) / m, z + h, lampe_, 7.5) for i in range(n) for k in range(m)]
        B.dedans.append((x0, y0, x1, y1, z - .05, z + h))
        if plinthe is not None:
            for c in murs:
                a0, a1 = (x0, x1) if c in "ns" else (y0, y1); u = a0; r = s.r(c)
                for p in sorted([(p[1] - p[2] / 2 - .07, p[1] + p[2] / 2 + .07) for p in s.port if p[0] == c]) + [(a1, a1)]:
                    if p[0] - u > .1: k = -1 if c in "ne" and 0 else 1; e = sorted((s._u(c, u), s._u(c, p[0]))); B.boite(r, *e, z, z + .11, 0, .018, PE, "YZ", plinthe)
                    u = max(u, p[1])
    def r(s, c): return {"n": R((0, s.y1, 0), (1, 0, 0), (0, 0, 1)), "s": R((0, s.y0, 0), (-1, 0, 0), (0, 0, 1)), "e": R((s.x1, 0, 0), (0, -1, 0), (0, 0, 1)), "w": R((s.x0, 0, 0), (0, 1, 0), (0, 0, 1))}[c]
    def _u(s, c, v): return v if c in "nw" else -v
    def _r(s, c, a, h, d, e=0.): return {"n": (a - h, s.y1 - d, a + h, s.y1 - e), "s": (a - h, s.y0 + e, a + h, s.y0 + d), "e": (s.x1 - d, a - h, s.x1 - e, a + h), "w": (s.x0 + e, a - h, s.x0 + d, a + h)}[c]
    def papier(s, t, bas=None, hb=.95, m=TI, murs=None, tb=None):
        """The walls painted (t), the lower part in boards or in another colour (bas: a material, tb: its tint)."""
        if not s.vu: return
        for c in murs or s.murs:
            r = s.r(c); a0, a1 = (s.x0, s.x1) if c in "ns" else (s.y0, s.y1); u0, u1 = sorted((s._u(c, a0), s._u(c, a1))); H = [(*sorted((s._u(c, p[1] - p[2] / 2 - .06), s._u(c, p[1] + p[2] / 2 + .06))), -.1, h + .06) for p, h in zip(s.port, s.hp) if p[0] == c] + [(*sorted((s._u(c, p[1] - p[2] / 2), s._u(c, p[1] + p[2] / 2))), p[3], p[4]) for p in s.fen if p[0] == c]; H = [(max(q[0], u0), min(q[1], u1), q[2] + s.z, min(q[3], s.h) + s.z) for q in H]
            if bas: s.B.nappe(r, u0, u1, s.z, s.z + hb, bas, tb or 0, "plat", H, rangs=(s.z,), pas=2.5, dz=.012); s.B.boite(r, u0, u1, s.z + hb, s.z + hb + .05, 0, .03, PE, "yYZ", tb or BRUN) if not any(q[2] < s.z + hb for q in H) else None
            s.B.nappe(r, u0, u1, s.z + (hb if bas else 0), s.z + s.h, m, t, "plat", H, rangs=(s.z, s.z + 1.3), pas=2.2, dz=.010)
    def libre(s, q, m=.03, h=2., sauf=None): return q[0] > s.x0 - .001 and q[1] > s.y0 - .001 and q[2] < s.x1 + .001 and q[3] < s.y1 + .001 and not any(q[0] < p[2] + m and q[2] > p[0] - m and q[1] < p[3] + m and q[3] > p[1] - m for p in s.pris if p is not sauf)
    def circule(s, q=None, r_=.31, pas=.16):
        """True when every door still sees every other one, a man 0.6 m wide."""
        O = [p for p, h in zip(s.pris, s.haut) if h > 0] + ([q] if q else []); nx, ny = int((s.x1 - s.x0) / pas) + 1, int((s.y1 - s.y0) / pas) + 1; X = s.x0 + np.arange(nx) * pas; Y = s.y0 + np.arange(ny) * pas; F = np.zeros((nx, ny), bool); F[(X > s.x0 + .29) & (X < s.x1 - .29)] = True; F[:, (Y < s.y0 + .29) | (Y > s.y1 - .29)] = False
        for o in O: F[np.ix_((X > o[0] - r_) & (X < o[2] + r_), (Y > o[1] - r_) & (Y < o[3] + r_))] = False
        D = []
        for c, a, w in s.port: p = s._r(c, a, .01, .5); D.append(((p[0] + p[2]) / 2 if c in "ns" else (s.x1 - .45 if c == "e" else s.x0 + .45), (p[1] + p[3]) / 2 if c in "ew" else (s.y1 - .45 if c == "n" else s.y0 + .45)))
        s.F, s.pas, s.V = F, pas, F.copy()
        if not D: D = [(X[np.argwhere(F)[0][0]], Y[np.argwhere(F)[0][1]])] if F.any() else []
        if not D: return False
        I = [(min(nx - 1, max(0, round((x - s.x0) / pas))), min(ny - 1, max(0, round((y - s.y0) / pas)))) for x, y in D]
        def pres_(i): c = [(abs(a - i[0]) + abs(b_ - i[1]), a, b_) for a in range(max(0, i[0] - 3), min(nx, i[0] + 4)) for b_ in range(max(0, i[1] - 3), min(ny, i[1] + 4)) if F[a, b_]]; return min(c)[1:] if c else None
        J = [pres_(i) for i in I]
        if None in J: return False
        V = np.zeros_like(F); st = [J[0]]; V[J[0]] = True
        while st:
            a, b_ = st.pop()
            for c, e in ((a + 1, b_), (a - 1, b_), (a, b_ + 1), (a, b_ - 1)):
                if 0 <= c < nx and 0 <= e < ny and F[c, e] and not V[c, e]: V[c, e] = True; st.append((c, e))
        s.V = V; return all(V[j] for j in J) and V.sum() > .93 * F.sum()
    def place(s, w, d, h, cotes=None, t=None, devant=0., fenetre=None, jeu=.02, coin=True):
        """Finds a place against a wall for a thing w x d x h: (side, abscissa) or None."""
        C = []
        for c in cotes or s.murs:
            a0, a1 = (s.x0, s.x1) if c in "ns" else (s.y0, s.y1)
            if a1 - a0 < w + .04: continue
            for a in ([t] if t is not None else np.arange(a0 + w / 2 + .02, a1 - w / 2 - .019, .11).tolist() + [a1 - w / 2 - .02]):
                q = s._r(c, a, w / 2, d + jeu)
                if not s.libre(q): continue
                fe = [f for f in s.fen if f[0] == c and abs(f[1] - a) < f[2] / 2 + w / 2 and f[3] < h - .02]
                if fe and fenetre is None: continue
                if devant and not s.libre(s._r(c, a, w / 2 - .05, d + devant, d + .03), 0.): continue
                e = min(a - w / 2 - a0, a1 - a - w / 2); vo = min([9.] + [max(p[0] - q[2], q[0] - p[2], p[1] - q[3], q[1] - p[3]) for p, k in zip(s.pris, s.haut) if k > 0]); C.append(((e * .5 if coin else -e * .3) + (.25 if vo < .12 else 0) + s.q.random() * 1.1 - (2 if fenetre and any(f[0] == c and abs(f[1] - a) < .15 for f in s.fen) else 0), c, a, q))
        for _, c, a, q in sorted(C, key=lambda v: v[0])[:14]:
            if s.circule(q): return c, a, q
        return None
    def _pose(s, c, a, d, off=0., jeu=.02):
        v = {"n": (a, s.y1 - d - jeu), "s": (a, s.y0 + d + jeu), "e": (s.x1 - d - jeu, a), "w": (s.x0 + d + jeu, a)}[c]; return v
    def mur(s, n, cotes=None, t=None, k=1., devant=.45, fenetre=None, coin=True, dit=True):
        """A true piece of furniture of the game with its back to a wall. Gives back (side, abscissa, rectangle, height)."""
        if not s.vu: return
        d = dim(n); w, p, h = (d[3] - d[0]) * k, (d[4] - d[1]) * k, d[5] * k; L = s.place(w, p, h, cotes, t, devant, fenetre, coin=coin)
        if L is None: dit and ERR.append(f"{n} finds no place in ({s.x0:.1f},{s.y0:.1f},{s.z:.1f})"); return
        c, a, q = L; g = TOURNE[c]; ux, uy = math.cos(math.radians(g)), math.sin(math.radians(g)); cx, cy = (d[0] + d[3]) / 2 * k, d[4] * k; X, Y = s._pose(c, a, 0.); garni(s.B, n, X - (cx * ux - cy * uy), Y - (cx * uy + cy * ux), s.z, g, k, sol=False); s.pris.append(q); s.haut.append(h); s.nb += 1
        if h > 1.25: s.cad[c].append((a - w / 2, a + w / 2))
        return c, a, q, h
    def fait(s, f, w, d, h, /, cotes=None, en=None, devant=.45, fenetre=None, coin=True, dit=True, **k):
        """A drawn piece (immeubles.py): f(B, x, y, z, a, **k); half depth d / 2 between its middle and its back."""
        if not s.vu: return
        L = s.place(w, d, h, cotes, en, devant, fenetre, coin=coin)
        if L is None: dit and ERR.append(f"{getattr(f, '__name__', 'thing')} {w}x{d} finds no place in ({s.x0:.1f},{s.y0:.1f},{s.z:.1f})"); return
        c, a, q = L; X, Y = s._pose(c, a, d / 2); f(s.B, X, Y, s.z, TOURNE[c], **k); s.pris.append(q); s.haut.append(h); s.nb += 1
        if h > 1.25: s.cad[c].append((a - w / 2, a + w / 2))
        return c, a, q, h
    def sur(s, m, n, u=0., v=0., a=0, k=1., z=None):
        """A small thing on a piece already placed. u along the wall, v out from its middle."""
        if not s.vu or m is None: return
        c, x, q, h = m; d = dim(n); X, Y = (q[0] + q[2]) / 2, (q[1] + q[3]) / 2; g = math.radians(TOURNE[c]); garni(s.B, n, X + u * math.cos(g) + v * math.sin(g), Y + u * math.sin(g) - v * math.cos(g), s.z + (h if z is None else z) - d[2] * k, TOURNE[c] + a, k, bute=False)
    def libre_en(s, n, x, y, a=0, k=1., mur_=False, m=0.):
        """A true piece standing free (chairs, tables)."""
        if not s.vu: return
        d = dim(n); g = math.radians(a); P = [(x + (u * math.cos(g) - v * math.sin(g)) * k, y + (u * math.sin(g) + v * math.cos(g)) * k) for u in (d[0], d[3]) for v in (d[1], d[4])]; q = (min(p[0] for p in P), min(p[1] for p in P), max(p[0] for p in P), max(p[1] for p in P))
        if not s.libre(q, m) or not s.circule(q): return ERR.append(f"{n} does not stand at ({x:.1f},{y:.1f},{s.z:.1f})")
        garni(s.B, n, x, y, s.z, a, k, mur=mur_); s.pris.append(q); s.haut.append(d[5] * k); s.nb += 1; return "o", 0, q, d[5] * k
    def repas(s, tab="d_table_f", ch="d_chaise_c", n=2, cotes=None, fenetre=True, k=1.):
        """A table with its long side against a wall and chairs at its ends (2) and before it (3)."""
        if not s.vu: return
        d, e = dim(tab), dim(ch); w, p = (d[3] - d[0]) * k, (d[4] - d[1]) * k; ew, ep_ = e[3] - e[0], e[4] - e[1]; L = s.place(w + 2 * ep_ + .04, p + (ep_ + .06 if n > 2 else 0), d[5] * k, cotes, None, .5, fenetre, coin=False)
        if L is None: ERR.append(f"table {tab} finds no place in ({s.x0:.1f},{s.y0:.1f},{s.z:.1f})"); return
        c, a, q = L; g = TOURNE[c]; G = math.radians(g); X, Y = s._pose(c, a, 0.); f = lambda u, v: (X + u * math.cos(G) + v * math.sin(G), Y + u * math.sin(G) - v * math.cos(G))
        cx, cy = (d[0] + d[3]) / 2 * k, d[4] * k; garni(s.B, tab, X - (cx * math.cos(G) - cy * math.sin(G)), Y - (cx * math.sin(G) + cy * math.cos(G)), s.z, g, k); my = p / 2
        for i, (u, v, b_) in enumerate(((-w / 2 - ep_ / 2 + .10, my, 90), (w / 2 + ep_ / 2 - .10, my, -90), (0, p + ep_ / 2 - .08, 180))[:n]): garni(s.B, ch, *f(u, v), s.z, g + b_, mur=False)
        s.pris.append(q); s.haut.append(d[5]); s.nb += 1; x, y = f(0, my); m = (c, a, (x, y, x, y), d[5] * k); return m
    def tapis(s, k, x=None, y=None, a=0, e=1.):
        if s.vu: garni(s.B, f"d_tapis_{k}", (s.x0 + s.x1) / 2 if x is None else x, (s.y0 + s.y1) / 2 if y is None else y, s.z + .004, a, (e, e, .35), bute=False)
    def cadres(s, *K, z=1.55, w=.8, h=.6, t=BRUN, cotes=None):
        """Pictures on the walls, each where the wall is free."""
        if not s.vu: return
        for k in K:
            P = []
            for c in cotes or s.murs:
                a0, a1 = (s.x0, s.x1) if c in "ns" else (s.y0, s.y1); P += [(s.q.random() - (.35 if len([v for v in s.cad[c]]) < 2 else 0), c, a) for a in np.arange(a0 + w / 2 + .15, a1 - w / 2 - .14, .13) if not any(a - w / 2 - .06 < v[1] and a + w / 2 + .06 > v[0] for v in s.cad[c])]
            if P: _, c, a = min(P); s.cad[c].append((a - w / 2 - .25, a + w / 2 + .25)); cadre(s.B, s.r(c), k, s._u(c, a), s.z + z, w, h, t)
    def butin(s, n=1):
        """Loot on the free floor, where one comes, far from doors and from what is already there."""
        if not s.vu: return
        s.circule(); G = np.argwhere(s.V); P = [(s.x0 + i * s.pas, s.y0 + j * s.pas) for i, j in G]; D = [(s._pose(c, a, .4)) for c, a, w in s.port]; pris = []
        for _ in range(n):
            if P: p = max(P, key=lambda p: min([2.2] + [math.dist(p, q) for q in D]) + min([2.5] + [math.dist(p, q) for q in pris]) + s.q.random() * .5); pris.append(p); s.L.append([round(p[0], 2), round(p[1], 2), round(s.z, 2)])
@meuble_
def cuisine_haute(B, r, L=.9, t=BLANC): w = L / 2; bx(B, r, (-w, w, -.18, .20, .06, 2.05), PE, t); [bx(B, r, (u + .02, u + w - .02, -.2, -.18, z0, z1), PE, t, "xXyYZz") for u in (-w, 0) for z0, z1 in ((.1, .95), (1.0, 2.0))]; [bx(B, r, (u - .012, u + .012, -.225, -.2, 1.1, 1.3), FE) for u in (-.06, .06)]; return w, .2, 2.05, "placard"
@meuble_
def coffre_jeux(B, r, L=.9):
    w = L / 2; bx(B, r, (-w, w, -.22, .22, .02, .40), PE, AZUR); bx(B, r, (-w - .02, w + .02, -.24, .23, .40, .45), PE, JAUNE); [bx(B, r, (u, u + .16, -.08, .08, .45, .45 + e), PE, t) for u, e, t in ((-.35, .16, TOMATE), (-.1, .12, FRAIS), (.15, .2, MARINE))]; return w, .23, .5, "coffre a jeux"
@meuble_
def pains(B, r, n=5):
    [B.tour(r.p(-.3 + .15 * i, (i % 2) * .1 - .05, 0), [(.06, .0), (.08, .04), (.05, .09), (0, .1)], PE, 6, OCRE if i % 2 else PECHE) for i in range(n)]; return .1, .1, .1, "pains"
def _a_part(f):
    """What the furniture stops is kept apart from what the walls stop (a storey can become a piece of its own)."""
    def g(s, *a, **k):
        if not s.vu: return None
        o = s.B.col; s.B.col = s.B.__dict__.setdefault("mcol", []); q = f(s, *a, **k); s.B.col = o; return q
    return g
for _n in ("mur", "fait", "libre_en", "repas"): setattr(Salle, _n, _a_part(getattr(Salle, _n)))
def garde_(f, que=None):
    """que: None the whole piece; 'coque' without furniture; (z0, z1) only the furniture between two heights, lit in its true walls."""
    def g(B):
        f(B); mc = B.__dict__.get("mcol", []); B.que = que
        if que is None: B.col += mc
        elif que == "coque":                             # what stands above the last storey (roof terrace, loft) belongs to no storey: it stays drawn with the shell
            B.garni = []; top = B.__dict__.get("top_", 1e9)
            for k in [k for k in B.T if k[0] == "meuble"]:
                L = [t[(np.asarray(t)[..., 2].mean(-1) if np.asarray(t).ndim == 3 else np.asarray(t)[:, 2]) >= top] for t in map(np.asarray, B.T.pop(k)) if len(t)]; L = [t for t in L if len(t)]
                if L and B.pres: B.T.setdefault(("near", k[1]), []).extend(L); print("TOIT", k[1], sum(map(len, L)))
        else: B.garni = [q for q in B.garni if que[0] <= q[3] < que[1]]; B.col = [t for t in mc if que[0] <= (t[0][2] + t[1][2] + t[2][2]) / 3 < que[1] + .4]
    return g
def morceaux(nom, f, d, niveaux, seul=False):
    """One building as a shell and one piece of furniture per storey, all with the same origin."""
    top = max(z1 for z0, z1 in niveaux.values()) - .3; P = {nom: dict(d, f=garde_(lambda B: (setattr(B, "top_", top), f(B)), "coque"))}; mini = lambda B: B.T.setdefault(("near", PE), []).append(np.array([[[0, 0, z, 0, 0, 1, 0, 0, 0] for z in (0.,)] * 3], float) + np.array([[[0] * 9, [.02] + [0] * 8, [0, .02] + [0] * 7]], float))
    for k, (z0, z1) in niveaux.items(): P[f"{nom}_m{k}"] = dict(vieux=d["vieux"], f=garde_(f, (z0 - .3, z1 - .3)), loin=mini, sans_moyen=True, pied=d["pied"], meubles_seuls=True, plus=dict(marge=3.))
    return P
# ---------- what rooms hold (true furniture; the plain boxes of immeubles.py only where the game has nothing) ----------
TAB = ["tableau%d" % i for i in range(8)] + [("t", i) for i in range(4)]
def tableaux(s, n=2, **k): s.cadres(*[TAB[(s.q.randrange(12) + 5 * i) % 12] for i in range(n)], **k)
def plante_(s, n=1): [s.fait(plante, .44, .44, 1.1, devant=0.) for _ in range(n)]
def coussins(s, m): s.sur(m, "d_coussins", .25, -.05, z=m[3] * .5) if m else None
def m_sejour(s, v=0, riche=False):
    s.papier((AMANDE, PAILLE, ROSE, AZUR)[v % 4])
    c = s.mur(("d_canape_a", "d_canape_b", "d_divan", "d_canape_c")[v % 4], devant=.8, coin=False); s.mur(("d_commode_c", "d_buffet_b", "d_biblio_a", "d_vitrine")[v % 4]); t = s.mur("d_commode_b" if v % 2 else "d_buffet_a", coin=False); s.sur(t, "d_tele_a" if v % 2 else "d_tele_b", 0, 0); LEGER[0] and v % 2 or s.mur("d_fauteuil_b" if LEGER[0] else ("d_fauteuil_a", "d_fauteuil_b", "d_fauteuil_c")[v % 3], devant=.5)
    if riche: s.mur(("d_horloge", "d_lampadaire", "d_etagere_b")[v % 3], devant=0.)
    plante_(s); s.tapis((0, 3, 6, 9, 12, 15)[v % 6], a=90 * (s.x1 - s.x0 > s.y1 - s.y0)); tableaux(s, 3); s.butin(2)
def m_cuisine(s, v=0, table_=True):
    s.papier((BLANC, PAILLE)[v % 2], TI, 1.1, tb=(TURQ, AMANDE)[v % 2])
    c = s.mur(("d_cuisine_blanche", "d_cuisine_evier")[v % 2], devant=.8, fenetre=True); s.mur(("d_frigo_b", "d_frigo_a")[v % 2]); s.fait(cuisine_haute, .9, .4, 2.05, devant=.3, dit=False); table_ and s.sur(s.repas("d_table_f", "d_chaise_ecole" if LEGER[0] else ("d_chaise_c", "d_chaise_a", "d_chaise_b")[v % 3], 2), "d_bol"); s.mur("d_poubelle", devant=0., k=.75); s.tapis((15, 10, 8)[v % 3], a=90 * (s.x1 - s.x0 > s.y1 - s.y0), e=.8); s.cadres("menu", ("tableau1", "tableau7")[v % 2], w=.62, h=.62); s.butin(1)
def m_chambre(s, v=0, double=True, riche=False):
    s.papier((AZUR, ROSE, LILAS, SABLE)[v % 4])
    l = s.mur(("d_lit_gothique", "d_lit_b", "d_lit_gothique", "d_lit_a")[v % 4], devant=.55, coin=not double); s.mur(("d_chevet_b", "d_chevet_a")[v % 2], devant=.1); a = s.mur(("d_armoire_a", "d_commode_c", "d_armoire_b")[v % 3], devant=.6); m = s.mur(("d_commode_a", "d_commode_b", "d_table_d")[v % 3], devant=.5, fenetre=True); LEGER[0] or s.sur(m, ("d_pendule", "d_radio", "d_livres_a")[v % 3], .2); riche and s.mur(("d_chaise_b", "d_malle", "d_fauteuil_a")[v % 3], devant=.1, dit=False); s.tapis((4, 13, 7, 1, 14, 8)[v % 6], a=90 * (v % 2)); tableaux(s, 2); s.butin(1)
def m_enfant(s, v=0):
    s.papier((PAILLE, AZUR)[v % 2], TI, .9, tb=(AZUR, PECHE)[v % 2])
    s.mur("d_divan", devant=.5); b_ = s.mur("d_table_d", devant=.8, fenetre=True); s.sur(b_, "d_livres_a", .25); s.mur("d_etagere_b"); s.mur("d_chaise_ecole", devant=.1, dit=False); s.fait(coffre_jeux, .9, .45, .5, devant=.2, dit=False); s.tapis(16); s.cadres("film3", "tableau2", w=.7, h=.9); s.butin(1)
def m_bain(s, v=0): s.papier(BLANC, TI, 1.3, tb=(TURQ, AZUR)[v % 2]); s.mur("d_baignoire", devant=.6, fenetre=True); s.fait(wc, .42, .64, .8, devant=.5, fenetre=True) if LEGER[0] else s.mur("d_toilettes", devant=.5, fenetre=True); s.fait(lavabo, 1.0, .5, .9, devant=.6); s.mur("d_lave_linge", devant=.5, dit=False); s.fait(armoire, .8, .6, 1.8, L=.8, h=1.8, t=BLANC, dit=False); s.tapis(12, e=.55); s.butin(1)
def m_wc(s, v=0): s.papier(BLANC, TI, 1.2, tb=AMANDE); s.fait(wc, .42, .64, .8, devant=.5, fenetre=True); s.fait(lavabo, 1.0, .5, .9, devant=.4, dit=False); s.cadres("tableau7", w=.5, h=.4); s.butin(1)
def m_bureau(s, v=0, n=1):
    s.papier((SABLE, AMANDE, AZUR)[v % 3])
    for i in range(n):
        m = s.mur("d_bureau_bois" if (v + i) % 2 else "d_bureau", devant=.75 if not (v + i) % 2 else .3, fenetre=True); s.sur(m, "d_portable", -.2, .05, z=.79); LEGER[0] or s.sur(m, "d_lampe_bureau", .55, -.15, z=.79)
        if m and not (v + i) % 2: g = TOURNE[m[0]]; G = math.radians(g); q = m[2]; X, Y = (q[0] + q[2]) / 2, (q[1] + q[3]) / 2; d = .82; s.libre_en("d_chaise_ecole", X + d * math.sin(G), Y - d * math.cos(G), g + 180)
    s.mur("d_biblio_a", devant=.4); s.mur("d_etagere_a", devant=.3); s.fait(plante, .44, .44, 1.1, devant=0.); s.tapis((2, 11, 17)[v % 3], a=90 * (s.x1 - s.x0 > s.y1 - s.y0)); s.cadres("ile" if v % 2 else "annonces", w=1.2, h=.62); tableaux(s, 1); s.butin(1)
def m_grenier(s, v=0):
    for n in ("d_malle" if v % 2 else "d_rack", "d_etagere_a", "d_carton", "d_caisse_b", "d_carton", "d_valise", "d_tabouret_b"): s.mur(n, devant=.15, dit=False)
    for i in range(3): s.fait(carton, .62, .42, .4, devant=0., dit=False, w=.6, d=.4, h=.4)
    s.tapis(11); tableaux(s, 1); s.butin(1)
def m_palier(s, v=0, riche=False):
    for n in (("d_console", "d_etagere_c"), ("d_commode_a", "d_chaise_d"), ("d_banc", "d_portemanteau"), ("d_biblio_a", "d_fauteuil_a"))[v % 4]:
        if n != "d_portemanteau" and (riche or not s.nb): s.mur(n, devant=.5, dit=False)
    plante_(s); tableaux(s, 1)
def m_reserve(s, v=0):
    for n in ("d_etagere_a", "d_rayon_a", "d_rack", "d_etagere_a")[:3 + v % 2]: s.mur(n, devant=.3, dit=False)
    s.fait(caisse, .95, .65, .6, devant=.2, dit=False, w=.9, d=.6, h=.6); [s.fait(carton, .62, .42, .4, devant=0., dit=False, w=.6, d=.4, h=.4) for _ in range(3)]; s.mur("d_tonneau", devant=0., dit=False) if v % 2 else s.mur("d_poubelle", devant=0., k=.8, dit=False); s.butin(1)
def bilan(nom):
    n = sum(s.nb for s in SALLES); v = [f"({s.x0:.1f},{s.y0:.1f},{s.z:.1f})" for s in SALLES if s.nb < 2]; print("ROOMS", nom, len(SALLES), "furniture", n, "nearly empty", v[:6], "NOT PLACED", ERR[:5])
# ---------- houses told as lists ----------
def etage(B, L, z, h, C, S_, tc=BLANC, g=0, lam=1.15):
    """Partitions ('x', v, a0, a1, [doors]) lie in [v - .1, v], ('y', …) in [v, v + .1]; then the rooms (x0, y0, x1, y1, what, things)."""
    if not B.pres: return []
    [cloison(B, c[0], c[1], c[2], c[3], z, z + h, c[4] if len(c) > 4 else [], .10, EN, CREME, tc, **(c[5] if len(c) > 5 else {})) for c in C]; R_ = []
    for s in S_: o = dict(s[5]) if len(s) > 5 else {}; o.setdefault("lampe_", lam); q = Salle(B, L, *s[:4], z, h, g, plinthe=tc, **o); s[4] and s[4](q); R_.append(q)
    return R_
def montee(B, p, d, L, w, z0, z1, bas=True, haut=True, cote=0, tp=BRUN, pre=.45):
    """A flight from p (middle of the foot) along d, the rails round its hole upstairs (cote: side open to the room, 1 left, -1 right, 0 both, None none). Gives back the hole x0, x1, y0, y1."""
    d = V3(*d, 0); g = V3(-d[1], d[0], 0); P = V3(*p, 0); q = [P + d * pre + g * w / 2, P + d * L - g * w / 2]; H = (min(q[0][0], q[1][0]) - (.03 if d[1] else 0), max(q[0][0], q[1][0]) + (.03 if d[1] else 0), min(q[0][1], q[1][1]) - (.03 if d[0] else 0), max(q[0][1], q[1][1]) + (.03 if d[0] else 0))
    if B.pres:
        marches(B, (*p, z0), tuple(d[:2]), L, z1 - z0, w, PL, EN if bas else PO, plein=bas, z0=z0 if bas else None, gardes=(0, 0) if bas else tuple(int(cote in (0, s_)) for s_ in (1, -1)))
        for s_ in (1, -1):
            if cote in (0, s_): a = P + g * s_ * (w / 2 + .09) + d * pre; c = P + g * s_ * (w / 2 + .09) + d * L; rambarde(B, [(a[0], a[1], z1), (c[0], c[1], z1)], 1., tp, BO)
        if haut: a, c = P + d * (pre - .04) + g * (w / 2 + .09 * (cote in (0, 1))), P + d * (pre - .04) - g * (w / 2 + .09 * (cote in (0, -1))); rambarde(B, [(a[0], a[1], z1), (c[0], c[1], z1)], 1., tp, BO)
    return H
def seuils(B, T, X0, X1, Y0, Y1, z):
    for t in T:
        if t[5] in "pq" and t[3] > .03:
            q = {"s": (t[1] - .1, t[2] + .1, Y0 - .34, Y0), "n": (t[1] - .1, t[2] + .1, Y1, Y1 + .34), "e": (X1, X1 + .34, t[1] - .1, t[2] + .1), "w": (X0 - .34, X0, t[1] - .1, t[2] + .1)}[t[0]]; B.boite(SOL, *q, -.3, z, SE, "xXyYZ"); B.bloc(SOL, *q, -.3, z, "xXyYZ")
def soubassement(B, x0, x1, y0, y1, T, h=.5, m=PI, sauf="", p=.05):
    for s_, P, q, f in (("s", (x0, y0), (x1, y0), lambda v: v - x0), ("e", (x1, y0), (x1, y1), lambda v: v - y0), ("n", (x1, y1), (x0, y1), lambda v: x1 - v), ("w", (x0, y1), (x0, y0), lambda v: y1 - v)):
        if s_ in sauf: continue
        r, L = repere(P, q); u = 0.
        for a, b_ in sorted([tuple(sorted((f(t[1]), f(t[2])))) for t in T if t[0] == s_ and t[5] in "pqgPo"]) + [(L, L)]: a - u > .05 and B.boite(r, u, a, -.4, h, 0, p, m, "xXYZ"); u = b_
def cheminee_toit(B, x, y, z0, z1, m=BR):
    B.boite(SOL, x - .35, x + .35, y - .28, y + .28, z0, z1, m, "xXyY"); B.boite(SOL, x - .42, x + .42, y - .35, y + .35, z1, z1 + .12, SE, "xXyYzZ"); B.bloc(SOL, x - .35, x + .35, y - .28, y + .28, z0, z1 + .1); B.pres and [B.tour((x + u, y, z1 + .12), [(.11, 0), (.09, .3)], TU, 7) for u in (-.16, .16)]
_ba = base27.banc
def banc(B, *a, **k): o = B.couche; B.couche = "meuble"; _ba(B, *a, **k); B.couche = o
def pans(B, x0, x1, y0, y1, he, hf, trous={}, m=AR, deb=.35, debp=.3, me=EN, te=0, ep=.28, goutt=GRIS, dess=EN, pign=True):
    """Two slopes, ridge along x, with rectangular holes. trous: side (-1 south, 1 north) -> [(xa, xb, ha, hb)], true x and heights."""
    c, W = (y0 + y1) / 2, (y1 - y0) / 2; k = (hf - he) / W; q_ = math.hypot(1, k); lp = (W + deb) * q_; Wd = x1 - x0 + 2 * debp
    for s_ in (-1, 1):
        r = R((x0 - debp if s_ < 0 else x1 + debp, c + s_ * (W + deb), he - deb * k), (-s_, 0, 0), N3(V3(0, -s_, k))); T = [(*sorted(((v - x0 + debp) if s_ < 0 else (x1 + debp - v)) for v in t[:2]), *[min(lp, max(0, ((h - he) / k + deb) * q_)) for h in t[2:]]) for t in trous.get(s_, [])]
        B.nappe(r, 0, Wd, 0, lp, m, 0, "plat", [] if B.loin else T, rangs=(0, lp / 2), pas=2.4); B.loin or B.nappe(r, 0, Wd, 0, lp, dess, 0, "plat", T, rangs=(0, lp / 2), pas=2.4, dz=-.16, envers=True); A = sorted({0., Wd, *[v for t in T for v in t[:2]]})
        for a, b_ in zip(A[:-1], A[1:]):
            I = [(0., lp)]
            for t in T:
                if t[0] < (a + b_) / 2 < t[1]: I = [q for u, v in I for q in ((u, min(v, t[2])), (max(u, t[3]), v)) if q[1] - q[0] > .02]
            for u, v in I: B.bute([r.p(a, u), r.p(b_, u), r.p(b_, v), r.p(a, v)]); B.bute([r.p(a, v, -.16), r.p(b_, v, -.16), r.p(b_, u, -.16), r.p(a, u, -.16)])
        if B.pres: B.boite(r, 0, Wd, -.02, .03, -.16, .03, PO, "xXyYz"); [B.boite(r, *q, 0, lp, -.16, .04, PO, "xXyZ") for q in ((-.02, .08), (Wd - .08, Wd + .02))]; goutt is not None and B.tube([r.p(0, -.06, -.02), r.p(Wd, -.06, -.02)], .06, PE, 5, goutt)
    B.loin or B.barre((x0 - debp, c, hf + .02), (x1 + debp, c, hf + .02), (0, 0, 1), .26, .10, SE, 0, True)
    if pign: [pig(B, q, he, hf - he, ep, me, te) for q in (((x0, y1), (x0, y0)), ((x1, y0), (x1, y1)))]
