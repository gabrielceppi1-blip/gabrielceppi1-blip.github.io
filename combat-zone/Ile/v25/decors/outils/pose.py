"""pose.json: what stands where on Montambre, why, and what is taken away. python pose.py"""
from cherche import *
from cherche import _T
import glob
PK = {}
for f in glob.glob(S + "/v25/decors/sortie/plus_*.json"):
    for n, a in json.load(open(f))["assets"].items(): PK[n] = (os.path.basename(f)[:-5], a["taille"])
L, OT, RE, VOEU, NOTES, BOUTS = [], [], [], [], [], []; r5 = lambda v: round(float(v), 3); pris = []
for n in PK: AS[n] = (PK[n][0], {}, PK[n][1][:3], PK[n][1][3:])
def met(thing, x, y, turn=0, place="", z=None, voeu=None, why=None, **k):
    z = sol(x, y) if z is None else z; q = dict(thing=thing, x=r5(x), y=r5(y), z=r5(z), turn=round(float(turn) % 360, 1), place=place); q |= {"wish": voeu} if voeu else {}; q |= {"why": why} if why else {}; q |= k; L.append(q); a = AS.get(thing)
    if a and thing not in ('stade_lignes',): pris.append([thing, boite((x, y, z, turn, 1), thing)])
def ote(n, i, why): OT.append(dict(thing=n, index=i, x=r5(INST[n][i][0]), y=r5(INST[n][i][1]), why=why)) if not any(o["thing"] == n and o["index"] == i for o in OT) else None
def nettoie(x, y, w, h, a, why, marge=.4, garde=()):
    for n, i, q in dedans(x, y, w, h, a, marge):
        if n not in garde: ote(n, i, why)
def rep(x, y, a): c, s = math.cos(math.radians(a)), math.sin(math.radians(a)); return lambda u, v: (x + u * c - v * s, y + u * s + v * c)
def libre(P, garde=(), marge=.25):
    """Nothing of the map (left in place), nothing of ours, at this place."""
    x, y = np.mean([p[0] for p in P]), np.mean([p[1] for p in P]); R = max(math.hypot(p[0] - x, p[1] - y) for p in P); g = 1 + marge / max(R, .1); P = [(x + (p[0] - x) * g, y + (p[1] - y) * g) for p in P]; ot = {(o["thing"], o["index"]) for o in OT}
    for i in np.where(np.hypot(_T[:, 0] - x, _T[:, 1] - y) < R * g + np.minimum(_T[:, 2], 40))[0]:
        n, k, q, r = TOUT[i]
        if (n, k) in ot or n in garde: continue
        B_ = [(q[0] + u, q[1] + v) for u, v in ((-.5, -.5), (.5, -.5), (.5, .5), (-.5, .5))] if n.startswith(("sapin", "arbre_")) else boite(q, n)
        if sat(P, B_): return False
    return not any(sat(P, B_) for _, B_ in pris)
def pose_libre(thing, x, y, turn, place, rmax=9, dz=.22, route_=1.2, marge=.4, zf=min, angles=(0,), garde=(), **k):
    """The nearest free and flat spot round a wished place."""
    a = AS[thing]; w, h = max(-a[2][0], a[3][0]) * 2, max(-a[2][1], a[3][1]) * 2; best = None
    for rr in np.arange(0, rmax + .1, .5):
        for t in np.arange(0, 6.28, .4 if rr else 7):
            X, Y = x + rr * math.cos(t), y + rr * math.sin(t)
            for da in angles:
                P = boite((X, Y, 0, turn + da, 1), thing)
                if min(route(*p) for p in P) < 3.3 + route_ or not libre(P, garde, marge): continue
                Z = [sol(*p) for p in P] + [sol(X, Y)]
                if max(Z) - min(Z) > dz: continue
                met(thing, X, Y, turn + da, place, zf(Z) if zf is not min else sum(sorted(Z)[:3]) / 3, **k); return True
    NOTES.append(f"pas de place pour {thing} ({place})"); return False
import heapq
ALLEES = {}
def chemin(p, q, w=1.5, bord_=18):
    """The way of a walker from p to q (or to the first road): round what stands, on gentle ground."""
    x0, y0, x1, y1 = min(p[0], q[0]) - bord_, min(p[1], q[1]) - bord_, max(p[0], q[0]) + bord_, max(p[1], q[1]) + bord_; pas = 1.; g = lambda a: (round((a[0] - x0) / pas), round((a[1] - y0) / pas)); W = lambda c: (x0 + c[0] * pas, y0 + c[1] * pas); s_, e_ = g(p), g(q); Q = [(0, 0, s_)]; D_ = {s_: 0}; PR = {}; ok = {}
    def libre_(c):
        if c not in ok: X, Y = W(c); e = w / 2 + .25; ok[c] = x0 <= X <= x1 and y0 <= Y <= y1 and rail(X, Y) > 3.5 and (math.dist((X, Y), p) < 2.2 or libre([(X - e, Y - e), (X + e, Y - e), (X + e, Y + e), (X - e, Y + e)], (), 0))
        return ok[c]
    fin = None
    while Q:
        _, d, c = heapq.heappop(Q)
        if d > D_[c]: continue
        if c == e_ or route(*W(c)) < 3.0: fin = c; break
        for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1), (1, 1), (1, -1), (-1, 1), (-1, -1), (2, 1), (1, 2), (-2, 1), (-1, 2), (2, -1), (1, -2), (-2, -1), (-1, -2)):
            n = (c[0] + dx, c[1] + dy)
            if not libre_(n): continue
            l = math.hypot(dx, dy); a, b_ = W(c), W(n); c_ = l * (1 + 14 * (abs(sol(*b_) - sol(*a)) / l) ** 1.5); v = d + c_
            if v < D_.get(n, 1e9): D_[n] = v; PR[n] = c; heapq.heappush(Q, (v + math.dist(n, e_), v, n))
    if fin is None: return None
    L_ = [fin]
    while L_[-1] in PR: L_.append(PR[L_[-1]])
    L_ = [W(c) for c in L_[::-1]]; L_[0] = p; L_ = [L_[0]] + L_[2:-1:3] + [L_[-1]]
    for _ in range(2): L_ = [L_[0]] + [z for a, b_ in zip(L_, L_[1:]) for z in ((a[0] * .75 + b_[0] * .25, a[1] * .75 + b_[1] * .25), (a[0] * .25 + b_[0] * .75, a[1] * .25 + b_[1] * .75))] + [L_[-1]]
    return [(round(float(a), 2), round(float(b_), 2)) for a, b_ in L_]
def allee(nom, p, q, place, w=1.5):
    L_ = chemin(p, q, w)
    if not L_: NOTES.append(f"pas d'allée pour {place}"); return None
    ALLEES[nom] = [L_, w]; met(nom, *L_[0], 0, place, sol(*L_[0])); pris.pop() if pris and pris[-1][0] == nom else None; long = sum(math.dist(a, b_) for a, b_ in zip(L_, L_[1:])); NOTES.append(f"allée de {long:.0f} m, {place}")
    for a, b_ in zip(L_[::4], L_[4::4]): pris.append([nom, [(a[0] - .8, a[1] - .8), (b_[0] + .8, a[1] - .8), (b_[0] + .8, b_[1] + .8), (a[0] - .8, b_[1] + .8)]]) if False else None
    return L_[-1]
# what team U adds or puts in place of the old: solid things only (its yards, quays and landing grounds are floors)
UD = S + "/v25/pret/industrie/"
if os.path.exists(UD + "ajouts.json"):
    for f_ in glob.glob(UD + "*.json"):
        j_ = json.load(open(f_))
        if isinstance(j_, dict) and "assets" in j_:
            for n_, a_ in j_["assets"].items():
                P_ = [p for q in (a_.get("parts") or {}).values() for p in q]
                if P_: AS[n_] = ("", {}, [min(p["mn"][k] for p in P_) for k in range(3)], [max(p["mn"][k] + p["sz"][k] for p in P_) for k in range(3)])
    SOLS = ("cour_", "quai", "heliport", "grue")
    for q in json.load(open(UD + "ajouts.json")):
        if not q["neuf"].startswith(SOLS) and q["neuf"] in AS: pris.append([q["neuf"], boite((q["x"], q["y"], 0, q["tour"], q.get("echelle", 1)), q["neuf"])])
    for q in json.load(open(UD + "remplace.json")):
        o = INST[q["vieux"]][q["i"]]
        if not q["neuf"].startswith(SOLS) and q["neuf"] in AS and q["vieux"].startswith(("hangar", "entrepot", "usine", "caserne", "hall", "manufacture", "depot")): pris.append([q["neuf"], boite((o[0] + q["dx"], o[1] + q["dz"], 0, o[3] + q["tour"], 1), q["neuf"])])
# ---------- 1. playgrounds ----------
for lab, (x, y, a), k in (("Port-Méral, square des Mésanges", (43.6, -288.6, 180), "a"), ("Les Trois-Granges, aire bombardée", (-158, -21, 0), "b")):
    z0, z1, _ = plat(x, y, 15.2, 12.2, a); z = z1 - .02; nettoie(x, y, 15.4, 12.4, a, "sous l'aire de jeux", .8); f = rep(x, y, a)
    for n in ("sol", "jeux", "objets"): met(f"aire_{k}_{n}", x, y, a, lab, z)
    for i, u in enumerate((3.05, 4.55)): met("balancoire_siege" if k == "a" or i == 0 else "balancoire_siege_b", *f(u, 2.4), a, lab, z + 2.27, mobile="balancoire")
    NOTES.append(f"{lab}: pente {z1 - z0:.2f} m, muret de {z1 - z0 + .1:.2f} m au plus bas")
    if k == "a":
        met("tricycle", *f(-.4, -4.6), a + 40, lab, z + .05); met("tricycle", *f(2.6, 4.7), a - 70, lab, z + .05)
    for u, v in ((-8.8, -3.0), (8.6, 3.4)): pose_libre("lampadaire_square", *f(u, v), a, lab, 4, .5, 1.)
    bout = allee(f"allee_aire_{k}", f(2.2, -6.0), (39, -249) if k == "a" else (-166, -52), lab)
    if bout: BOUTS.append((bout, lab))
J_ = ("toboggan", "toboggan_tubes", "tourniquet", "portique")
for n in J_:
    for i in range(len(INST[n])): ote(n, i, "jeu posé seul, sans aire de jeux : remplacé par les deux vraies aires")
# ---------- 2. railway ----------
G = json.load(open(S + "/v25/decors/log/ligne.json")); lab = "Halte de Val-Cendré"; AX, LI = G["axe"], G["ligne"]
for n in ("train_loco", "train_citerne", "train_couvert", "train_plat", "train_caisses", "train_auto"): RE.append(dict(old=n, new=n, how="même nom dans plus_train2 : prend la place tout seul, avec train.js"))
RE.append(dict(old="voie2_1 … voie2_16", new="mêmes noms dans plus_ligne", how="prennent la place tout seuls (mêmes endroits, mêmes hauteurs)"))
for s in range(570, 616): p = LI.get(str(s)); p and nettoie(p[0], p[1], 9.5, 2.2, p[3], "sous le quai de la halte", .1, ("palissade", "telephone", "distributeur", "machine_cafe", "feu_passage")) if s % 2 == 0 else None
for s in range(500, 566): p = AX[str(s)]; nettoie(p[0], p[1], 5.6, 1.4, p[3], "sur la voie de garage", .1, ("feu_passage",))
met("halte_valcendre", *G["halte"][:2], 0, lab, G["halte"][2]); lab = "Voie de garage, km 0,5"; met("voie_garage", *G["garage"][:2], 0, lab, G["garage"][2])
for n, s in (("wagon_voyageurs", 510), ("train_couvert", 523), ("wagon_planches", 535)): p = AX[str(s)]; met(n, p[0], p[1], p[3], lab, p[2])
p = AX["523"]; a = math.radians(p[3]); met("quai_bois", p[0] + 3.25 * math.cos(a), p[1] + 3.25 * math.sin(a), p[3], lab, sol(p[0] + 3.25 * math.cos(a), p[1] + 3.25 * math.sin(a)) * 0 + p[2] + .16)
for s, e in ((494, 1), (640, -1), (250, 1), (690, -1)):
    p = LI[str(s)]; a = math.radians(p[3]); d = 2.95; x, y = p[0] - e * d * math.cos(a) * -1, p[1] + e * d * math.sin(a); met("signal_voie", x, y, p[3] + (0 if e > 0 else 180), "Signal de la ligne", min(sol(x, y), p[2] + .3))
best = None                                                     # the tank wagon off the rails: beside the line, far from the halt and the crossings
for s in range(110, 770, 6):
    p = LI[str(s)]; g = math.radians(p[3])
    if abs(p[0]) < 75 or 60 < p[0] < 215 or min(math.hypot(p[0] - q[0], p[1] - q[1]) for q in PL["rail"]["passages"]) < 22: continue
    for e in (-1, 1):
        for d in (7.2, 8.5, 10, 12):
            x, y, t = p[0] + e * d * math.cos(g), p[1] + e * d * math.sin(g), p[3] + e * 9; P = boite((x, y, 0, t, 1), "citerne_couchee"); Z = [sol(*q) for q in P] + [sol(x, y)]
            if min(rail(*q) for q in P) < 2.7 or min(route(*q) for q in P) < 4.4: continue
            n_ = [q for q in dedans(x, y, 8, 16.5, t, 0) if not q[0].startswith(BIG)]
            if n_: continue
            c = (max(Z) - min(Z)) * 3 + d * .1 + len(dedans(x, y, 8, 16.5, t, 0)) * .3 + abs(sol(x, y) - p[2]) * .4
            if best is None or c < best[0]: best = (c, x, y, t, sum(Z) / len(Z) - .18, max(Z) - min(Z))
if best and best[5] < 1.7: _, x, y, t, z, dz = best; nettoie(x, y, 8, 16.5, t, "sous le wagon renversé", 0); met("citerne_couchee", x, y, t, "Wagon renversé au bord de la voie", z, why="arraché du train par la bombe : couvert de 2,4 m"); NOTES.append(f"wagon renversé en {x:.0f}, {y:.0f}, pente {dz:.2f}")
for s, e in ((545, -1), (582, 1), (655, 1), (240, -1)):
    p = LI[str(s if s % 2 == 0 else s + 1)]; g = math.radians(p[3]); pose_libre("pile_traverses", p[0] + e * 6.4 * math.cos(g), p[1] + e * 6.4 * math.sin(g), p[3] + 90, "Bord de la voie", 5, .5, .8, .3)
# ---------- 3. petrol stations, garage ----------
x, y, z, a = INST["station"][0][:4]; ote("station", 0, "remplacée par la station Corvanne"); lab = "Station Corvanne"; met("station_corvanne", x, y, a, lab, z); f = rep(x, y, a); nettoie(x, y, 22.6, 19.4, a, "sous la station neuve", .2, ("station",))
met("auto_blanche", *f(2.6, -4.55), a + 92, lab, z + .14, "berline laissée portière ouverte, pistolet encore au réservoir", "le conducteur est parti en courant pendant le plein"); met("camionnette", *f(8.4, 7.2), a + 2, lab, z + .13, "fourgonnette de dépannage Corvanne", "garée sur sa place"); met("break_bleu", *f(-8.9, 4.2), a + 176, lab, z + .13, "break familial, coffre chargé de valises", "devant la boutique, prêt à partir")
x, y, z, a = INST["vieille_station"][0][:4]; ote("vieille_station", 0, "remplacée par les Huiles Granval"); lab = "Ancienne station Huiles Granval"; met("vieille_station_granval", x, y, a, lab, z); f = rep(x, y, a); nettoie(x, y, 21, 12, a, "sous la vieille station", .2, ("vieille_station",)); met("auto_calee", *f(-7.6, -2.8), a + 24, lab, z + .11, "vieille berline sur cales, sans roues, rouillée", "abandonnée là depuis des années")
for i, lab in ((1, "Garage Trévanne, route de l'aciérie"), (3, "Garage Trévanne, Rochegrise")):
    x, y, z, a = INST["garage"][i][:4]; ote("garage", i, "remplacé par le garage Trévanne"); met("garage_trevanne", x, y, a, lab, z); f = rep(x, y, a); met("auto_rouge", *f(-.3, .2), a + 90 - 90, lab, z + .14 + 1.75, "petite voiture sans ses deux roues avant", "sur le pont élévateur (posée sur les bras, à 1,75 m)"); met("break_bleu", *f(-4.8, -8.9), a + 3, lab, sol(*f(-4.8, -8.9)), "break à réparer, capot ouvert", "attend devant la porte ouverte"); pose_libre("pan_stationnement", *f(3.6, -7.6), a, lab, 5, .6, .4)
# ---------- 4. streets and roads ----------
E_ = json.load(open(S + "/v25/decors/log/directions.json"))
for q in E_["pose"]:
    l_ = "Carrefour" if q[0].startswith("dir") else "Entrée de village"
    if any(sat(boite((q[1], q[2], 0, q[4], 1), q[0]), B_) for _, B_ in pris): pose_libre(q[0], q[1], q[2], q[4], l_, 10, .6, 1.0, .3)
    else: met(q[0], q[1], q[2], q[4], l_, q[3])
def bord(k, s, e, lat=4.7):
    """The right side of road k at the length s, for who drives in the direction e: place, turn of a sign that faces him."""
    R = ROUTES[k]; d = np.r_[0, np.cumsum(np.hypot(*np.diff(R[:, :2], axis=0).T))]
    if not 2 < s < d[-1] - 2: return None
    p, q0, q1 = [np.array([np.interp(s + o, d, R[:, i]) for i in (0, 1)]) for o in (0, -1.5, 1.5)]; t = (q1 - q0) / np.linalg.norm(q1 - q0) * e; x, y = p + np.array((t[1], -t[0])) * lat; return float(x), float(y), math.degrees(math.atan2(t[1], t[0])) - 90, p
def panneau(n, k, s, e, place, ecart=(0, 3, -3, 6, -6, 9, -9), why=None):
    for o in ecart:
        for lat in (4.7, 5.2, 5.8):
            b = bord(k, s + o, e, lat)
            if not b or route(b[0], b[1]) < 4.35 or (rail(b[0], b[1]) < 4.2): continue
            P = boite((b[0], b[1], 0, b[2], 1), n); Z = [sol(*p) for p in P]
            if max(Z) - min(Z) < .6 and libre(P, (), .3) and not PONT(k, s + o): met(n, b[0], b[1], b[2], place, min(sol(b[0], b[1]), min(Z) + .15), why=why); return True
    return False
def PONT(k, s): R = ROUTES[k]; d = np.r_[0, np.cumsum(np.hypot(*np.diff(R[:, :2], axis=0).T))]; f_ = PL["ponts"][k]; i = min(len(f_) - 1, int(np.searchsorted(d, s))); return bool(f_ and (f_[i] or f_[max(0, i - 2)] or f_[min(len(f_) - 1, i + 2)]))
def pres_route(x, y): best = min(((np.hypot(R[:, 0] - x, R[:, 1] - y).min(), k) for k, R in enumerate(ROUTES))); R = ROUTES[best[1]]; d = np.r_[0, np.cumsum(np.hypot(*np.diff(R[:, :2], axis=0).T))]; return best[1], float(d[np.hypot(R[:, 0] - x, R[:, 1] - y).argmin()]), best[0]
for x, y, *_ in PL["rail"]["passages"]:
    k, s, _ = pres_route(x, y); panneau("pan_train", k, s - 32, 1, "Passage à niveau", why="annonce le passage à niveau"); panneau("pan_train" if x > 0 else "pan_train_tordu", k, s + 32, -1, "Passage à niveau")
def annonce(n, x, y, place, av=38, why=None, deux=True):
    k, s, d = pres_route(x, y)
    if d < 30: a = panneau(n, k, s - av, 1, place, why=why); b = deux and panneau(n, k, s + av, -1, place, why=why); return a or b
annonce("pan_essence", 62, -13, "Route de la station", 42, "station Corvanne à 40 m"); annonce("pan_essence", 62, -13, "Route de la station", 24, None, False)
for q in INST["mairie_ecole"]: annonce("pan_ecole", q[0], q[1], "École", 30); annonce("pan_pieton", q[0], q[1], "École", 12)
for n, x, y in PL["noms"]:
    k, s, d = pres_route(x, y)
    if d > 25: continue
    if n in ("CLERVALLON", "PORT-MÉRAL", "BLANCHECOMBE", "RIVEVERTE", "L’ANSE-GRISE", "LES TROIS-GRANGES"): panneau("pan_vit30", k, s - 44, 1, n.title(), why="début de zone 30"); panneau("pan_vit30", k, s + 44, -1, n.title())
    if n in ("CLERVALLON", "PORT-MÉRAL", "BLANCHECOMBE"): panneau("pan_parking", k, s + 10, 1, n.title()); panneau("pan_pieton", k, s - 8, 1, n.title())
    if n in ("CAMP VALTOUR", "RADAR DU GRAND-DUC", "BATTERIE DU CAP"): panneau("pan_militaire", k, s - 36, 1, n.title()); panneau("pan_militaire", k, s + 36, -1, n.title()); panneau("pan_interdit", k, s - 26, 1, n.title())
    if n in ("BLANCHECOMBE",): panneau("pan_glisse", k, s - 66, 1, n.title(), why="neige")
    if n in ("CARRIÈRE DE ROCHEGRISE", "ACIÉRIE CORVANNE"): panneau("pan_danger", k, s - 40, 1, n.title()); panneau("pan_travaux", k, s + 40, -1, n.title())
    if n in ("LES TROIS-GRANGES", "SCIERIE DE BOIS-DORÉ"): panneau("pan_tracteur", k, s - 58, 1, n.title())
    if n == "BARRAGE DE MALRIVE": panneau("pan_poids", k, s - 60, 1, n.title(), why="la route passe sur le barrage"); panneau("pan_poids", k, s + 60, -1, n.title())
for (bx, by), lab in BOUTS: annonce("pan_ecole", bx, by, lab, 26, "des enfants sortent de l'aire de jeux")
nb = dict(virage=0, pente=0, pierres=0, cerf=0); arb = np.array([q[:2] for n in ("sapin", "arbre_a", "arbre_b") for q in INST[n]])
for k, R in enumerate(ROUTES):                                   # bends, slopes, falling stones, deer: read on the ground itself
    d = np.r_[0, np.cumsum(np.hypot(*np.diff(R[:, :2], axis=0).T))]; der = -99
    for s in np.arange(18, d[-1] - 18, 6):
        g = lambda o: np.array([np.interp(s + o, d, R[:, i]) for i in (0, 1, 2)]); a, c, e = g(-12), g(0), g(12); u, v = c[:2] - a[:2], e[:2] - c[:2]; ang = abs((math.degrees(math.atan2(v[1], v[0]) - math.atan2(u[1], u[0])) + 180) % 360 - 180); pe = abs(e[2] - a[2]) / 24; n_ = np.array((-(e - a)[1], (e - a)[0])) / max(np.hypot(*(e - a)[:2]), .1); mur = max(sol(*(c[:2] + n_ * o)) - c[2] for o in (9, -9)); bois = int((np.hypot(arb[:, 0] - c[0], arb[:, 1] - c[1]) < 24).sum())
        if s - der < 70: continue
        if ang > 48 and nb["virage"] < 9 and panneau("pan_virage", k, s - 24, 1, "Route"): nb["virage"] += 1; der = s
        elif pe > .115 and nb["pente"] < 6 and panneau("pan_pente", k, s, 1, "Route"): nb["pente"] += 1; der = s
        elif mur > 5.5 and nb["pierres"] < 5 and panneau("pan_pierres", k, s, 1, "Route"): nb["pierres"] += 1; der = s
        elif bois > 26 and nb["cerf"] < 5 and panneau("pan_cerf", k, s, 1, "Forêt"): nb["cerf"] += 1; der = s
for i, q in enumerate(E_["pose"][:29:4]): k, s, d = pres_route(q[1], q[2]); panneau("pan_arret", k, s - 9, 1, "Carrefour", why="on doit céder le passage")
for i, q in enumerate(INST["lampadaire"]): ote("lampadaire", i, "vieux lampadaire sans détail"); met("lampadaire_route", q[0], q[1], q[3], "Route, quai, base", q[2]); RE.append(dict(old="lampadaire", index=i, new="lampadaire_route"))
for i, q in enumerate(INST["reverbere"]):
    if 4 <= i < 6 or 6 <= i < 9: n, t = "lampadaire_square", q[3]
    elif i < 4: n, t = "lampadaire_square", q[3]
    else: n, t = "lampadaire_rue", q[3] + 180
    ote("reverbere", i, "s'allume enfin au crépuscule"); met(n, q[0], q[1], t, "Rue", q[2])
for i, q in enumerate(INST["abribus_bleu"]):
    k, s, d = pres_route(q[0], q[1]); R = ROUTES[k]; j = np.hypot(R[:, 0] - q[0], R[:, 1] - q[1]).argmin(); t = math.degrees(math.atan2(R[j, 1] - q[1], R[j, 0] - q[0])) + 90; ote("abribus_bleu", i, "remplacé par l'abribus de la ville, tourné vers la route"); met("abribus_valcendre", q[0], q[1], t, "Arrêt de bus, ligne 4", q[2]); annonce("pan_bus", q[0], q[1], "Arrêt de bus", 14, None, False) if i % 2 else None
for i, q in enumerate(INST["cabine_tel"]): ote("cabine_tel", i, "remplacée"); met("cabine_valcendre", q[0], q[1], q[3], "Cabine", q[2])
for i, (q, n) in enumerate(zip([INST["feu_passage"][0]], ["feu_panne"])): pass
# lights out of order where the two big roads of Clervallon meet
E0 = [q for q in E_["pose"] if q[0] in ("dir_12", "dir_25", "dir_28", "dir_3")]
for i, q in enumerate(E0): k, s, d = pres_route(q[1], q[2]); panneau("feu_casse" if i == 1 else "feu_panne", k, s + 7 * (-1) ** i, (-1) ** i, "Clervallon", why="carrefour, courant coupé")
# ---------- 5. small places ----------
lab = "Marché de Clervallon, arrêté net"; cx, cy, a = 158, 95, 29; f = rep(cx, cy, a); mk = []
for n in ("etal_a", "etal_b", "etal_c"): q = INST[n][0]; ote(n, 0, "étal remplacé"); met({"etal_a": "etal_fruits", "etal_b": "etal_fromages", "etal_c": "etal_miel"}[n], q[0], q[1], q[3], lab, sol(q[0], q[1]) + .02)
for n, u, v, t in (("etal_tombe", -8.5, 2.5, 80), ("etal_renverse", -4.5, 4.5, 20), ("etal_fruits", 6.5, 6.5, 185), ("etal_miel", 9.5, 1.0, 95), ("fontaine_valcendre", 1.0, 1.0, 0), ("guirlande", 0, 5.5, 5), ("tableau_avis", -11.5, -6, 90), ("banc_ville", 4, -4, 180), ("banc_ville", -2.5, -4.5, 180), ("bac_ville", 7, -5.5, 0), ("bac_ville", -6, -6, 0), ("borne_incendie", 11, -9, 0), ("poubelle_ville", 2.5, -6, 0)): pose_libre(n, *f(u, v), a + t, lab, 9, .32 if n.startswith(("etal", "guir", "font")) else .16, .3, .5, angles=(0, 15, -15, 40))
met("camionnette", *f(-12.5, 6.0), a + 85, lab, None, "fourgon de marchand ouvert à l'arrière, marchise sortie", "le marchand déballait") if libre(boite((*f(-12.5, 6.0), 0, a + 85, 1), "camionnette")) else None
lab = "Stade des Tilleuls, Vieux-Malrive"; cx, cy, a = -250, 327, 45; f = rep(cx, cy, a); nettoie(cx, cy, 24, 15, a, "sur le terrain de sport", .6); met("stade_lignes", cx, cy, 0, lab, sol(cx, cy))
for n, u, v, t in (("but_filet", -10.6, 0, 90), ("but_filet_troue", 10.6, 0, -90), ("gradin", 0, -9.6, 180), ("tableau_score", 7.5, 8.6, 0), ("banc_ville", -4.5, 8.4, 0), ("banc_ville_casse", 2.0, 8.4, 0), ("lampadaire_route", -12.6, 8.4, -45), ("lampadaire_route", 12.8, -8.6, 135), ("sacs_bas", 4.5, 3.0, 70)): pose_libre(n, *f(u, v), a + t, lab, 3.5, .9, .6, .2, angles=(0,))
for u in (-10.6, 10.6):
    for v in (-6.6, 6.6): met("piquet_corner", *f(u, v), a + 30, lab)
lab = "Camp de réfugiés, L'Anse-Grise"; cx, cy, a = -19, -297, 60; f = rep(cx, cy, a)
for i, q in enumerate([]): pass
for n, u, v, t in (("tente_accueil", 0, 1, 0), ("cuisine_camp", 7, -2, 90), ("point_eau", -6.5, -4, 0), ("tente_olive", -8, 3, 20), ("tente_bleue", 7, 6, -20), ("tente_ocre", -3, 9.5, 95), ("linge_camp", 3, 10, 10), ("panneau_refuge", 0, -7.5, 0), ("caisse", 5, -6, 10), ("wagon", 0, 0, 0), ("lampadaire_square", -3.8, -6.5, 0), ("sacs_bas", 9, -8, 30)):
    if n in AS: pose_libre(n, *f(u, v), a + t, lab, 13, .5 if n != "tente_accueil" else .75, .8, .5, angles=(0, 20, -20, 45, 90))
lab = "Potager des Trois-Granges"; cx, cy, a = -189, -34, 135; f = rep(cx, cy, a); nettoie(cx, cy, 13.4, 12.4, a, "dans le potager", .3)
for n, u, v, t in (("rang_choux", -3.2, 4.2, 0), ("rang_poireaux", -3.2, 2.4, 0), ("rang_tomates", -3.2, .5, 0), ("rang_haricots", -3.2, -1.7, 0), ("serre_jardin", 3.6, 1.0, 0), ("composteur", -5.4, -4.6, 0), ("tonneau_eau", 1.2, 4.6, 0), ("outils_jardin", .2, -4.0, 0), ("epouvantail", -.1, 1.4, 10)): z = [sol(*p) for p in boite((*f(u, v), 0, a + t, 1), n)]; met(n, *f(u, v), a + t, lab, sum(sorted(z)[:3]) / 3 + (.05 if n.startswith("rang") else 0))
for i in range(6):
    for v in (-6.1, 6.1):
        if (i, v) in ((2, -6.1), (4, 6.1)): continue
        met("cloture_potager", *f(-5.4 + i * 2.06, v), a, lab)
for i in range(6):
    for u in (-6.5, 6.8):
        if (i, u) == (3, 6.8): continue
        met("cloture_potager", *f(u, -5.1 + i * 2.04), a + 90, lab)
lab = "Poste de contrôle détruit, route du camp Valtour"; best = None
for k, R in enumerate(ROUTES):
    d = np.r_[0, np.cumsum(np.hypot(*np.diff(R[:, :2], axis=0).T))]
    for s in np.arange(20, d[-1] - 20, 4):
        b = bord(k, s, 1, 5.6); x, y, t, p = b; D_ = math.hypot(p[0] + 262, p[1] + 190)
        if D_ > 110 or PONT(k, s): continue
        Z = [sol(*rep(p[0], p[1], t)(u, v)) for u in (-8.5, -5.5, 0, 5.5, 8.5) for v in (-6, 0, 6)]; dz = max(Z) - min(Z); n_ = len([1 for q in dedans(p[0], p[1], 18, 13, t) if not q[0].startswith(BIG)]); c = D_ * .02 + dz * 4 + n_ * 2
        if min(segd(Q, *p) for j, Q in enumerate(ROUTES) if j != k) < 14: continue
        if best is None or c < best[0]: best = (c, float(p[0]), float(p[1]), t, dz, n_)
_, cx, cy, a, dz, n_ = best; NOTES.append(f"poste de contrôle en {cx:.0f}, {cy:.0f}, pente {dz:.2f}, objets {n_}"); f = rep(cx, cy, a)
for n, u, v, t, bordure in (("guerite", 5.9, 1.0, 90, 0), ("barriere_levante", 4.7, -1.2, 180, 1), ("sacs_angle", 6.6, -3.8, 0, 0), ("sacs_haut", -5.8, 1.5, 95, 0), ("sacs_bas", -5.6, -3.5, 90, 0), ("bloc_beton", -2.4, 5.0, 20, 1), ("bloc_beton", 2.4, -7.0, -12, 1), ("bloc_beton", -2.5, -10.5, 6, 1), ("herse", 4.9, 7.5, 80, 1), ("barriere_chantier", 5.0, 9.5, 180, 0), ("feu_panne", 9, 9, 0, 0)):
    P = boite((*f(u, v), 0, a + t, 1), n)
    if n == "feu_panne": continue
    if libre(P, (), .05) or bordure: Z = [sol(*p) for p in P]; met(n, *f(u, v), a + t, lab, max(sol(*f(u, v)), sum(Z) / 4) + (.03 if bordure else 0))
    else: pose_libre(n, *f(u, v), a + t, lab, 5, .6, .2, .2)
met("auto_brulee", *f(1.9, 3.4), a + 24, lab, sol(*f(1.9, 3.4)) + .04, "berline brûlée, portières ouvertes", "a forcé le barrage ; laisse 3 m de passage à gauche"); met("pan_arret", *f(4.8, -14), a, lab)
# ---------- 6. cars that have a reason to be there ----------
lab = "Accident au carrefour"
q = [q for q in E_["pose"] if q[0] == "dir_12"][0]; k, s, _ = pres_route(q[1], q[2]); b = bord(k, s + 12, 1, 3.9); met("auto_bleue", b[0], b[1], b[2] + 62, lab, None, "voiture encastrée contre un poteau, avant plié", "les feux étaient en panne") if libre(boite((b[0], b[1], 0, b[2] + 62, 1), "auto_bleue")) else None
json.dump(ALLEES, open(S + "/v25/decors/log/allees.json", "w")); json.dump({"map": "Montambre (placements_2.json)", "unites": "x est, y nord, z altitude du sol en mètres, turn en degrés comme `inst`", "poser": L, "oter": OT, "remplacer": RE, "notes": NOTES}, open(S + "/v25/decors/pose.json.tmp", "w"), ensure_ascii=False, indent=0); os.replace(S + "/v25/decors/pose.json.tmp", S + "/v25/decors/pose.json")
from collections import Counter; print(len(L), "à poser,", len(OT), "à ôter"); print(Counter(q["place"] for q in L)); print(Counter(q["thing"] for q in L if q["thing"].startswith("pan_"))); print("\n".join(NOTES)); print([q["thing"] for q in L if q["thing"] not in AS])
