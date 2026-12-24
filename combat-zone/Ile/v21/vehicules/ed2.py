p='/tmp/claude-0/s/676820219990/scratchpad/v21/vehicules/neuf/plus_finale3.py';s=open(p).read()
def r(a,b):
    global s
    assert s.count(a)>=1,a[:70]
    s=s.replace(a,b)
r('def partage(A, L, M, mats, total, layer="near"):','def partage(A, L, M, mats, total, layer="near", plus={}, cous=False):')
r('w = {o.name: aire(o, M) ** .55 * len(o.data.polygons) ** .22 for o in L}','w = {o.name: aire(o, M) ** .55 * len(o.data.polygons) ** .22 * next((v for k, v in plus.items() if o.name.startswith(k)), 1) for o in L}')
r('fin(q, max(8, int(want))) if tri_(q) > want else None','(fin if cous else light if tri_(q) < 60000 else plain)(q, max(8, int(want))) if tri_(q) > want else None\n        if tri_(q) > want * 1.6 + 40: fin(q, int(want * 1.3))')
r('partage(W_, r, T(-c) @ M, m_, 1750)','partage(W_, r[:1], T(-c) @ M, m_, 1250, cous=True); partage(W_, r[1:], T(-c) @ M, m_, 480)')
r('partage(A, fer, M, m_, 2000)','partage(A, fer, M, m_, 2300, plus={"Cylinder.003": 2.6, "Vert.005": 2, "Vert.006": 1.6, "Plane.026": 1.5, "Cylinder.010": 1.8})')
r('gomme, M_, 12, "far", A)','gomme, M_, 9, "far", A)');r('moyeu, M_, 8, "far", A)','moyeu, M_, 6, "far", A)')
r('(0, 1, 0), .20, n=9)','(0, 1, 0), .20, n=9, layers="near")')
r('    v = np.array(rgb) * np.clip(l / 150','    t = np.clip((np.minimum(g, b) - r - 6) / 14, 0, 1)[..., None]; a = a * (1 - t) + l * np.array([1.02, 1.06, .80]) * t       # blue-green spots\n    v = np.array(rgb) * np.clip(l / 150')
r('tole3 = pbr("Finale3 tole", grey("metal_plate", 0, 175) if "metal_plate" in GREY else tex("metal_plate"), tex("metal_plate", "n")','''def petit(n, k, s, f=None):
    """A picture of the kit, small, for what we build ourselves."""
    i = Image.open(tex(n, k)).convert("RGB").resize((s, s), Image.LANCZOS); a = np.asarray(i).astype(np.float32); return save(f(a) if f else a, f"Finale3{n.replace('_', '')}{k}.png")
gris3 = lambda m, g=.5: (lambda a: (lambda l: m + (l - l.mean()) * g)(np.asarray(Image.fromarray(a.mean(2).astype(np.uint8)).filter(__import__("PIL.ImageFilter", fromlist=["x"]).GaussianBlur(.7))).astype(np.float32)[..., None]) * np.ones(3))
tole3 = pbr("Finale3 tole", petit("metal_plate", "d", 512, gris3(170)), petit("metal_plate", "n", 512)''')
r('#SUITE','''# ---------- b) camion ----------
if want("camion"):
    O = ready("f953c51a"); o = O[0]; k = .92; M = turn(180) @ S(k) @ T((0, .65, 0))
    def clair(a): b = a * 1.42 + 7; l = b.mean(2, keepdims=True); b = b * (1 - .35 * np.clip((l - 150) / 60, 0, 1)); return np.clip(b * np.array([1.0, 1.02, .97]), 0, 225)
    src = o.data.materials[0]; mc = robe(src, "Finale3 camion", 2048, clair)
    # The file has only a colour: its light gives a little relief to the planks, the tyres and the cloth.
    h_ = Image.open(f"{GEN}/Finale3camion_col.png").convert("L").resize((1024, 1024), Image.LANCZOS); f_ = __import__("PIL.ImageFilter", fromlist=["x"]); h_ = np.asarray(h_.filter(f_.GaussianBlur(1.2))).astype(np.float32) - .7 * np.asarray(h_.filter(f_.GaussianBlur(14))).astype(np.float32)
    gx, gy = np.gradient(h_, axis=1), np.gradient(h_, axis=0); N_ = np.dstack([-gx * .055, gy * .055, np.ones_like(gx)]); N_ /= np.linalg.norm(N_, axis=2, keepdims=True); save((N_ * .5 + .5) * 255, "Finale3camion_nor.png")
    mc = pbr("Finale3 camion", f"{GEN}/Finale3camion_col.png", f"{GEN}/Finale3camion_nor.png", .78, None, .08)
    roue_ = lambda lo, hi: lo[0] > .9 and hi[1] < -2.1 and lo[1] > -3.45 and hi[2] < 1.25 and hi[0] - lo[0] < .6 and (hi[2] - lo[2]) < 1.25 and (lo[2] + hi[2]) / 2 < .75 and lo[0] > 0
    toutes = lambda lo, hi: abs(lo[0] + hi[0]) / 2 > 1.1 and hi[2] < 1.25 and any(abs((lo[1] + hi[1]) / 2 - y) < .40 for y in (-2.77, .775, 2.16)) and max(abs(lo[0]), abs(hi[0])) > 1.3 and min(abs(lo[0]), abs(hi[0])) > .93
    toile_i = lambda lo, hi: lo[2] > 1.9 and hi[2] > 3.2 and hi[1] > 3
    w_ = part(o, roue_); bache_ = part(o, toile_i); cab = part(o, lambda lo, hi: not toutes(lo, hi) and not toile_i(lo, hi))
    lo, hi = bounds([w_], M); print("ROUE camion", lo, hi, tri_(w_.data), "CAISSE", tri_(cab.data)); c = (lo + hi) / 2; rr = (hi.z - lo.z) / 2; Y_ = [-(y + .65) * k for y in (-2.77, .775, 2.16)]
    W_ = Asset("camion_roue"); W_.mesh(w_.data, T(-c) @ M @ w_.matrix_world, "near", mc); roue_loin(W_, rr, hi.x - lo.x); ground(W_)
    A = Asset("camion"); A.mesh(cab.data, M @ cab.matrix_world, "near", mc); into(A, [cab], M, mc, 0, 560, 0, True); cab.name = "cab"
    F0, X0, Y0, Y1 = 1.33, 1.345, -.12, -3.52                    # floor, half width inside, front and back of the bed
    bois3 = pbr("Finale3 plancher", petit("worn_planks", "d", 512, lambda a: a * .55 + a.mean() * .35), petit("worn_planks", "n", 512), .88, (.74, .70, .58))
    A.box((-X0, Y1 + .02, F0 - .05), (X0, Y0, F0), bois3, 1.5, col=False)
    bv = bv_([cab], M)
    for s in (-1, 1): signe(A, bv, (s * 4, -1.83, 1.66), (-s, 0, 0), (0, 0, 1), .20, n=4, eps=.012); signe(A, bv, (s * 4, 1.05, 1.62), (-s, 0, 0), (0, 0, 1), .15, n=4, eps=.012)
    signe(A, bv, (0, -6, 1.66), (0, 1, 0), (0, 0, 1), .20, n=4, eps=.012)
    ground(A); A.hull((-1.4, -3.6, .6), (1.4, 3.3, 2.0))
    # Open: rails that ten men hold; the bar is 1.14 m above the floor.
    R_ = Asset("camion_barres"); XB, ZB = 1.37, F0 + 1.14
    for s in (-1, 1):
        tube(R_, [(s * XB, Y0 + .02, 1.80), (s * XB, Y0 + .02, ZB - .10), (s * XB, Y0 - .08, ZB), (s * XB, Y1 + .12, ZB), (s * XB, Y1 + .02, ZB - .10), (s * XB, Y1 + .02, 1.80)], .026, noir_, 7, "near"); R_.bar((s * XB, Y0, ZB), (s * XB, Y1, ZB), .024, noir_, "far")
        tube(R_, [(s * XB, Y0, 2.16), (s * XB, Y1, 2.16)], .017, noir_, 6, "near")
        for i in range(5): y = Y0 + (Y1 - Y0) * i / 4; R_.bar((s * XB, y, 1.75), (s * XB, y, ZB), .022, noir_, "near far" if i in (0, 2, 4) else "near")
    tube(R_, [(-XB, Y0 + .02, ZB), (XB, Y0 + .02, ZB)], .026, noir_, 7, "near"); R_.bar((-XB, Y0, ZB), (XB, Y0, ZB), .024, noir_, "far"); tube(R_, [(-XB, Y0 + .02, 2.16), (XB, Y0 + .02, 2.16)], .017, noir_, 6, "near")
    for x in (-.55, 0, .55): R_.bar((x, Y0 + .02, 1.80), (x, Y0 + .02, ZB), .020, noir_, "near")
    ground(R_); R_.hull((-1.4, Y1, 1.8), (1.4, Y0, 2.4))
    # Shut: its cloth, a little higher than in the file, and two benches.
    C_ = Asset("camion_bache"); haut = 1.17; Z_ = 1.96 * k; K_ = T((0, 0, Z_)) @ Matrix.Diagonal((1, 1, haut, 1)) @ T((0, 0, -Z_)) @ M; C_.mesh(bache_.data, K_ @ bache_.matrix_world, "near", mc); print("BACHE", bounds([bache_], K_), tri_(bache_.data))
    lo, hi = bounds([bache_], K_); far_b = [(-1.38, 1.80), (-1.38, hi.z - .28), (-1.0, hi.z - .04), (1.0, hi.z - .04), (1.38, hi.z - .28), (1.38, 1.80)]; tl = pbr("Finale3 toile claire", (.40, .39, .30), rough=.95); tb = pbr("Finale3 ombre", (.05, .052, .045), rough=.95)
    for (xa, za), (xb, zb) in zip(far_b, far_b[1:]): C_.poly([(xa, lo.y, za), (xa, hi.y, za), (xb, hi.y, zb), (xb, lo.y, zb)], tl, 3, "far", False)
    C_.poly([(x, hi.y, z) for x, z in far_b[::-1]], tl, 3, "far", False); C_.poly([(x * .9, lo.y + .25, z) for x, z in far_b], tb, 3, "far", False)
    b2 = bv_([bache_], K_)
    for s in (-1, 1):
        signe(C_, b2, (s * 4, -1.80, 2.62), (-s, 0, 0), (0, 0, 1), .34, n=6, eps=.012); C_.box((s * 1.30, Y1 + .15, F0 + .41), (s * .92, Y0 - .10, F0 + .45), bois3, 1.5, layers="near", col=False)
        for y in (-.5, -1.8, -3.1): C_.box((s * 1.28, y - .03, F0), (s * .96, y + .03, F0 + .41), noir_, 1, layers="near", col=False)
    ground(C_); C_.hull((-1.4, Y1, 1.8), (1.4, Y0, 3.1))
    PLACES["camion"].update(roues=[g3((s * c.x, y, c.z)) for y in Y_ for s in (-1, 1)], rayon=round(rr, 3), roue="camion_roue", braque=[1, 0, 0], plancher=F0, barre=[XB, round(ZB, 2), round(-Y0, 2), round(-Y1, 2)], bancs=[.50, F0 + .45], phares=[g3((s * .835, 2.86, 1.28)) for s in (-1, 1)], echappement=g3((-1.15, .15, .70)), sieges=[g3((s * .47, .87, 1.52)) + [0] for s in (-1, 1)], drapeau=g3((-XB, Y1 + .05, 1.62)))
    atlas("Finale3 camion loin", {mc: f"{GEN}/Finale3camion_col.png", **{x: None for x in (noir_, gomme, moyeu, SIG, bois3, tl, tb)}}, [A, R_, C_, W_]); compte(A, R_, C_, W_); oust(O + [w_, bache_, cab])
#SUITE''')
open(p,'w').write(s)
