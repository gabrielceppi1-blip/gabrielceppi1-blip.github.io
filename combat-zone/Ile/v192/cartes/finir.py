"""finir.py <id> [q=80] [masque] [nav] [eau]: last touches on a finished map, without cooking the light again.
eau: the water takes the light of the place next to it (else it reflects nothing). nav: the bots' grid by zones (C.niveaux in the plan: [(shape, height)…]: the level nearest to that height). masque: moss computed again from the plan. q: the light picture written lighter; taille=1800: smaller. lift=g,s,f: the dark places lifted (light x (1 + g exp(-light / s)) + f), everywhere alike: no need to cook again.
Reads sortie_brute (a copy of what faire.py wrote: made by the word « prendre »), writes sortie: may be run as often as one likes."""
import sys, os; sys.path.insert(0, '/tmp/claude-0/s/676820219990/scratchpad/v192/outils')
from atelier import *
import atelier, heapq
ID = sys.argv[1]; A = sys.argv[2:]; D = f'{S}/v192/cartes/{ID}'; SO = f'{D}/sortie'; BR = f'{D}/sortie_brute'; import shutil
if 'prendre' in A or not os.path.isdir(BR): shutil.rmtree(BR, ignore_errors=True); shutil.copytree(SO, BR)
for n_ in os.listdir(BR): shutil.copy(f'{BR}/{n_}', f'{SO}/{n_}')
J = json.load(open(f'{SO}/plus_esc_{ID}.json')); b = bytearray(open(f'{SO}/plus_esc_{ID}.bin', 'rb').read()); inf = J['carte']; rap = []
def pos(p): return np.frombuffer(bytes(b[p['p']:p['p'] + p['n'] * 8]), np.uint16).reshape(-1, 4)[:, :3] / 65535 * np.array(p['sz']) + np.array(p['mn'])
def nor(p): return np.frombuffer(bytes(b[p['r']:p['r'] + p['n'] * 4]), np.int8).reshape(-1, 4)[:, :3] / 127
def lum(p): return np.frombuffer(bytes(b[p['l']:p['l'] + p['n'] * 4]), np.uint16).reshape(-1, 2) / 65535
def idx(p): return np.frombuffer(bytes(b[p['x']:p['x'] + p['i'] * (4 if p['w'] else 2)]), np.uint32 if p['w'] else np.uint16).reshape(-1, 3)
def ajoute(a):
    while len(b) % 4: b.append(0)
    p = len(b); b.extend(a.tobytes()); return p
f = f'{SO}/{inf["lum"]["f"]}'; im = np.asarray(Image.open(f).convert('RGBA')).copy(); H, W = im.shape[:2]; sale = False
plan_ = None
def val(k, d=None): return next((a[len(k) + 1:] for a in A if a.startswith(k + '=')), d)
if val('lift'):
    g_, s_, f_ = [float(v) for v in val('lift').split(',')]; LM = inf['lum']['max']; sol_ = np.array([1.0, .97, .92])
    def monte(v):
        L = (v.astype(np.float32) / 255) ** 2 * LM; l = L.mean(-1, keepdims=True); L = L * (1 + g_ * np.exp(-l / s_)) + f_ * sol_; return np.clip(np.sqrt(np.clip(L / LM, 0, 1)) * 255 + .5, 0, 255).astype(np.uint8)
    im[..., :3] = monte(im[..., :3]); sale = True
    for p in J['parts']:
        if 'k' in p: v = np.frombuffer(bytes(b[p['k']:p['k'] + p['n'] * 4]), np.uint8).reshape(-1, 4).copy(); v[:, :3] = monte(v[:, :3]); b[p['k']:p['k'] + p['n'] * 4] = v.tobytes()
    rap.append(f'ombres relevées {g_} {s_} {f_}, sommet {LM}')
def plan():
    global plan_
    if plan_ is None:
        bpy.ops.wm.read_factory_settings(use_empty=True); C = Carte(ID); ns = dict(vars(atelier)); ns.update(C=C, ICI=D); exec(compile(open(D + '/plan.py').read(), D + '/plan.py', 'exec'), ns); ns['plan'](C); plan_ = C
    return plan_
if 'eau' in A:
    G = [p for p in J['parts'] if p['c'] == 'gros']; P = np.concatenate([pos(p) for p in G]); N = np.concatenate([nor(p) for p in G]); L = np.concatenate([lum(p) for p in G]); px = np.clip((L * [W, H]).astype(int), 0, [W - 1, H - 1]); val = im[px[:, 1], px[:, 0], :3].astype(np.float32).mean(1)
    for p in J['parts']:
        if p['c'] != 'verre' or not J['mats'][p['m']].get('eau'): continue
        Q = pos(p); T = idx(p); par = np.arange(len(Q))
        def rac(i):
            while par[i] != i: par[i] = par[par[i]]; i = par[i]
            return i
        k = {}
        for i, q in enumerate(np.round(Q, 3)): par[rac(i)] = rac(k.setdefault(tuple(q), i))
        for t in T: par[rac(t[1])] = rac(t[0]); par[rac(t[2])] = rac(t[0])
        g = np.array([rac(i) for i in range(len(Q))]); out = np.zeros((len(Q), 2), np.uint16)
        for r_ in np.unique(g):
            w = g == r_; c = Q[w].mean(0); R_ = np.linalg.norm(Q[w] - c, axis=1).max(); d = np.linalg.norm(P[:, :2] - c[:2], axis=1); m = (d < R_ + 1.2) & (P[:, 2] > c[2] - .02) & (P[:, 2] < c[2] + 1.3) & (N[:, 2] > .5)
            if m.sum() < 3: m = (d < R_ + 2.5) & (np.abs(P[:, 2] - c[2]) < 2)
            j = np.flatnonzero(m); j = j[np.argsort(val[j])][int(len(j) * .7)]; out[w] = np.round(L[j] * 65535); rap.append(f"eau {np.round(c, 2).tolist()} lumière {val[j]:.0f}")
        p['l'] = ajoute(out)
if 'masque' in A:
    C = plan(); PO = np.zeros((H, W, 3), np.float32); NO = np.zeros((H, W, 3), np.float32); CO = np.zeros((H, W), bool)
    for p in J['parts']:
        if p['c'] != 'gros': continue
        P, N, T = pos(p), nor(p), idx(p); L = lum(p) * [W, H]
        for t in T:
            l = L[t]; x0, y0 = np.floor(l.min(0) - 1).astype(int); x1, y1 = np.ceil(l.max(0) + 1).astype(int); x0, y0 = max(x0, 0), max(y0, 0); x1, y1 = min(x1, W), min(y1, H)
            if x1 <= x0 or y1 <= y0: continue
            X, Y = np.meshgrid(np.arange(x0, x1) + .5, np.arange(y0, y1) + .5); (ax, ay), (bx, by), (cx, cy) = l; de = (by - cy) * (ax - cx) + (cx - bx) * (ay - cy)
            if abs(de) < 1e-9: continue
            u = ((by - cy) * (X - cx) + (cx - bx) * (Y - cy)) / de; v = ((cy - ay) * (X - cx) + (ax - cx) * (Y - cy)) / de; w = 1 - u - v; e = .75 / max(1e-3, math.sqrt(abs(de))); m = (u > -e) & (v > -e) & (w > -e); dedans = (u >= 0) & (v >= 0) & (w >= 0); m &= dedans | ~CO[y0:y1, x0:x1]
            if not m.any(): continue
            k = np.stack([u, v, w], -1)[m]; PO[y0:y1, x0:x1][m] = k @ P[t]; NO[y0:y1, x0:x1][m] = k @ N[t]; CO[y0:y1, x0:x1] |= dedans
    LU = (im[..., :3] / 255.) ** 2 * inf['lum']['max']; ref = max(1e-3, float(np.percentile(LU[CO].mean(1), 92))); MA = np.clip(np.asarray(C.mask(PO, NO, np.clip(LU.mean(2) / ref, 0, 1)), np.float32) * np.ones((H, W), np.float32), 0, 1); im[..., 3] = np.round((1 - MA * .98) * 255); sale = True; rap.append(f'mousse refaite, moyenne {MA[CO].mean():.2f}')
q = int(val('q', 0))
if sale or q:
    i_ = Image.fromarray(im, 'RGBA'); tt = int(val('taille', 0))
    if tt and max(i_.size) > tt: e_ = tt / max(i_.size); i_ = i_.resize((round(W * e_), round(H * e_)), Image.BOX if False else Image.BILINEAR)
    i_.save(f, 'WEBP', quality=q or 90, method=5, alpha_quality=70, exact=True); rap.append(f'lumière {os.path.getsize(f) // 1000} Ko')
if 'nav' in A:
    C = plan(); niveaux = getattr(C, 'niveaux', []); c = J['col']; KB = np.frombuffer(bytes(b[c['p']:c['p'] + c['n'] * 18]), np.uint16).reshape(-1, 3, 3) / 65535 * np.array(c['sz']) + np.array(c['mn']); bv = BVHTree.FromPolygons([tuple(map(float, p)) for p in KB.reshape(-1, 3)], [(i, i + 1, i + 2) for i in range(0, len(KB) * 3, 3)]); lim = Polygon(inf['lim']); PAS = .35; X0 = -56.; UP = Vector((0, 0, 1)); DW = -UP; ANG = [Vector((math.cos(a), math.sin(a), 0)) for a in np.arange(8) * pi / 4]; niv = {}; x0, y0, x1, y1 = lim.bounds
    for i in range(int((x0 - X0) / PAS), int((x1 - X0) / PAS) + 1):
        for j in range(int((y0 - X0) / PAS), int((y1 - X0) / PAS) + 1):
            x, y = X0 + (i + .5) * PAS, X0 + (j + .5) * PAS
            if not lim.contains(Point(x, y)): continue
            z = 16.; hs = []
            for _ in range(12):
                h = bv.ray_cast(Vector((x, y, z)), DW, 40)
                if h[0] is None: break
                z = h[0].z - .02
                if h[1].z < .55 or bv.ray_cast(h[0] + UP * .05, UP, 1.70)[0] is not None or any(bv.ray_cast(h[0] + UP * e, a, .30)[0] is not None for e in (.62, 1.25) for a in ANG): continue
                hs.append(round(h[0].z, 3))
            if hs: niv[i, j] = hs
    def but(x, y):
        for g, h in niveaux:
            if g.contains(Point(x, y)): return h
        return 0.
    seul = {}                                               # one level for each small square: the one nearest to what the zone asks
    for (i, j), hs in niv.items(): x, y = X0 + (i + .5) * PAS, X0 + (j + .5) * PAS; h = but(x, y); z = min(hs, key=lambda v: abs(v - h)); seul[i, j] = z
    def vois(n):
        for a, b_ in ((1, 0), (-1, 0), (0, 1), (0, -1), (1, 1), (1, -1), (-1, 1), (-1, -1)):
            m = (n[0] + a, n[1] + b_)
            if m in seul and abs(seul[m] - seul[n]) < (.42 if a and b_ else .34): yield m, math.hypot(a, b_) * PAS
    def pres(p): return min(seul, key=lambda n: math.hypot(X0 + (n[0] + .5) * PAS - p[0], X0 + (n[1] + .5) * PAS - p[1]) + abs(seul[n] - p[2]))
    dep = pres(inf['A']); dd = {dep: 0.}; qu = [(0., dep)]
    while qu:
        t, n = heapq.heappop(qu)
        if t > dd[n]: continue
        for m, w in vois(n):
            if t + w < dd.get(m, 1e9): dd[m] = t + w; heapq.heappush(qu, (t + w, m))
    rap.append(f"robots : A vers B {dd.get(pres(inf['B']), float('nan')):.1f} m, A vers le drapeau {dd.get(pres(inf['drapeau']), float('nan')):.1f} m, {len(dd) * PAS * PAS:.0f} m2 joints, dont {sum(1 for n in dd if seul[n] > 1.2) * PAS * PAS:.0f} en haut et {sum(1 for n in dd if seul[n] < -1.2) * PAS * PAS:.0f} en bas")
    NN, CS = inf['nav']['n'], inf['nav']['pas']; nav = np.full((NN, NN), -32768, np.int16); acc = {}
    for (i, j) in dd: I, K_ = int((X0 + (i + .5) * PAS + 56) / CS), int((56 - (X0 + (j + .5) * PAS)) / CS); acc.setdefault((K_, I), []).append(seul[i, j])
    for k, v in acc.items():
        if len(v) >= 2 or True: nav[k] = int(round(np.mean(v) * 100))
    b[inf['nav']['p']:inf['nav']['p'] + NN * NN * 2] = nav.tobytes(); v = np.where(nav == -32768, 0, np.clip((nav + 320) / 800 * 200 + 55, 40, 255)).astype(np.uint8); Image.fromarray(v[56:104, 50:110]).resize((1200, 960), Image.NEAREST).save(D + '/vues/nav.png')
    # does the bots' own grid (0.7 m, 8 neighbours, less than 0.5 m of difference) join the two starts?
    ca = lambda p: (int((56 - p[1]) / CS), int((p[0] + 56) / CS)); s0, s1, s2 = ca(inf['A']), ca(inf['B']), ca(inf['drapeau']); vu = {s0}; pi_ = [s0]
    while pi_:
        r_, c_ = pi_.pop()
        for a in (-1, 0, 1):
            for e in (-1, 0, 1):
                m = (r_ + a, c_ + e)
                if m not in vu and nav[m] != -32768 and abs(int(nav[m]) - int(nav[r_, c_])) < 50: vu.add(m); pi_.append(m)
    rap.append(f"grille des robots : B joint {s1 in vu}, drapeau joint {s2 in vu}, {len(vu)} cases sur {int((nav != -32768).sum())}")
json.dump(J, open(f'{SO}/plus_esc_{ID}.json', 'w'), separators=(',', ':'), ensure_ascii=False); open(f'{SO}/plus_esc_{ID}.bin', 'wb').write(b); print('\n'.join(rap)); open(f'{SO}/controle.txt', 'a').write('\n' + '\n'.join(rap) + f"\npoids après finition : formes {len(b) / 1e6:.2f} Mo, lumière {os.path.getsize(f) / 1e6:.2f} Mo")
