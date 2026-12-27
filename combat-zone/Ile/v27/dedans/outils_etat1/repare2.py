"""repare2.py <dossier> <vite|plein> <lieux…> : compare la marche d'un homme a celle des pieces d'origine (essai/base) ; ce qui coupe un chemin est note dans zones.json, la piece refaite, jusqu'a retrouver tout."""
import subprocess, re, json, os, sys, numpy as np
O = os.path.dirname(os.path.abspath(__file__)); D = os.path.dirname(O); M = os.path.abspath(sys.argv[1]); V = sys.argv[2:3] if sys.argv[2] == 'vite' else []; L = sys.argv[3:]; os.environ['SORTIE27'] = M; sys.path.insert(0, O); sys.argv = ['x']
import controle27 as c27, controle26 as ct, io, contextlib
ENS = json.load(open(D + '/ensembles27.json')); Z = json.load(open(O + '/zones.json')); BAT = set(open(D + '/essai/liste.txt').read().split()) | {'chateau_cour', 'chateau_sud', 'chateau_est', 'chateau_logis', 'chateau_ouest', 'cimetiere', 'stade_sud', 'stade_ouest'}
def marche(n, d):
    c27.MOD = ct.MOD = d
    with contextlib.redirect_stdout(io.StringIO()) as f: a, T, G_, G, I = ct.marche(n)
    global BUT; m = re.search(r'NOT REACHED (\[\[.*?\]\])', f.getvalue()); BUT = json.loads(m[1]) if m else []
    m = re.search(r'loot (\d+)/(\d+)', f.getvalue()); return a, np.asarray(I), (int(m[1]), int(m[2]))
def loin(I0, I):
    from mathutils import kdtree
    k = kdtree.KDTree(len(I)); [k.insert(p, i) for i, p in enumerate(I[:, :3])]; k.balance(); L = {(round(p[0] / .16), round(p[1] / .16), round(p[2] / .5)) for p in I0[:, :3] if k.find(p)[2] > .2}
    return np.array([(q[0] * .16, q[1] * .16, q[2] * .5) for q in L] or [(1e6, 0, 0)])
cle = lambda I: {(round(x / .16), round(y / .16), round(z / .5)) for x, y, z in I[:, :3]}
for l in L:
    a0, I0, b0 = marche(l, D + '/essai/base'); K0 = cle(I0); P = [p for p in (ENS.get(l) or dict(pieces=[[l, 0, 0, 0, 0]]))['pieces']]; vus = {}
    for tour in range(6):
        a, I, b = marche(l, M); K1 = cle(I); me = [(m[0], m[1], m[2], m[3], m[4], m[5], m[6]) for m in a['meubles']]; X = loin(I0, I); Y = np.array([(k[0] * .16, k[1] * .16, k[2] * .5) for k in K1] or [(1e6, 0, 0)])
        def dist(Q, m): g = np.radians(m[4]); u, v = (Q[:, 0] - m[1]) * np.cos(g) + (Q[:, 1] - m[2]) * np.sin(g), -(Q[:, 0] - m[1]) * np.sin(g) + (Q[:, 1] - m[2]) * np.cos(g); return np.where(np.abs(Q[:, 2] - m[3]) < .5, np.hypot(np.maximum(np.abs(u) - m[5], 0), np.maximum(np.abs(v) - m[6], 0)), 9)
        couv = np.zeros(len(X), bool)
        for m in me: couv |= dist(X, m) < .30
        lib = X[~couv]; perdu = len(lib) * .0256; anciens = {(m[0], round(m[1], 1), round(m[2], 1), round(m[3], 1)) for m in a0['meubles']}
        print(l, 'tour', tour, 'butin', b, 'origine', b0, 'sol perdu hors meubles', round(perdu, 1), 'm2', flush=True)
        if b[0] >= min(b0[0], b[1]) and perdu < max(2.5, .02 * len(K0) * .0256): break
        if tour and f_ == (b, round(perdu, 1)): print('  sans effet'); break
        f_ = (b, round(perdu, 1))
        C = []
        for m in me:
            if (m[0], round(m[1], 1), round(m[2], 1), round(m[3], 1)) in anciens: continue
            p, r = (dist(lib, m) < .48).sum() if len(lib) else 0, (dist(Y, m) < .48).sum()
            if p > 1: C.append((min(p, 14) + (14 if r > 1 else 0) + min(r, 10), m))
        for q in BUT:                                       # a loot nobody can reach any more: what stands over it goes
            for m in me:
                if (m[0], round(m[1], 1), round(m[2], 1), round(m[3], 1)) not in anciens and dist(np.array([q]), m)[0] < .30: C.append((99, m))
        C.sort(key=lambda q: -q[0]); pris = [m for s, m in C if s > 15][:3 + tour] or [m for s, m in C][:4]
        if not pris: print('  rien a oter', [tuple(np.round(q, 1)) for q in lib[:5]]); break
        faire = set()
        for m in pris:
            for p in P:                                   # back in the axes of its piece
                g = np.radians(p[4]); x, y = m[1] - p[1], m[2] - p[2]; q = (x * np.cos(g) + y * np.sin(g), -x * np.sin(g) + y * np.cos(g), m[3] - p[3]); f = f'{M}/{p[0]}.json'
                if p[0] in BAT and any(abs(e[1] - q[0]) < .03 and abs(e[2] - q[1]) < .03 and abs(e[3] - q[2]) < .1 for e in json.load(open(f))['assets'][p[0]].get('meubles', [])): Z.setdefault(re.sub(r'_m\d$', '', p[0]), []).append([round(float(v), 2) for v in q]); faire.add(p[0])
        print('  ote', [(m[0], round(m[1], 1), round(m[2], 1), round(m[3], 1)) for m in pris], faire, flush=True); json.dump(Z, open(O + '/zones.json', 'w'))
        if not faire: break
        for n in faire: subprocess.run([O + '/py.sh', 'batir27.py', n, *V], cwd=O, capture_output=True)
        subprocess.run(['python3', 'butin_d.py', M], cwd=O, capture_output=True)
    print('FINI', l, b, flush=True)
