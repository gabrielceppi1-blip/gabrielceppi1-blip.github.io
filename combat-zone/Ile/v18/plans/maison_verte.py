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
# A cottage: green lean-to, hall, sitting room, bedroom, kitchen. Its inner doors were painted shut: they are open, the two front doors turn, and one sees through the windows.
M = Maison('maison_verte', garder=True); Z = .34
k = [k for k in M.L if k[0] == "near" and k[1].endswith("Okno1")][0]; T = M.L[k]; n = np.cross(T[:, 1, :3] - T[:, 0, :3], T[:, 2, :3] - T[:, 0, :3]); s = np.linalg.norm(n, axis=1) / 2; c = T[..., :3].mean(1); ver = (np.abs(c[:, 0] - 1.14) < .03) & (c[:, 1] < -2.6); go = ((s > .10) & (np.abs(n[:, 2]) < .2 * s)) | ver; M.L[k] = T[~go]; M.tri("near", "Vitrage glass", T[go])
def creuse(lo, hi):
    for k in [k for k in M.L if k[0] == "near" and k[1].endswith("Dwer1")]: M.L[k] = clip(M.L[k], lo, hi)[0]
    M.col = clip(M.col, lo, hi)[0]
for lo, hi in (((-2.03, .62, Z + .006), (-1.08, 1.0, 2.48)), ((.60, -.76, Z + .006), (.96, .18, 2.48)), ((-.46, 1.52, Z + .006), (.48, 1.88, 2.48)), ((-.92, 3.09, Z + .006), (-.58, 4.03, 2.48))): creuse(lo, hi)
M.box((-3.02, -5.24, .20), (1.0, -1.88, .31), 'Planches grises', 'tsn')                                      # the lean-to had no floor
ver = M.espace(-3.01, -5.23, 1.12, -1.90, .31, 2.85, nom='appentis vert')
hal = M.espace(-3.55, -1.76, .73, .69, Z, 3.17, nom='entrée'); ha2 = M.espace(-.67, .69, .73, 1.63, Z, 3.17, nom='couloir')
ch = M.espace(-3.55, .85, -.83, 5.30, Z, 3.17, nom='chambre'); sa = M.espace(-.67, 2.76, 3.52, 5.30, Z, 3.17, nom='salon'); sa2 = M.espace(-.67, 1.77, .90, 2.76, Z, 3.17, nom='salon, devant la porte'); cu = M.espace(.89, -1.76, 3.52, 2.60, Z, 3.17, nom='cuisine')
vraie(M, 's', -.82, -5.39, 1.06, 2.02, .33, e=.16, dp=.05, prof=.20, garde='Dwer1', style='planches', bois='Bois clair', seuil='Planches grises')
vraie(M, 's', -.82, -1.92, 1.06, 2.13, Z, e=.16, dp=.06, prof=.22, garde='Dwer1', style='planches', bois='Bois clair', seuil='Planches grises')
abrite(M, .9); W = "material$|Stena"
for r, m in ((hal, 'Papier raye creme'), (ha2, 'Papier raye creme'), (ch, 'Papier fleurs bleu'), (sa, 'Papier damas brun'), (sa2, 'Papier damas brun'), (cu, 'Mur creme')): habille(M, r, m, quoi=W); habille(M, r, sol='Vieux plancher', quoi='material_8'); habille(M, r, plafond='Planches blanches', quoi='Kozirek')
# ---- the lean-to: tools, wood, boots
M.r = dict(ver, h=2.45); M.au_mur('rayon_a', 'w', -4.55); M.au_mur('bidon', 'w', -4.75, z=.66, e=.1, col=False); M.au_mur('casier_b', 'w', -4.35, z=.64, e=.05, col=False); M.au_mur('carton', 'w', -4.6, z=1.14, col=False); M.au_mur('conserves', 'w', -4.35, z=1.66, e=.2, s=1.5, col=False); objet(M, 'stere', -2.62, -2.95, 90, s=.55); M.au_mur('table_g', 'e', -3.6, s=1.1); M.au_mur('boite_outils', 'e', -3.75, z=.58, e=.1, col=False); M.au_mur('seau', 'e', -4.55); M.au_mur('tonneau', 'n', .62, e=.04, s=.9); M.au_mur('portemanteau', 'n', -2.25, z=1.6); M.lampe('lampe_indus', -.9, -3.6, s=.6)
# ---- the hall
M.r = hal; M.meuble('tapis_10', -.82, -.75, 0, s=.55); M.au_mur('buffet_a', 'n', -2.75); M.au_mur('miroir', 'n', -2.75, z=1.55) if 0 else None; M.au_mur('banc', 'w', -.95); M.au_mur('portemanteau', 'w', -.95, z=1.55) if 0 else None; M.au_mur('horloge', 's', -2.35); M.au_mur('cadre_b', 'n', -.45, z=1.4) if 0 else None; M.au_mur('commode_a', 's', .1) if 0 else M.au_mur('chevet_a', 's', .25); M.au_mur('vase_a', 's', .25, z=.70, e=.1, col=False); M.lampe('plafonnier', -.9, -.6)
# ---- the bedroom
M.r = ch; M.au_mur('lit_b', 'w', 4.1); M.au_mur('chevet_b', 'w', 2.95); M.lampe('lampe_tuyau', -3.3, 2.95, z=.62); M.au_mur('armoire_a', 's', -2.86, s=.92); M.au_mur('etagere_b', 'e', 2.42); M.au_mur('livres_a', 'e', 2.22, z=.79, e=.08, s=.6, col=False); M.au_mur('casier_b', 'e', 2.67, z=1.17, e=.02, s=.62, col=False); M.au_mur('vase_a', 'e', 2.3, z=1.55, e=.08, s=.8, col=False); M.meuble('tapis_7', -1.9, 3.6, 0, s=.6); M.au_mur('caisse_b', 'w', 2.3) if 0 else M.au_mur('reveil', 'w', 3.05, z=.62, e=.1, col=False); M.au_mur('cadre_a', 'e', 4.65, z=1.45); M.lampe('lustre_c', -2.0, 3.1, s=.8)
# ---- the sitting room
M.r = sa; M.au_mur('cheminee_a', 'n', .35); M.au_mur('pendule', 'n', .35, z=1.24, e=.12, col=False); M.au_mur('cadre_b', 'n', .35, z=1.75) if 0 else None; M.meuble('tapis_2', 1.75, 3.95, 90, s=.85); M.au_mur('canape_b', 'e', 4.0); M.meuble('table_basse_b', 2.0, 3.95, 90); M.au_mur('cadre_a', 'w', 4.65, z=1.45, s=1.1); M.au_mur('biblio_a', 's', 2.15, s=.9); M.au_mur('livres_a', 's', 2.0, z=.88, e=.13, s=.85, col=False); M.au_mur('livres_a', 's', 2.35, z=1.16, e=.13, s=.85, col=False); M.au_mur('gueridon', 's', 3.2, s=.9); M.au_mur('tele_b', 's', 3.2, z=.55, e=.02, col=False); M.lampe('lustre_c', 1.6, 3.95, s=.8)
# ---- the kitchen
M.r = cu; M.au_mur('cuisine_blanche', 'e', 1.55) if 0 else M.au_mur('cuisine_evier', 'e', .62); M.au_mur('gaziniere', 'e', -.82); M.au_mur('marmite', 'e', -.82, z=.87, e=.3, col=False); M.au_mur('frigo_b', 'n', 3.05); M.au_mur('cuisine_vaisselier', 'n', 1.75); M.meuble('table_f', 1.52, 1.28, 90); M.meuble('chaise_b', 1.52, .46, 180); M.meuble('tabouret_a', 1.12, 1.45, 90); M.meuble('panier', 1.75, 1.15, 20, z=.80, col=False) if 0 else M.meuble('vivres', 1.52, 1.12, 80, z=.80, col=False); M.meuble('cruche', 1.5, 1.6, 250, z=.80, col=False); M.au_mur('table_d', 's', 1.75) if 0 else M.au_mur('buffet_b', 's', 1.4) ; M.au_mur('horloge_mur', 'w', 1.6, z=1.9); M.lampe('lampe_indus', 2.0, .6, s=.85, long=.25)
cache(M, -2, 2, 3.8); M.fini(lum=32); adoucit(M.kind)
