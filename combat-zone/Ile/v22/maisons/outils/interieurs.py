"""The two houses one walks into: their rooms and furniture (system of V1.8, S/v18/outils/maisons.py), joined to the shell of the kit.
python3 interieurs.py <house> [final]"""
import sys, time; sys.path.insert(0, __file__.rsplit("/", 1)[0]); sys.path.insert(0, "/tmp/claude-0/s/676820219990/scratchpad/v18/outils")
import maisons as V18
from faire import *
V18.PACK = SORTIE + "/dedans"; V18.CUIT = ICI + "/cuisson"; [os.makedirs(d, exist_ok=True) for d in (V18.PACK, V18.CUIT)]
def coque(nom):
    """The shell of the kit as V1.8 wants it."""
    fam, seed, kw = liste.L[nom]; B = Bati(seed, False); C = FAMILLES[fam](B, seed, **kw); M = V18.Maison.__new__(V18.Maison); M.garder = False; M.mats = {}; M.kind = nom; M.quads = []; M.rooms = []; M.open = []; M.portes = []; M.hulls = []; M.lamps = []; M.assets = {}; M.sweep = []; M.trap = []; M.note = []; M.items = []; M.extra = []; M.src = {}
    M.L = {k: np.concatenate(v)[..., :8] for k, v in B.T.items()}; c = np.array(B.col); M.col = np.concatenate([c, np.zeros((len(c), 3, 5))], 2); return C, M
def ouvertures(C, M):
    """Tells the rooms where the windows and the doors of the shell are."""
    for side, H in C.vrais: a, b, c, d = H; f = C.F[side]; q = f.p(0, 0); w = f.z; s = 1 if f.x[0] + f.x[1] > 0 else -1; k = 0 if side in "sn" else 1; u, v = sorted((q[k] + s * a, q[k] + s * c)); e = q[1 - k]; M.open.append(dict(ax="x" if k == 0 else "y", c0=e, c1=e - w[1 - k] * EP, a=u, b=v, lo=b, hi=d, side=side, r=None))
def maison_kit_02():
    C, M = coque("maison_kit_02"); W, D, s0 = C.W, C.D, C.s0; e = EP; x0, x1, y0, y1 = -W / 2 + e, W / 2 - e, -D / 2 + e, D / 2 - e; h = C.h1 - .30; ym = .55; ouvertures(C, M)
    A = M.piece(x0, y0, x1, ym, z=s0, h=h, mur="Papier raye creme", sol="Tomettes", plafond="Plafond bois", vide=False, nom="salle"); K = M.piece(x0, ym + .12, x1, y1, z=s0, h=h, mur="Papier fleurs bleu", sol="Vieux plancher", plafond="Plafond bois", vide=False, nom="chambre")
    M.passage("x", ym, ym + .12, -.95, .05, z=s0, bois="Bois sombre"); xp = C.xp; a, b, c, d = C.ouvert["s"][0][0]; M.porte_la("s", (a + c) / 2, -D / 2, w=c - a, h=d - b, z=s0, style="panneaux", bois="Porte verte", e=e, dp=.17, vieille=False, seuil="Pierre de taille"); a, b, c, d = C.ouvert["n"][0][0]; M.porte_la("n", -(a + c) / 2, D / 2, w=c - a, h=d - b, z=s0, style="planches", bois="Porte brune", e=e, dp=.17, vieille=False)
    M.r = A; M.poutres(A, 4, sens="x"); M.poutres(K, 3, sens="x"); xw = 1.55
    M.meuble("tapis_0", 1.1, -1.7, 90, s=.62); M.meuble("table_f", 1.15, -1.75, 90); M.meuble("chaise_b", .45, -1.75, 270); M.meuble("chaise_b", 1.85, -1.75, 90); M.meuble("bol", 1.15, -1.7, 0, z=.8, col=False)
    M.au_mur("cuisine_blanche", "e", -.75) if False else M.au_mur("cuisine_blanche", "n", 2.0); M.au_mur("frigo_b", "e", -.55 if False else -.9) if False else None; M.au_mur("lampadaire", "w", -.35 if False else ym - .55); M.au_mur("commode_b", "w", -1.5); M.au_mur("miroir", "w", -1.5, z=1.05); M.au_mur("portemanteau", "w", -3.35 if False else -2.75, z=1.55); M.au_mur("horloge_mur", "n", -2.2, z=1.8)
    M.lampe("lustre_c", 1.1, -1.75); M.lampe("plafonnier", -1.7, -2.6)
    M.r = K; M.au_mur("lit_a", "n", 2.25, s=.92); M.au_mur("chevet_b", "n", .95); M.au_mur("lampe_tuyau", "n", .95, z=.62, e=.12, col=False); M.au_mur("armoire_a", "w", 1.65); M.meuble("tapis_7", -.3, 2.2, 0, s=.6); M.au_mur("cadre_b", "e", 3.2, z=1.4) ; M.au_mur("cadre_a", "s", -2.2, z=1.5); M.au_mur("meuble_tv", "s", 1.75, s=.7)
    M.lampe("plafonnier", -.3, 2.6); return C, M
def maison_kit_04():
    C, M = coque("maison_kit_04"); W, D, s0 = C.W, C.D, C.s0; e = EP; x0, x1, y0, y1 = -W / 2 + e, W / 2 - e, -D / 2 + e, D / 2 - e; h = 3.0; ym = 1.05; ouvertures(C, M)
    A = M.piece(x0, y0, x1, ym, z=s0, h=h, mur="Planches blanches", sol="Carreaux uses", plafond="Planches blanches", vide=False, nom="boutique"); K = M.piece(x0, ym + .12, x1, y1, z=s0, h=h, mur="Mur blanc", sol="Tomettes", plafond="Plafond", vide=False, nom="fournil"); vx = C.vx; M.open.append(dict(ax="x", c0=-D / 2, c1=-D / 2 + e, a=vx[0], b=vx[1], lo=s0 - .02, hi=s0 + 2.72, side="s", r=A))
    M.passage("x", ym, ym + .12, 2.35, 3.3, z=s0, bois="Porte verte"); a, b, c, d = C.ouvert["s"][0][0]; M.porte_la("s", (a + c) / 2, -D / 2, w=c - a - .10, h=d - b - .02, z=s0, style="vitree", bois="Porte verte", e=e, dp=.20, vieille=False); a, b, c, d = C.ouvert["n"][0][0]; M.porte_la("n", -(a + c) / 2, D / 2, w=c - a, h=d - b, z=s0, style="planches", bois="Porte brune", e=e, dp=.17, vieille=False)
    B = lambda *a, **k: M.box(*a, layer="meuble", **k)       # the counter and the shelves of bread
    cy = -.55; B((-2.9, cy - .32, s0), (1.7, cy + .28, s0 + .92), "Planches de mur", "snwet"); B((-2.98, cy - .40, s0 + .92), (1.78, cy + .34, s0 + .98), "Bois sombre", "snwetb", col=False)
    for i in range(6): x = -2.75 + i * .76; B((x, cy - .345, s0 + .10), (x + .64, cy - .32, s0 + .82), "Porte verte", "swetb", col=False)
    B((-3.2, ym - .04, s0 + .3), (1.6, ym, s0 + 2.3), "Bois sombre", "swetb", col=False)
    for z in (.85, 1.3, 1.75, 2.2): B((-3.2, ym - .36, s0 + z), (1.6, ym - .02, s0 + z + .035), "Bois clair", "swetb", col=False)
    for x in (-3.2, -1.6, 0., 1.565): B((x, ym - .36, s0), (x + .035, ym, s0 + 2.3), "Bois clair", "swe", col=False)
    M.poly([(-3.2, ym - .37, s0), (1.6, ym - .37, s0), (1.6, ym - .37, s0 + 2.3), (-3.2, ym - .37, s0 + 2.3)], "Noir", "", True); r = random.Random(5)
    for z in (.885, 1.335, 1.785):                           # loaves, one by one
        x = -3.05
        while x < 1.45:
            if min(abs(x - v) for v in (-1.6, 0.)) > .16 and r.random() < .86: l, w_, t = r.uniform(.10, .15), r.uniform(.13, .16), r.uniform(.09, .13); pain(M, x, ym - .20, s0 + z, l, w_, t, r)
            x += r.uniform(.27, .34)
    for i in range(7): pain(M, -2.6 + i * .16, cy - .05, s0 + .98, .035, .28, .055, r)
    M.r = A; M.au_mur("horloge_mur", "w", -1.6, z=1.9) ; M.au_mur("cadre_a", "e", -.2, z=1.6); M.au_mur("commode_b", "e", -2.6); M.lampe("lampe_indus", -1.9, -1.2, s=.8); M.lampe("lampe_indus", .6, -1.2, s=.8); M.meuble("chaise_b", 3.45, -1.45, 270) if False else None
    M.r = K; M.au_mur("cuisine_blanche", "s", -2.35); M.au_mur("frigo_b", "s", -.35); M.meuble("table_f", 1.5, 2.65, 0); M.meuble("chaise_b", 1.5, 3.2, 0) ; M.meuble("bol", 1.6, 2.65, 0, z=.8, col=False); M.au_mur("armoire_a", "e", 2.1) if False else M.au_mur("commode_b", "w", 2.7); M.au_mur("portemanteau", "e", 2.6, z=1.55); M.lampe("lustre_c", .9, 2.6); return C, M
def pain(M, x, y, z, l, w, t, r, m="Pain"):
    """A round loaf: a dome of eight sides."""
    V18.MATS.setdefault("Pain", (None, None, [.42, .20, .075], .8, 1.)); n = 8; A = [(math.cos(i * 2 * math.pi / n), math.sin(i * 2 * math.pi / n)) for i in range(n)]; R_ = ((1., 0.), (1.02, .35), (.80, .80), (.35, 1.)); P = lambda k, i: np.array([x + A[i % n][0] * l * R_[k][0], y + A[i % n][1] * w * R_[k][0], z + t * R_[k][1]]); c = np.array([x, y, z]); T = []
    def v(p): d = (p - c) / np.array([l, w, t]) / np.array([l, w, t]); return np.array([*p, *(d / (np.linalg.norm(d) or 1)), (p[0]) * 2, p[1] * 2])
    for k in range(3):
        for i in range(n): a, b, d, e = P(k, i), P(k, i + 1), P(k + 1, i + 1), P(k + 1, i); T += [[v(a), v(b), v(d)], [v(a), v(d), v(e)]]
    top = np.array([x, y, z + t * 1.03]); T += [[v(P(3, i)), v(P(3, i + 1)), v(top)] for i in range(n)]; M.tri("meuble", m, np.array(T))
def joint(nom):
    """The rooms of V1.8 and the shell of the kit in one pack."""
    j = json.load(open(f"{V18.PACK}/{nom}.json")); b = np.fromfile(f"{V18.PACK}/{nom}.bin", np.uint8); P = Paquet(); P, C = fait(nom, P); a = P.assets[nom]; q = j["assets"][nom]; cp = lambda o, n: P.store(b[o:o + n].copy())
    def part(p): d = dict(p); n = p["n"]; d["p"] = cp(p["p"], n * 8); d["r"] = cp(p["r"], n * 4); d["u"] = cp(p["u"], n * 8); d["x"] = cp(p["x"], p["i"] * (4 if p["w"] else 2)); "l" in p and d.__setitem__("l", cp(p["l"], n * 8)); "k" in p and d.__setitem__("k", cp(p["k"], n * 4)); return d
    for l in ("in", "meuble", "abri"):
        if l in q["parts"]: a["parts"][l] = [part(p) for p in q["parts"][l]]
    seuil = [p for p in q["parts"]["near"] if p["m"] == "Pierre de taille"]; a["col"] = dict(n=q["col"]["n"], p=cp(q["col"]["p"], q["col"]["n"] * 36)); a.update(lamps=q["lamps"], plein=1, battants=q["battants"], sols=q["sols"])
    if "garni" in q: a["garni"] = dict(l=q["garni"]["l"], k=cp(q["garni"]["k"], sum(len(p) for it in q["garni"]["l"] for m, p, _, _ in V18.points(it[0][2:])) * 4) if q["garni"]["k"] >= 0 else -1)
    for n, v in j["assets"].items():
        if n != nom: P.assets[n] = dict(parts=dict(near=[part(p) for p in v["parts"]["near"]]), col=dict(n=0, p=0), lamps=[])
    P.butin, P.portes = j["butin"], j["portes"]; M_ = {**j["mats"], **MATS}; P.mats.update({m: 1 for m in j["mats"] if not m.startswith("kit_")}); P.ecrit(f"{SORTIE}/{nom}", M_); print("joint", nom, f"{len(P.blob) / 1e6:.2f} Mo", {l: sum(p['i'] // 3 for p in v) for l, v in a["parts"].items()}, "col", a["col"]["n"], "battants", len(a["battants"]))
if __name__ == "__main__":
    n = sys.argv[1]; C, M = globals()[n](); M.fini(512); joint(n)
