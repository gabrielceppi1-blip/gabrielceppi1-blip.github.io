"""DEDANS27 : par dessus base272. (1) chaque piece est completee par ensembles credibles tant que plus de la moitie de son sol est nue ; (2) plafonds, murs, sols, plinthes et encadrements passent aux matieres propres ind_d_*."""
import math, random, numpy as np
import base27, base272 as K, immeubles as im
from base272 import *
b = base27.b; ES = K.Salle
IMG = dict(platre="dd_platre", papier1="dd_papier_fleurs", papier2="dd_papier_raies", papier3="dd_papier_losanges", papier4="dd_papier_feuilles", parquet="dd_parquet", chevron="dd_chevron", plancher="dd_plancher", carreau1="dd_carreau_motif", carreau2="dd_carreau_uni", faience="dd_faience", laque="dd_platre")
CM = dict(platre=1.5, papier1=1.1, papier2=1.1, papier3=1.1, papier4=1.1, parquet=2., chevron=1.6, plancher=2.2, carreau1=1.4, carreau2=1.4, faience=1.2, laque=1.5)
for k_, v_ in IMG.items(): b.MATS["ind_d_" + k_] = dict(couleur=v_ + ".webp", rugosite=.9, metal=0., verre=False); COTE["ind_d_" + k_] = CM[k_]
SIEGES = ("d_chaise_a", "d_chaise_b", "d_chaise_c", "d_chaise_d", "d_tabouret_a", "d_tabouret_c", "d_tabouret_d", "d_chaise_ecole", "d_tabouret_b"); FAUT = ("d_fauteuil_a", "d_fauteuil_b", "d_fauteuil_c")
BILAN = []; NOM = ""; MARCHES = []; _VX = {}
import json, os, re
D27 = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
DXV = [0.]
def vieux():
    """In the axes in which the room is being drawn: a building still to be moved (tours.py, decale) sees them moved back."""
    v = vieux0(); return v if not DXV[0] else tuple([[p[0] - DXV[0], *p[1:]] for p in q] for q in v)
def vieux0():
    """What the piece already in the game says: doors walked through, loot, chests. Nothing may stand there."""
    n = re.sub(r"_m\d$", "", NOM)
    if n not in _VX:
        try:
            j = json.load(open(f"{D27}/lieux2/modeles/{n}.json")); L = json.load(open(D27 + "/tout/data/m2_lieux.json"))["coffres"].get(n, []); q = L[1:]; _VX[n] = ([p[:3] for p in j["assets"][n].get("passages", [])], [p[:3] for p in j["butin"].get(n, [])], [[q[i] / 100, q[i + 1] / 100, q[i + 2] / 100] for i in range(0, len(q) - 3, 4)] if len(q) % 4 == 0 else [])
        except FileNotFoundError: _VX[n] = ([], [], [])
    return _VX[n]
def _note(f, g):
    def h(B, *a, **k):
        if B.pres: MARCHES.extend(g(*a, **k))
        return f(B, *a, **k)
    return h
def _bm(p, d, L, H, *a, **k): x, y, z = p; return [(x - d[0] * .5, y - d[1] * .5, z), (x + d[0] * (L + .5), y + d[1] * (L + .5), z + H)]
def _be(x, y, z, d, L, H, *a, **k): return _bm((x, y, z), d, L, H)
for M_ in (K, im, base27):
    for n_, g_ in (("marches", _bm), ("escalier", _be)):
        if hasattr(M_, n_) and not hasattr(getattr(M_, n_), "_d27"): f_ = _note(getattr(M_, n_), g_); f_._d27 = 1; setattr(M_, n_, f_)
_ini = ES.__init__
def ini(s, *a, **k):
    _ini(s, *a, **k)
    if not s.vu: return
    bl = json.load(open(D27 + "/dedans/outils/blocages.json")).get(re.sub(r"_m\d$", "", NOM), []) if os.path.exists(D27 + "/dedans/outils/blocages.json") else []
    s.sobre = any(abs(s.z - q[2]) < .75 and s.x0 - q[3] < q[0] < s.x1 + q[3] and s.y0 - q[3] < q[1] < s.y1 + q[3] for q in bl)
    if s.sobre: s.noeuds = []; s.large = 0; s.vb = [p for p in vieux()[1] if s.dans(p)]; return        # a room where the walk was hindered keeps its first, proven furniture
    P, L, C = vieux(); P = P + {'guinguette': [[0, 2.5, .25]]}.get(NOM, []); s.noeuds = []; s.vb = [p for p in L if s.dans(p)]
    for q, e, no in [(p, .5, 1) for p in P] + [(p, .28, 0) for p in L] + [(p, .55, 0) for p in C]:
        if s.dans(q, .35): x, y = min(max(q[0], s.x0), s.x1), min(max(q[1], s.y0), s.y1); no and s.noeuds.append((x, y)); s.pris.append((x - e, y - e, x + e, y + e)); s.haut.append(-1)
    for r in (.48, .42, .36, .31):
        if relie(s, None, r): break
    s.large = r
ES.dans = lambda s, p, m=0.: s.x0 - m < p[0] < s.x1 + m and s.y0 - m < p[1] < s.y1 + m and abs(p[2] - s.z) < .7
ES.__init__ = ini
def h_(s, n=0): return int(abs(s.x0 * 37 + s.y0 * 91 + s.z * 53 + s.x1 * 17) * 10 + n * 7919) & 0xffff
def siege(s, n=0): return SIEGES[(h_(s) // 3 + n) % 8]
# ---------- the same blue chair is no longer everywhere ----------
_garni = K.garni
def garni_(B, n, x, y, z=0., a=0, s=1., **k):
    if n == "d_chaise_ecole": n = ("d_chaise_a", "d_chaise_c", "d_chaise_d", "d_chaise_b", "d_chaise_ecole", "d_tabouret_c")[int(abs(x * 7.3 + y * 3.1 + z * 11.7)) % 6]
    return _garni(B, n, x, y, z, a, s, **k)
K.garni = garni_; garni = garni_
# ---------- a passage of one metre ----------
def relie(s, q=None, r=.48):
    """Every door sees every other one by a way 2 r wide."""
    pas = .12; nx, ny = int((s.x1 - s.x0) / pas) + 1, int((s.y1 - s.y0) / pas) + 1; X = s.x0 + np.arange(nx) * pas; Y = s.y0 + np.arange(ny) * pas; F = np.zeros((nx, ny), bool); m = min(r, .45); F[(X > s.x0 + m) & (X < s.x1 - m)] = True; F[:, (Y < s.y0 + m) | (Y > s.y1 - m)] = False
    for o in [p for p, h in zip(s.pris, s.haut) if h > 0] + ([q] if q else []): F[np.ix_((X > o[0] - r) & (X < o[2] + r), (Y > o[1] - r) & (Y < o[3] + r))] = False
    J = []
    for c, a, w in s.port:
        x, y = {"n": (a, s.y1 - m), "s": (a, s.y0 + m), "e": (s.x1 - m, a), "w": (s.x0 + m, a)}[c]; i, j = round((x - s.x0) / pas), round((y - s.y0) / pas); c_ = [(abs(u - i) + abs(v - j), u, v) for u in range(max(0, i - 4), min(nx, i + 5)) for v in range(max(0, j - 4), min(ny, j + 5)) if F[u, v]]
        if not c_: return False
        J.append(min(c_)[1:])
    for x, y in s.__dict__.get('noeuds', []):
        i, j = round((x - s.x0) / pas), round((y - s.y0) / pas); c_ = [(abs(u - i) + abs(v - j), u, v) for u in range(max(0, i - 6), min(nx, i + 7)) for v in range(max(0, j - 6), min(ny, j + 7)) if F[u, v]]
        if not c_: return False
        J.append(min(c_)[1:])
    if len(J) < 2: return True
    V = np.zeros_like(F); st = [J[0]]; V[J[0]] = True
    while st:
        u, v = st.pop()
        for c, e in ((u + 1, v), (u - 1, v), (u, v + 1), (u, v - 1)):
            if 0 <= c < nx and 0 <= e < ny and F[c, e] and not V[c, e]: V[c, e] = True; st.append((c, e))
    return all(V[j] for j in J)
_circ = ES.circule
def circule(s, q=None, r_=.31, pas=.16):
    return _circ(s, q, r_, pas) and (q is None or not s.__dict__.get("large") or relie(s, q, s.large))
ES.circule = circule
# ---------- what stands where ----------
for _n in ("mur", "fait", "repas"):
    def _w(f, _n=_n):
        def g(s, n, /, *a, **k): m = f(s, n, *a, **k); m and s.__dict__.setdefault("poses", []).append((n if isinstance(n, str) else getattr(n, "__name__", "?"), m)); return m
        def g2(s, tab="d_table_f", ch="d_chaise_c", *a, **k): m = f(s, tab, siege(s, 1) if ch in SIEGES and not s.__dict__.get('sobre') else ch, *a, **k); m and s.__dict__.setdefault("poses", []).append((tab, m)); return m
        return g2 if _n == "repas" else g
    setattr(ES, _n, _w(getattr(ES, _n)))
_tap = ES.tapis
def tapis(s, k, x=None, y=None, a=0, e=1.):
    if s.vu: d = dim(f"d_tapis_{k}"); w, h = (d[3] - d[0]) * e / 2, (d[4] - d[1]) * e / 2; w, h = (h, w) if round(a / 90) % 2 else (w, h); fin = 'fin' in s.__dict__; X = (s.x0 + s.x1) / 2 if x is None else x; Y = (s.y0 + s.y1) / 2 if y is None else y; q = (X - w, Y - h, X + w, Y + h); L = s.__dict__.setdefault("tap", []); fin and (any(q[0] < p[2] and q[2] > p[0] and q[1] < p[3] and q[3] > p[1] for p in L) or q[0] < s.x0 or q[1] < s.y0 or q[2] > s.x1 or q[3] > s.y1) or (L.append(q), _tap(s, k, x, y, a, e))
ES.tapis = tapis
def nu(s):
    """Share of the floor with neither furniture nor rug, doorways apart."""
    pas = .1; X = np.arange(s.x0 + pas / 2, s.x1, pas); Y = np.arange(s.y0 + pas / 2, s.y1, pas); F = np.ones((len(X), len(Y)), bool); P = np.zeros_like(F)
    for p, h in list(zip(s.pris, s.haut)) + [(t, 1) for t in s.__dict__.get("tap", [])]: (F if h > 0 else P)[np.ix_((X > p[0]) & (X < p[2]), (Y > p[1]) & (Y < p[3]))] = h <= 0
    return float((F & ~P).sum() / max(1, (~P).sum()))
# ---------- sets ----------
def pose(s, n, *a, dit=False, **k): return s.mur(n, *a, dit=dit, **k)
def sur(s, m, n, u=0., v=0., a=0, k=1., z=None):
    if not m: return
    if n in ("d_livres_a", "d_reveil", "d_service_the", "d_plante_c"): c, x, q, h = m; g = math.radians(TOURNE[c]); X, Y = (q[0] + q[2]) / 2, (q[1] + q[3]) / 2; return livres(s.B, X + u * math.cos(g) + v * math.sin(g), Y + u * math.sin(g) - v * math.cos(g), s.z + (h if z is None else z), TOURNE[c] + a + 15)
    s.sur(m, n, u, v, a, k, z)
def devant(s, m, n, e=.42, **k):
    """A low table before a sofa already against a wall."""
    c, a, q, h = m; d = dim(n); g = TOURNE[c]; G = math.radians(g); dx, dy = math.sin(G), -math.cos(G); w, p = d[3] - d[0], d[4] - d[1]; pr = (q[3] - q[1]) if c in "ns" else (q[2] - q[0]); X, Y = (q[0] + q[2]) / 2, (q[1] + q[3]) / 2; t = pr / 2 + e + p / 2; return libre(s, n, X + dx * t, Y + dy * t, g)
def libre(s, n, x, y, a=0, m=.02):
    d = dim(n); g = math.radians(a); P = [(x + u * math.cos(g) - v * math.sin(g), y + u * math.sin(g) + v * math.cos(g)) for u in (d[0], d[3]) for v in (d[1], d[4])]; q = (min(p[0] for p in P), min(p[1] for p in P), max(p[0] for p in P), max(p[1] for p in P))
    if not s.libre(q, m) or not s.circule(q): return None
    e = len(K.ERR); r = s.libre_en(n, x, y, a); del K.ERR[e:]; r = r and ("n", 0, r[2], r[3]); r and s.__dict__.setdefault("poses", []).append((n, r)); return r
def table_milieu(s, tab, nc, k0=0, objets=(), tap=None):
    """A table in the open with its chairs, where there is most room."""
    d = dim(tab); w, p = d[3] - d[0], d[4] - d[1]; a = 0 if s.x1 - s.x0 >= s.y1 - s.y0 else 90; W, H_ = (w, p) if a == 0 else (p, w); ch = siege(s, k0); e = dim(ch); ep = e[4] - e[1]; m = ep * .62 + .05; cx, cy = (s.x0 + s.x1) / 2, (s.y0 + s.y1) / 2; C = []
    for x in np.arange(s.x0 + W / 2 + m, s.x1 - W / 2 - m + .01, .24):
        for y in np.arange(s.y0 + H_ / 2 + m, s.y1 - H_ / 2 - m + .01, .24): C.append((math.hypot(x - cx, y - cy), x, y))
    for _, x, y in sorted(C)[:260]:
        q = (x - W / 2 - m, y - H_ / 2 - m, x + W / 2 + m, y + H_ / 2 + m)
        if not s.libre(q, .02) or not s.circule(q): continue
        g = math.radians(a); garni(s.B, tab, x - ((d[0] + d[3]) / 2 * math.cos(g) - (d[1] + d[4]) / 2 * math.sin(g)), y - ((d[0] + d[3]) / 2 * math.sin(g) + (d[1] + d[4]) / 2 * math.cos(g)), s.z, a, mur=False); L_ = [(0, p / 2, 0), (0, -p / 2, 180), (w / 2, 0, -90), (-w / 2, 0, 90)] if w < 1.5 else [(-w / 4, p / 2, 0), (w / 4, -p / 2, 180), (w / 4, p / 2, 0), (-w / 4, -p / 2, 180), (w / 2, 0, -90), (-w / 2, 0, 90)]
        for i, (u, v, t) in enumerate(L_[:nc]):
            o = ep * .28; u += o * (1 if t == -90 else -1 if t == 90 else 0); v += o * (1 if t == 0 else -1 if t == 180 else 0); garni(s.B, siege(s, k0 + (i % 2) * (h_(s) % 2)), x + u * math.cos(g) - v * math.sin(g), y + u * math.sin(g) + v * math.cos(g), s.z, a + t + s.q.uniform(-9, 9), mur=False)
        s.pris.append(q); s.haut.append(d[5]); s.nb += 1; m_ = ("n", x, (x, y, x, y), d[5])
        for i, o in enumerate(objets): sur(s, m_, o, (-.28, .24, 0)[i % 3] * w, (.05, -.06, .1)[i % 3], 25 * i, z=d[5])
        tap is not None and s.tapis(tap, x, y, a + 90, e=.72); return m_
def accroche(s, n, z=1.75, ep=0.):
    d = dim(n); w = d[3] - d[0]; P = []
    for c in s.murs:
        a0, a1 = (s.x0, s.x1) if c in "ns" else (s.y0, s.y1); P += [(s.q.random(), c, a) for a in np.arange(a0 + w / 2 + .15, a1 - w / 2 - .14, .13) if not any(a - w / 2 - .06 < v[1] and a + w / 2 + .06 > v[0] for v in s.cad[c])]
    if not P: return
    _, c, a = min(P); s.cad[c].append((a - w / 2 - .15, a + w / 2 + .15)); g = TOURNE[c]; G = math.radians(g); X, Y = s._pose(c, a, .012); cx, cy = (d[0] + d[3]) / 2, d[4]; garni(s.B, n, X - (cx * math.cos(G) - cy * math.sin(G)), Y - (cx * math.sin(G) + cy * math.cos(G)), s.z + z - (d[2] + d[5]) / 2, g, 1., bute=False)
TISSUS = (BLANC, PECHE, AZUR, AMANDE, PAILLE, ROSE, CREME, LILAS)
def rideaux(s, t=None):
    """Two lengths of cloth drawn aside, with folds, under a rod."""
    t = TISSUS[h_(s, 3) % 8] if t is None else t; B = s.B
    for c, a, w, f0, f1 in s.fen:
        if w < .5 or f1 - f0 < .5 or c not in s.murs: continue
        r = s.r(c); u = s._u(c, a); z1 = min(s.z + f1 + .14, s.z + s.h - .04); z0 = s.z + (.06 if f0 < 1.0 and not any(abs(((p[0] + p[2]) / 2 if c in "ns" else (p[1] + p[3]) / 2) - a) < w / 2 + .5 and h > 0 and s._mur(p, c) for p, h in zip(s.pris, s.haut)) else max(.05, f0 - .16)); o = B.couche; B.couche = "meuble"
        B.boite(r, u - w / 2 - .22, u + w / 2 + .22, z1, z1 + .03, .06, .09, PE, "yYZz", BRUN)
        for g in (-1, 1):
            l = min(.36, w * .24) + .08; n = 6; e0 = u + g * (w / 2 + .16); Q = [(e0 - g * l * i / n, .055 + .045 * (i % 2)) for i in range(n + 1)]
            for (p0, d0), (p1, d1) in zip(Q[:-1], Q[1:]):
                P = [(p0, z0, d0), (p1, z0, d1), (p1, z1, d1), (p0, z1, d0)]; P = P if g < 0 else [P[1], P[0], P[3], P[2]]; B.face(r, P, "ind_d_platre", t)
        B.couche = o
ES._mur = lambda s, p, c: {"n": s.y1 - p[3], "s": p[1] - s.y0, "e": s.x1 - p[2], "w": p[0] - s.x0}[c] < .1
def tr(s, n):   # a thing already placed whose name starts so
    return next((m for k, m in s.__dict__.get("poses", []) if k.startswith(n)), None)
def garnit_etageres(s):
    for k, m in list(s.__dict__.get("poses", [])):
        if k in ("d_biblio_a", "d_etagere_a", "d_etagere_b", "d_rayon_a", "d_rack"):
            H = {"d_biblio_a": (.30, .66, 1.02, 1.38), "d_etagere_a": (.42, .82, 1.22, 1.62), "d_etagere_b": (.36, .72, 1.08), "d_rayon_a": (.45, .9, 1.35), "d_rack": (.55, 1.05)}[k]
            c, a, q, h = m; r = s.r(c); u = s._u(c, a); w = ((q[2] - q[0]) if c in "ns" else (q[3] - q[1])) / 2 - .10; p = min(.24, ((q[3] - q[1]) if c in "ns" else (q[2] - q[0])) - .08); o = s.B.couche; s.B.couche = "meuble"
            for z in H:
                v = u - w
                while v < u + w - .05:
                    if s.q.random() < .22: v += s.q.uniform(.08, .2); continue
                    e = s.q.uniform(.07, .19); y = s.q.uniform(.17, .25); s.B.boite(r, v, min(v + e, u + w), s.z + z, s.z + z + y, .05, .05 + p * s.q.uniform(.6, .9), PE, "xXYZ", s.q.choice((TOMATE, MARINE, AMANDE, CREME, PAILLE, AZUR, TERRE, PECHE, FRAIS, BLANC, SABLE) if k[2:4] in ("bi", "et") else (SABLE, BOISC, CREME, AZUR, TOMATE))); v += e + .006
            s.B.couche = o
# ---------- light drawn things: books, mirror ----------
def livres(B, x, y, z, a=0):
    r = sols(x, y, z, a); o = B.couche; B.couche = "meuble"; q = B.loc((x, y, z)); h = 0.
    for i in range(3): e = q.uniform(.025, .045); w, p = q.uniform(.10, .13), q.uniform(.075, .095); B.boite(r, -w, w, -p, p, h, h + e, PE, "xXyYZ", q.choice((TOMATE, MARINE, AMANDE, CREME, PAILLE, AZUR, TERRE))); h += e
    B.couche = o
def miroir(s):
    n = len(s.cad); P = []; w, h = .5, .8
    for c in s.murs:
        a0, a1 = (s.x0, s.x1) if c in "ns" else (s.y0, s.y1); P += [(s.q.random(), c, a) for a in np.arange(a0 + w / 2 + .15, a1 - w / 2 - .14, .13) if not any(a - w / 2 - .06 < v[1] and a + w / 2 + .06 > v[0] for v in s.cad[c])]
    if P: _, c, a = min(P); s.cad[c].append((a - .4, a + .4)); r = s.r(c); u = s._u(c, a); z = s.z + 1.55; o = s.B.couche; s.B.couche = "meuble"; s.B.boite(r, u - w / 2, u + w / 2, z - h / 2, z + h / 2, 0, .03, BO, "xXyYZ", BOISC); s.B.face(r, [(u - w / 2 + .05, z - h / 2 + .05, .034), (u + w / 2 - .05, z - h / 2 + .05, .034), (u + w / 2 - .05, z + h / 2 - .05, .034), (u - w / 2 + .05, z + h / 2 - .05, .034)], PE, NEIGE); s.B.couche = o
_but = ES.butin
def butin(s, n=1):
    if not s.vu: return
    if s.vb or vieux()[1]: s.L.extend(list(p) for p in s.vb if p not in s.L); return
    k = len(s.L); _but(s, n)
    if s.vu: [(s.pris.append((p[0] - .36, p[1] - .36, p[0] + .36, p[1] + .36)), s.haut.append(-1)) for p in s.L[k:]]
ES.butin = butin
G = {}
def ge(*n):
    def d(f): [G.__setitem__(k, f) for k in n]; return f
    return d
@ge("sejour")
def c_sejour(s, A):
    c = tr(s, "d_canape") or tr(s, "d_divan"); T = ("d_table_basse_a", "d_table_basse_b", "d_table_basse_c", "d_table_h")[h_(s, 1) % 4]; t = c and (devant(s, c, T) or devant(s, c, "d_table_h", .36)); t and (sur(s, t, ("d_bol", "d_vase_a", "d_service_the")[h_(s, 2) % 3], .12, .03), sur(s, t, "d_livres_a", -.24, -.05, 20)); yield
    pose(s, FAUT[h_(s, 4) % 3], devant=.3); pose(s, "d_lampadaire", devant=0.); yield
    if A > 14: table_milieu(s, ("d_table_b", "d_table_f", "d_table_a")[h_(s, 5) % (3 if A > 24 else 2)], 4 if A > 18 else 3, 2, ("d_vase_b", "d_bol")); yield
    m = pose(s, "d_console" if A > 12 else "d_gueridon", devant=.2); sur(s, m, "d_lampe_bureau" if h_(s) % 2 else "d_vase_a", -.2 if A > 12 else 0); A > 12 and sur(s, m, "d_radio", .3); accroche(s, "d_horloge_mur", 1.85); miroir(s); yield
    pose(s, FAUT[(h_(s, 4) + 1) % 3], devant=.3); s.fait(im.plante, .44, .44, 1.1, devant=0., dit=False); pose(s, "d_biblio_a", devant=.4); yield
    pose(s, "d_vitrine" if A > 16 else "d_etagere_b", devant=.3); pose(s, "d_buffet_c", devant=.3); yield
@ge("cuisine")
def c_cuisine(s, A):
    c = tr(s, "d_cuisine"); sur(s, c, "d_micro_ondes", -.42, .06, z=.93); sur(s, c, "d_bouilloire", .55, .02, z=.93); m = pose(s, "d_gaziniere", devant=.6) if A > 7 else None; sur(s, m, "d_marmite", .08, .02, z=.86); yield
    tr(s, "d_table") or table_milieu(s, "d_table_f", 3, 1, ("d_cruche", "d_bol")); m = pose(s, "d_buffet_a", devant=.4); sur(s, m, "d_bol", -.2); sur(s, m, "d_cruche", .3); yield
    accroche(s, "d_horloge_mur", 1.9); A > 11 and table_milieu(s, "d_table_b", 3, 3, ("d_bol", "d_vase_a")); yield
    pose(s, "d_cuisine_vaisselier", devant=.4); pose(s, siege(s, 4), devant=.1); s.fait(im.plante, .44, .44, 1.1, devant=0., dit=False); yield
@ge("chambre")
def c_chambre(s, A):
    l = tr(s, "d_lit"); ch = tr(s, "d_chevet"); sur(s, ch, "d_lampe_bureau", .0, .0, k=.7); sur(s, ch, "d_reveil", .16, .1)
    if l: m = pose(s, "d_chevet_a", (l[0],), devant=.1); sur(s, m, "d_vase_b", .1); sur(s, m, "d_livres_a", -.05, .06, 0, .6)
    yield
    l and l[0] != "o" and devant(s, l, "d_malle", .12); miroir(s); pose(s, siege(s, 2), devant=.2); yield
    pose(s, "d_lampadaire", devant=0.); pose(s, FAUT[h_(s, 6) % 3], devant=.3); yield
    m = pose(s, "d_commode_b", devant=.4); sur(s, m, "d_vase_a", .3); s.fait(im.plante, .44, .44, 1.1, devant=0., dit=False); yield
    A > 13 and s.tapis((1, 4, 7, 10)[h_(s) % 4], s.x0 + (s.x1 - s.x0) * .28, s.y0 + (s.y1 - s.y0) * .5, 90 * (h_(s) % 2), .6); pose(s, "d_banc", devant=.2); pose(s, "d_etagere_b", devant=.2); yield
@ge("enfant")
def c_enfant(s, A):
    b_ = tr(s, "d_table"); b_ and devant(s, b_, "d_tabouret_b", .05); m = pose(s, "d_chevet_b", devant=.1); sur(s, m, "d_lampe_bureau", 0, 0, k=.7); s.fait(coffre_jeux, .9, .45, .5, devant=.2, dit=False); yield
    pose(s, "d_divan", devant=.4); accroche(s, "d_horloge_mur", 1.7); pose(s, "d_commode_a", devant=.4); yield
    table_milieu(s, "d_table_h", 2, 4, ("d_livres_a",)); pose(s, "d_etagere_c", devant=.2); yield
@ge("bain", "wc")
def c_bain(s, A):
    miroir(s); pose(s, "d_tabouret_a", devant=0.); yield
    m = pose(s, "d_etagere_c", devant=.1); sur(s, m, "d_plante_c", 0, 0); m = pose(s, "d_chevet_a", devant=.1); sur(s, m, "d_vase_b", .1); yield
    A > 7 and (pose(s, "d_buffet_a", devant=.4), pose(s, "d_banc", devant=.3), s.fait(im.plante, .44, .44, 1.1, devant=0., dit=False)); A > 3 and s.tapis(10, s.x0 + (s.x1 - s.x0) * .5, s.y0 + (s.y1 - s.y0) * .5, 90 * (s.x1 - s.x0 > s.y1 - s.y0), min(.8, .3 * min(s.x1 - s.x0, s.y1 - s.y0))); yield
@ge("bureau")
def c_bureau(s, A):
    for k, m in list(s.__dict__.get("poses", [])):
        if k in ("d_bureau", "d_bureau_bois"): sur(s, m, "d_livres_a", .1, -.2, z=.79)
    pose(s, "d_lampadaire", devant=0.); pose(s, "d_casier_a", devant=.1); pose(s, "d_poubelle", k=.6, devant=0.); yield
    A > 12 and table_milieu(s, "d_table_b" if A < 22 else "d_table_a", 4, 1, ("d_portable", "d_livres_a", "d_bol")); accroche(s, "d_horloge_mur", 1.9); yield
    pose(s, FAUT[h_(s, 4) % 3], devant=.3); pose(s, "d_biblio_a", devant=.4); s.fait(im.plante, .44, .44, 1.1, devant=0., dit=False); yield
    c = pose(s, "d_canape_b", devant=.5); c and devant(s, c, "d_table_basse_b"); pose(s, "d_etagere_a", devant=.3); yield
@ge("grenier")
def c_grenier(s, A):
    m = pose(s, "d_table_e" if s.h > 2. else "d_table_d", devant=.5); sur(s, m, "d_boite_outils", .3, .05, z=None); pose(s, "d_coffre_outils", devant=.2); yield
    pose(s, "d_tonneau", devant=0.); pose(s, "d_fauteuil_a", devant=.2); pose(s, "d_caisse_a", devant=0.); yield
    pose(s, "d_malle", devant=.1); pose(s, "d_commode_a", devant=.2); pose(s, "d_seau", devant=0.); pose(s, "d_lampadaire", devant=0.); yield
    s.tapis(9, a=90, e=.8); pose(s, "d_caisse_a", devant=0.); pose(s, "d_caisse_b", devant=0.); [s.fait(im.carton, .62, .42, .4, devant=0., dit=False, w=.6, d=.4, h=.4) for _ in range(3)]; yield
@ge("palier")
def c_palier(s, A):
    m = pose(s, "d_console" if A > 7 else "d_table_g", devant=.4); sur(s, m, "d_vase_a", .2); s.__dict__.get("tap") or s.tapis((5, 2, 14)[h_(s) % 3], a=90 * (s.x1 - s.x0 > s.y1 - s.y0), e=min(1., .36 * min(s.x1 - s.x0, s.y1 - s.y0))); yield
    miroir(s); pose(s, "d_banc", devant=.3); pose(s, siege(s, 3), devant=.1); yield
    pose(s, "d_biblio_a", devant=.4); pose(s, "d_horloge", devant=.1); s.fait(im.plante, .44, .44, 1.1, devant=0., dit=False); yield
    A > 16 and (pose(s, "d_canape_a", devant=.4), pose(s, FAUT[h_(s) % 3], devant=.3), table_milieu(s, "d_table_h", 2, 5, ("d_livres_a",))); yield
@ge("reserve")
def c_reserve(s, A):
    pose(s, "d_rayon_b", devant=.2); pose(s, "d_tonneau", devant=0.); m = pose(s, "d_caisse_b", devant=0.); sur(s, m, "d_boite_outils", .1); yield
    pose(s, "d_rayon_c", devant=.4); pose(s, "d_bidon", devant=0.); pose(s, "d_seau", devant=0.); yield
    pose(s, "d_table_e", devant=.5); pose(s, "d_servante", devant=.2); [s.fait(im.carton, .62, .42, .4, devant=0., dit=False, w=.6, d=.4, h=.4) for _ in range(4)]; yield
    A > 14 and table_milieu(s, "d_table_e", 2, 4, ("d_boite_outils",)); pose(s, "d_rack", devant=.2); yield
def c_boutique(s, A):
    s.fait(im.plante, .44, .44, 1.1, devant=0., dit=False); m = pose(s, "d_table_e" if A > 14 else "d_table_g", devant=.4); sur(s, m, "d_bol", -.3); sur(s, m, "d_vase_a", .2); yield
    A > 12 and table_milieu(s, "d_table_b", 0, 0, ("d_bol", "d_vase_a")); pose(s, siege(s, 1), devant=.1); accroche(s, "d_horloge_mur", 2.); yield
    pose(s, "d_vitrine" if A > 14 else "d_etagere_b", devant=.4); pose(s, "d_buffet_a", devant=.4); s.__dict__.get("tap") or s.tapis((3, 6, 0)[h_(s) % 3], a=90 * (s.x1 - s.x0 > s.y1 - s.y0), e=.8); yield
    A > 24 and table_milieu(s, "d_table_a", 4, 2, ("d_livres_a", "d_bol")); yield
def c_divers(s, A):
    pose(s, "d_banc", devant=.4); s.fait(im.plante, .44, .44, 1.1, devant=0., dit=False); yield
    A > 9 and table_milieu(s, "d_table_b" if A > 12 else "d_table_h", 3, 1, ("d_bol", "d_livres_a")); accroche(s, "d_horloge_mur", 2.); yield
    m = pose(s, "d_commode_b", devant=.4); sur(s, m, "d_vase_a", .2); A > 8 and (s.__dict__.get("tap") or s.tapis((0, 9, 15)[h_(s) % 3], a=90 * (s.x1 - s.x0 > s.y1 - s.y0), e=.9)); yield
    A > 26 and (table_milieu(s, "d_table_a", 6, 0, ("d_vase_b", "d_bol")), pose(s, "d_canape_b", devant=.5), pose(s, FAUT[h_(s) % 3], devant=.4)); yield
    A > 40 and [table_milieu(s, "d_table_b", 4, i, ("d_bol",)) for i in range(3)]; yield
ALIAS = (("cuisine", "cuisine"), ("sejour", "sejour"), ("salon", "sejour"), ("living", "sejour"), ("chambre", "chambre"), ("dortoir", "chambre"), ("enfant", "enfant"), ("bain", "bain"), ("buanderie", "bain"), ("toilettes", "bain"), ("wc", "wc"), ("bureau", "bureau"), ("tours_bureaux", "bureau"), ("etat_civil", "bureau"), ("maire", "bureau"), ("archives", "reserve"), ("reserve", "reserve"), ("atelier", "reserve"), ("garage", "reserve"), ("consigne", "reserve"), ("grenier", "grenier"), ("palier", "palier"), ("entree", "palier"), ("couloir", "palier"))
def genre(s):
    g = s.__dict__.get("genre", ""); return next((v for k, v in ALIAS if g.startswith(k)), g)
def finit(B):
    if not B.pres or "garage" in NOM: return
    for s in [s for s in K.SALLES if s.B is B and ici(B, s)]:
        A = (s.x1 - s.x0) * (s.y1 - s.y0); g = s.genre = genre(s); s.__dict__.setdefault("poses", []); n0 = nu(s); o = B.couche
        if not (A < 2.6 or s.h < 1.4 or not s.murs or s.x0 < -1e3 or min(s.x1 - s.x0, s.y1 - s.y0) < 1.25):
            s.fin = 1
            if s.__dict__.get("sobre"):
                g not in ("grenier", "reserve") and rideaux(s); garnit_etageres(s); accroche(s, "d_horloge_mur", 1.85); A > 7 and not s.__dict__.get("tap") and s.tapis((0, 3, 6, 9, 15)[h_(s) % 5], a=90 * (s.x1 - s.x0 > s.y1 - s.y0), e=min(1.1, (max(s.x1 - s.x0, s.y1 - s.y0) - .5) / 3.54, (min(s.x1 - s.x0, s.y1 - s.y0) - .7) / 2.5)); B.couche = o; BILAN.append((g or "divers", round(A, 1), round(n0, 2), round(nu(s), 2), .48, round(s.x0, 1), round(s.y0, 1), round(s.z, 1))); continue
            for p in MARCHES:
                if s.dans(p, .5): x, y = min(max(p[0], s.x0), s.x1), min(max(p[1], s.y0), s.y1); s.noeuds.append((x, y)); s.pris.append((x - .55, y - .55, x + .55, y + .55)); s.haut.append(-1)
            for r in (.48, .42, .36, .31):
                if relie(s, None, r): break
            s.large = r; f = G.get(g) or (c_boutique if g in BOUT else c_divers); ne_ = len(K.ERR)
            for i, _ in enumerate(f(s, A)):
                if i >= 1 and nu(s) < .44: break
            if nu(s) > .47 and A > 5 and g not in ("bain", "wc"):
                X, Y = s.x1 - s.x0, s.y1 - s.y0; w, h = (X, Y) if X >= Y else (Y, X); n = max(1, round(w / 4.4)); e = min((w / n - .5) / 3.54, (h - .7) / 2.5, 1.25)
                for i in range(n): u = (i + .5) / n; e > .3 and s.tapis((0, 3, 6, 9, 15)[(h_(s) + i) % 5], s.x0 + X * (u if X >= Y else .5), s.y0 + Y * (.5 if X >= Y else u), 90 * (X >= Y), e)
            for n, dv in ((siege(s, 6), .1), (FAUT[h_(s, 8) % 3], .3), ("d_banc", .3), ("d_commode_b", .4), (siege(s, 2), .1), ("d_console", .3), ("d_etagere_b", .2), ("d_canape_a", .4)):
                if nu(s) < .47 or A < 7: break
                pose(s, n, devant=dv)
            g not in ("grenier", "reserve") and rideaux(s); garnit_etageres(s); del K.ERR[ne_:]
        B.couche = o; BILAN.append((g or "divers", round(A, 1), round(n0, 2), round(nu(s), 2), s.__dict__.get("large"), round(s.x0, 1), round(s.y0, 1), round(s.z, 1)))
BOUT = ("boulangerie", "librairie", "fleuriste", "presse_", "cafe", "epicerie")
def nomme(f, g):
    def h(s, *a, **k):
        if s.vu and "genre" not in s.__dict__: s.genre = g
        return f(s, *a, **k)
    h.__name__ = f.__name__; h.__qualname__ = f.__qualname__; return h
for _g in ("sejour", "cuisine", "chambre", "enfant", "bain", "wc", "bureau", "grenier", "palier", "reserve"): setattr(K, "m_" + _g, nomme(getattr(K, "m_" + _g), _g))
_gd = K.garde_
def garde_(f, que=None): return _gd(lambda B: (f(B), setattr(B, 'que0', que), finit(B)), que)
def ici(B, s):
    """The rooms this piece will really show: none for the shell of a tower, one storey for its _m pieces."""
    q = B.__dict__.get('que0'); return q is None or q != 'coque' and q[0] <= s.z < q[1]
K.garde_ = garde_
_et = K.etage
def etage(B, L, z, h, C, S_, *a, **k):   # rooms told by their own function take its name
    return _et(B, L, z, h, C, [(*q[:4], (nomme(q[4], getattr(q[4], "__name__", "")) if len(q) > 4 and q[4] and not getattr(q[4], "__name__", "").startswith("m_") and getattr(q[4], "__name__", "") not in ("<lambda>", "g") else q[4] if len(q) > 4 else None), *q[5:]) for q in S_], *a, **k)
K.etage = etage
# ---------- clean materials ----------
def matieres(B, KK, O, nom):
    """KK, O: triangles and colours of the near layer; those of a room change their name."""
    if not B.pres: return
    if ("meuble", PE) in KK: KK[("meuble", "ind_d_laque")], O[("meuble", "ind_d_laque")] = KK.pop(("meuble", PE)), O.pop(("meuble", PE))
    if isinstance(B.__dict__.get("que"), tuple): return
    hm = sum(ord(c) * (i + 3) for i, c in enumerate(nom)); R_ = [(s.x0, s.y0, s.x1, s.y1, s.z, s.z + s.h, s.__dict__.get("genre", ""), s) for s in K.SALLES if s.B is B]; R_ += [(*d[:5], d[5], "?", None) for d in B.dedans]; N_ = {}; garage = "garage" in nom
    LV = {}; [LV.setdefault(round(q[4], 1), []).append(q) for q in R_ if q[7] is not None and not q[6].startswith("garage")]
    def entre(c, n):
        """Corridors and stairwells: what has rooms of its storey on both sides."""
        out = np.zeros(len(c), bool); p = c + n * .12
        for z, L in LV.items():
            if len(L) < 3: continue
            zz = (c[:, 2] > z - .1) & (c[:, 2] < max(q[5] for q in L) + .13)
            for a, b_ in ((0, 1), (1, 0)):
                lo, hi = np.zeros(len(c), bool), np.zeros(len(c), bool)
                for q in L: k = (p[:, b_] > q[b_] - .15) & (p[:, b_] < q[b_ + 2] + .15); lo |= k & (q[a + 2] < p[:, a] + .1); hi |= k & (q[a] > p[:, a] - .1)
                out |= zz & lo & hi
        return out
    for q in [q for q in KK if q[0] == "near" and q[1] in (EN, TI, PL, BE, DA, SE, PE, AR, "ind_poutre")]:
        T, V = KK[q], O[q][0]; E = O[q][1]; P = T[..., :3]; c = P.mean(1); n = T[:, 0, 3:6]; t = T[:, 0, 8].round().astype(int); lib = np.ones(len(T), bool); m = q[1]
        for x0, y0, x1, y1, z0, z1, g, s in R_ + [(-1e3, -1e3, 1e3, 1e3, 0., 99., "??", None)]:
            e = .12 if m == PE else .035; i = lib & (c[:, 0] > x0 - e) & (c[:, 0] < x1 + e) & (c[:, 1] > y0 - e) & (c[:, 1] < y1 + e) & (c[:, 2] > z0 - .09) & (c[:, 2] < z1 + .12)
            if not s and m == EN and g != "??": i &= (c[:, 0] > x0 + .02 - 9 * (n[:, 0] > .5)) & (c[:, 0] < x1 - .02 + 9 * (n[:, 0] < -.5)) & (c[:, 1] > y0 + .02 - 9 * (n[:, 1] > .5)) & (c[:, 1] < y1 - .02 + 9 * (n[:, 1] < -.5)) | ((abs(n[:, 2]) > .3) & i)
            if g == '??': i = lib & entre(c, n) if m != PE else lib & False
            if not i.any(): continue
            hs = (h_(s) if s else hm); d = np.minimum(np.minimum(abs(c[:, 0] - x0), abs(c[:, 0] - x1)), np.minimum(abs(c[:, 1] - y0), abs(c[:, 1] - y1))); pap = f"papier{1 + (hm + hs % 2) % 4}"; hum = g in ("bain", "wc", "cuisine")
            Z = []
            if m == PE: Z = [("platre", i & (abs(n[:, 2]) < .9) & (d < .13) & np.isin(t, (BLANC, CREME, 0, SABLE)), None), ("laque", i, None)]
            else:
                if m not in (PL, "ind_poutre") or garage: Z.append(("platre", i & (n[:, 2] < -.2) & (c[:, 2] > z0 + 1.), 0))
                if m in (PL, DA, EN, BE) and not garage: Z.append(("carreau1" if g in ("cuisine", "bain", "wc") and hs % 3 else "carreau2" if g in ("cuisine", "bain", "wc") or g in BOUT else "plancher" if g in ("grenier", "reserve") or "chalet" in nom else ("parquet", "chevron")[(hm + int(z0)) % 2], i & (n[:, 2] > .8) & ((abs(c[:, 2] - z0) < .09) if s else (m == PL)), 0))
                if m == TI and s: Z += [("faience", i & (abs(n[:, 2]) < .3) & (d < .05) & (c[:, 2] < z0 + 1.32), None), ("platre", i & (abs(n[:, 2]) < .3) & (d < .05), None)] if hum else [(pap, i & (abs(n[:, 2]) < .3) & (d < .05), None)]
                if m == EN or (garage and m == BE): Z.append(("platre", i & (abs(n[:, 2]) < .3) & ((d < .16) if s and not garage else True), None))
                if garage and m == BE: Z.append(("laque", i & (n[:, 2] > .8), (AZUR, AMANDE, SABLE, PECHE)[int(max(0, z0 + .3) / 2.9) % 4]))
            for k, j, tt in Z:
                j = j & lib
                if not j.any(): continue
                lib &= ~j; T2, V2 = T[j].copy(), V[j].copy(); p = T2[..., :3]; n2 = n[j]; w = CM[k]; h2 = abs(n2[:, 2]) > .6; ax = abs(n2[:, 1]) > abs(n2[:, 0]); lg = (x1 - x0) >= (y1 - y0)
                U = np.where(h2[:, None], p[..., 0], np.where(ax[:, None], p[..., 0], p[..., 1])); W = np.where(h2[:, None], p[..., 1], -p[..., 2]); 
                if k in ("parquet", "plancher") and not lg: U, W = np.where(h2[:, None], W, U), np.where(h2[:, None], U, W)
                T2[..., 6] = U / w; T2[..., 7] = W / w
                if tt is not None: T2[..., 8] = tt; V2[..., 3] = tt
                if garage and k == "platre" and tt is None: V2[..., 3] = T2[..., 8] = BLANC
                N_.setdefault(("near", "ind_d_" + k), []).append((T2, V2, None if E is None else E[j]))
        if not lib.all():
            if lib.any(): KK[q] = T[lib]; O[q] = (V[lib], None if E is None else E[lib])
            else: KK.pop(q); O.pop(q)
    for q, L in N_.items(): KK[q] = np.concatenate([l[0] for l in L]); O[q] = (np.concatenate([l[1] for l in L]), (lambda f: None if f is None else np.concatenate([np.zeros((len(l[0]), *f.shape[1:])) if l[2] is None else l[2] for l in L]))(next((l[2] for l in L if l[2] is not None), None)))
