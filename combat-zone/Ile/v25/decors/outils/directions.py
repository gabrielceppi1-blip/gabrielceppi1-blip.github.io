"""Where the roads go: true distances along them, places for the finger posts and for the boards at the entrance of the villages."""
from carte import *
import heapq
N = []; ED = {}
for r in ROUTES:
    b0 = len(N)
    for i, p in enumerate(r): N.append(p); ED.setdefault(len(N) - 1, [])
    for i in range(len(r) - 1): l = float(np.linalg.norm(r[i + 1] - r[i])); ED[b0 + i].append((b0 + i + 1, l)); ED[b0 + i + 1].append((b0 + i, l))
N = np.array(N); own = np.concatenate([[k] * len(r) for k, r in enumerate(ROUTES)]); ends = []
k = 0
for r in ROUTES: ends += [k, k + len(r) - 1]; k += len(r)
JN = []
for e in ends:
    d = np.hypot(N[:, 0] - N[e, 0], N[:, 1] - N[e, 1]) + 9 * (np.abs(N[:, 2] - N[e, 2]) > 2.5) + 999 * (own == own[e]); j = int(d.argmin())
    if d[j] < 9: l = float(d[j]); ED[e].append((j, l)); ED[j].append((e, l)); JN.append((e, j))
for a in range(0, len(N), 1):                                   # roads that cross
    pass
for i in range(len(ROUTES)):
    for j in range(i + 1, len(ROUTES)):
        A, B = np.where(own == i)[0], np.where(own == j)[0]; D_ = np.hypot(N[A][:, None, 0] - N[B][None, :, 0], N[A][:, None, 1] - N[B][None, :, 1]) + 99 * (np.abs(N[A][:, None, 2] - N[B][None, :, 2]) > 2); q = np.unravel_index(D_.argmin(), D_.shape)
        if D_[q] < 2.2: a, b = int(A[q[0]]), int(B[q[1]]); ED[a].append((b, float(D_[q]))); ED[b].append((a, float(D_[q]))); JN.append((a, b))
def chemins(s):
    Q, D_, P = [(0, s)], {s: 0}, {}
    while Q:
        d, a = heapq.heappop(Q)
        if d > D_[a]: continue
        for b, l in ED[a]:
            if d + l < D_.get(b, 1e9): D_[b] = d + l; P[b] = a; heapq.heappush(Q, (d + l, b))
    return D_, P
LX = {n: int(np.hypot(N[:, 0] - x, N[:, 1] - y).argmin()) for n, x, y in PL["noms"]}
JOLI = dict(zip([n for n, *_ in PL["noms"]], ["Port-Méral", "Aciérie Corvanne", "Batterie du Cap", "L’Anse-Grise", "Camp Valtour", "Scierie de Bois-Doré", "Les Trois-Granges", "Viaduc des Brumes", "Chapelle Saint-Elme", "Riveverte", "Barrage de Malrive", "Vieux-Malrive", "Blanchecombe", "Radar du Grand-Duc", "Manoir des Hautbois", "Clervallon", "Carrière de Rochegrise"]))
pts = []
for a, b in JN:
    p = N[a][:2]
    if all(np.hypot(*(p - q)) > 24 for q, *_ in pts): pts.append((p, a))
print(len(pts), "carrefours")
def place(p, r0=5.2, r1=9.5, libre=1.6):
    best = None
    for rr in np.arange(r0, r1, .6):
        for t in np.arange(0, 6.28, .2):
            x, y = p[0] + rr * math.cos(t), p[1] + rr * math.sin(t); d = route(x, y)
            if not 4.5 < d < 6.6 or rail(x, y) < 5 or pres(x, y, libre + .4, True): continue
            z = [sol(x + u, y + v) for u in (-1, 0, 1) for v in (-1, 0, 1)]
            if max(z) - min(z) > .55: continue
            q = rr + 3 * (max(z) - min(z))
            if best is None or q < best[0]: best = (q, round(x, 2), round(y, 2), round(sol(x, y), 3))
    return best and best[1:]
OUT = dict(dir={}, entrees={}, pose=[])
for i, (p, a) in enumerate(pts):
    D_, P = chemins(a); L = []
    for n, k in LX.items():
        if k not in D_ or D_[k] < 45: continue
        c = k; way = [k]
        while c != a and c in P: c = P[c]; way.append(c)
        w = next((N[q] for q in way[::-1] if np.hypot(*(N[q][:2] - p)) > 9), N[way[0]]); L.append((D_[k], n, math.degrees(math.atan2(w[1] - p[1], w[0] - p[0]))))
    L.sort(); q = place(p)
    if not q or len(L) < 2: continue
    S_ = []
    for d, n, g in L:                                             # at most two in the same direction, four in all
        if sum(abs((g - h + 180) % 360 - 180) < 30 for _, _, h in S_) < 2 and len(S_) < 4: S_.append((JOLI[n], f"{round(d / 50) * 50} m" if d < 950 else f"{d / 1000:.1f} km".replace(".", ","), round(g, 1)))
    k = f"dir_{len(OUT['dir']) + 1}"; OUT["dir"][k] = S_; OUT["pose"].append([k, *q, 0]); 0
for n, x, y in PL["noms"]:                                       # one or two boards for each place, on the right of who arrives, 45 to 70 m before the middle
    k = LX[n]; D_, P = chemins(k); done = []
    for s in sorted(D_, key=D_.get):
        if not 48 < D_[s] < 75 or any(np.hypot(*(N[s][:2] - q)) < 45 for q in done) or len(done) == 2 or n in ("VIADUC DES BRUMES", "CARRIÈRE DE ROCHEGRISE", "BARRAGE DE MALRIVE"): continue
        t = (N[P[s]] - N[s])[:2]; l = np.linalg.norm(t)
        if l < .3: continue
        t = t / l; r_ = np.array((t[1], -t[0]))
        for lat in (4.9, 5.3, 5.8):
            q = N[s][:2] + r_ * lat; z = [sol(q[0] + u, q[1] + v) for u in (-1, 0, 1) for v in (-1, 0, 1)]
            if route(*q) > 4.4 and max(z) - min(z) < .7 and not pres(*q, 1.9, True) and rail(*q) > 5:
                g = math.degrees(math.atan2(t[1], t[0])) - 90; m = "entree_" + "".join(c for c in __import__("unicodedata").normalize("NFD", JOLI[n].lower()) if c.isalpha() and ord(c) < 128); OUT["entrees"][m] = JOLI[n]; OUT["pose"].append([m, round(float(q[0]), 2), round(float(q[1]), 2), round(sol(*q), 3), round(g, 1)]); done.append(N[s][:2]); break
print(len(OUT["dir"]), "poteaux,", len(OUT["entrees"]), "entrées", list(OUT["entrees"].values())); json.dump(OUT, open(S + "/v25/decors/log/directions.json", "w"), ensure_ascii=False)
