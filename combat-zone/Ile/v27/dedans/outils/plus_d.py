"""PLUS_D : ce qui remplit ce que base_d laissait nu. Un moteur (Lieu) lit la VRAIE matiere de la piece (tout ce qui est dessine ou arrete) : il pose contre un mur seulement s'il y a un mur derriere,
au sol seulement s'il y a un sol et rien d'autre, et refuse tout ce qui couperait un passage. Puis des ensembles : hall, couloir, grenier, salles diverses, chateau, stade, chapelle."""
import math, random, json, os, re, numpy as np
import base_d as D, base27, base272 as K, immeubles as im
from base_d import *
import bpy
from mathutils import Vector
from mathutils.bvhtree import BVHTree
V3 = base27.V3; R = base27.R; D27 = D.D27; BIL = []
ZONES = json.load(open(D27 + '/dedans/outils/zones.json')) if os.path.exists(D27 + '/dedans/outils/zones.json') else {}
TRI_ = {}
def tri_(B): return sum(len(t) for q, L in B.T.items() if q[0] == 'meuble' for t in L)
def banni(x, y, z, e=.32): return any(abs(x - q[0]) < e and abs(y - q[1]) < e and abs(z - q[2]) < .5 for q in ZONES.get(re.sub(r'_m\d$', '', D.NOM), []))      # what repare2.py found in the way
def vieux2():
    v = vieux()
    if v[0] or v[1] or v[2]: return v
    n = re.sub(r"_m\d$", "", D.NOM)
    try:
        j = json.load(open(f"{D27}/lieux/modeles/{n}.json")); a = j["assets"][n]; q = json.load(open(D27 + "/tout/data/m2_lieux.json"))["coffres"].get(n, [])[1:]
        return [p[:3] for p in a.get("passages", [])], [p[:3] for p in j["butin"].get(n, [])], [[q[i] / 100, q[i + 1] / 100, q[i + 2] / 100] for i in range(0, len(q) - 3, 4)] if len(q) % 4 == 0 else []
    except FileNotFoundError: return [], [], []
class _S: pass
HAUT0 = {"d_biblio_a": (.30, .66, 1.02, 1.38), "d_etagere_a": (.42, .82, 1.22, 1.62), "d_etagere_b": (.36, .72, 1.08), "d_rayon_a": (.45, .9, 1.35), "d_rack": (.55, 1.05)}
def _LX(): return re.match('chateau|stade|cimetiere', D.NOM)      # there lieux_d fills every shelf at the end
def livres_sur(s, n):
    """What stands on the shelves of a true bookcase: books, boxes."""
    d = base27.dim(n); w, p, q, B = (d[3] - d[0]) / 2 - .10, (d[4] - d[1]) / 2 - .05, s.q, s.B
    def sur(r, h_):
        for h in HAUT0[n]:
            v = -w
            while v < w - .06:
                if q.random() < .2: v += q.uniform(.08, .22); continue
                e = q.uniform(.06, .17); B.boite(r, v, min(v + e, w), -p, p * q.uniform(.5, .9), h, h + q.uniform(.17, .25), PE, "xXyYZ", q.choice((TOMATE, MARINE, AMANDE, CREME, PAILLE, AZUR, TERRE, PECHE, FRAIS, BLANC, JAUNE))); v += e + .006
    return sur
class Lieu:
    """box: x0, y0, x1, y1 ; z floor ; h free height ; murs: [(p, q)] seen from inside, the inside on the left of p>q is NOT assumed: the normal looks to the centre."""
    def __init__(s, B, box, z, h, murs=None, g=0):
        s.B, s.z, s.h = B, z, h; s.x0, s.y0, s.x1, s.y1 = box; s.c = ((s.x0 + s.x1) / 2, (s.y0 + s.y1) / 2); s.q = random.Random(int((s.x0 * 13 + s.y0 * 71 + z * 131) * 10) + 7 + g); s.n = 0; s.poses = []; s.acc = []; s.tapis_ = [(g[1], g[2], g[4], (base27.dim(g[0])[3] - base27.dim(g[0])[0]) * g[5], (base27.dim(g[0])[4] - base27.dim(g[0])[1]) * g[6]) for g in B.garni if g and g[0].startswith('d_tapis') and abs(g[3] - z) < .3 and box[0] < g[1] < box[2] and box[1] < g[2] < box[3]]; s.refus = 0
        s.segs = murs or [((s.x0, s.y1), (s.x1, s.y1)), ((s.x1, s.y0), (s.x0, s.y0)), ((s.x1, s.y1), (s.x1, s.y0)), ((s.x0, s.y0), (s.x0, s.y1))]
        T = [np.concatenate(v)[..., :3] for k, v in B.T.items() if v]; col = B.col + [c for c in B.__dict__.get("mcol", []) if c is not None]; T = np.concatenate(T + ([np.array(col, float)] if col else [])); lo, hi = T.min(1), T.max(1)
        T = T[(hi[:, 0] > s.x0 - .8) & (lo[:, 0] < s.x1 + .8) & (hi[:, 1] > s.y0 - .8) & (lo[:, 1] < s.y1 + .8) & (hi[:, 2] > z - .5) & (lo[:, 2] < z + h + .5)]
        s.T = [tuple(map(tuple, t)) for t in T.tolist()]; s.bvh(); P, L, C = vieux2(); s.loot = [(p, .34) for p in L] + [(p, .6) for p in C]; s.portes = [p for p in P if abs(p[2] - z) < .8]
        s.pas = .12; s.X = np.arange(s.x0 + .06, s.x1, s.pas); s.Y = np.arange(s.y0 + .06, s.y1, s.pas); s.carte()
    def bvh(s): s.t = BVHTree.FromPolygons([p for t in s.T for p in t], [(3 * i, 3 * i + 1, 3 * i + 2) for i in range(len(s.T))]) if s.T else None
    def bvh2(s): U = [t for t in s.T if max(p[2] for p in t) > s.z + .2 and min(p[2] for p in t) < s.z + 1.9]; return BVHTree.FromPolygons([p for t in U for p in t], [(3 * i, 3 * i + 1, 3 * i + 2) for i in range(len(U))]) if U else s.t
    def carte(s):
        t2 = s.bvh2(); s.F = np.zeros((len(s.X), len(s.Y))); up, bas = Vector((0, 0, 1)), Vector((0, 0, -1))   # distance to the nearest thing that hinders a man
        for i, x in enumerate(s.X):
            for j, y in enumerate(s.Y):
                p = s.t.ray_cast(Vector((x, y, s.z + .45)), bas, 1.)
                if p[0] is None or abs(p[0].z - s.z) > .16: continue
                u = s.t.ray_cast(Vector((x, y, s.z + .2)), up, 1.75)
                if u[0] is not None: continue
                s.F[i, j] = min((q if q is not None else .75) for q in (t2.find_nearest(Vector((x, y, s.z + a)), .75)[3] for a in (.35, .8, 1.3)))
        s.S = s.F > 0; s.n0 = s.compo(s.F)
    def compo(s, F, r=(.30, .46)): return [s._c(F > a) for a in r]
    @staticmethod
    def _c(M):
        """Sizes of the connected parts and who is in which."""
        G = np.zeros(M.shape, int); n = 0; T = []
        for i, j in np.argwhere(M):
            if G[i, j]: continue
            n += 1; G[i, j] = n; st = [(i, j)]; k = 0
            while st:
                a, b_ = st.pop(); k += 1
                for c, d in ((a + 1, b_), (a - 1, b_), (a, b_ + 1), (a, b_ - 1)):
                    if 0 <= c < M.shape[0] and 0 <= d < M.shape[1] and M[c, d] and not G[c, d]: G[c, d] = n; st.append((c, d))
            T.append(k)
        return G, T
    def coins(s, x, y, a, w, d): g = math.radians(a); C, S_ = math.cos(g), math.sin(g); return [(x + u * C - v * S_, y + u * S_ + v * C) for u, v in ((-w / 2, -d / 2), (w / 2, -d / 2), (w / 2, d / 2), (-w / 2, d / 2))]
    def dist(s, x, y, a, w, d):
        """Distance of every cell to the rectangle."""
        g = math.radians(a); XX, YY = np.meshgrid(s.X - x, s.Y - y, indexing="ij"); u, v = XX * math.cos(g) + YY * math.sin(g), -XX * math.sin(g) + YY * math.cos(g); return np.hypot(np.maximum(np.abs(u) - w / 2, 0), np.maximum(np.abs(v) - d / 2, 0))
    def vide(s, x, y, a, w, d, z0, h, m=.035):
        g = math.radians(a); C, S_ = math.cos(g), math.sin(g); n = lambda l: max(2, int(math.ceil(l / .16)) + 1)
        for z in np.linspace(s.z + max(z0, .12), s.z + z0 + max(h - .03, .14), n(h - .12) if h > .2 else 1):
            for u in np.linspace(-w / 2 + m, w / 2 - m, n(w)):
                for v in np.linspace(-d / 2 + m, d / 2 - m, n(d)):
                    if s.t.find_nearest(Vector((x + u * C - v * S_, y + u * S_ + v * C, z)), m * .95)[3] is not None: return False
        return True
    def sol(s, x, y, a, w, d):
        for X, Y in s.coins(x, y, a, w - .06, d - .06) + [(x, y)]:
            q = s.t.ray_cast(Vector((X, Y, s.z + .4)), Vector((0, 0, -1)), .8)
            if q[0] is None or abs(q[0].z - s.z) > .10 or q[1].z < .7: return False
        return True
    def passe(s, x, y, a, w, d, serre=0):
        """The ways stay: nobody is cut from anybody, at .6 m and at .92 m; doors, loot and chests keep their place."""
        E = s.dist(x, y, a, w, d); g = math.radians(a)
        for (p, r) in s.loot + [(q, .75) for q in s.portes] + [((*n[:2], s.z), .5) for n in s.noeuds]:
            if abs(p[2] - s.z) < 1.3 or r in (.75, .5):
                u, v = (p[0] - x) * math.cos(g) + (p[1] - y) * math.sin(g), -(p[0] - x) * math.sin(g) + (p[1] - y) * math.cos(g)
                if math.hypot(max(abs(u) - w / 2, 0), max(abs(v) - d / 2, 0)) < r: return None
        F = np.minimum(s.F, E); N = s.compo(F)
        for k, ((G0, T0), (G1, T1), r) in enumerate(zip(s.n0, N, (.30, .46))):
            for c, t in enumerate(T0, 1):
                if t * s.pas ** 2 < .25: continue
                L = np.unique(G1[(G0 == c) & (E > r + .04) & (F > r)]); L = [l for l in L if l and T1[l - 1] * s.pas ** 2 > (.12 if k == 0 else .3)]
                if len(L) > 1: return None
        if s.noeuds and any(s.relie(r) and not s.relie(r, F) for r in (.30, .42)): return None
        for (p, r) in s.loot:                               # each loot keeps a place where a man stands within .42 m of it
            if r < .5 and abs(p[2] - s.z) < .6 and s.atteint(p) and not s.atteint(p, F, N): return None
        return F, N
    def atteint(s, p, F=None, N=None):
        F, N = s.F if F is None else F, N or s.n0; (G, T) = N[0]
        if not T: return False
        XX, YY = np.meshgrid(s.X - p[0], s.Y - p[1], indexing="ij"); L = G[(np.hypot(XX, YY) < .42) & (F > .30)]; return any(l and T[l - 1] * s.pas ** 2 > .6 for l in np.unique(L))
    noeuds = ()
    def cell(s, n, F=None):
        """The best place to stand near a node."""
        XX, YY = np.meshgrid(s.X - n[0], s.Y - n[1], indexing="ij"); M = np.where(np.hypot(XX, YY) < n[2], s.F if F is None else F, 0); i = np.unravel_index(int(M.argmax()), M.shape); return i if M[i] > .22 else None
    def relie(s, r, F=None):
        J = [s.cell(n, F) for n in s.noeuds]
        if len(J) < 2: return True
        if None in J: return False
        G, T = s._c((s.F if F is None else F) > r); k = {G[j] for j in J}; return len(k) == 1 and 0 not in k
    def passage(s, F=None): return 9. if len(s.noeuds) < 2 else next((round(2 * (r + .05), 2) for r in (.50, .47, .44, .42, .40, .37, .34, .31, .28, .25) if s.relie(r, F)), 0.)
    def serre(s):
        """The narrow points between the parts that a man of 1 m cannot join: middle of the closest cells of two parts."""
        G, T = s._c(s.F > .42); J = [G[s.cell(n)] for n in s.noeuds]; k = sorted({j for j in J}); out = []
        for n, j in zip(s.noeuds, J):
            if j == 0: out.append(n)
        for a, b_ in zip([q for q in k if q], [q for q in k if q][1:]): A, C = np.argwhere(G == a), np.argwhere(G == b_); d = ((A[:, None, :] - C[None, ::3, :]) ** 2).sum(-1) if len(A) * len(C) < 4e6 else ((A[::4, None, :] - C[None, ::9, :]) ** 2).sum(-1); i, q = np.unravel_index(int(d.argmin()), d.shape); A_ = A if len(A) * len(C) < 4e6 else A[::4]; C_ = C[::3] if len(A) * len(C) < 4e6 else C[::9]; out.append((float(s.X[A_[i][0]] + s.X[C_[q][0]]) / 2, float(s.Y[A_[i][1]] + s.Y[C_[q][1]]) / 2))
        return out
    def pose(s, x, y, a, w, d, h, f, z0=0., marche=True, bute=True, nom="chose"):
        if marche and banni(x, y, s.z): return False
        if marche and not s.sol(x, y, a, w, d) or not s.vide(x, y, a, w, d, z0, h): return False
        if marche:
            q = s.passe(x, y, a, w, d)
            if q is None: s.refus += 1; return False
            s.F, s.n0 = q
        B = s.B; o, oc = B.couche, B.col; B.couche = "meuble"; B.col = B.__dict__.setdefault("mcol", []); r = K.sols(x, y, s.z, a); t0_ = tri_(B); f(r); TRI_[nom] = TRI_.get(nom, 0) + tri_(B) - t0_
        if bute and marche: B.bloc(r, -w / 2 + .02, w / 2 - .02, -d / 2 + .02, d / 2 - .02, 0, h, "xXyYZ"); base27.note(B, nom, x, y, s.z, a, w / 2, d / 2, False)
        B.couche, B.col = o, oc; c = s.coins(x, y, a, w, d); z = s.z
        for i in range(4): p, q_ = c[i], c[(i + 1) % 4]; s.T += [((*p, z + z0), (*q_, z + z0), (*q_, z + z0 + h)), ((*p, z + z0), (*q_, z + z0 + h), (*p, z + z0 + h))]
        s.T += [((*c[0], z + z0 + h), (*c[1], z + z0 + h), (*c[2], z + z0 + h)), ((*c[0], z + z0 + h), (*c[2], z + z0 + h), (*c[3], z + z0 + h))]; s.bvh(); s.n += 1; s.poses.append((nom, x, y, a, w, d, h, z0)); return True
    def places(s, w, pas=.23, tri="coin"):
        """Places along the walls: (score, point on the wall, inward normal, angle)."""
        L = []
        for p, q in s.segs:
            p, q = np.array(p, float), np.array(q, float); l = np.linalg.norm(q - p); e = (q - p) / l; n = np.array([-e[1], e[0]]); n = n if n @ (np.array(s.c) - (p + q) / 2) > 0 else -n
            if l < w + .04: continue
            for t in np.arange(w / 2 + .02, l - w / 2 - .019, pas): b_ = min(t, l - t) - w / 2; L.append(((b_ * .4 if tri == "coin" else -min(b_, 1.2) if tri == "milieu" else 0) + s.q.random() * 1.2, p + e * t, n, math.degrees(math.atan2(n[0], -n[1])), e))
        return sorted(L, key=lambda v: v[0])
    def fond(s, p, n, e, w, z0, z1, m=.12, jeu=.035):
        """The wall truly behind the thing: its mean distance, or None if there is a hole, a window, a door, a frame."""
        d = Vector((-n[0], -n[1], 0)); L = []
        for u in np.linspace(-w / 2 + .03, w / 2 - .03, max(2, int(w / .25) + 2)):
            for z in np.linspace(z0 + .04, z1 - .04, max(2, int((z1 - z0) / .3) + 2)):
                q = s.t.ray_cast(Vector((p[0] + n[0] * .5 + e[0] * u, p[1] + n[1] * .5 + e[1] * u, s.z + z)), d, .5 + m)
                if q[0] is None: return None
                L.append(q[3] - .5)
        return min(L) if max(L) - min(L) < jeu and min(L) > -.3 else None
    def mur(s, w, d, h, f, nom="chose", n=1, devant=.5, tri="coin", bute=True, mur_=True, essais=60):
        """Furniture standing with its back to the wall. f(r): r of the floor, the back at +y."""
        k = 0
        for _, p, nn, a, e in s.places(w, tri=tri)[:essais * 2]:
            if k >= n: break
            v = s.fond(p, nn, e, w, .15, min(h, s.h - .1), jeu=.09) if mur_ else 0
            if v is None: continue
            c = p + nn * (-v + d / 2 + .015)
            if devant and not s.vide(*(c + nn * (d / 2 + devant / 2 + .04)), a, w * .7, devant, .3, .9): continue
            k += bool(s.pose(*c, a, w, d, h, f, nom=nom, bute=bute))
        return k
    def accroche(s, w, z0, z1, f, ep=.12, nom="cadre", n=1, tri="milieu", marge=.06, essais=90):
        """A thing hung on the wall, no stop. f(r): x along the wall, y up from the FLOOR, z out of the wall."""
        k = 0
        for _, p, nn, a, e in s.places(w + marge * 2, pas=.17, tri=tri)[:essais]:
            if k >= n: break
            v = s.fond(p, nn, e, w + marge, z0, z1)
            if v is None or any(math.hypot(p[0] - q[0], p[1] - q[1]) < (w + q[2]) / 2 + .10 and nn @ q[4] > .5 and not (z1 < q[3][0] or z0 > q[3][1]) for q in s.acc): continue
            c = p - nn * v; m = c + nn * (ep / 2 + .02)
            if not s.vide(*m, a, w, ep, z0, z1 - z0, m=.012 if ep < .06 else .03): continue
            r = R((c[0], c[1], s.z), (-nn[1] * -1, nn[0] * -1, 0), (0, 0, 1)) if 0 else R((c[0], c[1], s.z), tuple(np.cross((0, 0, 1), (nn[0], nn[1], 0))), (0, 0, 1)); B = s.B; o = B.couche; B.couche = "meuble"; f(r); B.couche = o
            s.acc.append((p[0], p[1], w, (z0, z1), nn)); k += 1; s.n += 1
            if ep > .1:
                q = s.coins(*m, a, w, ep); s.T += [((*q[0], s.z + z0), (*q[1], s.z + z0), (*q[1], s.z + z1)), ((*q[0], s.z + z0), (*q[1], s.z + z1), (*q[0], s.z + z1))]; s.bvh()
        return k
    def centre(s, w, d, h, f, nom="chose", n=1, a=None, autour=.35, loin=False):
        """Standing free where there is most room."""
        a0 = (0 if s.x1 - s.x0 >= s.y1 - s.y0 else 90) if a is None else a; k = 0; I = [(-(s.F[i, j] if not loin else 0) * 1.5 + math.hypot(s.X[i] - s.c[0], s.Y[j] - s.c[1]) * (.25 if not loin else -.2) + s.q.random() * .2, s.X[i], s.Y[j]) for i, j in np.argwhere(s.F > min(.62, min(w, d) / 2))]; I = sorted(I)
        for _, x, y in I[::max(1, min(7, len(I) // 160))][:240]:
            if k >= n: break
            for g in (a0, a0 + 90):
                if s.pose(x, y, g, w, d, h, f, nom=nom): k += 1; break
        return k
    def meuble(s, n, k=1., devant=.4, nb=1, sur=None, tri="coin", libre=False):
        """A true piece of the game with its back to the wall (or free), its own stop."""
        if n in HAUT0 and not sur and not _LX(): sur = livres_sur(s, n)
        d = base27.dim(n); w, p, h = (d[3] - d[0]) * k, (d[4] - d[1]) * k, (d[5] - max(0, min(d[2], 0))) * k
        def f(r): x, y, z = r.p((-(d[0] + d[3]) / 2) * k, (-(d[1] + d[4]) / 2) * k, 0); a = math.degrees(math.atan2(r.x[1], r.x[0])); s.B.garni.append([n, float(x), float(y), s.z, a, k, k, k]); sur and sur(r, h)
        return s.centre(w, p, h, f, n, nb) if libre else s.mur(w + .02, p + .02, h, f, n, nb, devant, tri)
    def nu(s):
        C = np.zeros(s.F.shape, bool)
        for t in s.poses: C |= s.dist(*t[1:6]) < .06 if t[7] == 0 else False
        for t in s.tapis_: C |= s.dist(*t) < .06
        return float((s.S & ~C).sum() / max(1, s.S.sum()))
    def sol_tapis(s, w, d, f, a=None, x=None, y=None):
        """A rug where nothing stands: entirely on the floor, at least 60 % free of furniture."""
        a0 = (0 if s.x1 - s.x0 >= s.y1 - s.y0 else 90) if a is None else a; x, y = s.c if x is None else (x, y)
        for dx, dy in ((0, 0), (.3, 0), (-.3, 0), (0, .3), (0, -.3), (.6, 0), (-.6, 0), (0, .6), (0, -.6), (1.1, 0), (-1.1, 0), (0, 1.1), (0, -1.1)):
            X, Y = x + dx, y + dy; E = s.dist(X, Y, a0, w, d); M = E == 0
            if M.sum() < .85 * w * d / s.pas ** 2 or (s.F[M] > .02).mean() < .72 or not s.sol(X, Y, a0, w, d): continue
            if any(s.dist(*t)[M].min() < .1 for t in s.tapis_): continue
            r = K.sols(X, Y, s.z, a0); o = s.B.couche; s.B.couche = "meuble"; f(r); s.B.couche = o; s.tapis_.append((X, Y, a0, w, d)); return True
        return False
# ================================================================ things drawn by us: light, bright
def _g(*c): return lambda q: c[int(q * 997) % len(c)]
CLAIRS = (AZUR, AMANDE, PAILLE, PECHE, CREME, TURQ, BLANC); VIFS = (TOMATE, AZUR, JAUNE, FRAIS, TURQ, PECHE, AMANDE, CIEL)
def runner(B, w, d, t=AZUR, t2=CREME, t3=TOMATE, m=TI):
    def f(r):
        B.boite(r, -w / 2, w / 2, -d / 2, d / 2, .002, .012, m, "Z", t2); B.boite(r, -w / 2 + .06, w / 2 - .06, -d / 2 + .06, d / 2 - .06, .012, .015, m, "Z", t); n = max(2, int(w / .75))
        for i in range(n): u = -w / 2 + w * (i + .5) / n; e = min(.17, d * .22); B.face(r, [(u - e, 0, .018), (u, -e, .018), (u + e, 0, .018), (u, e, .018)], m, t3 if i % 2 else t2)
        for v in (-1, 1): B.boite(r, -w / 2 + .10, w / 2 - .10, *sorted((v * (d / 2 - .13), v * (d / 2 - .10))), .015, .017, m, "Z", t3)
    return f
_runner0 = runner
def coupe_(T, e=1.1):
    """Long triangles cut in halves until no side is longer than e: the light is kept at the corners, a long carpet took the shade of its two ends."""
    T = np.asarray(T, float); fin = []
    while len(T):
        P_ = T[..., :3]; l = np.stack([np.linalg.norm(P_[:, i] - P_[:, (i + 1) % 3], axis=1) for i in range(3)], 1); g = l.max(1) > e; fin.append(T[~g]); T, k = T[g], l[g].argmax(1)
        if not len(T): break
        n = np.arange(len(T)); a_, b_, c_ = T[n, k], T[n, (k + 1) % 3], T[n, (k + 2) % 3]; m = (a_ + b_) / 2; T = np.concatenate([np.stack([a_, m, c_], 1), np.stack([m, b_, c_], 1)])
    return np.concatenate(fin)
def runner(B, *a, **k):
    f0 = _runner0(B, *a, **k)
    def f(r):
        n = {q: len(v) for q, v in B.T.items()}; f0(r)
        for q, v in B.T.items():
            for i in range(n.get(q, 0), len(v)):
                if len(v[i]): v[i] = coupe_(v[i])
    return f
def paillasson(B, t=OCRE): return lambda r: (B.boite(r, -.36, .36, -.22, .22, .002, .018, TI, "xXyYZ", t), B.boite(r, -.31, .31, -.17, .17, .018, .020, TI, "Z", CREME))
def boites_lettres(B, n=5, m=3, t=AZUR):
    def f(r):
        w, h = .30 * n, .24 * m; B.boite(r, -w / 2 - .03, w / 2 + .03, .82, .82 + h + .06, 0, .15, PE, "xXyYZ", BLANC)
        for i in range(n):
            for k in range(m): x, y = -w / 2 + i * .30 + .015, .85 + k * .24 + .012; B.boite(r, x, x + .27, y, y + .216, .15, .163, PE, "xXyYZ", (t, t, CREME, t, PAILLE)[(i * 3 + k) % 5]); B.boite(r, x + .05, x + .22, y + .155, y + .175, .163, .165, PE, "Z", MARINE); B.boite(r, x + .08, x + .19, y + .05, y + .09, .163, .166, PE, "Z", BLANC)
        B.boite(r, -.32, .32, .93 + h, 1.05 + h, 0, .02, PE, "xXyYZ", t); [B.boite(r, -.25 + i * .1, -.18 + i * .1, .97 + h, 1.01 + h, .02, .022, PE, "Z", BLANC) for i in range(5)]
    return f
def extincteur(B):
    def f(r): B.tour(r.p(0, .62, .11), [(.0, 0), (.075, .0), (.08, .05), (.08, .40), (.05, .47), (.022, .49), (.022, .53), (0, .53)], PE, 7, TOMATE); B.boite(r, -.05, .05, 1.14, 1.17, .06, .19, PE, "xXyYZ", SOMBRE); B.tube([r.p(.03, 1.14, .14), r.p(.11, 1.0, .15), r.p(.10, .78, .14)], .012, PE, 4, SOMBRE); B.boite(r, -.10, .10, 1.32, 1.52, 0, .012, PE, "xXyYZ", TOMATE); B.boite(r, -.05, .05, 1.36, 1.48, .012, .014, PE, "Z", BLANC)
    return f
def appl(B, t=PAILLE): return lambda r: (B.boite(r, -.04, .04, 1.72, 1.92, 0, .02, PE, "xXyYZ", LAITON), B.tube([r.p(0, 1.78, .02), r.p(0, 1.78, .11)], .012, PE, 4, LAITON), B.tour(r.p(0, 1.78, .12), [(.095, 0), (.06, .19)], PE, 6, t), B.tour(r.p(0, 1.80, .12), [(.03, 0), (.035, .06), (0, .12)], LA_, 5))
def porte_f(B, t=AZUR, num=0):
    def f(r):
        for a, c in ((-.50, -.41), (.41, .50)): B.boite(r, a, c, 0, 2.12, 0, .05, PE, "xXyYZ", BLANC)
        B.boite(r, -.50, .50, 2.03, 2.12, 0, .05, PE, "xXyYZ", BLANC); B.boite(r, -.41, .41, .01, 2.03, 0, .03, PE, "Z", t); [B.boite(r, *q, .03, .042, PE, "xXyYZ", t) for q in ((-.31, -.05, .18, .86), (.05, .31, .18, .86), (-.31, -.05, 1.0, 1.82), (.05, .31, 1.0, 1.82))]
        B.tour(r.p(.34, .98, .035), [(.02, 0), (.03, .01), (.028, .05), (0, .055)], PE, 5, LAITON); B.boite(r, -.06, .06, 1.86, 1.95, .03, .038, PE, "xXyYZ", LAITON); B.boite(r, -.30, .30, .02, .13, .03, .036, PE, "Z", LAITON)
    return f
def ascenseur(B, k=0):
    def f(r):
        for a, c in ((-.62, -.50), (.50, .62)): B.boite(r, a, c, 0, 2.26, 0, .07, PE, "xXyYZ", CREME)
        B.boite(r, -.62, .62, 2.12, 2.26, 0, .07, PE, "xXyYZ", CREME); B.boite(r, -.495, -.005, .01, 2.12, 0, .03, PE, "XZ", AZUR); B.boite(r, .005, .495, .01, 2.12, 0, .03, PE, "xZ", AZUR); [B.boite(r, x - .02, x + .02, .3, 1.9, .03, .036, PE, "xXZ", BLANC) for x in (-.35, .35)]; B.boite(r, -.13, .13, 2.15, 2.23, .07, .074, LA_, "Z"); B.boite(r, .66, .76, 1.0, 1.22, 0, .02, PE, "xXyYZ", LAITON); [B.boite(r, .695, .725, y, y + .03, .02, .026, LA_, "Z") for y in (1.05, 1.14)]
    return f
def panneau(B, q, w=1.0):
    def f(r):
        B.boite(r, -w / 2, w / 2, 1.18, 1.86, 0, .03, BO, "xXyYZ", BOISC); B.boite(r, -w / 2 + .04, w / 2 - .04, 1.22, 1.82, .03, .032, TI, "Z", OCRE)
        for i in range(int(w * 7)): x, y = -w / 2 + .16 + (i % 4) * (w - .32) / 3.2 + q.uniform(-.03, .03), 1.36 + (i // 4) * .27 + q.uniform(-.03, .03); l, h = q.uniform(.07, .10), q.uniform(.08, .12); B.boite(r, x - l, x + l, y - h, y + h, .033, .035, PE, "Z", q.choice((BLANC, PAILLE, AZUR, ROSE, AMANDE, CREME))); B.boite(r, x - .012, x + .012, y + h - .03, y + h - .006, .035, .045, PE, "xXyYZ", TOMATE)
    return f
def patere(B, q, n=5):
    def f(r):
        w = n * .22; B.boite(r, -w / 2, w / 2, 1.60, 1.70, 0, .025, BO, "xXyYZ", BOISC); B.boite(r, -w / 2, w / 2, 1.86, 1.885, 0, .20, BO, "xXyYzZ", BOISC)
        for i in range(n):
            x = -w / 2 + .11 + i * .22; B.tube([r.p(x, 1.66, .02), r.p(x, 1.64, .09), r.p(x, 1.68, .11)], .010, PE, 4, LAITON)
            if q.random() < .72: t = q.choice(VIFS + (MARINE, BLANC)); l = q.uniform(.55, .85); P = [(x - .055, 1.64, .09), (x + .055, 1.64, .09), (x + .10, 1.64 - l * .5, .12), (x + .115, 1.64 - l, .11), (x - .115, 1.64 - l, .11), (x - .10, 1.64 - l * .5, .12)]; B.face(r, P, TI, t); B.boite(r, x - .10, x + .10, 1.64 - l, 1.58, .02, .085, TI, "xXyY", t)
        for x in np.arange(-w / 2 + .12, w / 2 - .1, .27): t = q.choice(VIFS); q.random() < .8 and B.tour(r.p(x, 1.885, .11), [(.10, 0), (.10, .012), (.065, .02), (.055, .10), (0, .115)], TI, 6, t)
    return f
def etagere_m(B, q, z=1.5, w=.9):
    def f(r):
        B.boite(r, -w / 2, w / 2, z, z + .025, 0, .20, BO, "xXyYzZ", BOISC); [B.boite(r, x - .012, x + .012, z - .12, z, 0, .16, PE, "xXyYZ", LAITON) for x in (-w * .36, w * .36)]; v = -w / 2 + .05
        while v < w / 2 - .12:
            k = q.random()
            if k < .55:
                for _ in range(q.randint(2, 4)): e, h = q.uniform(.025, .045), q.uniform(.16, .23); B.boite(r, v, v + e, z + .025, z + .025 + h, .02, .15, PE, "xXYZ", q.choice(VIFS + (MARINE, CREME))); v += e + .003
            elif k < .8: B.tour(r.p(v + .07, z + .025, .10), [(.045, 0), (.065, .09), (.055, .09), (0, .08)], TU, 5); [B.face(r, [(v + .07 + math.cos(g) * .02, z + .11, .10), (v + .07 + math.cos(g + .5) * .10, z + .2, .10 + math.sin(g + .5) * .09), (v + .07 + math.cos(g) * .15, z + .27, .10 + math.sin(g) * .09), (v + .07 + math.cos(g - .5) * .10, z + .2, .10 + math.sin(g - .5) * .09)], TI, FRAIS) for g in (.3, 1.6, 2.8, 4.2, 5.4)]; v += .2
            else: B.tour(r.p(v + .06, z + .025, .10), [(.03, 0), (.06, .06), (.03, .14), (.04, .18), (0, .18)], PE, 6, q.choice(CLAIRS)); v += .17
            v += .04
    return f
def cadres3(B, q, m=3):
    """A row of coloured pictures: hills, sun, sea, flowers in flat colours."""
    def f(r):
        for i in range(m):
            w, h = q.choice(((.42, .52), (.50, .40), (.36, .48))); x = (i - (m - 1) / 2) * .62; y = 1.62 + q.uniform(-.05, .05); B.boite(r, x - w / 2, x + w / 2, y - h / 2, y + h / 2, 0, .025, BO, "xXyYZ", q.choice((BOISC, BLANC, LAITON))); a, b_, c, d = x - w / 2 + .035, x + w / 2 - .035, y - h / 2 + .035, y + h / 2 - .035; z = .027; k = q.randrange(3); B.face(r, [(a, c, z), (b_, c, z), (b_, d, z), (a, d, z)], PE, q.choice((AZUR, PECHE, PAILLE, CREME)))
            if k < 2: e = c + (d - c) * .45; B.face(r, [(a, c, z + .001), (b_, c, z + .001), (b_, e - .03, z + .001), ((a + b_) / 2, e + .07, z + .001), (a, e, z + .001)], PE, FRAIS if k else TURQ); B.face(r, [(a, c, z + .002), (b_, c, z + .002), (b_, c + .09, z + .002), (a, c + .05, z + .002)], PE, VERT if k else PAILLE); s_ = .05; u, v = x + q.uniform(-.06, .08), d - .11; B.face(r, [(u + math.cos(g) * s_, v + math.sin(g) * s_, z + .001) for g in np.linspace(0, 5.5, 8)], PE, JAUNE if k else BLANC)
            else: [B.face(r, [(u + math.cos(g) * .045, v + math.sin(g) * .045, z + .002) for g in np.linspace(0, 5.2, 6)], PE, t) for u, v, t in ((x - .06, y + .05, TOMATE), (x + .06, y + .08, JAUNE), (x, y - .01, ROSE))]; [B.face(r, [(x - .008, c + .02, z + .001), (x + .008, c + .02, z + .001), (u + .008, v, z + .001), (u - .008, v, z + .001)], PE, FRAIS) for u, v in ((x - .06, y + .05), (x + .06, y + .08), (x, y - .01))]
    return f
def radiateur(B, w=.8): return lambda r: [B.boite(r, -w / 2 + i * .085, -w / 2 + i * .085 + .06, .14, .70, .03, .12, PE, "xXYZ", BLANC) for i in range(int(w / .085))] + [B.boite(r, -w / 2, w / 2, y, y + .04, .02, .10, PE, "xXyYZ", BLANC) for y in (.17, .62)]
def compteurs(B, q):
    def f(r):
        B.boite(r, -.42, .42, .95, 1.75, 0, .10, PE, "xXyYZ", CREME)
        for i in range(3):
            for k in range(2): x, y = -.28 + i * .28, 1.12 + k * .36; B.boite(r, x - .10, x + .10, y - .11, y + .14, .10, .16, PE, "xXyYZ", BLANC); B.boite(r, x - .06, x + .06, y + .02, y + .10, .16, .163, PE, "Z", AZUR); B.boite(r, x - .02, x + .02, y - .07, y - .03, .16, .17, PE, "xXyYZ", TOMATE if (i + k) % 2 else JAUNE)
    return f
def velo(B, t=TOMATE):
    def f(r):
        for x in (-.52, .52): A = [math.pi * i / 7 for i in range(15)]; B.tube([r.p(x + math.cos(g) * .32, 0, .34 + math.sin(g) * .32) for g in A], .022, PE, 4, SOMBRE); [B.tube([r.p(x + math.cos(g) * .31, 0, .34 + math.sin(g) * .31), r.p(x - math.cos(g) * .31, 0, .34 - math.sin(g) * .31)], .004, PE, 3, BLANC) for g in (0, .79, 1.57, 2.36)]
        p = {"a": (-.52, .34), "b": (-.08, .32), "s": (-.20, .82), "g": (.36, .84), "d": (.52, .34), "h": (.33, .98), "k": (-.23, .95)}; [B.tube([r.p(p[u][0], 0, p[u][1]), r.p(p[v][0], 0, p[v][1])], .017, PE, 5, t) for u, v in ("ab", "as", "bs", "sg", "bg", "gd", "gh", "sk")]
        B.tube([r.p(.33, -.24, 1.0), r.p(.33, 0, .98), r.p(.33, .24, 1.0)], .014, PE, 5, LAITON); B.boite(r, -.35, -.12, -.07, .07, .94, .99, PE, "xXyYZ", BRUN); B.tour(r.p(-.08, -.03, .32), [(.0, 0), (.07, 0), (.07, .02), (0, .02)], PE, 6, LAITON); B.boite(r, .40, .64, -.13, .13, .72, .92, TI, "xXyYz", PAILLE)
    return f
def plante_p(B, q, h=1.15, pot=None):
    def f(r):
        t = q.choice((TU, TU, None)); p = pot or q.choice(CLAIRS); B.tour(r.p(0, 0, 0), [(.13, 0), (.19, .34), (.165, .34), (0, .30)], PE, 7, p); k = q.randrange(3)
        for i in range(11 if k else 8):
            g = i * 2.4 + q.random() * .4; e = q.uniform(.75, 1.); u, v = math.cos(g), math.sin(g); l = (.20 + .024 * i) * (1 if k else .8); z0, z1 = .30, .30 + (h - .30) * (.55 + .045 * i) * e; w = .055 if k else .035; m = V3(u * l * .55, v * l * .55, (z0 + z1) / 2 + .12); a, b_ = V3(u * .02, v * .02, z0), V3(u * l, v * l, z1); s_ = V3(-v, u, 0) * w; c = q.choice((FRAIS, VERT, FRAIS, AMANDE)); [B.face(r, P, TI, c) for P in ([tuple(a), tuple(m - s_), tuple(b_), tuple(m + s_)], [tuple(a), tuple(m + s_), tuple(b_), tuple(m - s_)])]
    return f
def poubelles(B): return lambda r: [(B.boite(r, x - .17, x + .17, -.17, .17, 0, .62, PE, "xXyY", t), B.boite(r, x - .18, x + .18, -.18, .18, .62, .68, PE, "xXyYZ", BLANC), B.boite(r, x - .09, x + .09, -.183, -.17, .40, .52, PE, "y", BLANC)) for x, t in ((-.37, FRAIS), (0, JAUNE), (.37, AZUR))]
def banc_c(B, t=TURQ, w=1.5): return lambda r: (B.boite(r, -w / 2, w / 2, -.21, .21, .40, .46, TI, "xXyYzZ", t), [B.boite(r, x - .03, x + .03, -.18, .18, 0, .40, BO, "xXyY", BOISC) for x in (-w / 2 + .12, w / 2 - .12)], [B.boite(r, u - .19, u + .19, .05, .20, .46, .78, TI, "xXyYZ", c) for u, c in ((-w / 4, PAILLE), (w / 4, PECHE))])
def comptoir_c(B, w=2., t=AZUR):
    def f(r):
        B.boite(r, -w / 2, w / 2, -.28, .28, 0, 1.0, PE, "xXyY", t); B.boite(r, -w / 2 - .02, w / 2 + .02, -.32, .30, 1.0, 1.05, PL, "xXyYzZ", 0, "x"); n = int(w / .5)
        for i in range(n): u = -w / 2 + w * (i + .5) / n; B.boite(r, u - .19, u + .19, -.295, -.28, .14, .86, PE, "xXyYZ", BLANC)
        B.tour(r.p(-w * .32, 0, 1.05), [(.05, 0), (.08, .10), (.045, .22), (0, .22)], PE, 6, PECHE); [B.tube([r.p(-w * .32, 0, 1.25), r.p(-w * .32 + a, .04, 1.48)], .006, PE, 3, FRAIS) for a in (-.09, 0, .09)]; [B.tour(r.p(-w * .32 + a, .04, 1.46), [(.0, 0), (.045, .03), (.03, .07), (0, .07)], PE, 5, c) for a, c in ((-.09, TOMATE), (0, JAUNE), (.09, ROSE))]
        B.boite(r, w * .14, w * .14 + .34, -.04, .0, 1.09, 1.33, PE, "xXyYZ", MARINE); B.boite(r, w * .14 + .13, w * .14 + .21, -.05, .08, 1.05, 1.09, PE, "xXyYZ", MARINE); B.boite(r, -.16, .06, -.22, -.05, 1.05, 1.075, PE, "xXyYZ", CREME); B.tour(r.p(w * .42, -.15, 1.05), [(.045, 0), (.04, .03), (0, .05)], PE, 5, LAITON)
    return f
# ---- attic
def cartons(B, q, n=5):
    def f(r):
        P = [(-.33, .06, 0), (.30, .04, 0), (-.28, .05, 1), (.26, .06, 1), (0, .05, 2)][:n]
        for x, y, k in P:
            w, d, h = q.uniform(.25, .30), q.uniform(.20, .24), .36; z = k * .37; g = K.R(r.p(x, y, z), V3(*r.x) * math.cos(e := q.uniform(-.12, .12)) + V3(*r.y) * math.sin(e), V3(*r.y) * math.cos(e) - V3(*r.x) * math.sin(e)); c = q.choice((SABLE, BOISC, SABLE, PECHE)); B.boite(g, -w, w, -d, d, 0, h, TI, "xXyYZ", c); B.boite(g, -.03, .03, -d - .001, d + .001, h, h + .004, PE, "Z", CREME); B.boite(g, -.12, .12, -d - .004, -d, .12, .24, PE, "y", q.choice((BLANC, AZUR, JAUNE)))
    return f
def valises(B, q):
    def f(r):
        z = 0
        for i, (w, d, h) in enumerate(((.36, .24, .20), (.32, .22, .17), (.26, .19, .15))): t = (TURQ, TOMATE, PAILLE, AZUR, FRAIS)[(q.randrange(5) + i) % 5]; B.boite(r, -w, w, -d, d, z, z + h, PE, "xXyYZ", t); [B.boite(r, x - .02, x + .02, -d - .004, d + .004, z - .001 + .002, z + h + .004, PE, "yYZ", BRUN) for x in (-w * .55, w * .55)]; B.boite(r, -.07, .07, -d - .03, -d, z + h * .45, z + h * .60, PE, "xXyYzZ", LAITON); z += h + .005
    return f
def drap(B, q):
    """An armchair asleep under its white sheet."""
    def f(r):
        t = q.choice((BLANC, NEIGE, CREME)); P = [(-.42, -.40), (.42, -.40), (.42, .36), (-.42, .36)]; H = [.52, .52, 1.02, 1.02]; n = 4
        top = [(-.34, -.30, .50), (.34, -.30, .50), (.34, .08, .55), (-.34, .08, .55), (.34, .30, 1.02), (-.34, .30, 1.02)]; F = [(0, 1, 2, 3), (3, 2, 4, 5)]; [B.face(r, [top[i] for i in q_], TI, t) for q_ in F]; E = [(0, 1), (1, 2), (2, 4), (4, 5), (5, 3), (3, 0)]
        for a, c in E:
            A, C = np.array(top[a]), np.array(top[c]); o = np.array([(A[0] + C[0]) / 2, (A[1] + C[1]) / 2 - .0, 0]); m = o / (np.linalg.norm(o) or 1); k = 4
            for i in range(k): u0, u1 = A + (C - A) * i / k, A + (C - A) * (i + 1) / k; p0, p1 = u0 + m * (.09 + .05 * (i % 2)), u1 + m * (.09 + .05 * ((i + 1) % 2)); p0[2] = p1[2] = .02; B.face(r, [tuple(p0), tuple(p1), tuple(u1), tuple(u0)], TI, t)
    return f
def mannequin(B, t=ROSE): return lambda r: (B.tour(r.p(0, 0, 0), [(.20, 0), (.18, .03), (.02, .05), (.02, .72), (.0, .72)], BO, 7, BOISC), B.tour(r.p(0, 0, .72), [(.13, 0), (.17, .10), (.12, .30), (.17, .48), (.15, .60), (.05, .68), (.045, .76), (0, .77)], TI, 8, t), B.boite(r, -.02, .02, -.19, -.17, 1.0, 1.22, PE, "xXyYZ", JAUNE))
def skis(B, q): return lambda r: [B.boite(K.R(r.p(x, .10, .02), V3(*r.x), (V3(*r.y) * .13 + V3(0, 0, .99))), -.04, .04, 0, h, 0, .015, PE, "xXyYzZ", t) for x, h, t in ((-.28, 1.62, TOMATE), (-.18, 1.62, TOMATE), (.06, 1.45, AZUR), (.16, 1.45, AZUR))] + [B.tube([r.p(x, -.02, .02), r.p(x, .17, 1.15)], .009, PE, 4, LAITON) for x in (-.05, .26)]
def linge(B, q, L):
    """A line under the beams with clothes; hangs above the heads (bottom at 1.95 at least)."""
    def f(r, z):
        B.tube([r.p(-L / 2, 0, z), r.p(0, 0, z - .06), r.p(L / 2, 0, z)], .006, PE, 3, BLANC); x = -L / 2 + .25
        while x < L / 2 - .3: w, h = q.uniform(.26, .46), q.uniform(.30, .42); t = q.choice(VIFS + (BLANC, CREME)); P = [(x, -.005, z - .04), (x + w, -.005, z - .04), (x + w, .01, z - h), (x, .01, z - h)]; B.face(r, P, TI, t); B.face(r, P[::-1], TI, t); x += w + .10
    return f
def jouets(B, q): return lambda r: [(B.boite(r, -.34, .10, -.14, .14, .16, .30, PE, "xXyYzZ", TOMATE), B.boite(r, -.34, -.12, -.13, .13, .30, .52, PE, "xXyYZ", AZUR), B.tour(r.p(.0, 0, .30), [(.07, 0), (.07, .12), (.04, .14), (.05, .22), (0, .22)], PE, 6, JAUNE)), [B.tour(r.p(x, y, .02), [(0, 0), (.09, .0), (.09, .16), (0, .16)], PE, 7, MARINE) for x, y in ((-.24, -.16), (-.24, .16), (0, -.16), (0, .16))], [B.boite(r, x, x + .13, y, y + .13, z, z + .13, PE, "xXyYZ", t) for x, y, z, t in ((.20, -.12, 0, JAUNE), (.34, -.10, 0, AZUR), (.26, -.10, .13, TOMATE), (.24, .06, 0, FRAIS))]]
def tapis_roules(B, q): return lambda r: [(B.tube([r.p(-.62, y, z), r.p(.62, y, z)], .085, TI, 6, t, True), [B.tube([r.p(x - .02, y, z), r.p(x + .02, y, z)], .089, TI, 6, CREME) for x in (-.35, .35)]) for y, z, t in ((-.09, .09, TOMATE), (.09, .09, AZUR), (0, .24, OCRE))]
def poteau(B, h): return lambda r: (B.boite(r, -.08, .08, -.08, .08, 0, h, PO, "xXyY", 0, "z"), B.boite(r, -.11, .11, -.11, .11, 0, .10, PI, "xXyYZ"))
# ================================================================ sets
def h2(s, n=0): return int(abs(s.x0 * 37 + s.y0 * 91 + s.z * 53 + s.x1 * 17) * 10 + n * 7919) & 0xffff
def murs_vivants(s, A, coul=True):
    """Pictures, wall lamps, shelves: what a wall wants, never a stop."""
    B, q = s.B, s.q; l = (s.x1 - s.x0 + s.y1 - s.y0) * 2; s.accroche(1.8, 1.32, 1.92, cadres3(B, q, 3), .03, "cadres", n=1); s.accroche(.18, 1.70, 1.98, appl(B, q.choice((PAILLE, PECHE, CREME))), .22, "applique", n=max(1, min(4, int(l / 7)))); s.accroche(.92, 1.36, 1.86, etagere_m(B, q), .21, "etagere", n=1); l > 16 and s.accroche(1.2, 1.32, 1.92, cadres3(B, q, 2), .03, "cadres", n=1); s.h > 1.9 and s.accroche(.8, .12, .72, radiateur(B), .13, "radiateur", tri="")
def e_hall(s, A):
    B, q = s.B, s.q; t = (AZUR, TURQ, AMANDE, PECHE)[h2(s) % 4]; w, d = max(s.x1 - s.x0, s.y1 - s.y0), min(s.x1 - s.x0, s.y1 - s.y0)
    s.accroche(1.6, .80, 1.80, boites_lettres(B, 5, 3, t), .17, "boites", n=1); d > 1.8 and s.accroche(1.45, .0, 2.27, ascenseur(B), .08, "ascenseur", n=1); s.accroche(1.0, 1.16, 1.88, panneau(B, q), .05, "panneau"); s.accroche(.3, .60, 1.54, extincteur(B), .2, "extincteur", tri="coin")
    A > 16 and s.centre(2.0, .64, 1.08, comptoir_c(B, 2., t), "comptoir") if d > 3.6 else None; s.sol_tapis(min(w - .5, 4.2), min(1.3, d * .5), runner(B, min(w - .5, 4.2), min(1.3, d * .5), t, CREME, TOMATE)); s.mur(1.5, .44, .78, banc_c(B, TOMATE if t != PECHE else TURQ), "banc", n=1 + (A > 14)); s.mur(.4, .4, 1.1, plante_p(B, q), "plante", n=2 + (A > 20), devant=0); s.mur(1.12, .38, .68, poubelles(B), "poubelles", devant=.1) if A > 9 else None; s.mur(1.72, .52, 1.02, velo(B, q.choice((TOMATE, AZUR, FRAIS))), "velo", devant=.1); murs_vivants(s, A)
def e_couloir(s, A):
    B, q = s.B, s.q; w, d = max(s.x1 - s.x0, s.y1 - s.y0), min(s.x1 - s.x0, s.y1 - s.y0); t = (AZUR, TURQ, TOMATE, FRAIS)[h2(s) % 4]; e = min(1.0, d * .62)
    for k in (.86, .66, .45):
        if s.sol_tapis(w * k, e, runner(B, w * k, e, t, CREME, JAUNE if t == TOMATE else TOMATE)): break
    p = (TURQ, AZUR, TOMATE, AMANDE, PAILLE)[h2(s, 1) % 5]; n = s.accroche(1.02, 0, 2.13, porte_f(B, p), .06, "porte", n=max(1, min(4, int(w / 2.6)))) if s.h > 2.15 else 0
    for a in [a for a in s.acc if a[2] == 1.02][:4]: x, y = a[0] + a[4][0] * .30, a[1] + a[4][1] * .30; s.sol_tapis(.72, .44, paillasson(B), math.degrees(math.atan2(a[4][0], -a[4][1])), x, y)
    s.accroche(.18, 1.70, 1.98, appl(B, PAILLE), .22, "applique", n=max(2, min(5, int(w / 1.8)))); s.accroche(.3, .60, 1.54, extincteur(B), .2, "extincteur", tri="coin"); s.accroche(1.12, .76, 1.99, patere(B, q), .22, "pateres"); s.accroche(.86, .92, 1.78, compteurs(B, q), .17, "compteurs", tri="coin") if d > 1.3 else None; s.mur(.4, .4, 1.1, plante_p(B, q), "plante", n=2, devant=0); s.mur(1.72, .52, 1.02, velo(B, q.choice((TOMATE, AZUR, JAUNE))), "velo", devant=.1) if d > 1.7 else None; s.mur(1.2, .44, .78, banc_c(B, TURQ, 1.2), "banc", devant=.3); s.accroche(1.8, 1.32, 1.92, cadres3(B, q, 3), .03, "cadres", n=2); s.accroche(.55, 1.32, 1.92, cadres3(B, q, 1), .03, "cadres", n=2)
def e_grenier(s, A):
    B, q = s.B, s.q; l = max(s.x1 - s.x0, s.y1 - s.y0); a0 = 0 if s.x1 - s.x0 >= s.y1 - s.y0 else 90
    s.centre(.22, .22, min(s.h - .05, 2.3), poteau(B, min(s.h, 2.3)), "poteau", n=1) if A > 22 else None
    s.mur(1.24, .56, 1.12, cartons(B, q), "cartons", n=1 + int(A / 16), devant=.1); s.meuble("d_malle", nb=1 + (A > 20), devant=.2); s.mur(.76, .52, .56, valises(B, q), "valises", n=1 + (A > 18), devant=.1); s.mur(.92, .88, 1.04, drap(B, q), "fauteuil au drap", n=1 + (A > 24), devant=.2); s.mur(.42, .42, 1.5, mannequin(B, q.choice((ROSE, AZUR, PAILLE))), "mannequin", devant=0); s.mur(.7, .3, 1.66, skis(B, q), "skis", devant=.1); s.mur(.86, .42, .55, jouets(B, q), "jouets", devant=.1); s.mur(1.3, .38, .36, tapis_roules(B, q), "tapis roules", devant=.1); s.mur(1.72, .52, 1.02, velo(B, AZUR), "velo", devant=.1) if A > 14 else None
    s.meuble("d_etagere_a", devant=.3); s.meuble("d_commode_a", devant=.3); s.sol_tapis(min(2.4, l - .8), 1.5, runner(B, min(2.4, l - .8), 1.5, OCRE, CREME, TOMATE)); s.centre(1.24, .56, 1.12, cartons(B, q), "cartons", n=1) if A > 18 else None; s.accroche(1.2, 1.32, 1.92, cadres3(B, q, 2), .03, "cadres"); s.accroche(.18, 1.70, 1.98, appl(B, PECHE), .22, "applique", n=2)
    if s.h > 2.35:
        z = min(s.h - .12, 2.6); f = linge(B, q, 2.4); r = K.sols(s.c[0], s.c[1], s.z, a0)
        if s.vide(*s.c, a0, 2.5, .1, z - .45, .45): o = B.couche; B.couche = "meuble"; f(r, z); B.couche = o
def e_divers(s, A):
    B, q = s.B, s.q; w, d = max(s.x1 - s.x0, s.y1 - s.y0), min(s.x1 - s.x0, s.y1 - s.y0); t = (AZUR, TURQ, TOMATE, OCRE)[h2(s) % 4]; e = min(1.9, d * .55); L = min(3., w * .62)
    s.sol_tapis(L, e, runner(B, L, e, t, CREME, PAILLE if t != OCRE else TOMATE)); s.mur(1.5, .44, .78, banc_c(B, q.choice((TURQ, TOMATE, AZUR))), "banc", n=1 + (A > 22)); s.mur(.4, .4, 1.1, plante_p(B, q), "plante", n=1 + (A > 8) + (A > 20), devant=0); murs_vivants(s, A); s.accroche(1.12, .76, 1.99, patere(B, q), .22, "pateres"); A > 10 and s.meuble("d_biblio_a", devant=.4); A > 14 and s.meuble(("d_table_b", "d_table_h")[h2(s) % 2], libre=True); A > 18 and s.meuble("d_fauteuil_c", nb=2, devant=.4); A > 24 and s.meuble("d_canape_a", devant=.5); A > 12 and s.meuble("d_commode_b", devant=.4)
def chaises_autour(B, q, t, L=1.5):
    def f(r):
        B.boite(r, -L / 2, L / 2, -.40, .40, .72, .77, PL, "xXyYzZ", 0, "x"); [B.boite(r, x - .035, x + .035, y - .035, y + .035, 0, .72, BO, "xXyY", BOISC) for x in (-L / 2 + .08, L / 2 - .08) for y in (-.32, .32)]; B.boite(r, -L * .3, L * .3, -.14, .14, .77, .774, TI, "Z", t)
        for i, (x, s_) in enumerate(((-L / 4, -1), (L / 4, -1), (-L / 4, 1), (L / 4, 1))): c = (t, CREME)[i % 2]; y = s_ * .66; B.boite(r, x - .20, x + .20, y - .20, y + .20, .42, .46, PE, "xXyYzZ", c); [B.boite(r, x + a - .016, x + a + .016, y + b_ - .016, y + b_ + .016, 0, .42, PE, "xXyY", c) for a in (-.17, .17) for b_ in (-.17, .17)]; B.boite(r, x - .20, x + .20, *sorted((y + s_ * .20, y + s_ * .165)), .46, .88, PE, "xXyYZ", c)
        B.tour(r.p(0, 0, .774), [(.05, 0), (.07, .10), (.04, .20), (0, .20)], PE, 6, q.choice(CLAIRS)); [B.tour(r.p(x, 0, .774), [(.05, 0), (.10, .05), (0, .03)], PE, 6, c) for x, c in ((-L * .3, JAUNE), (L * .3, AZUR))]
    return f
def ilots(s, A):
    B, q = s.B, s.q; g = s.__dict__.get("genre", "")
    for i in range(int(A / 9) + 1):
        if s.nu() < .46: return
        t = (TOMATE, AZUR, FRAIS, TURQ, OCRE)[(h2(s) + i) % 5]; k = 0
        if g in ("grenier", "reserve"): k += s.centre(1.24, .56, 1.12, cartons(B, q), "cartons") if i % 2 else s.centre(.92, .88, 1.04, drap(B, q), "fauteuil au drap")
        elif g == "chambre" and i < 2: k += s.meuble(("d_lit_b", "d_divan")[i % 2], devant=.5); s.meuble("d_commode_a", devant=.4)
        elif g == "bureau" and i % 2 == 0: k += s.meuble(("d_bureau_bois", "d_bureau")[i % 4 // 2], devant=.8); s.meuble("d_biblio_a", devant=.4)
        else: k += s.centre(1.55, 1.78, .8, chaises_autour(B, q, t), "table")
        for a, d in ((2.8, 1.7), (2.0, 1.3)):
            I = np.argwhere(s.F > .55)
            if len(I): j = I[q.randrange(len(I))]; s.sol_tapis(a, d, runner(B, a, d, t, CREME, JAUNE if t in (TOMATE, FRAIS) else TOMATE), None, s.X[j[0]], s.Y[j[1]]) if s.nu() > .46 else None
GENRE2 = dict(grenier=e_grenier, palier=e_couloir, couloir=e_couloir)
def sorte(s, A):
    g = s.__dict__.get("genre", ""); w, d = max(s.x1 - s.x0, s.y1 - s.y0), min(s.x1 - s.x0, s.y1 - s.y0)
    if g in ("grenier", "reserve"): return e_grenier
    if s.z < .5 and A > 5 and re.match("immeuble|mitoyenne", D.NOM) and g in ("palier", "entree", "") and (d < 3.4 or g != ""): return e_hall
    if g in ("palier", "couloir") or w > 1.9 * d or A < 7: return e_couloir
    return e_divers
for _n in ("mur", "fait", "libre_en", "repas"):
    def _w(f):
        def g(s, *a, **k):
            if not s.vu: return f(s, *a, **k)
            B = s.B; mc = B.__dict__.setdefault("mcol", []); n = (len(B.garni), len(mc), {q: len(v) for q, v in B.T.items()}, len(s.pris), len(base27.MEUB)); m = f(s, *a, **k)
            if len(s.pris) > n[3]: s.__dict__.setdefault("hist", []).append((m, n, (len(B.garni), len(mc), {q: len(v) for q, v in B.T.items()}, len(s.pris), len(base27.MEUB))))
            return m
        return g
    setattr(D.ES, _n, _w(getattr(D.ES, _n)))
def desserre(s):
    """A room whose way is narrower than 1 m gives up the one or two pieces that choke it, with what stood on them."""
    if D.relie(s, None, .48): return 0
    H = [h for h in s.__dict__.get("hist", []) if not (isinstance(h[0], tuple) and h[0][0] == "o" and 0)]; pr, ha = s.pris, s.haut; best = None
    def sans(L):
        X = {i for h in L for i in range(h[1][3], h[2][3])}; s.pris = [p for i, p in enumerate(pr) if i not in X]; s.haut = [p for i, p in enumerate(ha) if i not in X]; r = D.relie(s, None, .48); s.pris, s.haut = pr, ha; return r
    aire = lambda h: sum((pr[i][2] - pr[i][0]) * (pr[i][3] - pr[i][1]) for i in range(h[1][3], h[2][3])); H.sort(key=aire); C = [[h] for h in H] + [[a, c] for i, a in enumerate(H) for c in H[i + 1:]]
    for L in C[:260]:
        if sans(L): best = L; break
    if not best:
        if not sans(H): return (-2, [(c, round(a, 1), w) for c, a, w in s.port], [tuple(round(v, 1) for v in n) for n in s.__dict__.get('noeuds', [])])
        return (-1, len(H))
    return retire(s, best)
def retire(s, best):
    B = s.B
    for m, n0, n1 in best:
        for i in range(n0[0], n1[0]): B.garni[i] = None
        for i in range(n0[1], n1[1]): B.mcol[i] = None
        for q, e in n1[2].items():
            for i in range(n0[2].get(q, 0), e): B.T[q][i] = B.T[q][i][:0]
        for i in range(n0[4], n1[4]): base27.MEUB[i] = None
        for i in range(n0[3], n1[3]):
            q = s.pris[i]
            for k, g in enumerate(B.garni):
                if g and q[0] < g[1] < q[2] and q[1] < g[2] < q[3] and s.z + .15 < g[3] < s.z + 2.3: B.garni[k] = None
            s.pris[i] = (1e6, 1e6, 1e6, 1e6); s.haut[i] = -1
        s.poses = [e for e in s.__dict__.get("poses", []) if e[1] is not m]
    return len(best)
_tm = D.table_milieu
def table_milieu_(s, *a, **k):
    B = s.B; mc = B.__dict__.setdefault("mcol", []); n = (len(B.garni), len(mc), {q: len(v) for q, v in B.T.items()}, len(s.pris), len(base27.MEUB)); m = _tm(s, *a, **k)
    if len(s.pris) > n[3]: s.__dict__.setdefault("hist", []).append((m, n, (len(B.garni), len(mc), {q: len(v) for q, v in B.T.items()}, len(s.pris), len(base27.MEUB))))
    return m
D.table_milieu = table_milieu_
def purge(B): B.garni[:] = [g for g in B.garni if g]; B.mcol = [c for c in B.__dict__.get("mcol", []) if c is not None]; base27.MEUB[:] = [m for m in base27.MEUB if m]
def noeuds(s, l=None):
    """Where one must be able to go: doors told by the walls, doors walked through in the old piece, feet and heads of the stairs."""
    N = [(*{"n": (a, s.y1 - .5), "s": (a, s.y0 + .5), "e": (s.x1 - .5, a), "w": (s.x0 + .5, a)}[c], .55, "porte") for c, a, w in s.port]
    for p, k in [(p, "passage") for p in vieux2()[0]] + [(p, "marche") for p in D.MARCHES]:
        if not s.dans(p, .6): continue
        x, y = min(max(p[0], s.x0 + .45), s.x1 - .45), min(max(p[1], s.y0 + .45), s.y1 - .45)
        if not any(math.hypot(x - q[0], y - q[1]) < .35 for q in N): N.append((x, y, .6, k))
    if l is not None:                                       # every place of the edge where the floor goes on outside: open bays, stairs beside the room
        t2 = l.bvh2(); bas = Vector((0, 0, -1)); lib = lambda x, y: (lambda q: q[0] is not None and -.6 < q[0].z - s.z < .46 and q[1].z > .7 and all(t2.find_nearest(Vector((x, y, max(q[0].z, s.z) + a)), .30)[3] is None for a in (.55, 1.1, 1.5)))(l.t.ray_cast(Vector((x, y, s.z + .62)), bas, 1.4))
        for c, (ax, ay), (ux, uy), L in (("s", (s.x0, s.y0), (1, 0), s.x1 - s.x0), ("n", (s.x0, s.y1), (1, 0), s.x1 - s.x0), ("w", (s.x0, s.y0), (0, 1), s.y1 - s.y0), ("e", (s.x1, s.y0), (0, 1), s.y1 - s.y0)):
            nx, ny = {"s": (0, 1), "n": (0, -1), "w": (1, 0), "e": (-1, 0)}[c]; run = []
            for u in list(np.arange(.12, L - .1, .12)) + [None]:
                ok = u is not None and all(lib(ax + ux * u - nx * e, ay + uy * u - ny * e) for e in (-.12, .10, .32))
                if ok: run.append(u)
                elif run:
                    if run[-1] - run[0] >= .20:
                        n = max(1, round((run[-1] - run[0]) / 1.6))
                        for i in range(n):
                            m = run[0] + (run[-1] - run[0]) * (i + .5) / n; x, y = ax + ux * m + nx * .42, ay + uy * m + ny * .42
                            if not any(math.hypot(x - q[0], y - q[1]) < .5 for q in N): N.append((x, y, .5, "ouverture"))
                    run = []
    return N
def assure(s):
    """The room as it is: every loot reached, every door and stair joined, by a way of 1 m where the walls allow it; what hinders goes. Gives back the Lieu."""
    B = s.B; ote = set(); NO = None
    for h in s.__dict__.get('hist', []):
        if any(s.pris[i][0] < 1e5 and banni((s.pris[i][0] + s.pris[i][2]) / 2, (s.pris[i][1] + s.pris[i][3]) / 2, s.z) for i in range(h[1][3], h[2][3])): retire(s, [h])
    for tour in range(9):
        m0 = B.mcol; B.mcol = [c for c in m0 if c is not None]; l = Lieu(B, (s.x0, s.y0, s.x1, s.y1), s.z, s.h); B.mcol = m0; NO = NO or noeuds(s, l); l.noeuds = [n for n in NO if l.cell(n)]; w = l.passage(); mal = [p for p, r in l.loot if r < .5 and s.dans(p) and abs(p[2] - s.z) < .5 and not l.atteint(p)] + [n for n in NO if n[3] != "marche" and not l.cell(n)]
        H = [h for i, h in enumerate(s.__dict__.get("hist", [])) if i not in ote and any(s.pris[i][0] < 1e5 for i in range(h[1][3], h[2][3]))]
        if w < .9 and not mal: mal = l.serre()
        if not mal or not H: break
        def d(h, p): return min([9.] + [math.hypot(max(s.pris[i][0] - p[0], p[0] - s.pris[i][2], 0), max(s.pris[i][1] - p[1], p[1] - s.pris[i][3], 0)) for i in range(h[1][3], h[2][3])])
        c = min((d(h, p), k) for p in mal for k, h in enumerate(H))
        if c[0] > .8: break
        h = H[c[1]]; ote.add(s.hist.index(h)); retire(s, [h])
    s.nb_ote = len(ote); s.w = w; w < .9 and SERRE.append(("etroit", w, [(round(n[0], 1), round(n[1], 1), n[3], round(float(l.F[l.cell(n)]), 2) if l.cell(n) else None) for n in NO], round(s.x0, 1), round(s.y0, 1), round(s.z, 1))); return l
SERRE = []
_finit = D.finit
def finit(B):
    if B.pres and "garage" not in D.NOM:
        for s in [s for s in K.SALLES if s.B is B and s.vu and D.ici(B, s)]:
            bou = [h for h in s.__dict__.get("hist", []) for i in range(h[1][3], h[2][3]) if s.haut[i] > .9 and any(s.dans(p) and abs(p[2] - s.z) < .5 and s.pris[i][0] - .05 < p[0] < s.pris[i][2] + .05 and s.pris[i][1] - .05 < p[1] < s.pris[i][3] + .05 for p in vieux2()[1])]
            if bou: retire(s, bou); SERRE.append(("butin degage", round(s.x0, 1), round(s.y0, 1), round(s.z, 1)))
            if s.__dict__.get("sobre") or (s.x1 - s.x0) * (s.y1 - s.y0) < 2.6: continue
            for p in D.MARCHES:
                if s.dans(p, .5): s.noeuds.append((min(max(p[0], s.x0), s.x1), min(max(p[1], s.y0), s.y1)))
            r = desserre(s); r and SERRE.append((r, round(s.x0, 1), round(s.y0, 1), round(s.z, 1)))
    o_ = B.col; B.col = B.__dict__.setdefault('mcol', [])      # what base_d adds stops people with the furniture, not with the walls: what is taken away takes its stop with it
    try: _finit(B)
    finally: B.col = o_
    if not B.pres: return
    if "garage" in D.NOM: return parking(B)
    for s in [s for s in K.SALLES if s.B is B and D.ici(B, s)]:
        A = (s.x1 - s.x0) * (s.y1 - s.y0); n0 = D.nu(s)
        if A < 1.8 or s.h < 1.4 or s.x0 < -1e3 or min(s.x1 - s.x0, s.y1 - s.y0) < .95: continue
        g = s.__dict__.get("genre", "")
        try: l = assure(s)
        except Exception as e: K.ERR.append(f"lieu {e}"); continue
        l.genre = g; k0 = len(l.acc)
        if g in ("bain", "wc", "cuisine", "chambre", "sejour", "enfant") and n0 < .5: l.accroche(1.2, 1.32, 1.92, cadres3(B, l.q, 2), .03, "cadres")
        elif n0 > .5 or g in ("palier", "couloir", "grenier", ""): sorte(s, A)(l, A)
        else: murs_vivants(l, A)
        ilots(l, A)
        BIL.append((g or "divers", round(A, 1), round(n0, 2), round(1 - (1 - n0) - (1 - l.nu()) if l.tapis_ or l.poses else n0, 2), l.n, len(l.acc), l.refus, round(s.x0, 1), round(s.y0, 1), round(s.z, 1), l.passage(), s.nb_ote))
    purge(B)
D.finit = finit
# ================================================================ parking: life on the floor and the walls
def P_CAISSE(B): return lambda r: [(B.boite(r, x, x + .62, -.34, .34, h, h + .56, PL, "xXyYZ", 0, "x"), B.boite(r, x + .2, x + .42, -.352, -.34, h + .16, h + .40, PE, "y", t)) for x, h, t in ((-.64, 0, TOMATE), (.02, 0, AZUR), (-.34, .57, JAUNE))]
def parking(B):
    B.lampes[:] = [(l[0], l[1], l[2], tuple(v * .62 for v in l[3]), *l[4:]) for l in B.lampes]      # the paint of the floors was drowned in light
    for d in list(B.dedans):
        x0, y0, x1, y1, z, h = d; z = z + .05
        if x1 - x0 < 8 or h - z < 1.9: continue
        try: s = Lieu(B, (x0, y0, x1, y1), z, h - z, g=3)
        except Exception as e: K.ERR.append(f"parking {e}"); continue
        q = s.q; t = (TOMATE, AZUR, FRAIS, JAUNE)[int(abs(z) / 2.6) % 4]
        def trace(r, L=5.): [[B.face(r, [(x + e0, v - .09, .004), (x + e1, v - .09, .004), (x + e1, v + .09, .004), (x + e0, v + .09, .004)], PE, SOMBRE) for x, e0, e1 in ((-L / 2 + i * L / 5, 0, L / 5) for i in range(5))] for v in (-.75, .75)]
        def fleche(r): B.face(r, [(-1.1, -.10, .004), (.2, -.10, .004), (.2, .10, .004), (-1.1, .10, .004)], PE, BLANC); B.face(r, [(.2, -.34, .004), (1.0, 0, .004), (.2, .34, .004)], PE, BLANC)
        def tache(r): B.face(r, [(math.cos(g) * q.uniform(.22, .42), math.sin(g) * q.uniform(.22, .42), .003) for g in np.linspace(0, 5.6, 9)], PE, GRIS)
        SEG = {"0": "abcdef", "1": "bc", "2": "abged", "3": "abgcd", "4": "fgbc", "5": "afgcd", "6": "afgedc", "7": "abc", "8": "abcdefg", "9": "abcdfg"}; BO7 = dict(a=(-.16, .16, .30, .38), g=(-.16, .16, -.04, .04), d=(-.16, .16, -.38, -.30), f=(-.20, -.12, 0, .38), b=(.12, .20, 0, .38), e=(-.20, -.12, -.38, 0), c=(.12, .20, -.38, 0)); lv = int(round(max(0, z) / 3.)); k_ = 0
        for yb, xs, s_ in ((-4.95, np.arange(-9.4 if lv == 0 else -14.2, 9.4, 2.6), 1), (1.55, np.arange(-7.8, 8., 2.6), -1)):
            for x in xs:
                k_ += 1; X = x + 1.3
                if not s.sol(X, yb, 0, .9, .8): continue
                r = K.sols(X, yb, z, 0 if s_ > 0 else 180); o = B.couche; B.couche = "meuble"
                for i, c in enumerate(f"{(lv + 1) * 100 + k_}"):
                    for g_ in SEG[c]: a_ = BO7[g_]; u = (i - 1) * .52; B.face(r, [(u + a_[0], a_[2], .012), (u + a_[1], a_[2], .012), (u + a_[1], a_[3], .012), (u + a_[0], a_[3], .012)], PE, BLANC)
                B.couche = o; yc = -6.55 if s_ > 0 else 3.1
                if (k_ + lv) % 6 == 2: s.pose(X, yb - s_ * .1, 0, .54, .54, .78, lambda r: B.garni.append(["cone", float(r.p(0, 0, 0)[0]), float(r.p(0, 0, 0)[1]), z, 0., 1., 1., 1.]), nom="cone")
                elif (k_ + lv) % 4 == 0 and s.sol(X, yc, 0, 2.3, 3.4): B.couche = "meuble"; [B.face(K.sols(X, yc, z, 0), [(u - .09 - v * .42, v - .0, .010), (u + .09 - v * .42, v - .0, .010), (u + .09 - (v + 2.6) * .42, v + 2.6, .010), (u - .09 - (v + 2.6) * .42, v + 2.6, .010)], PE, JAUNE) for u, v in ((-.55, -1.3), (0, -1.3), (.55, -1.3))]; B.couche = o
        def auto(v_, e_): return lambda r: B.garni.append([v_, float(r.p(0, 0, 0)[0]), float(r.p(0, 0, 0)[1]), z, math.degrees(math.atan2(r.x[1], r.x[0])), e_, e_, e_])
        G_ = [(x, y, a) for x in np.arange(x0 + 1.4, x1 - 1.3, .35) for y, a in ((-6.4, 0), (-6.2, 0), (2.9, 0), (2.6, 0), (-1.2, 90), (6.6, 90))]; q.shuffle(G_); mis = []
        for v_, e_, w_, l_, h_ in [("break_bleu", .97, 1.78, 4.12, 1.44), ("voiture", .94, 1.72, 4.2, 1.32), ("camionnette", .95, 1.76, 4.2, 1.74), ("voiture", .94, 1.72, 4.2, 1.32), ("fourgon", .82, 1.96, 4.55, 1.82), ("camionnette", .95, 1.76, 4.2, 1.74)][int(abs(z)) % 2:]:
            for x, y, a in G_:
                if len(mis) > 4 or any(abs(x - m[0]) < 2.6 and abs(y - m[1]) < 4.6 for m in mis): continue
                if s.pose(x, y, a + q.choice((0, 180)), w_, l_, h_, auto(v_, e_), nom=v_): mis.append((x, y)); break
        for _ in range(5): s.mur(1.32, .76, 1.18, P_CAISSE(B), "caisses", n=1, devant=.2)
        s.meuble("d_bidon", nb=2, devant=.1); s.meuble("d_servante", devant=.2)
        w, dd = x1 - x0, y1 - y0
        def zebre(r): [B.face(r, [(x, -.55, .005), (x + .34, -.55, .005), (x + .34, .55, .005), (x, .55, .005)], PE, (BLANC, t)[i % 2]) for i, x in enumerate(np.arange(-1.7, 1.5, .34))]
        for f, l, e, n in ((zebre, 3.4, 1.1, 2), (fleche, 2.2, .7, 4), (lambda r: trace(r), 5., 1.7, 3), (tache, .85, .85, 6)):
            for _ in range(n * 6):
                if n <= 0: break
                n -= bool(s.sol_tapis(l, e, f, q.choice((0, 180)) if w > dd else q.choice((90, 270)), q.uniform(x0 + 3, x1 - 3), q.uniform(y0 + 2, y1 - 2)))
        s.accroche(1.8, .6, 2.0, lambda r: (B.boite(r, -.9, .9, .60, 2.0, 0, .012, PE, "xXyYZ", t), B.boite(r, -.5, .5, .85, 1.05, .012, .014, PE, "Z", BLANC), B.face(r, [(-.35, 1.2, .014), (.35, 1.2, .014), (0, 1.8, .014)], PE, BLANC)), .02, "enseigne", n=3); s.accroche(.3, .60, 1.54, extincteur(B), .2, "extincteur", n=3); s.accroche(1.9, 1.32, 1.92, cadres3(B, q, 3), .03, "affiches", n=3); s.mur(.4, .4, 1.1, plante_p(B, q), "plante", n=4, devant=0); s.mur(1.72, .52, 1.02, velo(B, TOMATE), "velo", n=2, devant=.1); s.mur(1.12, .38, .68, poubelles(B), "poubelles", n=1)
        BIL.append(("parking", round(w * dd), 1., round(s.nu(), 2), s.n, len(s.acc), s.refus, round(x0), round(y0), round(z, 1)))
