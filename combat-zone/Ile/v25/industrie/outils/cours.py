"""python cours.py : the marks of the yards (port, steelworks, camp, radar), laid on the ground of the valley: lines, bays, arrows, tyre marks, oil, cracks, puddles. One piece for each yard, put at its x, y with z = 0."""
from kiti import *
import plan_avant
Pl = json.load(open(S + "/plus21/placements_2.json")); HT = np.fromfile(S + "/plus21/hauteur_2.bin", np.uint16).reshape(897, 897) / 65535. * (Pl["haut"] - Pl["bas"]) + Pl["bas"]; AC = json.load(open(ICI + "/actifs.json"))
def h(x, y): c, r = min(max(x + 448, 0), 895.99), min(max(-y + 448, 0), 895.99); i, j = int(r), int(c); a, b = r - i, c - j; return (HT[i, j] * (1 - b) + HT[i, j + 1] * b) * (1 - a) + (HT[i + 1, j] * (1 - b) + HT[i + 1, j + 1] * b) * a
GROS = []
for k, L in Pl["inst"].items():
    a = AC.get(k)
    if not a or not a[0].get("col") or k.startswith(("sapin", "arbre", "rocher", "heliport")): continue
    ps = a[0]["parts"].get("near") or list(a[0]["parts"].values())[0]
    if not ps: continue
    b = (min(p["mn"][0] for p in ps), min(p["mn"][1] for p in ps), max(p["mn"][0] + p["sz"][0] for p in ps), max(p["mn"][1] + p["sz"][1] for p in ps))
    if k == "quai": b = (-12., -27.2, 12., 27.2)
    if b[2] - b[0] > 2.2 or b[3] - b[1] > 2.2: GROS += [(q[0], q[1], math.radians(q[3]), b) for q in L if q[4]]
def libre(x, y, m=.4):
    for X, Y, a, b in GROS:
        if abs(x - X) > 60 or abs(y - Y) > 60: continue
        c, s_ = math.cos(a), math.sin(a); u, v = (x - X) * c + (y - Y) * s_, -(x - X) * s_ + (y - Y) * c
        if b[0] - m < u < b[2] + m and b[1] - m < v < b[3] + m: return False
    return True
def cour(nom, x0, y0, w, l, deg, graine, runway=False, mil=False):
    B = Kit(graine); q = random.Random(graine); g = math.radians(deg); c, s_ = math.cos(g), math.sin(g); T = {}; M_ = lambda u, v: (x0 + u * c - v * s_, y0 + u * s_ + v * c)
    def marque(k, u, v, ww, ll, a=0., mat=SI, dz=.0, marge=.3):
        """A mark cut in pieces of 1.2 m that follow the ground."""
        a_ = math.radians(a); ca, sa = math.cos(a_), math.sin(a_); nx, ny = max(1, round(ww / 1.3)), max(1, round(ll / 1.3)); x_, y_, pw, ph = Z[k]; u0, v0, u1, v1 = (x_ + .5) / 2048, (y_ + .5) / 2048, (x_ + pw - .5) / 2048, (y_ + ph - .5) / 2048; P_, U, X = [], [], []
        f = lambda i, j: M_(u + (i / nx - .5) * ww * ca - (j / ny - .5) * ll * sa, v + (i / nx - .5) * ww * sa + (j / ny - .5) * ll * ca)
        if not all(libre(*f(i, j), marge) for i in (0, nx / 2, nx) for j in (0, ny / 2, ny)): return
        if any(abs(o[0]) > w / 2 or abs(o[1]) > l / 2 for o in ((u + (i - .5) * ww * ca - (j - .5) * ll * sa, v + (i - .5) * ww * sa + (j - .5) * ll * ca) for i in (0, 1) for j in (0, 1))): return
        for j in range(ny + 1):
            for i in range(nx + 1): p = f(i, j); P_.append((p[0] - x0, p[1] - y0, h(*p) + .055 + dz)); U.append((u0 + (u1 - u0) * i / nx, v1 + (v0 - v1) * j / ny))
        for j in range(ny):
            for i in range(nx): o = j * (nx + 1) + i; X += [(o, o + 1, o + nx + 2), (o, o + nx + 2, o + nx + 1)]
        B.tri(mat, np.array(P_), (0, 0, 1), np.array(U), 0, X)
    def ligne(u0, v0, u1, v1, k="blanc", e=.12):
        L = math.hypot(u1 - u0, v1 - v0); n = max(1, round(L / 2.4)); a = math.degrees(math.atan2(v1 - v0, u1 - u0)); [marque(k, u0 + (u1 - u0) * (i + .5) / n, v0 + (v1 - v0) * (i + .5) / n, L / n + .01, e, a) for i in range(n)]
    if runway:                                            # the strip of the camp: axis, edges, numbers
        [marque("blanc", u, 0, 4.2, .35) for u in np.arange(-w / 2 + 6, w / 2 - 5, 9.)]; [ligne(-w / 2 + 2, v, w / 2 - 2, v, "blanc", .2) for v in (-l / 2 + .8, l / 2 - .8)]; [[marque("blanc", e * (w / 2 - 6), v, 5., .9) for v in np.arange(-l / 2 + 2.2, l / 2 - 2, 2.)] for e in (-1, 1)]; [marque("n%d" % d, e * (w / 2 - 13), v, 3., 4.4, -90 * e) for e, (d1, d2) in ((-1, (2, 1)), (1, (0, 3))) for d, v in ((d1, 1.7 * e), (d2, -1.7 * e))]
    else:
        # rows of bays, a lane with arrows, hatched corners
        for r_ in np.arange(-l / 2 + 4.5, l / 2 - 4, 14.):
            for u in np.arange(-w / 2 + 3, w / 2 - 3, 3.2):
                if (int(u // 26) + int(r_ // 14)) % 2 == 0: ligne(u, r_ - 2.4, u, r_ + 2.4, "blanc", .11)
        for r_ in np.arange(-l / 2 + 10.5, l / 2 - 3, 14.): [marque("fleche", u, r_, 1.3, 1.9, -90 if int(u) % 2 else 90) for u in np.arange(-w / 2 + 8, w / 2 - 6, 17.)]; [ligne(u, r_ + 3.1, u + 2.2, r_ + 3.1, "jaune", .12) for u in np.arange(-w / 2 + 2, w / 2 - 3, 4.4)]
        for _ in range(int(w * l / 420)): marque("hachures", q.uniform(-w / 2 + 3, w / 2 - 3), q.uniform(-l / 2 + 2, l / 2 - 2), 4., .95, q.choice([0, 90]))
        for i in range(int(w * l / 900) + 1): u, v = q.uniform(-w / 2 + 5, w / 2 - 5), q.uniform(-l / 2 + 4, l / 2 - 4); marque("quai" if nom.startswith("cour_port") else "ecusson" if mil and i == 0 else "n%d" % q.randrange(1, 9), u, v, 4.4 if nom.startswith("cour_port") else 1.5, 1.7 if nom.startswith("cour_port") else 2.2, q.choice([0, 180]))
    k_ = w * l
    for _ in range(int(k_ / 70)): marque(q.choice(["huile1", "huile2"]), q.uniform(-w / 2, w / 2), q.uniform(-l / 2, l / 2), q.uniform(1.4, 3.4), q.uniform(1.2, 2.8), q.uniform(0, 360), SI, .002)
    for _ in range(int(k_ / 90)): marque("pneus", q.uniform(-w / 2, w / 2), q.uniform(-l / 2, l / 2), q.uniform(6, 13), q.uniform(.7, 1.1), q.choice([0, 0, 0, 90, 12, -9, 40]) + q.uniform(-6, 6), SI, .001)
    for _ in range(int(k_ / 110)): marque(q.choice(["fissure", "fissure2"]), q.uniform(-w / 2, w / 2), q.uniform(-l / 2, l / 2), q.uniform(3, 6), q.uniform(2.4, 4.), q.uniform(0, 360), SI, .001)
    for _ in range(int(k_ / 170)): marque(q.choice(["huile1", "huile2"]), q.uniform(-w / 2, w / 2), q.uniform(-l / 2, l / 2), q.uniform(2.6, 6.5), q.uniform(2., 4.6), q.uniform(0, 360), "ind_flaque", .004)
    P = Paquet(); K = {k: np.concatenate(v) for k, v in B.T.items()}; a = dict(parts=dict(near=[P.part(m, V, np.zeros((len(V), 3, 4))) for (_, m), V in sorted(K.items())]), col=dict(n=0, p=0), lamps=[], plein=1, pied=[-w / 2, -l / 2, w / 2, l / 2], vieux=None); P.assets[nom] = a
    from batir import MATS
    P.ecrit(f"{SORTIE}/{nom}", MATS); print(nom, sum(len(v) for v in K.values()), "triangles", round(len(P.blob) / 1e6, 2), "Mo"); return dict(neuf=nom, x=x0, y=y0, z=0, tour=0, echelle=1, teinte=0, lieu=nom)
if __name__ == "__main__":
    O = [cour("cour_port_ind", 150, -268, 122, 27, 0, 3), cour("cour_acierie_ind", 286, -166, 88, 88, 0, 5), cour("cour_camp_ind", -300, -246, 112, 44, 21.5, 7, mil=True), cour("cour_piste_ind", -288, -274, 236, 17, 21.5, 9, runway=True), cour("cour_radar_ind", 238, 321, 34, 28, 0, 11, mil=True)]; json.dump(O, open(ICI + "/cours.json", "w"))
