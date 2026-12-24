"""What the second great ending needs beside plus_finale: the tank, the bars of the pick-ups, rope, small flag, badge.
python plus_finale2.py <models> <textures> <out> <folder of the downloaded files> [only,these]    Metres, tracks or feet at zero, front towards +y (north in the game)."""
import os, sys
HERE_ = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE_)
exec(compile(open(HERE_ + "/plus_finale.py").read().split("# ---------- a) The buggy")[0], "plus_finale", "exec"))
def frange(n): return [i / n for i in range(n + 1)]
# ---------- a) The bars of the pick-up ----------
if want("technique_barres"):
    A = Asset("technique_barres"); K = 1.62
    for s in (-1, 1):
        tube(A, [(s * .70, -.12, K), (s * .775, -.22, K), (s * .80, -.34, K), (s * .80, -2.06, K), (s * .80, -2.14, K - .03), (s * .80, -2.18, K - .11), (s * .825, -2.19, .74)], .024, noir_, 8)
        tube(A, [(s * .80, -1.12, K), (s * .845, -1.12, .84)], .020, noir_, 6); tube(A, [(s * .795, -.13, 1.16), (s * .825, -1.12, 1.16), (s * .81, -2.185, 1.16)], .016, noir_, 6)
        for y, z in ((-1.12, .85), (-2.19, .75)): A.box((s * .85 - .05, y - .05, z - .012), (s * .85 + .05, y + .05, z + .010), noir_, 1, layers="near", col=False)
        # Our mark, on a small plate between the bars.
        A.poly([(s * .838, -1.40, 1.19), (s * .838, -1.86, 1.19), (s * .838, -1.86, 1.55), (s * .838, -1.40, 1.55)][::-s], (pl_ := globals().get("pl_") or pbr("Finale2 plaque", (lambda im: save(im, "Finale2Plaque.png"))((lambda im, d: (d.rectangle((6, 6, 249, 193), outline=(70, 74, 66), width=4), chevrons(d, 128, 66, 50, ORANGE), im)[2])(*(lambda im: (im, ImageDraw.Draw(im)))(Image.new("RGB", (256, 200), (24, 27, 23))))), None, .7)), 1, "near far", False, [(0, 0), (1, 0), (1, 1), (0, 1)] if s < 0 else [(0, 1), (1, 1), (1, 0), (0, 0)])
        A.poly([(s * .834, -1.40, 1.19), (s * .834, -1.86, 1.19), (s * .834, -1.86, 1.55), (s * .834, -1.40, 1.55)][::s], noir_, 1, "near far", False)
        for y in (-1.43, -1.83):
            for z in (1.165, 1.55): A.box((s * .826 - .008, y - .012, z - .012), (s * .826 + .010, y + .012, z + .070 * (z > 1.3)), noir_, 1, layers="near", col=False)
    tube(A, [(-.81, -2.19, 1.04), (.81, -2.19, 1.04)], .016, noir_, 6)
    # The machine gun stands higher: it fires over the cab and between the men.
    lathe([(.050, 1.20), (.050, 1.29), (.040, 1.30), (.036, 1.66), (.062, 1.67), (.062, 1.70), (.030, 1.71), (.028, 1.745)], acier_, T((0, -1.02, 0)), 14, "near far", A)
    for a in range(3): A.bar((.16 * math.cos(a * 2.094 + .5), -1.02 + .16 * math.sin(a * 2.094 + .5), .62), (.036 * math.cos(a * 2.094 + .5), -1.02 + .036 * math.sin(a * 2.094 + .5), 1.34), .012, acier_)
    # Two ammunition boxes and a rolled cloth against the cab, a bag tied to the bar.
    ground(A); PLACES["technique_barres"].update(arme=g3((0, -1.02, 1.76)), tireur=g3((0, -1.99, .45)), drapeau=g3((-.80, -2.16, .90)), barre=[.80, 1.62, -.12, 2.06])
# ---------- b) The rope ----------
if want("corde"):
    h_, w_ = 256, 64; y, x = np.mgrid[0:h_, 0:w_]; q = ((x / w_ * 3 + y / h_ * 2) % 1); a = np.array([122, 112, 84]) * (.42 + .62 * np.sin(q * np.pi) ** .6)[..., None] * (.88 + .2 * bruit(h_, w_, 3))[..., None]
    co_ = pbr("Finale2 corde", save(a, "Finale2Corde.png"), None, .95); A = Asset("corde")
    for l, seg, n in (("near", 28, 7), ("far", 14, 3)):
        r = .021; sheet(A, lambda u, v: (r * math.cos(-u * math.tau) * (1 + .25 * (v > .985)), r * math.sin(-u * math.tau) * (1 + .25 * (v > .985)), -14 * v), n, seg, co_, lambda u, v: (u, v * 70), l)
    ground(A); PLACES["corde"].update(long=14)
# ---------- c) The small flag of the pick-ups ----------
if want("drapeau_pickup"):
    W_, H_ = 512, 334
    im = Image.new("RGB", (W_, H_), (20, 22, 20)); d = ImageDraw.Draw(im); chevrons(d, W_ // 2, 146, 100, ORANGE); a = np.asarray(im).astype(np.float32); y, x = np.mgrid[0:H_, 0:W_]; a *= (.90 + .12 * bruit(H_, W_, 40) + .05 * ((x // 2 + y // 2) % 2))[..., None]; save(a, "Finale2Drapeau.png"); fl = pbr("Finale2 drapeau", f"{GEN}/Finale2Drapeau.png", None, .92)
    A = Asset("drapeau_pickup"); lathe([(.016, 0), (.016, .30), (.011, .31), (.008, 1.74), (.014, 1.745), (.014, 1.77), (0, 1.785)], noir_, Matrix(), 8, "near far", A)
    f = lambda u, v: (0, -.012 - u * .95, 1.70 - v * .62); sheet(A, f, 16, 9, fl, lambda u, v: (u, 1 - v), "near"); sheet(A, f, 6, 3, fl, lambda u, v: (u, 1 - v), "far"); ground(A); PLACES["drapeau_pickup"].update(toile=[.62, .95])
# ---------- d) The badge ----------
if want("insigne"):
    A = Asset("insigne"); arg = pbr("Finale2 insigne metal", (.62, .60, .55), rough=.28, metal=.95); em = pbr("Finale2 insigne email", (.018, .021, .020), rough=.22, metal=.1); om = pbr("Finale2 insigne orange", (.80, .20, .025), rough=.25, metal=.15)
    def ecu(s, n=10):                                      # a shield with a soft point: right half from the top middle to the point
        P = [(0, 1.02), (.42, .93), (.86, 1.0), (.93, .30)] + [(.93 * math.cos(t * 1.45) ** .8, .30 - 1.40 * math.sin(t * 1.45) ** 1.15) for t in [i / n for i in range(1, n)]] + [(0, -1.16)]
        return [(x * s, y * s) for x, y in P] + [(-x * s, y * s) for x, y in P[1:-1][::-1]]
    def bloc(P, z0, z1, m, c=None):
        b = bmesh.new(); lo = [b.verts.new((x, y, z0)) for x, y in P]; hi = [b.verts.new((x, y, z1)) for x, y in P]
        if c: # bevelled rim
            r = [b.verts.new((x * c, y * c, z1 + .0012)) for x, y in P]
            for i in range(len(P)): b.faces.new((hi[i], hi[(i + 1) % len(P)], r[(i + 1) % len(P)], r[i]))
            b.faces.new(r)
        else: b.faces.new(hi)
        b.faces.new(lo[::-1])
        for i in range(len(P)): b.faces.new((lo[i], lo[(i + 1) % len(P)], hi[(i + 1) % len(P)], hi[i]))
        bmesh.ops.recalc_face_normals(b, faces=b.faces[:]); u = b.loops.layers.uv.new()
        me = bpy.data.meshes.new("i"); b.to_mesh(me); b.free(); me.materials.append(m); A.mesh(me, Matrix(), "near far")
    s = .031; bloc(ecu(s), -.0035, .0012, arg, .93); bloc(ecu(s * .84), .0022, .0030, em)
    for y in (.013, -.003):
        for q in (-1, 1): bloc([(0, y + .004), (q * .0165, y - .0125), (q * .0165, y - .0195), (0, y - .003)][::q], .0028, .0050, om)
    for q in (-1, 1): bloc([(q * .0325, .012), (q * .0415, .020), (q * .0405, .0125), (q * .0445, .0085), (q * .0385, .004), (q * .040, -.004), (q * .031, -.004)][::q], -.0025, .0008, arg)
    lathe([(.006, -.0085), (.006, -.0035)], arg, Matrix(), 10, "near", A); ground(A)
# ---------- e) The tank ----------
if want("char"):
    O = ready("7cb23d53"); n = lambda *k: [o for o in O if any(x in o.name for x in k)]; k = .94; sol = -1.081; M = S(k) @ T((0, .10, -sol))
    vert = lambda a: np.clip((lambda l: np.where(l > 1, (a * .55 + np.array([96, 100, 72]) / 60. * l * .62), a))(a.mean(2, keepdims=True)) * 1.35, 0, 255)
    def sans(q):                                           # no mark of anybody: small signs of the turret, cross of the rear lamp
        def f(a):
            a = a.copy(); r = a.shape[0] / 1024; c_ = lambda x0, y0, x1, y1, dy: a.__setitem__((slice(int(y0 * r), int(y1 * r)), slice(int(x0 * r), int(x1 * r))), a[int((y0 + dy) * r):int((y0 + dy) * r) + int(y1 * r) - int(y0 * r), int(x0 * r):int(x1 * r)].copy())
            if q == "turret": c_(25, 495, 43, 510, 17); c_(682, 494, 702, 510, 18)
            if q == "body": a[int(918 * r):int(944 * r), int(822 * r):int(850 * r)] = (30, 32, 26)
            return vert(a)
        return f
    mt = {}
    def m_(o):
        q = o.data.materials[0].name.split(".")[0]; q = "turret" if q == "l2_2" else q
        if q not in mt: mt[q] = robe(o.data.materials[0], "Finale2 char " + {"l2_2": "roues", "turret": "tourelle", "body": "caisse", "track": "chenille"}.get(q, q), 1024, sans(q) if q != "track" else (lambda a: a * 1.25), metal=.35)
        return mt[q]
    print("MATS", [(o.name, [m.name for m in o.data.materials]) for o in O if "wheel" not in o.name][:8])
    tk = n("track_0", "track.001"); wh = n("op wheel", "w wheel", "n wheel", "p wheel"); gun = n("gun_0"); tur = n("turret_0"); body = [o for o in O if o not in tk + wh + gun + tur]
    lo, hi = bounds(tur, M); gl_, gh_ = bounds(gun, M)
    V = verts(tur[0], M); bas = V[V[:, 2] < lo.z + .05]; c = (bas.min(0) + bas.max(0)) / 2; piv = Vector((0, float(c[1]), float(lo.z)))
    G = verts(gun[0], M); tip = G[G[:, 1] > gh_.y - .25]; ax = (tip.min(0) + tip.max(0)) / 2; cul = Vector((float(ax[0]), gl_.y + .35, float(ax[2])))
    def morceaux(o):
        """Loose pieces of a mesh, in place: [(faces as a new mesh object, low, high)]."""
        b = bmesh.new(); b.from_mesh(o.data); b.transform(M @ o.matrix_world); b.faces.ensure_lookup_table(); near_ = {}
        for v in b.verts: near_.setdefault((round(v.co.x, 4), round(v.co.y, 4), round(v.co.z, 4)), []).append(v)
        seen, R_ = set(), []
        for f in b.faces:
            if f.index in seen: continue
            st, g = [f], []; seen.add(f.index)
            while st:
                x = st.pop(); g.append(x.index)
                for v in x.verts:
                    for w in near_[(round(v.co.x, 4), round(v.co.y, 4), round(v.co.z, 4))]:
                        for y in w.link_faces:
                            if y.index not in seen: seen.add(y.index); st.append(y)
            P = np.array([v.co[:] for q in g for v in b.faces[q].verts]); R_.append((g, P.min(0), P.max(0)))
        def fait(L):
            k_ = set(q for g, _, _ in L for q in g); d_ = b.copy(); d_.faces.ensure_lookup_table(); bmesh.ops.delete(d_, geom=[f for f in d_.faces if f.index not in k_], context="FACES"); me = bpy.data.meshes.new("m"); d_.to_mesh(me); d_.free(); me.materials.append(o.data.materials[0]); q = bpy.data.objects.new(o.name + " m", me); scene.collection.objects.link(q); return q
        return R_, fait
    # The track: one link, and the road it follows. Its sliding is done in the game.
    tr = n("track_0")[0]; R_, fait = morceaux(tr); pad = [r for r in R_ if len(r[0]) == 36 and (r[1][0] + r[2][0]) / 2 > 1.40 * k and (r[2][0] - r[1][0]) > .15]; C = np.array([(r[1] + r[2]) / 2 for r in pad]); mil = C[:, 1:].mean(0)
    # In the order of the way: from one to its nearest neighbour.
    o_ = [int(np.argmin(C[:, 2] * 10 + abs(C[:, 1])))]; reste = set(range(len(C))) - set(o_)
    while reste: a = C[o_[-1]]; i = min(reste, key=lambda q: np.linalg.norm(C[q][1:] - a[1:]) + (10 if len(o_) == 1 and C[q][1] < a[1] else 0)); o_.append(i); reste.discard(i)
    way = C[o_][:, 1:]; print("CHENILLE", len(way), "maillons, pas", np.linalg.norm(np.diff(way, axis=0), axis=1).min(), np.linalg.norm(np.diff(way, axis=0), axis=1).max())
    p0 = C[o_[0]]; one = [r for r in R_ if p0[1] - .05 * k < (r[1][1] + r[2][1]) / 2 < p0[1] + .16 * k and (r[1][2] + r[2][2]) / 2 < p0[2] + .15]; print("MAILLON", [len(r[0]) for r in one])
    li = fait(one); xm = 1.328 * k; L_ = Asset("char_maillon"); into(L_, [li], T((-xm, -p0[1], -p0[2])), m_, 60, 0)
    L_.box((-.29, -.10, -.045), (.29, .10, .03), mt["track"], 1, layers="far", col=False); ground(L_)
    # Wheels: what turns goes apart, their arms stay with the hull.
    fixe, PL, done = [], {}, {}
    for o in wh:
        genre = "roue" if "op wheel" in o.name else "barbotin" if "w wheel" in o.name else "poulie" if "n wheel" in o.name else None
        if not genre: fixe.append(o); continue
        R_, fait = morceaux(o); big = max(R_, key=lambda r: min(r[2][1] - r[1][1], r[2][2] - r[1][2])); ce = (big[1] + big[2]) / 2; tourne = [r for r in R_ if np.linalg.norm(((r[1] + r[2]) / 2 - ce)[1:]) < .03]; arr = [r for r in R_ if not any(r is q for q in tourne)]
        rr = max((r[2][2] - r[1][2]) / 2 for r in tourne); PL.setdefault(genre, []).append([*g3((ce[0], ce[1], ce[2])), round(float(rr), 3)])
        if arr: fixe.append(fait(arr))
        if genre not in done and ce[0] > 0: done[genre] = 1; q = fait(tourne); W_ = Asset("char_" + genre); into(W_, [q], T((-float(ce[0]), -float(ce[1]), -float(ce[2]))), m_, dict(roue=460, barbotin=520, poulie=340)[genre], 60); print(genre, bounds([q]), rr); ground(W_)
    A = Asset("char"); into(A, body, M, m_, 7800, 0)
    def gros(o, t):                                        # what still counts far away
        R_, fait = morceaux(o); return fait([r for r in R_ if sorted(r[2] - r[1])[1] > t])
    into(A, [gros(o, .30) for o in body if len(o.data.polygons) > 2000], Matrix(), m_, 0, 1500, 0, True)
    MF = lambda o: Matrix() if o.name.endswith(" m") else M
    for o in fixe: into(A, [o], MF(o), m_, max(40, min(110, len(o.data.polygons) // 6)), 0)
    lo_, hi_ = ground(A); PLACES["char"]["bas"] = 0.0
    # Far away the tracks and the wheels are one plain shape.
    for s in (-1, 1):
        r = [(float(y), float(z)) for y, z in way[::4]]; b = bmesh.new(); I_ = [b.verts.new((s * (xm - .29), y, z)) for y, z in r]; J_ = [b.verts.new((s * (xm + .29), y, z)) for y, z in r]
        for i in range(len(r)): b.faces.new((I_[i], I_[(i + 1) % len(r)], J_[(i + 1) % len(r)], J_[i]))
        b.faces.new(J_); b.faces.new(I_[::-1]); bmesh.ops.recalc_face_normals(b, faces=b.faces[:]); b.loops.layers.uv.new(); me = bpy.data.meshes.new("c"); b.to_mesh(me); b.free(); me.materials.append(mt["track"]); A.mesh(me, Matrix(), "far")
    A.hull((-1.75, -3.7, .5), (1.75, 3.3, 1.7))
    B = Asset("char_tourelle"); into(B, tur, T(-piv) @ M, m_, 8200, 0); into(B, [gros(tur[0], .32)], T(-piv), m_, 0, 1300, 0, True); ground(B)
    # Our mark on both sides of the turret, painted on its skin.
    mw = T(-piv) @ M @ tur[0].matrix_world; bv = BVHTree.FromPolygons([mw @ v.co for v in tur[0].data.vertices], [p.vertices[:] for p in tur[0].data.polygons]); sig = P_("2 peinture orange", (.62, .17, .022), .8)
    for s in (-1, 1):
        b = bmesh.new(); b.loops.layers.uv.new(); cy, cz, w_, n_ = -1.32, .60, .30, 6
        def pose(y, z): h = bv.ray_cast(Vector((s * 3, y, z)), Vector((-s, 0, 0))); return Vector((h[0].x + s * .009, y, z)) if h[0] is not None else None
        for k_ in (0, -.62):
            for q in (-1, 1):
                for i in range(n_):
                    Q = [(q * w_ * a / n_, k_ * w_ * 1.5 / 1.5 + w_ * (1 - a / n_) - e - w_ * .5) for a, e in ((i, 0), (i + 1, 0), (i + 1, w_ * .5), (i, w_ * .5))]; v = [pose(cy + a, cz + z) for a, z in Q]
                    if any(x is None for x in v): continue
                    f = b.faces.new([b.verts.new(x) for x in v]); f.normal_update()
                    if f.normal.x * s < 0: f.normal_flip()
        print("SIGNE", s, len(b.faces)); me = bpy.data.meshes.new("s"); b.normal_update(); b.to_mesh(me); b.free(); me.materials.append(sig); B.mesh(me, Matrix(), "near far", None, False)
    C_ = Asset("char_canon"); into(C_, gun, T(-cul) @ M, m_, 1500, 220); ground(C_)
    PLACES["char"].update(tourelle=dict(objet="char_tourelle", place=g3(piv)), canon=dict(objet="char_canon", place=g3(cul - piv)), bouche=g3((0, gh_.y - cul.y, 0)), roues=PL, chenille=dict(x=round(xm, 3), y0=round(float(p0[2]), 3), route=[[round(-float(y), 3), round(float(z), 3)] for y, z in way])); oust(O)
# ---------- f) The case with one switch ----------
def pave(A, M, a, b_, m, layers="near far"):
    b = bmesh.new(); bmesh.ops.create_cube(b, size=1); b.transform(M @ T([(x + y) / 2 for x, y in zip(a, b_)]) @ Matrix.Diagonal((*[y - x for x, y in zip(a, b_)], 1))); b.loops.layers.uv.new(); b.normal_update(); me = bpy.data.meshes.new("pave"); b.to_mesh(me); b.free(); me.materials.append(m); A.mesh(me, Matrix(), layers)
if want("mallette"):
    A = Asset("mallette"); al = pbr("Finale2 mallette", (.34, .35, .35), rough=.38, metal=.8); mo = pbr("Finale2 mousse", (.030, .032, .034), rough=.95); ro = pbr("Finale2 rouge", (.55, .035, .02), rough=.35); ja = pbr("Finale2 jaune", (.72, .47, .05), rough=.6); L_, P, H_ = .17, .125, .036
    def coque(M, h, fond):
        for a, b in (((-L_, -P, 0), (L_, -P + .006, h)), ((-L_, P - .006, 0), (L_, P, h)), ((-L_, -P, 0), (-L_ + .006, P, h)), ((L_ - .006, -P, 0), (L_, P, h)), ((-L_, -P, 0), (L_, P, .005))): pave(A, M, a, b, al)
        pave(A, M, (-L_ + .006, -P + .006, .005), (L_ - .006, P - .006, fond), mo)
        for x in (-1, 1):
            for y in (-1, 1): pave(A, M, (x * (L_ - .008) - .012, y * (P - .008) - .012, h - .014), (x * (L_ - .008) + .012, y * (P - .008) + .012, h + .001), acier_, "near")
    # The hinge is on the far side (+y: ahead of the one who holds it), the lid stands open.
    coque(Matrix(), H_, .020); LM = T((0, P, H_)) @ RX(-105) @ T((0, -P, .022)) @ RX(180); coque(LM, .022, .012)
    pave(A, Matrix(), (-.075, -.060, .020), (.105, .055, .026), al)
    for i in range(7): pave(A, Matrix(), (-.066 + i * .025, -.057, .0258), (-.056 + i * .025, -.045, .0266), ja, "near")
    lathe([(.017, .026), (.017, .032), (.013, .033), (.013, .031)], acier_, T((.045, -.020, 0)), 16, "near far", A); lathe([(.0115, .031), (.0115, .041), (.0095, .0435), (0, .044)], ro, T((.045, -.020, 0)), 16, "near far", A)
    for x in (-.045, -.020): lathe([(.006, .026), (.006, .031), (0, .033)], ja if x < -.03 else pbr("Lumiere finale2 verte", (.10, .85, .22), rough=.4), T((x, .020, 0)), 10, "near", A)
    # Our mark inside the lid; the handle.
    om2 = P_("2 peinture orange", (.62, .17, .022), .8)
    for y in (.012, -.022):
        for s_ in (-1, 1):
            v = [LM @ Vector((x, z, .0128)) for x, z in ((0, y + .030), (s_ * .042, y - .010), (s_ * .042, y - .030), (0, y + .010))]; b = bmesh.new(); f = b.faces.new([b.verts.new(p) for p in v]); f.normal_update(); n_ = LM.to_3x3() @ Vector((0, 0, 1)); (f.normal.dot(n_) < 0) and f.normal_flip(); b.loops.layers.uv.new(); me = bpy.data.meshes.new("c"); b.to_mesh(me); b.free(); me.materials.append(om2); A.mesh(me, Matrix(), "near far")
    tube(A, [(-.045, -P, .018), (-.040, -P - .022, .018), (.040, -P - .022, .018), (.045, -P, .018)], .0055, noir_, 8, "near")
    ground(A)
    # The cover of the switch turns on its far edge.
    C_ = Asset("mallette_capot"); pave(C_, Matrix(), (-.021, -.044, 0), (.021, 0, .026), ro); pave(C_, Matrix(), (-.021, -.046, .010), (.021, -.044, .018), ja, "near"); ground(C_); PLACES["mallette"].update(capot=dict(objet="mallette_capot", place=g3((.045, .004, .027)), ferme=0, ouvert=1.75), bouton=g3((.045, -.020, .044)))
for A in ASSETS.values():
    if A.name not in PLACES or "taille" not in PLACES[A.name]: ground(A)
json.dump(PLACES, open(f"{OUT}/places.json", "w"), ensure_ascii=False, indent=1)
write("plus_finale2")
