import sys; sys.path.insert(0, "/tmp/claude-0/s/676820219990/scratchpad/v18/outils")
from maisons import *
def adoucit(kind, R=.8, part=.5, suie=None, fond=None):
    """After fini(): the light of the walls has no black spot any more where a frame, a shutter or a piece of furniture touches them."""
    f = f"{PACK}/{kind}"; j = json.load(open(f + ".json")); b = np.fromfile(f + ".bin", np.uint8); L = [p for p in j["assets"][kind]["parts"].get("abri", []) if "k" in p]
    if not L: return
    P = np.concatenate([b[p["p"]:p["p"] + p["n"] * 8].view(np.uint16).reshape(-1, 4)[:, :3] / 65535. * np.array(p["sz"]) + np.array(p["mn"]) for p in L]); N = np.concatenate([b[p["r"]:p["r"] + p["n"] * 4].view(np.int8).reshape(-1, 4)[:, :3] / 127. for p in L]); K = np.concatenate([b[p["k"]:p["k"] + p["n"] * 4].reshape(-1, 4)[:, :3] for p in L]).astype(float); l = (K / 255.) ** 2; g = l.max(1); new = l.copy()
    c = np.floor(P / R).astype(int); cells = {}
    for i, q in enumerate(map(tuple, c)): cells.setdefault(q, []).append(i)
    for q, I in cells.items():
        J = np.array([i for d in np.ndindex(3, 3, 3) for i in cells.get((q[0] + d[0] - 1, q[1] + d[1] - 1, q[2] + d[2] - 1), ())])
        for i in I:
            w = J[(((P[J] - P[i]) ** 2).sum(1) < R * R) & (N[J] @ N[i] > .8)]
            if len(w) > 3: t = np.percentile(g[w], 75) * part; t > g[i] and new.__setitem__(i, l[w].mean(0) / max(l[w].mean(0).max(), 1e-6) * t)
    if fond is not None: new = new + np.array(fond)
    if suie: new = new * suie(P, N)[:, None]
    K = (np.sqrt(np.clip(new, 0, 1)) * 255).round().astype(np.uint8); o = 0
    for p in L: v = b[p["k"]:p["k"] + p["n"] * 4].reshape(-1, 4); v[:, :3] = K[o:o + p["n"]]; o += p["n"]
    g = j["assets"][kind].get("garni")
    if suie and g and g["k"] >= 0:                         # the furniture too
        P = np.concatenate([q for it in g["l"] for _, q, _, _ in pose(it)]); v = b[g["k"]:g["k"] + len(P) * 3].reshape(-1, 3); l = (v / 255.) ** 2 + (np.array(fond) if fond is not None else 0); v[:] = (np.sqrt(np.clip(l * suie(P, None)[:, None], 0, 1)) * 255).round().astype(np.uint8)
    b.tofile(f + ".bin")
def decoupe(M, grand=.5):
    """Before M.abrite(): the big faces that run through several rooms (floors, ceilings, walls) are cut along the rooms, so that none stays in the light of the outside."""
    for k in [k for k in M.L if k[0] == "near" and not k[1].startswith(("Vitrage", "Feuilles"))]:
        T = M.L[k]; P = T[..., :3]; e = np.max([np.linalg.norm(P[:, i] - P[:, (i + 1) % 3], axis=1) for i in range(3)], 0); S_ = T[e > grand]
        if not len(S_): continue
        for r in M.rooms: a, b = clip(S_, (r["x0"] - .04, r["y0"] - .04, r["z"] - .05), (r["x1"] + .04, r["y1"] + .04, r["z"] + r["h"] + .05)); S_ = np.concatenate([a, b])
        M.L[k] = np.concatenate([T[e <= grand], S_])
def abrite(M, maille=.9):
    decoupe(M); M.abrite(maille=maille)
    for k in [k for k in M.L if k[0] == "abri"]:                          # normals of the model that look away from their own face make a black light
        T = M.L[k]; n = np.cross(T[:, 1, :3] - T[:, 0, :3], T[:, 2, :3] - T[:, 0, :3]); n /= np.maximum(np.linalg.norm(n, axis=1, keepdims=True), 1e-9); bad = (T[..., 3:6].mean(1) * n).sum(1) < .3; T[bad, :, 3:6] = n[bad][:, None]
def habille(M, r, mur=None, sol=None, plafond=None, quoi="."):
    """After abrite(): new clothes for the walls, floor and ceiling of a room of a ready-made model (quoi: which of its materials)."""
    for k in [k for k in M.L if k[0] == "abri" and re.search(quoi, k[1])]:
        T = M.L[k]; n = np.cross(T[:, 1, :3] - T[:, 0, :3], T[:, 2, :3] - T[:, 0, :3]); n /= np.maximum(np.linalg.norm(n, axis=1, keepdims=True), 1e-9); q = T[..., :3].mean(1) + n * .05; done = np.zeros(len(T), bool)
        ins = (q[:, 0] > r["x0"] - .03) & (q[:, 0] < r["x1"] + .03) & (q[:, 1] > r["y0"] - .03) & (q[:, 1] < r["y1"] + .03) & (q[:, 2] > r["z"] - .03) & (q[:, 2] < r["z"] + r["h"] + .05)
        for sel, m in ((np.abs(n[:, 2]) < .35, mur), (n[:, 2] > .7, sol), (n[:, 2] < -.7, plafond)):
            g = ins & sel & ~done
            if not m or m == k[1] or not g.any(): continue
            X = T[g].copy(); P = X[..., :3]; nn = n[g]; f = metres(m)
            if m == mur: u = np.stack([-nn[:, 1], nn[:, 0], 0 * nn[:, 0]], 1); u /= np.maximum(np.linalg.norm(u, axis=1, keepdims=True), 1e-9); X[..., 6] = (P * u[:, None]).sum(2) / f; X[..., 7] = -P[..., 2] / f
            else: X[..., 6] = P[..., 0] / f; X[..., 7] = -P[..., 1] / f
            X[..., 3:6] = nn[:, None]; M.tri("abri", m, X); done |= g
        M.L[k] = T[~done]
def objet(M, n, x, y, a=0, z=0., s=1., col=True, garde=None):
    """A thing of the game's own packs (not of the furniture sheet) placed in the last room said."""
    A, _, b = source(n); an = math.radians(a); at = np.array([x, y, M.r["z"] + z]); s = np.array([s, s, s] if np.isscalar(s) else s); Q = []
    for p in A["parts"]["near"]:
        if garde and not re.search(garde, p["m"]): continue
        T = corners(p, b); T[..., :3] = turn(T[..., :3] * s, an) + at; T[..., 3:6] = turn(T[..., 3:6], an); M.tri("meuble", p["m"], T); Q.append(turn((T[..., :3] - at).reshape(-1, 3), -an))
    Q = np.concatenate(Q); lo, hi = Q.min(0), Q.max(0); C = turn(((lo + hi) / 2)[None], an)[0] + at; w, d = (hi - lo)[:2] / 2; M.hulls.append((C[0], C[1], w, d, an, at[2] + lo[2], at[2] + hi[2], n, bool(col)))
    if col:
        q = [np.array([C[0], C[1], 0]) + turn(np.array([i * w * .94, k * d * .94, 0.]), an) for i, k in ((-1, -1), (1, -1), (1, 1), (-1, 1))]; up = np.array([0, 0, 1.]); u, v = at[2] + lo[2] + .03, at[2] + hi[2]
        for i in range(4): M.poly([q[i] + up * u, q[(i + 1) % 4] + up * u, q[(i + 1) % 4] + up * v, q[i] + up * v], "Noir", "", True)
        M.poly([p + up * v for p in q], "Noir", "", True)
def tombe(M, n, x, y, z=0., a=0, axe=0, t=90, s=1., col=True):
    """A piece of furniture that has fallen: t degrees round its own axis 0 (x) or 1 (y), then turned by a, its lowest point at z."""
    A, b, _ = pieces(); w, an = math.radians(t), math.radians(a); L = [(p["m"], corners(p, b)) for p in A["d_" + n]["parts"]["near"]]
    def tourne(V):
        q = V.copy(); i, j = (1, 2) if axe == 0 else (2, 0); q[..., i] = V[..., i] * math.cos(w) - V[..., j] * math.sin(w); q[..., j] = V[..., i] * math.sin(w) + V[..., j] * math.cos(w); return turn(q, an)
    for _, T in L: T[..., :3] = tourne(T[..., :3] * s); T[..., 3:6] = tourne(T[..., 3:6])
    Q = np.concatenate([T[..., :3].reshape(-1, 3) for _, T in L]); lo, hi = Q.min(0), Q.max(0); at = np.array([x - (lo[0] + hi[0]) / 2, y - (lo[1] + hi[1]) / 2, M.r["z"] + z - lo[2]])
    for m, T in L: T[..., :3] += at; M.tri("meuble", m, T)
    lo, hi = lo + at, hi + at; M.hulls.append(((lo[0] + hi[0]) / 2, (lo[1] + hi[1]) / 2, (hi[0] - lo[0]) / 2, (hi[1] - lo[1]) / 2, 0., lo[2], hi[2], n, bool(col))); col and M.box(lo + (.05, .05, 0), hi - (.05, .05, .02), "Noir", "snwet", "", True)
def vraie(M, side, x, c, w, h, z, e=.10, dp=.03, col=None, prof=.16, garde=None, **k):
    """The closed leaf that the model shows in a hole of its wall becomes the leaf that turns. garde: materials that belong to the leaf."""
    F = M.local(side, c); A, B = F(x - w / 2, -prof, z + .006), F(x + w / 2, prof, z + h); lo, hi = np.minimum(A, B), np.maximum(A, B); got = {}
    for q in [q for q in M.L if q[0] == "near" and (garde is None or re.search(garde, q[1]))]: M.L[q], i = clip(M.L[q], lo, hi); len(i) and got.__setitem__(q, i)
    M.col = clip(M.col, *(col or (lo, hi)))[0]; M.porte_la(side, x, c, w, h, z, e=e, dp=dp, vieille=False, **k); n = f"porte_{M.kind}_{len(M.portes) - 1}"; q = M.portes[-1]; q["w"] = round(w - .006, 3); M.assets[n] = M.feuille("sienne", w - .006, h - .014, .045, None, got, (side, c, x - w / 2, z, w, h), 1)
def cache(M, x, y, z): M.poly([(x, y, z), (x + .2, y, z), (x + .2, y + .2, z), (x, y + .2, z)], "Plafond", "in", col=False)      # one small hidden face: without a baked face the light is not made
# A log house after the fire: soot on the walls, a hole burnt through the ceiling, black beams and ash on the floor, iron that did not burn; somebody camped there since.
M = Maison('maison_brulee', garder=True); Z = .57; rng = np.random.default_rng(5)
matiere("Bois brule", MATS["Planches de mur"][0], MATS["Planches de mur"][1], [.16, .14, .13], .95, 1.6); matiere("Cendre", MATS["Mur use"][0], MATS["Mur use"][1], [.20, .19, .18], 1., 1.8)
for i in range(9): x0 = -.22 + .17 * i; M.ote((x0, .55 + rng.uniform(0, .75), 3.54), (x0 + .17, 2.35 + rng.uniform(-.5, .5), 3.80))          # board after board
ves = M.espace(-2.62, -4.55, 1.62, -2.46, Z, 2.95, nom='entrée')
gra = M.espace(-.64, -2.19, 1.65, 4.20, Z, 3.04, nom='grande pièce')
ch1 = M.espace(-2.68, -2.19, -.73, .93, Z, 3.04, nom='chambre brûlée')
ch2 = M.espace(-2.68, 1.03, -.73, 4.20, Z, 3.04, nom='campement')
M.abrite(maille=.8)
M.porte_la('s', .47, -4.66, .86, 2.26, .60, style='planches', bois='Planches grises', e=.12, dp=.05, vieille=False, seuil='Planches grises')
def poutre(a, b, r=.075): M.bar(a, b, r, 'Bois brule', 'meuble', False)
# ---- what fell from the ceiling, in the big room
poutre((1.45, 2.75, Z + .02), (.15, .85, 3.5), .085); poutre((.05, 2.65, Z + .06), (1.35, 1.35, Z + .62), .07); poutre((-.35, 1.35, Z + .06), (1.45, 1.75, Z + .10), .065); poutre((.25, .75, Z + .05), (.55, 2.45, Z + .28), .05); poutre((1.05, .35, Z + .05), (1.45, 1.95, Z + .05), .055)
for i in range(34): x, y, a = rng.uniform(-.3, 1.4), rng.uniform(.4, 3.0), rng.uniform(0, 3.1); l = rng.uniform(.15, .45); M.bar((x, y, Z + .03 + rng.uniform(0, .06)), (x + math.cos(a) * l, y + math.sin(a) * l, Z + .03 + rng.uniform(0, .12)), rng.uniform(.012, .03), 'Bois brule', 'meuble')
M.r = gra; M.extra.append(fan([np.array([*p, 0, 0, 1, 0, 0]) for p in ((.3, 1.1, Z + .18), (1.45, 1.1, Z + .18), (1.45, 2.4, Z + .18), (.3, 2.4, Z + .18))])); M.hulls.append((.65, 1.75, .85, .9, 0., Z, Z + .6, 'poutres', True))

M.au_mur('gaziniere', 'e', -.75); M.lampe('lanterne', 1.30, -.72, z=.88); M.au_mur('buffet_b', 'e', -1.65, s=.95); tombe(M, 'chaise_c', .85, 3.55, 0, 35, 0, 90); tombe(M, 'table_f', .75, .02, 0, 80, 1, 97, s=.9); M.au_mur('poele', 'n', 1.2, e=.08)
# ---- the room of the iron bed
M.r = ch1
M.meuble('lit_fer', -2.15, -1.12, 180, s=.96); tombe(M, 'chevet_a', -1.05, .55, 0, 20, 0, -90); M.au_mur('chevet_a', 's', -1.35); poutre((-1.35, .75, Z + .05), (-2.62, .15, 1.95), .06); tombe(M, 'miroir', -1.15, -1.55, 0, 60, 0, 88, col=False)
# ---- somebody slept here since
M.r = ch2
M.box((-2.55, 1.30, Z + .005), (-1.72, 3.15, Z + .075), 'Rideau lin', 'snwet', 'meuble', False, k=.5); M.box((-2.50, 1.32, Z + .075), (-1.78, 1.70, Z + .15), 'Rideau lin', 'snwet', 'meuble', False, k=.5); M.box((-2.57, 2.05, Z + .076), (-1.66, 3.17, Z + .10), 'Finale lit toile', 'snwet', 'meuble', False)
M.meuble('caisse_a', -1.15, 1.55, 100); M.lampe('lanterne', -1.15, 1.45, z=.34); M.meuble('conserves', -1.15, 1.75, 40, z=.34, s=1.3, col=False); objet(M, 'detritus', -1.35, 2.55, 40, s=.8, col=False); M.meuble('bidon', -1.0, 2.25, 200); M.au_mur('caisse_mil', 'n', -2.0, s=.6)
# ---- the entrance
M.r = ves; M.au_mur('tonneau', 'w', -3.05, s=.95); M.au_mur('banc', 'n', -1.45, e=.05); M.au_mur('seau', 'e', -2.95); poutre((-2.45, -4.35, Z + .06), (-1.0, -4.3, Z + .06), .07); poutre((-2.4, -4.25, Z + .18), (-.9, -4.42, Z + .17), .06); M.au_mur('bidon', 'e', -3.6); M.lampe('lanterne', -1.75, -2.75, z=.52)
cache(M, -2, 0, 3.3 + .34); M.fini(lum=32)
def bruit(P, s): return .5 + .25 * (np.sin(P[:, 0] * 2.1 * s + 1.3 * np.sin(P[:, 1] * 1.7 * s)) + np.sin(P[:, 1] * 1.9 * s + 2.1 + 1.1 * np.sin(P[:, 2] * 2.3 * s + P[:, 0] * s)))
def suie(P, N):
    """Smoke climbs: black under the ceiling, lighter at the foot of the walls; everything is blacker where the fire was."""
    feu = np.exp(-(((P[:, 0] - .6) / 1.6) ** 2 + ((P[:, 1] - 1.4) / 2.4) ** 2)); h = np.clip((P[:, 2] - Z - .7) / 1.9, 0, 1); k = np.clip(.44 + .55 * h + .55 * feu + .75 * (bruit(P, 1.) - .5), 0, 1); k = np.where(P[:, 1] < -2.4, k * .75, k); camp = (P[:, 0] < -.7) & (P[:, 1] > 1.0); k = np.where(camp, k * .85, k); f = 1 - .90 * k
    if N is not None: return f
    g = np.where(camp & (P[:, 2] < 1.3), 1., np.clip(f * .5, .10, .5)); four = (P[:, 0] > .85) & (P[:, 1] > -1.1) & (P[:, 1] < -.4) & (P[:, 2] < Z + .875)          # the white stove went black too
    return np.where(four, .07, g)
adoucit(M.kind, suie=suie, fond=(.040, .043, .048))
