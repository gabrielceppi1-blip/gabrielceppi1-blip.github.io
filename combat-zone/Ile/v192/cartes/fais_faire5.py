s=open('faire4.py').read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:80]); s=s.replace(a,b)
r("dict(essai=(512, 8), moyen=(1024, 24), final=(2048, 48))","dict(essai=(512, 8), moyen=(1024, 20), final=(1664, 36))")
r("if SANS: LU = np.ones","""import hashlib as hl
_h = hl.md5(); [_h.update(np.ascontiguousarray(l[2]).tobytes()) or _h.update(l[1].encode()) or _h.update(np.round(np.array(couleur(l[1])), 3).tobytes()) for l in L]; _h.update(repr((C.lampes, C.soleil_, C.ciel_, TW, TH, SPP)).encode()); CACHE = f'{D}/tmp/lumiere_{_h.hexdigest()[:12]}.npz'
if SANS: LU = np.ones""")
r("""else:
    PO = cuit('POSITION', 1)""","""elif os.path.exists(CACHE):
    z_ = np.load(CACHE); PO, NO, COUV, LU = [z_[k].astype(np.float32) if k != 'COUV' else z_[k] for k in ('PO', 'NO', 'COUV', 'LU')]; VE = {k[3:]: z_[k] for k in z_.files if k.startswith('VE_')}; dit('lumière déjà cuite', CACHE)
else:
    PO = cuit('POSITION', 1)""")
r("sommets(o, max(8, SPP // 2), {'DIRECT', 'INDIRECT'})","sommets(o, max(8, SPP), {'DIRECT', 'INDIRECT'})"); r("sommets(o, max(8, SPP // 2), {'INDIRECT'})","sommets(o, max(8, SPP), {'INDIRECT'})")
i=s.index("LUM = float(np.clip(np.percentile(LU[COUV]"); 
s=s[:i]+"""if not SANS and not os.path.exists(CACHE):
    import glob; [os.remove(f) for f in sorted(glob.glob(D + '/tmp/lumiere_*.npz'), key=os.path.getmtime)[:-1]]; os.makedirs(D + '/tmp', exist_ok=True); np.savez(CACHE, PO=PO.astype(np.float32), NO=NO.astype(np.float16), COUV=COUV, LU=LU.astype(np.float16), **{'VE_' + k: v for k, v in VE.items()}); dit('lumière gardée')
# ---------- The light made readable: no black hole anywhere, no speckle on small things ----------
_poids = np.array([.2126, .7152, .0722], np.float32); DIRS = np.array([[1, 0, 0], [-1, 0, 0], [0, 1, 0], [0, -1, 0], [0, 0, 1], [0, 0, -1]], np.float32)
class Champ:
    \"\"\"The mean light of a place for each of six directions, on a grid: splat then read.\"\"\"
    def __init__(s, pas): s.pas = pas; s.k = []; s.v = []
    def cases(s, P, N, omni):
        g = P / s.pas; b = np.floor(g).astype(np.int64); f = g - b; W = np.ones((len(P), 6), np.float32) if omni else np.clip(N @ DIRS.T, 0, 1) ** 2 + 1e-3 * 0
        for c in range(8):
            o = np.array([c & 1, c >> 1 & 1, c >> 2 & 1]); w = np.prod(np.where(o, f, 1 - f), 1); q = b + o + 512; kk = (q[:, 0] << 40) | (q[:, 1] << 20) | q[:, 2]
            for d in range(6):
                m = np.flatnonzero(W[:, d] * w > 1e-3)
                if len(m): yield m, kk[m] * 6 + d, (W[m, d] * w[m]).astype(np.float32)
    def pose(s, P, N, V, w0):
        for m, k, w in s.cases(P, N, False): w = w * w0[m]; s.k.append(k); s.v.append(np.concatenate([V[m] * w[:, None], w[:, None]], 1))
    def ferme(s): k = np.concatenate(s.k); v = np.concatenate(s.v); s.K, i = np.unique(k, return_inverse=True); i = i.ravel(); s.V = np.stack([np.bincount(i, v[:, c]) for c in range(4)], 1).astype(np.float32); s.k = s.v = None
    def lit(s, P, N, omni=False):
        out = np.zeros((len(P), 4), np.float32)
        for m, k, w in s.cases(P, N, omni):
            j = np.searchsorted(s.K, k); j[j == len(s.K)] = 0; ok = s.K[j] == k; m = m[ok]; a = s.V[j[ok]] * w[ok][:, None]
            for c in range(4): out[:, c] += np.bincount(m, a[:, c], len(P))
        return out[:, :3] / np.maximum(out[:, 3:], 1e-6), out[:, 3]
REG = dict(plancher=.42, lift=(1.6, .40, .06), teinte=(1, .98, .95), feuil=.95, pas=.9); REG.update(getattr(C, 'reglage', {}))
if not SANS:
    lum_ = lambda A: A @ _poids; ks = np.flatnonzero(COUV.ravel()); sub = ks[::max(1, len(ks) // 260000)]; Ps, Ns, Ls = PO[..., :3].reshape(-1, 3)[sub], NO[..., :3].reshape(-1, 3)[sub], LU.reshape(-1, 3)[sub].astype(np.float32); ls = lum_(Ls); med = float(np.median(ls)); G1 = Champ(REG['pas']); G1.pose(Ps, Ns, Ls, ls / (ls + .15 * med)); G1.ferme(); G2 = Champ(.34); G2.pose(Ps, Ns, Ls, .5 * ls / (ls + .25 * med)); sm = {}
    for nom, ls_ in (('menu', MENU), ('feuil', FEUIL)):
        if ls_: sm[nom] = (np.concatenate([l[2] for l in ls_]).reshape(-1, 3), np.concatenate([l[4] for l in ls_]).reshape(-1, 3))
    if 'menu' in sm: P, N = sm['menu']; v = VE['menu']; lv = lum_(v); G2.pose(P[::2], N[::2], v[::2], (lv / (lv + .4 * med))[::2])
    G2.ferme()
    def plancher(A, P, N, k, omni=False):
        l = lum_(A); R_, w = G1.lit(P, N, omni); r_ = lum_(R_) * k; r_ = np.where(w > 1e-4, r_, .3 * med); l2 = (l ** 3 + r_ ** 3) ** (1 / 3); c = np.where((r_ > 1e-4)[:, None], R_ * k / np.maximum(r_, 1e-4)[:, None], 1.); return A + (l2 - l)[:, None] * c
    def monte(A): g_, s_, f_ = REG['lift']; l = lum_(A)[:, None]; return A * (1 + g_ * np.exp(-l / s_)) + f_ * np.array(REG['teinte'], np.float32)
    if 'menu' in sm:
        P, N = sm['menu']; F, w = G2.lit(P, N); v = VE['menu']; t = np.where(w > .05, .80, 0)[:, None]; v = v * (1 - t) + F * t; VE['menu'] = monte(plancher(v, P, N, REG['plancher'])).astype(np.float32)
    if 'feuil' in sm:
        P, N = sm['feuil']; F, w = G1.lit(P, N, True); v = VE['feuil'] * .5 + F * .5; VE['feuil'] = (monte(np.maximum(v, F * REG['feuil'])) * REG.get('feuil_x', 1.)).astype(np.float32)
    A = LU.reshape(-1, 3).astype(np.float32); B_ = np.empty_like(A[ks])
    for i in range(0, len(ks), 400000): q = ks[i:i + 400000]; B_[i:i + 400000] = monte(plancher(A[q], PO[..., :3].reshape(-1, 3)[q], NO[..., :3].reshape(-1, 3)[q], REG['plancher']))
    A[ks] = B_; LU = A.reshape(LU.shape); l = lum_(LU[COUV]); dit('lumière lisible : 5 % au-dessous de', np.percentile(l, 5).round(2), 'milieu', np.median(l).round(2), '95 % ', np.percentile(l, 95).round(2)); sys.path.insert(0, S + '/v192/cartes'); from oidn4 import bouche; LU = bouche(LU, COUV, 4)
"""+s[i:]
r("quality=90, method=5, alpha_quality=80","quality=int(os.environ.get('Q', '82')), method=5, alpha_quality=60")
r("(limite 9)","(limite 6 environ, formes tassées {len(__import__('zlib').compress(bytes(blob), 6)) / 1e6:.2f} Mo)")
r("og = maillage('gros', G, True); om = maillage('menu', MENU) if MENU else None; of = maillage('feuil', FEUIL) if FEUIL else None","og = maillage('gros', G, True); om = maillage('menu', MENU) if MENU else None; loin_ = lambda l: 'Loin' in l[1]; FP, FL = [l for l in FEUIL if not loin_(l)], [l for l in FEUIL if loin_(l)]; of = maillage('feuil', FP) if FP else None; ol = maillage('loin', FL) if FL else None\nif ol: ol.visible_diffuse = ol.visible_shadow = ol.visible_glossy = ol.visible_transmission = False      # the wood far away does not hide the sun")
r("for o in (om, of) if o}","for o in (om, of, ol) if o}"); r("        for o in (om, of):","        for o in (om, of, ol):") if False else None
s=s.replace("    for o in (om, of):\n","    for o in (om, of, ol):\n").replace("        for o in (om, of):\n","        for o in (om, of, ol):\n")
r("REG = dict(plancher","if 'loin' in VE:                                             # both kinds of leaves, in the order of L\n    a_, b_, o_ = 0, 0, []\n    for l in FEUIL:\n        n_ = len(l[2]) * 3\n        if loin_(l): o_.append(VE['loin'][b_:b_ + n_]); b_ += n_\n        else: o_.append(VE['feuil'][a_:a_ + n_]); a_ += n_\n    VE['feuil'] = np.concatenate(o_)\nREG = dict(plancher")
r("SO = D + '/sortie'; os.makedirs","SO = os.environ.get('SO_') or D + '/sortie'; os.makedirs")
r("if of: VE['feuil'] = soude(VE['feuil'], FEUIL)","if of: VE['feuil'] = soude(VE['feuil'], FP)")
open('faire5.py','w').write(s)
