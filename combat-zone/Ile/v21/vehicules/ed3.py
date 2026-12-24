p='/tmp/claude-0/s/676820219990/scratchpad/v21/vehicules/neuf/plus_finale3.py';s=open(p).read()
def r(a,b):
    global s
    assert s.count(a)>=1,a[:70]
    s=s.replace(a,b)
r('def aire(o, M):','''def joint(L):
    """Pieces of one thing cut by the file become one again."""
    b = bmesh.new()
    for o in L: q = o.data.copy(); q.transform(o.matrix_world); b.from_mesh(q); bpy.data.meshes.remove(q)
    q = bpy.data.meshes.new("joint"); b.to_mesh(q); b.free(); q.materials.append(L[0].data.materials[0]); r = bpy.data.objects.new("joint", q); scene.collection.objects.link(r); return r
def aire(o, M):''')
r('partage(W_, r[:1], T(-c) @ M, m_, 1250, cous=True); partage(W_, r[1:], T(-c) @ M, m_, 480)','partage(W_, [joint(r)], T(-c) @ M, m_, 1750, cous=True)')
r('moyeu, M_, 6, "far", A)','moyeu, M_, 9, "far", A)')
r('w_ = part(o, roue_); bache_ = part(o, toile_i); cab = part(o, lambda lo, hi: not toutes(lo, hi) and not toile_i(lo, hi))','''arceau = lambda lo, hi: lo[2] > 2.05 and hi[2] > 3.2 and hi[0] - lo[0] > 2.8 and hi[1] < 3; banc = lambda lo, hi: lo[2] > 1.6 and hi[2] < 1.80 and hi[1] > 2 and hi[1] - lo[1] > 2 and hi[0] - lo[0] < 1
    w_ = part(o, roue_); bache_ = part(o, toile_i); arc_ = part(o, arceau); cab = part(o, lambda lo, hi: not toutes(lo, hi) and not toile_i(lo, hi) and not arceau(lo, hi) and not banc(lo, hi))''')
r('F0, X0, Y0, Y1 = 1.33,','F0, X0, Y0, Y1 = 1.374,')
r('    A.box((-X0, Y1 + .02, F0 - .05), (X0, Y0, F0), bois3, 1.5, col=False)\n','')
r('print("BACHE",','C_.mesh(arc_.data, K_ @ arc_.matrix_world, "near", mc); print("BACHE",')
r('C_.poly([(xa, lo.y, za), (xa, hi.y, za), (xb, hi.y, zb), (xb, lo.y, zb)], tl','C_.poly([(xa, lo.y, za), (xb, lo.y, zb), (xb, hi.y, zb), (xa, hi.y, za)], tl')
r('for x, z in far_b[::-1]], tl','for x, z in far_b], tl');r('for x, z in far_b], tb','for x, z in far_b[::-1]], tb')
r('oust(O + [w_, bache_, cab])','oust(O + [w_, bache_, cab, arc_])')
r('#SUITE','''# ---------- c) blinde ----------
if want("blinde"):
    O = ready("c99364af"); k = 1.25; M = turn(180) @ S(k) @ T((-1.5, 0, 0)); bo = {o.name: [np.array(v[:]) for v in bounds([o])] for o in O}
    def camo(a):
        """Its two colours become ours: our green and a clear sand; the brown of the hidden parts becomes grey steel."""
        a = a.astype(np.float32); l = (a * np.array([.35, .5, .15])).sum(2, keepdims=True); d = (a[..., :1] - a[..., 1:2]); s_ = np.clip((d - 8) / 14, 0, 1) * np.clip((l - 62) / 26, 0, 1); v = np.clip((-d - 3) / 8, 0, 1) * np.clip((l - 40) / 20, 0, 1); b_ = np.clip((a[..., 2:] - a[..., :1] - 12) / 20, 0, 1) * (1 - v)
        gris = np.minimum(l * 1.25 + 16, 165) * np.array([1.0, 1.0, .90]); q = gris * (1 - s_) * (1 - v) + (np.array([158, 148, 108]) * np.clip(l / 138, .35, 1.3)) * s_ * (1 - v) + (np.array(PEINT) * np.clip(l / 98, .4, 1.35)) * v
        rouge_ = np.clip((a[..., :1] - np.maximum(a[..., 1:2], a[..., 2:]) * 1.35 - 45) / 30, 0, 1); return np.clip(q * (1 - rouge_) + a * rouge_, 0, 235)
    src = {o.data.materials[0].name: o.data.materials[0] for o in O}; print("MATS", list(src))
    Z4 = [(.045, .34, .085, .385), (.005, .468, .045, .51)]
    mt = {"Material_Main": robe(src["Material_Main"], "Finale3 blinde caisse", 2048, camo, metal=.25), "Material.004": robe(src["Material.004"], "Finale3 blinde tourelle", 2048, lambda a: efface(camo(a), Z4, (158, 148, 108)), metal=.25), "Material.005": robe(src["Material.005"], "Finale3 blinde roues", 1024, lambda a: camo(a) * .92, metal=.2)}
    m_ = lambda o: mt[o.data.materials[0].name]
    pneu = [o for o in O if o.name.split("_")[0] in ("Circle.1611", "Circle.1610", "Circle.1357")]; r = coupe([o for o in pneu if "1357" in o.name][0], lambda x, y, z: x > 0, M); lo, hi = bounds([r], M); c = (lo + hi) / 2; rr = (hi.z - lo.z) / 2; print("ROUE blinde", lo, hi, rr, [bounds([o], M) for o in pneu])
    W_ = Asset("blinde_roue"); partage(W_, [r], T(-c) @ M, m_, 950, cous=True); roue_loin(W_, rr, hi.x - lo.x); ground(W_)
    canon_ = [o for o in O if o.name.split("_")[0] in ("Circle.1101", "Circle.1102", "Circle.1129")]
    antenne = [o for o in O if bo[o.name][1][2] > 2.3]
    def est_t(o): lo, hi = bo[o.name]; return lo[2] > 1.585 and lo[1] > -1.27 and hi[1] < .64 and not (hi[2] < 1.72 and lo[1] > .30)
    def devant(o): lo, hi = bo[o.name]; return lo[2] > 1.74 and hi[2] < 1.98 and hi[1] < -1.05 and lo[0] > 1.25 and hi[0] < 1.75
    tour = [o for o in O if o not in canon_ + antenne + pneu and (est_t(o) or devant(o))]; print("TOURELLE", len(tour), sum(tri_(o.data) for o in tour)); print("DEVANT", [(o.name.encode("ascii", "replace").decode(), bo[o.name][0].round(2).tolist(), bo[o.name][1].round(2).tolist()) for o in tour if not est_t(o)][:20])
    ress = [o for o in O if o.name.split("_")[0] in ("Circle.1575", "Circle.1569", "Circle.1235")]
    dim = lambda o: float((bo[o.name][1] - bo[o.name][0]).max()) * k; dim2 = lambda o: sorted(bo[o.name][1] - bo[o.name][0])[1] * k
    corps = [o for o in O if o not in tour + canon_ + antenne + pneu + ress]; gros_ = lambda L, t: [o for o in L if dim(o) > t]
    print("PETITS", len(corps), len(gros_(corps, .12)), len(tour), len(gros_(tour, .10)))
    A = Asset("blinde"); partage(A, gros_(corps, .12), M, m_, 7000); into(A, [o for o in corps if dim2(o) > .32 and len(o.data.polygons) > 3], M, m_, 0, 470, .3, True); ground(A); A.hull((-1.35, -2.8, .5), (1.35, 2.8, 2.05))
    bv = bv_([o for o in corps if dim2(o) > .3], M)
    for s in (-1, 1): signe(A, bv, (s * 4, -1.25, 1.72), (-s, 0, 0), (0, 0, 1), .22, n=4, eps=.012)
    piv = M @ Vector((1.5, -.45, 1.60)); cr = M @ Vector((1.445, -1.12, 1.85)); print("PIVOT", piv, cr, bounds(tour, M))
    B = Asset("blinde_tourelle"); partage(B, gros_(tour, .10), T(-piv) @ M, m_, 3300); into(B, [o for o in tour if dim2(o) > .30], T(-piv) @ M, m_, 0, 150, 0, True); b3 = bv_([o for o in tour if dim2(o) > .3], T(-piv) @ M)
    for s in (-1, 1): signe(B, b3, (s * 4, -.35, .30), (-s, 0, 0), (0, 0, 1), .15, n=4, eps=.012)
    ground(B); C = Asset("blinde_canon"); partage(C, canon_, T(-cr) @ M, m_, 420); into(C, canon_, T(-cr) @ M, m_, 0, 36, 0, True); gl, gh = bounds(canon_, M); ground(C)
    PLACES["blinde"].update(roues=[g3((s * c.x, y, c.z)) for y in (1.185 * k, 0, -1.185 * k) for s in (-1, 1)], rayon=round(rr, 3), roue="blinde_roue", braque=[1, .45, 0], pont=round(1.70 * k, 2), tourelle=dict(objet="blinde_tourelle", place=g3(piv)), canon=dict(objet="blinde_canon", place=g3(cr - piv)), bouche=g3((0, gh.y - cr.y, 0)), recul=.18, phares=[g3((s * .74, 2.86, 1.62)) for s in (-1, 1)], echappement=g3((1.30, -1.2, 1.9)))
    atlas("Finale3 blinde loin", {mt["Material_Main"]: f"{GEN}/Finale3blindecaisse_col.png", mt["Material.004"]: f"{GEN}/Finale3blindetourelle_col.png", mt["Material.005"]: f"{GEN}/Finale3blinderoues_col.png", **{x: None for x in (noir_, gomme, moyeu, SIG)}}, [A, B, C, W_]); compte(A, B, C, W_); oust(O + [r])
#SUITE''')
open(p,'w').write(s)
