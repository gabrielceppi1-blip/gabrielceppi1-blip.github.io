"""faire.py <id> [essai|moyen|final] [sans_lumiere]: runs cartes/<id>/plan.py, bakes the light, writes cartes/<id>/sortie/plus_esc_<id>.json/.bin + pictures, checks the ground (controle.txt).
essai: light picture of 512, 8 rays (one minute); moyen: 1024, 24; final: 2048, 48 (in the background, with a log)."""
import sys, os; sys.path.insert(0, '/tmp/claude-0/s/676820219990/scratchpad/v192/outils')
for _f in ('/tmp/claude-0/s/676820219990/scratchpad/v192/MESSAGE.txt', '/tmp/claude-0/s/676820219990/scratchpad/v192/cartes/%s/MESSAGE.txt' % (sys.argv[1] if len(sys.argv) > 1 else '')):
    if os.path.exists(_f): print(open(_f, encoding='utf8').read(), flush=True)          # orders of the boss
from atelier import *
import atelier, xatlas
ID = sys.argv[1]; NIV = sys.argv[2] if len(sys.argv) > 2 else 'essai'; SANS = 'sans_lumiere' in sys.argv; D = f'{S}/v192/cartes/{ID}'; SO = os.environ.get('SO_') or D + '/sortie'; os.makedirs(SO, exist_ok=True)
TAILLE, SPP = dict(essai=(512, 8), moyen=(1024, 14), final=(1664, 36))[NIV]; T0 = time.time()
def dit(*a): print(f'{time.time() - T0:6.1f} s', *a, flush=True)
if os.path.isdir(D + '/tex'): atelier.TEX.insert(0, D + '/tex')
bpy.ops.wm.read_factory_settings(use_empty=True); C = Carte(ID); ns = dict(vars(atelier)); ns.update(C=C, ICI=D); src = open(D + '/plan.py').read(); exec(compile(src, D + '/plan.py', 'exec'), ns); ns['plan'](C); dit('plan fait', {f'{c} {m}': sum(len(p) for p, _ in v) for (c, m), v in C.T.items()} if '-v' in sys.argv else '', sum(sum(len(p) for p, _ in v) for v in C.T.values()), 'triangles')

# ---------- Points and normals ----------
def normales(P, angle=42):
    """Normals of each corner, round where the angle is small."""
    n = np.cross(P[:, 1] - P[:, 0], P[:, 2] - P[:, 0]).astype(np.float64); a = np.linalg.norm(n, axis=1); u = n / np.maximum(a, 1e-12)[:, None]; k = np.round(P.reshape(-1, 3) / 2e-4).astype(np.int64); h = (k[:, 0] * 73856093) ^ (k[:, 1] * 19349663) ^ (k[:, 2] * 83492791); o = np.argsort(h, kind='stable'); hs = h[o]; d = np.flatnonzero(np.concatenate([[True], hs[1:] != hs[:-1], [True]])); m = np.diff(d); f = np.arange(len(h)) // 3; out = np.empty((len(h), 3)); ca = math.cos(rad(angle))
    for q in np.unique(m):
        i = o[(d[:-1][m == q])[:, None] + np.arange(q)]; t = f[i]; N = u[t]
        if q == 1: out[i[:, 0]] = N[:, 0]; continue
        if q > 40: out[i.ravel()] = N.reshape(-1, 3); continue
        w = (np.einsum('gik,gjk->gij', N, N) > ca) * a[t][:, None, :]; r = np.einsum('gij,gjk->gik', w, N); r /= np.maximum(np.linalg.norm(r, axis=2, keepdims=True), 1e-12); out[i.ravel()] = r.reshape(-1, 3)
    return out.reshape(-1, 3, 3).astype(np.float32)
L = []                                                      # (layer, material, P, U, N)
for (c, m), v in C.T.items():
    P = np.concatenate([p for p, _ in v]); U = np.concatenate([u for _, u in v]); ar = np.linalg.norm(np.cross(P[:, 1] - P[:, 0], P[:, 2] - P[:, 0]), axis=1); g = ar > 2e-7; P, U = P[g], U[g]
    if MAT[m].get('verre') or MAT[m].get('eau'): c = 'verre'
    if MAT[m].get('feuille'): c = 'feuil'
    N = normales(P)
    if c == 'feuil': N = (N * .35 + np.array([0, 0, .8], np.float32)); N /= np.linalg.norm(N, axis=2, keepdims=True)
    L.append([c, m, P, U, N])
G = [l for l in L if l[0] == 'gros']; PG = np.concatenate([l[2] for l in G]); dit('normales', len(PG), 'gros')

# ---------- Every face finds its place in the picture of the light ----------
k = np.round(PG.reshape(-1, 3), 4); vs, inv = np.unique(k, axis=0, return_inverse=True); inv = inv.reshape(-1, 3).astype(np.uint32); at = xatlas.Atlas(); at.add_mesh(vs.astype(np.float32), inv); co = xatlas.ChartOptions(); co.max_iterations = 1; co.normal_deviation_weight = 4.; co.max_cost = 3.; po = xatlas.PackOptions(); po.padding = 2 if TAILLE < 2000 else 3; po.resolution = TAILLE; po.bilinear = True; po.create_image = False; at.generate(co, po)
vm, ix, uv = at[0]; W, H = at.width, at.height; nt = at.atlas_count if hasattr(at, 'atlas_count') else 1; dit('place de la lumière', W, H, 'pages', nt, 'morceaux', at.chart_count)
if nt > 1 or max(W, H) > TAILLE * 1.5:                      # too fine: one page, a little coarser
    d = 8.
    for _ in range(9):
        at = xatlas.Atlas(); at.add_mesh(vs.astype(np.float32), inv); po = xatlas.PackOptions(); po.padding = 2; po.bilinear = True; po.create_image = False; po.texels_per_unit = d; at.generate(co, po); W, H = at.width, at.height
        if max(W, H) > TAILLE * 1.02: d *= max(.5, TAILLE / max(W, H) * .97)
        elif max(W, H) < TAILLE * .9: d *= TAILLE / max(W, H) * .97
        else: break
    vm, ix, uv = at[0]; dit('refait', W, H, 'points au mètre', round(d, 1))
LUV = uv[ix].astype(np.float32); TW = TH = TAILLE; LUV = LUV * np.array([W, H], np.float32) / TAILLE if max(W, H) <= TAILLE else LUV     # 0..1, y upwards
if max(W, H) > TAILLE: TW, TH = W, H
i0 = 0
for l in G: l.append(LUV[i0:i0 + len(l[2])]); i0 += len(l[2])

# ---------- The light, by Cycles ----------
sc = bpy.context.scene
def simple(nom, coul, emis=None, alpha=False):
    m = bpy.data.materials.new(nom); m.use_nodes = True; nt_ = m.node_tree; nt_.nodes.clear(); o = nt_.nodes.new('ShaderNodeOutputMaterial'); b = nt_.nodes.new('ShaderNodeEmission' if emis else 'ShaderNodeBsdfDiffuse'); b.inputs['Color'].default_value = (*(emis or coul), 1)
    if alpha: x = nt_.nodes.new('ShaderNodeMixShader'); t = nt_.nodes.new('ShaderNodeBsdfTransparent'); x.inputs[0].default_value = .55; nt_.links.new(t.outputs[0], x.inputs[1]); nt_.links.new(b.outputs[0], x.inputs[2]); nt_.links.new(x.outputs[0], o.inputs[0])
    else: nt_.links.new(b.outputs[0], o.inputs[0])
    return m
def maillage(nom, ls, uvs=False):
    P = np.concatenate([l[2] for l in ls]); n = len(P); me = bpy.data.meshes.new(nom); me.vertices.add(n * 3); me.vertices.foreach_set('co', P.ravel()); me.loops.add(n * 3); me.loops.foreach_set('vertex_index', np.arange(n * 3, dtype=np.int32)); me.polygons.add(n); me.polygons.foreach_set('loop_start', np.arange(0, n * 3, 3, dtype=np.int32)); mi = np.concatenate([np.full(len(l[2]), i, np.int32) for i, l in enumerate(ls)]); me.polygons.foreach_set('material_index', mi)
    for l in ls: me.materials.append(simple('b ' + l[1], couleur(l[1]), MAT[l[1]].get('emission'), l[0] == 'feuil'))
    if uvs: u = me.uv_layers.new(name='L'); u.data.foreach_set('uv', np.concatenate([l[5] for l in ls]).ravel())
    me.update(); me.validate(); me.normals_split_custom_set(np.concatenate([l[4] for l in ls]).reshape(-1, 3)) if nom not in ('feuil', 'loin') else None; o = bpy.data.objects.new(nom, me); sc.collection.objects.link(o); return o
MENU = [l for l in L if l[0] == 'menu']; FEUIL = [l for l in L if l[0] == 'feuil']; og = maillage('gros', G, True); om = maillage('menu', MENU) if MENU else None; loin_ = lambda l: 'Loin' in l[1]; FP, FL = [l for l in FEUIL if not loin_(l)], [l for l in FEUIL if loin_(l)]; of = maillage('feuil', FP) if FP else None; ol = maillage('loin', FL) if FL else None
if ol: ol.visible_diffuse = ol.visible_shadow = ol.visible_glossy = ol.visible_transmission = False      # the wood far away does not hide the sun
w = bpy.data.worlds.new('w'); sc.world = w; w.use_nodes = True; nd = w.node_tree; bg = next(n for n in nd.nodes if n.type == 'BACKGROUND'); hb, bb, fo = C.ciel_; fo *= 2.3; tc = nd.nodes.new('ShaderNodeTexCoord'); se = nd.nodes.new('ShaderNodeSeparateXYZ'); ra = nd.nodes.new('ShaderNodeValToRGB'); nd.links.new(tc.outputs['Generated'], se.inputs[0]); nd.links.new(se.outputs['Z'], ra.inputs[0]); nd.links.new(ra.outputs[0], bg.inputs[0]); e = ra.color_ramp.elements; e[0].position = 0.; e[0].color = (*[c * .35 for c in bb], 1); e[1].position = .75; e[1].color = (*hb, 1); q = e.new(.06); q.color = (*bb, 1); bg.inputs[1].default_value = fo
if C.soleil_:
    cap, cs, fs = C.soleil_; l = bpy.data.lights.new('soleil', 'SUN'); l.energy = fs; l.color = cs; l.angle = rad(.6); os_ = bpy.data.objects.new('soleil', l); os_.rotation_euler = Vector(cap).normalized().to_track_quat('Z', 'Y').to_euler(); sc.collection.objects.link(os_)
OL = []
for x, y, z, c, wt, r, cone, vers in C.lampes:
    l = bpy.data.lights.new('l', 'SPOT' if cone else 'POINT'); l.energy = wt; l.color = c; l.shadow_soft_size = r
    if cone: l.spot_size = rad(cone); l.spot_blend = .6
    o = bpy.data.objects.new('l', l); o.location = (x, y, z); o.rotation_euler = Vector(vers).to_track_quat('-Z', 'Y').to_euler(); sc.collection.objects.link(o); OL.append(o)
sc.render.engine = 'CYCLES'; cy = sc.cycles; cy.device = 'CPU'; cy.max_bounces = 5; cy.diffuse_bounces = 4; cy.sample_clamp_indirect = 6; cy.sample_clamp_direct = 0; cy.use_adaptive_sampling = False; cy.caustics_reflective = cy.caustics_refractive = False; sc.render.bake.margin = 0; sc.render.threads_mode = 'FIXED'; sc.render.threads = int(os.environ.get('FILS', '3'))
def choisit(o):
    for q in bpy.context.selected_objects: q.select_set(False)
    o.select_set(True); bpy.context.view_layer.objects.active = o
def cible(nom):
    im = bpy.data.images.new(nom, TW, TH, float_buffer=True, alpha=True); im.generated_color = (0, 0, 0, 0)
    for m in og.data.materials: t = m.node_tree.nodes.get('cible') or m.node_tree.nodes.new('ShaderNodeTexImage'); t.name = 'cible'; t.image = im; m.node_tree.nodes.active = t; t.select = True
    return im
def cuit(genre, spp, filtre=None):
    cy.samples = spp; im = cible(genre); choisit(og); k = dict(type=genre, margin=0, use_clear=True)
    if filtre: k['pass_filter'] = filtre
    if genre == 'NORMAL': k['normal_space'] = 'OBJECT'
    bpy.ops.object.bake(**k); a = np.empty(TW * TH * 4, np.float32); im.pixels.foreach_get(a); bpy.data.images.remove(im); return a.reshape(TH, TW, 4)
def sommets(o, spp, filtre):
    me = o.data; cy.samples = spp; n = me.attributes.get('eclat') or me.color_attributes.new('eclat', 'FLOAT_COLOR', 'POINT'); me.color_attributes.active_color = me.color_attributes['eclat']; choisit(o); bpy.ops.object.bake(type='DIFFUSE', pass_filter=filtre, target='VERTEX_COLORS'); a = np.empty(len(me.vertices) * 4, np.float32); me.color_attributes['eclat'].data.foreach_get('color', a); return a.reshape(-1, 4)[:, :3].copy()
def eteint(soleil, reste):
    if C.soleil_: os_.hide_render = soleil
    for o in OL: o.hide_render = reste
    bg.inputs[1].default_value = 0. if reste else fo
_poids = np.array([.2126, .7152, .0722], np.float32); DIRS = np.array([[1, 0, 0], [-1, 0, 0], [0, 1, 0], [0, -1, 0], [0, 0, 1], [0, 0, -1]], np.float32)
class Champ:
    """The mean light of a place for each of six directions, on a grid: splat then read."""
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
import hashlib as hl, glob
REB = getattr(C, 'reglage', {}).get('rebond', 2.6)                # the bounce of the sun, a little richer than nature
_h = hl.md5(); [_h.update(np.ascontiguousarray(l[2]).tobytes()) or _h.update(l[1].encode()) or _h.update(np.round(np.array(couleur(l[1])), 3).tobytes()) for l in L]; _h.update(repr((C.lampes, C.soleil_, C.ciel_, TW, TH, SPP)).encode()); CACHE = f'{D}/tmp/lumiere_{_h.hexdigest()[:12]}.npz'
if SANS: LU = np.ones((TH, TW, 3), np.float32) * .5; PO = NO = np.zeros((TH, TW, 4), np.float32); VE = {o.name: np.full((len(o.data.vertices), 3), .5, np.float32) for o in (om, of, ol) if o}; COUV = np.ones((TH, TW), bool)
elif os.environ.get('VIEUX') and not os.path.exists(CACHE) and any('VP_menu' in np.load(f).files for f in glob.glob(D + '/tmp/lumiere_*.npz')):
    # small touches: the light of the last cooking is laid on the new shapes (same place, same side), nothing is cooked again
    f_ = [f for f in sorted(glob.glob(D + '/tmp/lumiere_*.npz'), key=os.path.getmtime) if 'VP_menu' in np.load(f).files][-1]; z_ = np.load(f_); PO = cuit('POSITION', 1); NO = cuit('NORMAL', 1); COUV = (np.abs(NO[..., :3]).sum(2) > .01) & (NO[..., 3] > .5) if NO[..., 3].max() > 0 else np.abs(NO[..., :3]).sum(2) > .01; NO[..., :3] = NO[..., :3] * 2 - 1
    c0 = z_['COUV']; p0, n0, l0 = [z_[k][c0].astype(np.float32)[:, :3] for k in ('PO', 'NO', 'LU')]; w0 = np.ones(len(p0), np.float32); pm, nm, vm_ = z_['VP_menu'], z_['VN_menu'].astype(np.float32), z_['VE_menu']; pf, vf = z_['VP_feuil'], z_['VE_feuil']
    def tire(P, N, sources, omni=False, pas=(.11, .24, .55, 1.3)):
        out = np.zeros((len(P), 3), np.float32); reste = np.arange(len(P))
        for h in pas:
            H = Champ(h); [H.pose(a, b, c, np.full(len(a), k, np.float32)) for a, b, c, k in sources]; H.ferme(); v, w = H.lit(P[reste], N[reste], omni); ok = w > .02; out[reste[ok]] = v[ok]; reste = reste[~ok]
            if not len(reste): break
        dit('lumière reprise de', os.path.basename(f_), 'sans modèle :', len(reste), 'sur', len(P)); return out
    q_ = COUV.ravel(); LU = np.zeros((TH * TW, 3), np.float32); LU[q_] = tire(PO[..., :3].reshape(-1, 3)[q_], NO[..., :3].reshape(-1, 3)[q_], [(p0, n0, l0, 1.)]); LU = LU.reshape(TH, TW, 3); VE = {}
    pn = np.concatenate([l[2] for l in MENU]).reshape(-1, 3); nn_ = np.concatenate([l[4] for l in MENU]).reshape(-1, 3); VE['menu'] = tire(pn, nn_, [(pm, nm, vm_, 1.), (p0[::3], n0[::3], l0[::3], .02)])
    pn = np.concatenate([l[2] for l in FEUIL]).reshape(-1, 3); up_ = np.tile(np.array([[0, 0, 1.]], np.float32), (len(pn), 1)); VE['feuil'] = tire(pn, up_, [(pf, np.tile(np.array([[0, 0, 1.]], np.float32), (len(pf), 1)), vf, 1.)], pas=(.3, .8, 2., 6.))
    for _ in range(6):
        if COUV.all(): break
        s_ = np.zeros_like(LU); n_ = np.zeros(COUV.shape, np.float32)
        for dy, dx in ((0, 1), (0, -1), (1, 0), (-1, 0)): r = np.roll(COUV, (dy, dx), (0, 1)); s_ += np.roll(LU, (dy, dx), (0, 1)) * r[..., None]; n_ += r; PO = np.where((~COUV & r)[..., None], np.roll(PO, (dy, dx), (0, 1)), PO); NO = np.where((~COUV & r)[..., None], np.roll(NO, (dy, dx), (0, 1)), NO)
        z = ~COUV & (n_ > 0); LU[z] = s_[z] / n_[z][:, None]; COUV = COUV | z
    CACHE = 'rien'
elif os.path.exists(CACHE):
    z_ = np.load(CACHE); PO, NO, COUV, LU = [z_[k].astype(np.float32) if k != 'COUV' else z_[k] for k in ('PO', 'NO', 'COUV', 'LU')]; VE = {k[3:]: z_[k] for k in z_.files if k.startswith('VE_')}; dit('lumière déjà cuite', CACHE)
else:
    PO = cuit('POSITION', 1); NO = cuit('NORMAL', 1); COUV = (np.abs(NO[..., :3]).sum(2) > .01) & (NO[..., 3] > .5) if NO[..., 3].max() > 0 else np.abs(NO[..., :3]).sum(2) > .01; NO[..., :3] = NO[..., :3] * 2 - 1; dit('places et normales', round(float(COUV.mean()), 2), 'de la feuille')
    eteint(True, False); CI = cuit('DIFFUSE', SPP, {'DIRECT', 'INDIRECT'})[..., :3]; dit('ciel et lampes', CI[COUV].mean(0).round(3)); VE = {}
    for o in (om, of, ol):
        if o: VE[o.name] = sommets(o, max(8, SPP), {'DIRECT', 'INDIRECT'})
    if C.soleil_:
        eteint(False, True); SI = cuit('DIFFUSE', SPP, {'INDIRECT'})[..., :3]; CI = CI + SI * REB; dit('rebonds du soleil', SI[COUV].mean(0).round(3))
        for o in (om, of, ol):
            if o: VE[o.name] += REB * sommets(o, max(8, SPP), {'INDIRECT'})
    LU = CI
    # The grain goes away without crossing an edge: neighbours count when they are near in space and look the same way.
    def lave(A, tours=(1, 2, 4), sp=.10):
        P, N = PO[..., :3], NO[..., :3]; Q = COUV
        for t in tours:
            s_, w_ = A * .30, np.full(A.shape[:2] + (1,), .30, np.float32)
            for dy in (-1, 0, 1):
                for dx in (-1, 0, 1):
                    if not dx and not dy: continue
                    r = lambda X: np.roll(X, (dy * t, dx * t), (0, 1)); d = np.linalg.norm(r(P) - P, axis=2); w = np.exp(-(d / (sp * t)) ** 2) * np.clip((r(N) * N).sum(2), 0, 1) ** 12 * r(Q) * (.14 if dx and dy else .2); s_ = s_ + r(A) * w[..., None]; w_ = w_ + w[..., None]
            A = np.where(Q[..., None], s_ / w_, A)
        return A
    pas = 8. / TAILLE * 5; sys.path.insert(0, '/tmp/claude-0/s/676820219990/scratchpad/v192/cartes'); from oidn4 import debruite; LU = np.maximum(debruite(LU, COUV, int(os.environ.get('FILS', '3'))), 0); dit('grain enlevé (OIDN)')
    for _ in range(6):                                       # a few points beyond the edges, so that nothing dark bleeds in
        if COUV.all(): break
        s_ = np.zeros_like(LU); n_ = np.zeros(COUV.shape, np.float32)
        for dy, dx in ((0, 1), (0, -1), (1, 0), (-1, 0)): r = np.roll(COUV, (dy, dx), (0, 1)); s_ += np.roll(LU, (dy, dx), (0, 1)) * r[..., None]; n_ += r; PO = np.where((~COUV & r)[..., None], np.roll(PO, (dy, dx), (0, 1)), PO); NO = np.where((~COUV & r)[..., None], np.roll(NO, (dy, dx), (0, 1)), NO)
        z = ~COUV & (n_ > 0); LU[z] = s_[z] / n_[z][:, None]; COUV = COUV | z
def soude(E, ls):
    P = np.concatenate([l[2] for l in ls]).reshape(-1, 3); N = np.concatenate([l[4] for l in ls]).reshape(-1, 3); k = np.concatenate([np.round(P / .004), np.round(N * 2.2)], 1).astype(np.int32); _, i = np.unique(k, axis=0, return_inverse=True); i = i.ravel(); n = np.bincount(i); return np.stack([(np.bincount(i, E[:, c]) / n)[i] for c in range(3)], 1).astype(np.float32)
if not SANS:
    if om: VE['menu'] = soude(VE['menu'], MENU)
    if of and len(VE['feuil']) == sum(len(l[2]) * 3 for l in FP): VE['feuil'] = soude(VE['feuil'], FP)
if 'loin' in VE:                                             # both kinds of leaves, in the order of L
    a_, b_, o_ = 0, 0, []
    for l in FEUIL:
        n_ = len(l[2]) * 3
        if loin_(l): o_.append(VE['loin'][b_:b_ + n_]); b_ += n_
        else: o_.append(VE['feuil'][a_:a_ + n_]); a_ += n_
    VE['feuil'] = np.concatenate(o_); del VE['loin']
if not SANS and CACHE != 'rien' and (not os.path.exists(CACHE) or 'VP_menu' not in np.load(CACHE).files):
    os.path.exists(CACHE) and os.remove(CACHE); [os.remove(f) for f in sorted(glob.glob(D + '/tmp/lumiere_*.npz'), key=os.path.getmtime)[:-1]]; VPN = {k + n: (np.concatenate([l[i] for l in ls_]).reshape(-1, 3).astype(t)) for n, ls_ in (('menu', MENU), ('feuil', FEUIL)) for k, i, t in (('VP_', 2, np.float32), ('VN_', 4, np.float16))}; os.makedirs(D + '/tmp', exist_ok=True); np.savez(CACHE, PO=PO.astype(np.float32), NO=NO.astype(np.float16), COUV=COUV, LU=LU.astype(np.float16), **{'VE_' + k: v for k, v in VE.items()}, **VPN); dit('lumière gardée')
# ---------- The light made readable: no black hole anywhere, no speckle on small things ----------
REG = dict(plancher=.42, lift=(1.6, .40, .06), teinte=(1, .98, .95), feuil=.95, pas=.9); REG.update(getattr(C, 'reglage', {}))
if not SANS:
    lum_ = lambda A: A @ _poids; ks = np.flatnonzero(COUV.ravel()); sub = ks[::max(1, len(ks) // 260000)]; Ps, Ns, Ls = PO[..., :3].reshape(-1, 3)[sub], NO[..., :3].reshape(-1, 3)[sub], LU.reshape(-1, 3)[sub].astype(np.float32); ls = lum_(Ls); med = float(np.median(ls)); G1 = Champ(REG['pas']); G1.pose(Ps, Ns, Ls, ls / (ls + .15 * med)); G1.ferme(); G2 = Champ(.34); G2.pose(Ps, Ns, Ls, .5 * ls / (ls + .25 * med)); sm = {}
    for nom, ls_ in (('menu', MENU), ('feuil', FEUIL)):
        if ls_: sm[nom] = (np.concatenate([l[2] for l in ls_]).reshape(-1, 3), np.concatenate([l[4] for l in ls_]).reshape(-1, 3))
    if 'menu' in sm: P, N = sm['menu']; v = VE['menu']; lv = lum_(v); G2.pose(P[::2], N[::2], v[::2], (lv / (lv + .4 * med))[::2])
    G2.ferme()
    def plancher(A, P, N, k, omni=False):
        l = lum_(A); R_, w = G1.lit(P, N, omni); r_ = lum_(R_) * k; r_ = np.where(w > 1e-4, r_, .3 * med); l2 = (l ** 3 + r_ ** 3) ** (1 / 3); c = np.where((r_ > 1e-4)[:, None], R_ * k / np.maximum(r_, 1e-4)[:, None], 1.); return A + (l2 - l)[:, None] * c
    def monte(A):
        g_, s_, f_ = REG['lift']; T_, p_ = REG.get('haut', (9., 1.)); l = lum_(A)[:, None]; B = A * (1 + g_ * np.exp(-l / s_)) + f_ * np.array(REG['teinte'], np.float32); m = lum_(B)[:, None]; w = np.log1p(np.exp((m - T_) / .12)) * .12; return B * np.maximum(m - w * (1 - p_), 1e-4) / np.maximum(m, 1e-4)      # the open air a little lower: the sun shows
    def appoint(A, P, N, feuille=False):
        for x, y, z, ray, k, co, bo in REG.get('appoint', ()):     # a soft light without a source, only inside its box
            d = np.array([x, y, z], np.float32) - P; q = np.linalg.norm(d, axis=1); w = k * np.exp(-(q / ray) ** 2) * (.8 if feuille else .5 + .5 * (d * N).sum(1) / np.maximum(q, .05)); w = np.where(((P > np.array(bo[:3])) & (P < np.array(bo[3:]))).all(1), w, 0); A = A + w[:, None].astype(np.float32) * np.array(co, np.float32)
        return A
    if 'menu' in sm:
        P, N = sm['menu']; F, w = G2.lit(P, N); v = VE['menu']; t = np.where(w > .05, .80, 0)[:, None]; v = v * (1 - t) + F * t; VE['menu'] = appoint(monte(plancher(v, P, N, REG['plancher'])), P, N).astype(np.float32)
    if 'feuil' in sm:
        P, N = sm['feuil']; F, w = G1.lit(P, N, True); v = VE['feuil'] * .5 + F * .5; VE['feuil'] = (monte(np.maximum(v, F * REG['feuil'])) * REG.get('feuil_x', 1.)).astype(np.float32)
    A = LU.reshape(-1, 3).astype(np.float32); B_ = np.empty_like(A[ks])
    for i in range(0, len(ks), 400000): q = ks[i:i + 400000]; B_[i:i + 400000] = appoint(monte(plancher(A[q], PO[..., :3].reshape(-1, 3)[q], NO[..., :3].reshape(-1, 3)[q], REG['plancher'])), PO[..., :3].reshape(-1, 3)[q], NO[..., :3].reshape(-1, 3)[q])
    A[ks] = B_; LU = A.reshape(LU.shape); l = lum_(LU[COUV]); dit('lumière lisible : 5 % au-dessous de', np.percentile(l, 5).round(2), 'milieu', np.median(l).round(2), '95 % ', np.percentile(l, 95).round(2)); sys.path.insert(0, S + '/v192/cartes'); from oidn4 import bouche; LU = bouche(LU, COUV, 4)
LUM = float(np.clip(np.percentile(LU[COUV].max(1), 99.7) * 1.15, .6, 24)); MA = np.zeros((TH, TW), np.float32)
if C.mask is not None and not SANS: ref = max(1e-3, float(np.percentile(LU[COUV].mean(1), 92))); MA = np.clip(np.asarray(C.mask(PO[..., :3], NO[..., :3], np.clip(LU.mean(2) / ref, 0, 1)), np.float32) * np.ones((TH, TW), np.float32), 0, 1)
R8 = np.clip(LU / LUM, 0, 1) ** .5; im = np.concatenate([R8, 1 - MA[..., None] * .98], 2); im = Image.fromarray((im * 255 + .5).astype(np.uint8), 'RGBA'); im.save(f'{SO}/esc_{ID}_lum.webp', 'WEBP', quality=int(os.environ.get('Q', '82')), method=5, alpha_quality=60, exact=True); dit('lumière écrite', os.path.getsize(f'{SO}/esc_{ID}_lum.webp') // 1000, 'Ko, sommet', round(LUM, 2))

# ---------- The pack ----------
blob = bytearray(); parts = []
def range_(a):
    while len(blob) % 4: blob.append(0)
    p = len(blob); blob.extend(a.tobytes()); return p
i0 = {'menu': 0, 'feuil': 0}
for l in L:
    c, m, P, U, N = l[:5]; n = len(P) * 3; col = [np.round(P.reshape(-1, 3), 4), np.round(N.reshape(-1, 3), 2), np.round(U.reshape(-1, 2), 4)]
    if c == 'gros': col.append(np.round(l[5].reshape(-1, 2), 5))
    if c in i0: E = np.clip(VE[c][i0[c]:i0[c] + n] / LUM, 0, 1) ** .5; i0[c] += n; col.append(np.round(E * 60) / 60)
    q = np.concatenate(col, 1).astype(np.float32); _, first, inv = np.unique(q, axis=0, return_index=True, return_inverse=True); inv = inv.ravel()
    # an order that keeps neighbours together
    o = np.argsort(first, kind='stable'); rk = np.empty(len(o), np.int64); rk[o] = np.arange(len(o)); first = first[o]; inv = rk[inv]; q = q[first]; mn, mx = q[:, :3].min(0), q[:, :3].max(0); sz = np.maximum(mx - mn, 1e-5); u0 = q[:, 6:8].min(0); us = np.maximum(q[:, 6:8].max(0) - u0, 1e-5); base = np.floor(u0); u0 = u0 - base
    ps = np.zeros((len(q), 4), np.uint16); ps[:, :3] = np.round((q[:, :3] - mn) / sz * 65535); nn = np.zeros((len(q), 4), np.int8); v = N.reshape(-1, 3)[first]; nn[:, :3] = np.round(v * 127); uq = np.round((q[:, 6:8] - base - u0) / us * 65535).astype(np.uint16); d = dict(c=c, m=m, n=len(q), i=len(inv), w=int(len(q) > 65535), p=range_(ps), r=range_(nn), u=range_(uq), x=range_(inv.astype(np.uint32 if len(q) > 65535 else np.uint16)), mn=[round(float(a), 5) for a in mn], sz=[round(float(a), 5) for a in sz], uo=[round(float(a), 5) for a in u0], us=[round(float(a), 5) for a in us])
    if c == 'gros': d['l'] = range_(np.round(np.clip(l[5].reshape(-1, 2)[first], 0, 1) * 65535).astype(np.uint16))
    if c in i0: k8 = np.zeros((len(q), 4), np.uint8); k8[:, :3] = np.round(q[:, 8:11] * 255); d['k'] = range_(k8)
    parts.append(d)
K = np.concatenate([c for c in C.col] or [np.zeros((0, 3, 3), np.float32)]); ar = np.linalg.norm(np.cross(K[:, 1] - K[:, 0], K[:, 2] - K[:, 0]), axis=1); K = K[ar > 1e-5]; B = getattr(C, 'bord', np.zeros((0, 3, 3), np.float32)); KB = np.concatenate([K, B]); mn, mx = KB.reshape(-1, 3).min(0), KB.reshape(-1, 3).max(0); sz = np.maximum(mx - mn, 1e-5); colj = dict(n=len(KB), bord=len(B), p=range_(np.round((KB - mn) / sz * 65535).astype(np.uint16)), mn=[float(a) for a in mn], sz=[float(a) for a in sz])

# ---------- Where one walks: the bots, the distances, the sight ----------
bv = BVHTree.FromPolygons([tuple(map(float, p)) for p in KB.reshape(-1, 3)], [(i, i + 1, i + 2) for i in range(0, len(KB) * 3, 3)]); inf = C.infos; lim = Polygon(inf['lim']) if 'lim' in inf else rect(-20, -14, 20, 14); PAS = .35; NX = 320; X0 = -56.; niv = {}; UP = Vector((0, 0, 1)); DW = Vector((0, 0, -1)); ANG = [Vector((math.cos(a), math.sin(a), 0)) for a in np.arange(8) * pi / 4]
x0, y0, x1, y1 = lim.bounds
for i in range(int((x0 - X0) / PAS), int((x1 - X0) / PAS) + 1):
    for j in range(int((y0 - X0) / PAS), int((y1 - X0) / PAS) + 1):
        x, y = X0 + (i + .5) * PAS, X0 + (j + .5) * PAS
        if not lim.contains(Point(x, y)): continue
        z = 16.; hs = []
        for _ in range(12):
            h = bv.ray_cast(Vector((x, y, z)), DW, 40)
            if h[0] is None: break
            z = h[0].z - .02
            if h[1].z < .55: continue
            t = bv.ray_cast(h[0] + UP * .05, UP, 1.70)
            if t[0] is not None: continue
            if any(bv.ray_cast(h[0] + UP * e, a, .30)[0] is not None for e in (.62, 1.25) for a in ANG): continue
            hs.append(round(h[0].z, 3))
        if hs: niv[i, j] = hs
import heapq
def voisins(n):
    i, j, z = n
    for a, b in ((1, 0), (-1, 0), (0, 1), (0, -1), (1, 1), (1, -1), (-1, 1), (-1, -1)):
        for h in niv.get((i + a, j + b), ()):
            if abs(h - z) < (.42 if a and b else .34) or -2.6 < h - z < 0 and not (a and b): yield (i + a, j + b, h), math.hypot(a, b) * PAS + (1.2 if h < z - .5 else 0)
def case(p): c = [(abs(h - p[2]) + math.hypot(X0 + (i + .5) * PAS - p[0], X0 + (j + .5) * PAS - p[1]) * 2, (i, j, h)) for (i, j), hs in niv.items() if abs(X0 + (i + .5) * PAS - p[0]) < 1.6 and abs(X0 + (j + .5) * PAS - p[1]) < 1.6 for h in hs]; return min(c)[1] if c else None
def loin(d):
    D_ = {d: 0.}; q = [(0., d)]; av = {}
    while q:
        t, n = heapq.heappop(q)
        if t > D_[n]: continue
        for v, w in voisins(n):
            if t + w < D_.get(v, 1e9): D_[v] = t + w; av[v] = n; heapq.heappush(q, (t + w, v))
    return D_, av
rap = []; A, Bp, F = inf.get('A'), inf.get('B'), inf.get('drapeau')
if A and Bp and F:
    ca, cb, cf = case(A), case(Bp), case(F); rap.append(f'départ A {ca is not None}, départ B {cb is not None}, drapeau {cf is not None}')
    if ca and cb and cf:
        da, av = loin(ca); db, _ = loin(cb); g = lambda D_, n: D_.get(n, float('nan')); rap += [f'A vers B : {g(da, cb):.1f} m, soit {g(da, cb) / 5.6:.1f} s en courant', f'A vers le drapeau : {g(da, cf):.1f} m ; B vers le drapeau : {g(db, cf):.1f} m (écart voulu : moins de 1 m)', f'surface où l’on marche : {len(da) * PAS * PAS:.0f} m2, dont {sum(1 for n in da if n[2] > 1.2) * PAS * PAS:.0f} en hauteur']
        perdu = sum(1 for (i, j), hs in niv.items() for h in hs if (i, j, h) not in da and h < 6); rap.append(f'endroits où l’on tient debout sans pouvoir y aller : {perdu * PAS * PAS:.0f} m2')
        seul = [n for n in da if n not in loin(n)[0]] if False else []; piege = [n for n in list(da)[::97] if cb not in loin(n)[0]]; rap.append(f'trous d’où l’on ne sort pas : {len(piege)} sur {len(list(da)[::97])} essayés' + (' ' + str([(round(X0 + (i + .5) * PAS, 1), round(X0 + (j + .5) * PAS, 1), z) for i, j, z in piege[:5]]) if piege else ''))
        voit = 0; mx_ = 0
        for a in [(u, v) for u in (-1.5, 0, 1.5) for v in (-1.5, 0, 1.5)]:
            for b in [(u, v) for u in (-1.5, 0, 1.5) for v in (-1.5, 0, 1.5)]: p, q = Vector((A[0] + a[0], A[1] + a[1], ca[2] + 1.6)), Vector((Bp[0] + b[0], Bp[1] + b[1], cb[2] + 1.6)); e = q - p; voit += bv.ray_cast(p, e.normalized(), e.length)[0] is None
        rap.append(f'lignes de vue de départ à départ : {voit} sur 81 (voulu : 0)'); N_ = [n for n in da]; R_ = random.Random(5); lon = []
        for _ in range(4000): a, b = R_.choice(N_), R_.choice(N_); p, q = [Vector((X0 + (n[0] + .5) * PAS, X0 + (n[1] + .5) * PAS, n[2] + 1.5)) for n in (a, b)]; e = q - p; lon.append(e.length if e.length > .5 and bv.ray_cast(p, e.normalized(), e.length)[0] is None else 0)
        lon = np.array(lon); rap.append(f'deux points au hasard se voient : {(lon > 0).mean() * 100:.0f} % (bon : 18 à 35) ; plus longue vue : {lon.max():.1f} m ; vues de plus de 22 m : {(lon > 22).mean() * 100:.1f} %'); m_ = sorted((abs(da[n] - db[n]), da[n]) for n in da if n in db); rap.append(f'première rencontre possible à {min(max(da[n], db[n]) for n in da if n in db) / 5.6:.1f} s du départ')
        # what the bots take: one height for each place of their own grid (0.7 m), the level that joins the starts, the one asked by priorite where there are two
        CS = .7; NN = 160; nav = np.full((NN, NN), -32768, np.int16)
        for (i, j, z) in da:
            if n_ := True: I, J = int((X0 + (i + .5) * PAS + 56) / CS), int((56 - (X0 + (j + .5) * PAS)) / CS); x, y = X0 + (i + .5) * PAS, X0 + (j + .5) * PAS; haut_ = any(p.contains(Point(x, y)) for p in C.priorite); a = nav[J, I]; v = int(round(z * 100)); nav[J, I] = v if a == -32768 else (max(a, v) if haut_ else min(a, v) if abs(a - v) > 60 else int((a + v) / 2))
        inf['nav'] = dict(n=NN, pas=CS, p=range_(nav), vide=-32768)
rap.append(f'triangles : {sum(d["i"] // 3 for d in parts)} (gros {sum(d["i"] // 3 for d in parts if d["c"] == "gros")}, menu {sum(d["i"] // 3 for d in parts if d["c"] == "menu")}, feuilles {sum(d["i"] // 3 for d in parts if d["c"] == "feuil")}) ; chocs : {len(KB)} ; matières : {len(parts)}')
inf.update(ciel=round(fo * float(np.mean(hb) + np.mean(bb)) / 2, 3), lum=dict(f=f'esc_{ID}_lum.webp', max=round(LUM, 4)), cam=C.cam); inf.setdefault('air', {})
if C.soleil_: (a, b, c), q, f = C.soleil_; f = f * REG.get('soleil', 1.); inf['air'].update(cap=[a, c, -b], soleil=list(q), force=f)
else: inf['air'].setdefault('cap', [.3, .9, .2]); inf['air'].update(force=0., soleil=[1, 1, 1])
inf['lampes'] = [[round(v, 3) for v in (x, y, z)] + [list(c), wt] for x, y, z, c, wt, r, cone, vers in C.lampes]
noms = []
for d in parts:
    for n in (d['m'], MAT[d['m']].get('dessus')):
        if n and n not in noms: noms.append(n)
fi = {n: fiche(n) for n in noms}; json.dump(dict(carte=inf, mats=fi, parts=parts, col=colj), open(f'{SO}/plus_esc_{ID}.json', 'w'), separators=(',', ':'), ensure_ascii=False); open(f'{SO}/plus_esc_{ID}.bin', 'wb').write(blob)
imgs = sorted({f[k] for f in fi.values() for k in 'dna' if f.get(k)}); neuves = [n for n in imgs if os.path.exists(f'{IM}/{n}')]; po_ = sum(os.path.getsize(f'{IM}/{n}') for n in neuves); lu_ = os.path.getsize(f'{SO}/esc_{ID}_lum.webp'); open(f'{SO}/images.txt', 'w').write('\n'.join(neuves))
rap.append(f'poids : formes {len(blob) / 1e6:.2f} Mo, lumière {lu_ / 1e6:.2f} Mo, images neuves {po_ / 1e6:.2f} Mo ({len(neuves)}), images du jeu {len(imgs) - len(neuves)} ; total {(len(blob) + lu_ + po_) / 1e6:.2f} Mo (limite 6 environ, formes tassées {len(__import__('zlib').compress(bytes(blob), 6)) / 1e6:.2f} Mo)'); open(f'{SO}/controle.txt', 'w').write('\n'.join(rap)); print('\n'.join(rap)); dit('fini')
