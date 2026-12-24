"""The grenade stand, the forge, the two heavy weapons and what they fire.
python grenade.py <models> <textures> <out> <folder of the downloaded files>    Metres. Objects: feet at zero, front towards -y. Weapons: barrel to +y, origin above the trigger."""
import os, sys
HERE_ = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE_)
exec(compile(open(HERE_ + "/armes2.py").read().split("\n# --- ")[0], "armes2", "exec"))
_all = {}
def memo(names, **kw):
    """Same picture, same material, even when the file is opened again."""
    def f(o):
        k = o.data.materials[0].name.split(".")[0]; n = names.get(k) or "Arme " + {"DefaultMaterial": "caisse", "material": "caisse2"}.get(k, "C4" if "c4" in k else k)
        if n not in _all: _all[n] = look(o.data.materials[0], n, **kw)
        return _all[n]
    return f
def into(A, L, M, mats, near, far=0):
    n = sum(len(o.data.polygons) for o in L)
    for layer, want in (("near", near), ("far", far)):
        if not want: continue
        for o in L:
            q = o.evaluated_get(bpy.context.evaluated_depsgraph_get()); q = bpy.data.meshes.new_from_object(q); light(q, max(12, int(want * len(q.polygons) / n))); A.mesh(q, M @ o.matrix_world, layer, mats(o) if callable(mats) else mats)
def lathe(P, m, M=Matrix(), n=20, layers="near far", A=None):
    """A turned shape: (radius, height) from the bottom to the top."""
    b = bmesh.new(); R_ = [[b.verts.new((r * math.cos(i * math.tau / n), r * math.sin(i * math.tau / n), z)) for i in range(n)] if r > 1e-6 else [b.verts.new((0, 0, z))] for r, z in P]
    for p, q in zip(R_, R_[1:]):
        for i in range(n):
            v = [p[i % len(p)], p[(i + 1) % len(p)], q[(i + 1) % len(q)], q[i % len(q)]]; v = [x for k, x in enumerate(v) if x not in v[:k]]
            if len(v) > 2: b.faces.new(v)
    me = bpy.data.meshes.new("tour"); b.normal_update(); b.to_mesh(me); b.free(); me.materials.append(m); me.polygons.foreach_set("use_smooth", [True] * len(me.polygons)); me.set_sharp_from_angle(angle=.7)
    u = me.uv_layers.new()
    for l in me.loops: c = me.vertices[l.vertex_index].co; u.data[l.index].uv = (math.atan2(c.y, c.x) / math.tau * 2, c.z * 3)
    A.mesh(me, M, layers)
RX = lambda a: Matrix.Rotation(math.radians(a), 4, "X")
RY = lambda a: Matrix.Rotation(math.radians(a), 4, "Y")
P_ = lambda n, c, r, k=0: pbr(n, c, rough=r, metal=k)
# --- LG-6: six chambers, one barrel ---
O = ready("01361ceb"); by = {o.name.split("_")[1]: o for o in O}
b, L = islands(by["DarkSteel"]); f = next(f for f, lo, hi in L if abs(lo[1] - 6.48) < .03 and hi[1] > 8.5); V_ = np.array([v.co[:] for i in f for v in b.faces[i].verts]); c = V_.mean(0); _, _, vt = np.linalg.svd(V_ - c); fw = Vector(vt[0]); fw = fw if fw.y > 0 else -fw; b.free()
up = (Vector((0, 0, 1)) - fw * fw.z).normalized(); si = fw.cross(up); AX = Matrix((si, fw, up)).to_4x4()   # rows: right, forward, up
drum = lambda lo, hi: abs(lo[1] - 4.10) < .02 and abs(hi[1] - 5.96) < .02 or abs(lo[1] - 5.30) < .02 and abs(hi[1] - 6.48) < .02
B0 = AX @ T(-Vector(c)); k = .0785
noir = P_("LG6 polymere", (.0125, .013, .0135), .62); acier_ = P_("LG6 acier", (.034, .035, .037), .36, .9); pieces_ = P_("LG6 pieces", (.10, .10, .102), .42, .95); vert_ = P_("LG6 vert", (.040, .046, .027), .66)
mt = lambda o: {"DarkPlastic": noir, "DarkSteel": acier_, "Detail": pieces_, "PlasticDesert": vert_}[next(k for k in ("DarkPlastic", "DarkSteel", "Detail", "PlasticDesert") if k in o.name)]
dr = part(by["PlasticDesert"], drum); q = [B0 @ v.co for v in dr.data.vertices]; mid = sum(q, Vector()) / len(q); print("BARILLET axe", (mid * k)[:], "canon", 0)
# The trigger: where the hand comes.
tr = part(by["Detail"], lambda lo, hi: abs(lo[1] - 3.15) < .02 and abs(lo[2] - 4.09) < .02); t = [B0 @ v.co for v in tr.data.vertices]; ty = sum(v.y for v in t) / len(t); print("DETENTE", ty * k)
G_ = S(k) @ T((-mid.x, -ty, 0)) @ B0; axis = (G_ @ B0.inverted()) @ Vector((mid.x, mid.y, mid.z)); print("AXE", axis[:])
rest = [part(by["PlasticDesert"], lambda lo, hi: not drum(lo, hi)), by["DarkPlastic"], by["DarkSteel"], by["Detail"]]
# The pistol grip of the file is too fat for the gloves: a third thinner.
gi = by["DarkPlastic"]; I_ = (G_ @ gi.matrix_world).inverted()
for v in gi.data.vertices:
    p = G_ @ gi.matrix_world @ v.co
    if -.13 < p.y < .02 and p.z < -.045: f_ = min(1, (-.045 - p.z) / .03); p.x *= 1 - .34 * f_; v.co = I_ @ p
put("lance6", rest, G_, mt, 13500, 1500)
# The cylinder turns around its own axis: its origin is there.
put("lance6_barillet", [dr], T((0, 0, -axis.z)) @ G_, mt, 1500, 260); print("HAUTEUR", axis.z)
_m.clear()
# --- RK-1: the tube, and its rocket ---
O = ready("6c8683f0"); mt = memo({"VR_DefaultMaterial": "Arme RK1"}, gain=1.08); M = S(.622) @ turn(-90) @ T((.515, 0, 0)); fu = [o for o in O if o.name.startswith("Ojiva")]
put("rk", [o for o in O if o not in fu], M, mt, 14500, 1500); put("rk_fusee", fu, M, mt, 3600, 420); _m.clear()
# --- A 40 mm round, standing ---
laiton, ogive, pointe = P_("Douille 40 alu", (.36, .35, .32), .38, .95), P_("Obus vert", (.052, .064, .026), .55), P_("Obus or", (.46, .30, .055), .42, .8)
def round40(A, M, layers="near", n=16):
    lathe([(0, 0), (.0215, 0), (.0215, .004), (.0195, .005), (.0195, .008), (.0205, .010), (.0205, .046), (.0199, .048)], laiton, M, n, layers, A); lathe([(.0199, .048), (.0199, .060), (.0190, .070), (.0165, .080), (.0148, .083)], ogive, M, n, layers, A); lathe([(.0148, .083), (.0140, .091), (.0100, .097), (0, .099)], pointe, M, n, layers, A)
A = Asset("obus40"); round40(A, T((0, 0, -.05)), "near", 22); round40(A, T((0, 0, -.05)), "far", 8)
# --- C4 ---
O = ready("617d7546"); mt = memo({}, gain=1.); c, d = [f for f in (lambda L: (sum(((o.matrix_world @ v.co) for o in L for v in o.data.vertices), Vector()) / sum(len(o.data.vertices) for o in L), None))(O)][0], None
P0 = [o.matrix_world @ v.co for o in O for v in o.data.vertices]; lo, hi = [Vector([g(p[i] for p in P0) for i in range(3)]) for g in (min, max)]; c = (lo + hi) / 2
put("charge_c4", O, S(.0265) @ T((-c.x, -c.y, -lo.z)), mt, 4000, 260); _m.clear()
# --- Hammer of the forge ---
fer, manche_, brule = P_("Forge fer", (.085, .080, .074), .52, .7), pbr("Forge manche", tex("worn_planks"), tex("worn_planks", "n"), .8, (.78, .74, .66)), P_("Forge noir", (.018, .017, .016), .8, .3)
A = Asset("marteau_forge"); lathe([(0, 0), (.015, 0), (.0175, .06), (.0135, .20), (.0150, .34), (.0120, .37), (0, .37)], manche_, Matrix(), 12, "near far", A)
A.box((-.024, -.075, .325), (.024, .075, .375), fer, .4); lathe([(.024, 0), (.031, .006), (.031, .030), (.024, .036)], fer, T((0, .070, .35)) @ RX(-90), 14, "near far", A); lathe([(.024, 0), (.024, .02), (.008, .055), (0, .056)], fer, T((0, -.070, .35)) @ RX(90), 14, "near far", A)
# ---------- The grenade stand ----------
bois_, toile = pbr("Stand planches", tex("worn_planks"), tex("worn_planks", "n"), .85, (.66, .68, .66)), pbr("Stand toile", tex("grey_plaster_02"), tex("grey_plaster_02", "n"), .95, (.36, .40, .24))
fut_, olive = P_("Stand tube", (.075, .080, .058), .62, .3), pbr("Stand olive", grey("green_metal_rust", *GREY["green_metal_rust"]), tex("green_metal_rust", "n"), .7, (.23, .26, .15))
A = Asset("stand_grenade")
# Table: six planks on a folding frame.
for i in range(5): y = -.34 + i * .137; A.box((-.98, y, .800), (.98, y + .130, .832), bois_, 1.1)
for x in (-.86, .86):
    A.bar((x, -.32, 0), (x, .30, .80), .019, fut_); A.bar((x, .32, 0), (x, -.30, .80), .019, fut_)
for y in (-.31, .31): A.bar((-.92, y, .782), (.92, y, .782), .018, fut_)
A.bar((-.86, 0, .40), (.86, 0, .40), .016, fut_); A.hull((-.98, -.36, 0), (.98, .36, .84))
# Tray of rounds, a rocket laid down, two charges.
A.box((-.94, -.27, .832), (-.40, .17, .838), olive, .5)
for y in (-.27, .16): A.box((-.94, y, .832), (-.40, y + .012, .874), olive, .5)
for x in (-.94, -.412): A.box((x, -.27, .832), (x + .012, .172, .874), olive, .5)
for i in range(7):
    for j in range(5):
        if (i, j) in ((6, 0), (5, 0), (6, 1)): continue
        round40(A, T((-.895 + i * .075, -.215 + j * .082, .838)), "near", 7)
round40(A, T((-.30, -.235, .8535)) @ RX(90) @ turn(20), "near", 12); round40(A, T((-.20, -.19, .8535)) @ turn(62) @ RX(90), "near", 12)
O = ready("6c8683f0"); fu = [o for o in O if o.name.startswith("Ojiva")]; mt = memo({"VR_DefaultMaterial": "Arme RK1"}, gain=1.08)
for y, a in ((.21, 1.5), (.09, -2)): into(A, fu, T((.10, y, .873)) @ turn(a) @ S(.622) @ T((.91, 0, 0)), mt, 1300, 160)
_m.clear(); O = ready("617d7546"); mt = memo({})
for x, y, z, a in ((.36, -.18, .832, 12), (.62, -.20, .832, -8)): into(A, O, T((x, y, z)) @ turn(90 + a) @ S(.0265) @ T((-c.x, -c.y, -lo.z)), mt, 1100, 90)
_m.clear()
# Crates: one of rockets, two of shells, one open with grenades in straw.
def crate(f, name, x, y, z, a, long, near, far):
    O = ready(f); P0 = [o.matrix_world @ v.co for o in O for v in o.data.vertices]; l, h = [Vector([g(p[i] for p in P0) for i in range(3)]) for g in (min, max)]; m = (l + h) / 2; k = long / max(h.x - l.x, h.y - l.y); M = T((x, y, z)) @ turn(a) @ S(k) @ T((-m.x, -m.y, -l.z)); into(A, O, M, memo({"material": "Caisse roquettes", "DefaultMaterial": "Caisse munitions"}, gain=1.05), near, far); _m.clear()
    w, d, t = (h.x - l.x) * k / 2, (h.y - l.y) * k / 2, (h.z - l.z) * k; old = A.M; A.M = T((x, y, z)) @ turn(a); A.hull((-w, -d, 0), (w, d, t)); A.M = old; return t
h1 = crate("d3049e1b", "r", 1.62, .10, 0, 4, 1.05, 1500, 160); crate("d3049e1b", "r", 1.64, .14, h1, 11, 1.05, 1300, 110)
h2 = crate("d5d50dec", "m", -1.58, .06, 0, 92, .92, 1500, 140); crate("d5d50dec", "m", -1.62, .02, h2, 84, .92, 1300, 110)
crate("d5d50dec", "m", -.50, .10, 0, 90, .74, 1000, 90)
# The rack behind, with both launchers on their pegs.
for x in (-.82, .82): A.box((x - .035, .66, 0), (x + .035, .73, 1.86), bois_, 1.1); A.bar((x, .70, 1.2), (x, 1.10, 0), .024, bois_, metres=1.1)
for z in (.52, 1.16, 1.60): A.box((-.92, .640, z), (.92, .668, z + .15), bois_, 1.1)
def peg(x, z): A.bar((x, .645, z), (x, .515, z + .012), .011, fut_); A.bar((x, .515, z), (x, .513, z + .055), .011, fut_)
A.hull((-.92, .50, 0), (.92, 1.08, 1.85))
O = ready("6c8683f0"); mt = memo({"VR_DefaultMaterial": "Arme RK1"}, gain=1.08); into(A, [o for o in O if not o.name.startswith("Ojiva")], T((.02, .555, 1.665)) @ S(.622) @ T((.05, 0, 0)), mt, 3400, 420); peg(-.30, 1.62); peg(.20, 1.612)
O = ready("01361ceb"); mt = lambda o: {"DarkPlastic": noir, "DarkSteel": acier_, "Detail": pieces_, "PlasticDesert": vert_}[next(k for k in ("DarkPlastic", "DarkSteel", "Detail", "PlasticDesert") if k in o.name)]; into(A, O, T((.12, .560, 1.235)) @ turn(90) @ G_, mt, 4200, 420); peg(-.20, 1.205); peg(.26, 1.18)
for i in range(4): round40(A, T((-.60 + i * .07, .61, 1.31)), "near", 7)
# The canopy: canvas on four poles, that sags a little, and the lamp hung under it.
def Z(u, v): return 2.42 + .16 * (1 - (2 * v - 1) ** 2) - .07 * math.sin(u * math.pi) * (1 - abs(2 * v - 1)) - .035 * math.sin(u * math.pi * 2) ** 2
N_ = 8; X0, X1, Y0, Y1 = -2.05, 2.05, -.95, 1.25; g = lambda i, j: Vector((X0 + (X1 - X0) * i / N_, Y0 + (Y1 - Y0) * j / N_, Z(i / N_, j / N_)))
b = bmesh.new(); V2 = [[b.verts.new(g(i, j)) for j in range(N_ + 1)] for i in range(N_ + 1)]
for i in range(N_):
    for j in range(N_): b.faces.new((V2[i][j], V2[i + 1][j], V2[i + 1][j + 1], V2[i][j + 1]))
# The hem that hangs all around.
def hem(R1):
    low = [b.verts.new(v.co + Vector((0, 0, -.17 - .02 * math.sin(k * 2.3)))) for k, v in enumerate(R1)]
    for k in range(len(R1) - 1): b.faces.new((R1[k], low[k], low[k + 1], R1[k + 1]))
hem([V2[i][0] for i in range(N_ + 1)]); hem([V2[i][N_] for i in range(N_ + 1)][::-1]); hem(V2[0][::-1]); hem(V2[N_])
bmesh.ops.recalc_face_normals(b, faces=b.faces); me = bpy.data.meshes.new("toile"); b.to_mesh(me); u = me.uv_layers.new(); me.materials.append(toile); me.polygons.foreach_set("use_smooth", [True] * len(me.polygons)); me.set_sharp_from_angle(angle=.9)
for l in me.loops: q = me.vertices[l.vertex_index].co; u.data[l.index].uv = (q.x * .8, (q.y + q.z) * .8)
A.mesh(me, Matrix()); r = me.copy(); r.flip_normals(); A.mesh(r, Matrix())
for x in (X0 + .04, X1 - .04):
    for y in (Y0 + .04, Y1 - .04): lathe([(.05, 0), (.05, .012), (.021, .013), (.021, 2.44), (0, 2.44)], fut_, T((x, y, 0)), 10, "near far", A); A.hull((x - .03, y - .03, 0), (x + .03, y + .03, 2.4))
for y in (Y0 + .04, Y1 - .04): A.bar((X0 + .04, y, 2.40), (X1 - .04, y, 2.40), .014, fut_)
A.bar((X0 + .04, .05, 2.42), (X1 - .04, .05, 2.42), .014, fut_)
for y in (Y0 + .04, Y1 - .04):
    for x in (X0 + .04, X1 - .04): A.bar((x, y, 2.40), (x, .05, 2.42), .014, fut_)
lathe([(.006, 0), (.006, .30)], brule, T((0, .02, 2.10)), 6, "near", A); lathe([(.150, 0), (.148, .012), (.060, .085), (.030, .10), (.030, .13), (0, .13)], olive, T((0, .02, 1.99)), 18, "near far", A); lathe([(0, 0), (.026, .012), (.032, .035), (.020, .06), (.012, .07)], pbr("Stand ampoule", (.95, .80, .55), rough=.3), T((0, .02, 1.975)), 12, "near", A)
# ---------- The forge ----------
A = Asset("forge"); O = ready("bd128d8e"); mt = memo({"core1_MatSG": "Forge coeur", "inner_sup_MatSG": "Forge cadre", "outer_sup2_MatSG": "Forge bati", "out_conduit_MatSG": "Forge conduit"}, gain=1.05); k = .372
M = T((-.45, .55, .03)) @ S(k); into(A, O, M, mt, 13000, 1100); A.hull((-.45 - .88, .55 - .67, 0), (-.45 + .88, .55 + .85, 1.9)); A.hull((-.75, .25, 1.8), (-.15, .85, 2.7)); _m.clear()
# The bed of coals and hot bricks one sees through the window.
brique = pbr("Forge brique", tex("red_brick_03"), tex("red_brick_03", "n"), .9, (.55, .42, .36)); A.box((-.70, .32, .60), (-.20, .80, .735), brique, .8)
rr = random.Random(5); coal = P_("Forge charbon", (.05, .018, .008), .9)
for i in range(46): x, y, s = rr.uniform(-.66, -.24), rr.uniform(.34, .74), rr.uniform(.018, .034); o = Matrix.Rotation(rr.uniform(0, 3), 4, Vector((rr.random(), rr.random(), rr.random() + .1)).normalized()); old = A.M; A.M = T((x, y, .745)) @ o; A.box((-s, -s, -s * .8), (s, s, s * .8), coal, .2, layers="near", col=False); A.M = old
# Anvil on its stump, with the hoop of iron.
lathe([(.0, 0), (.275, 0), (.265, .10), (.262, .50), (.250, .515), (0, .515)], pbr("Forge billot", tex("worn_planks"), tex("worn_planks", "n"), .9, (.56, .56, .50)), T((.95, -.32, 0)), 18, "near far", A)
for z in (.09, .40): lathe([(.268, 0), (.274, .004), (.274, .040), (.268, .044)], fer, T((.95, -.32, z)), 18, "near far", A)
O = ready("3529b9ef"); into(A, O, T((.95, -.32, .513)) @ turn(6) @ S(.0085), memo({"Anvil_mtl": "Forge enclume"}, gain=.80, tint=(.62, .72, .80)), 642, 200); _m.clear(); A.hull((.62, -.55, 0), (1.28, -.09, .82))
fut2 = pbr("Forge fut", tex("green_metal_rust"), tex("green_metal_rust", "n"), .75, (.50, .50, .47), .3)
# Quenching drum, full of black water, and the tools hung on it.
lathe([(0, 0), (.27, 0), (.275, .01), (.275, .28), (.285, .29), (.275, .30), (.275, .56), (.285, .57), (.275, .58), (.275, .82), (.283, .83), (.268, .835), (.262, .82), (.262, .70)], fut2, T((1.55, .62, 0)), 24, "near far", A); lathe([(.262, 0), (0, .001)], P_("Forge eau", (.010, .012, .013), .06), T((1.55, .62, .72)), 24, "near far", A); A.hull((1.29, .36, 0), (1.81, .88, .83))
for x, l in ((-.10, .62), (.02, .70), (.13, .56)): A.bar((1.55 + x, .345, .84), (1.55 + x, .325, .84 - l), .0075, fer, "near"); A.bar((1.55 + x, .345, .84), (1.55 + x, .40, .86), .0075, fer, "near")
# A bench against the wall side: bars of steel, a vice.
for i in range(3): A.box((-2.30, .20 + i * .17, .80), (-1.50, .362 + i * .17, .84), bois_, 1.1)
for x in (-2.24, -1.56):
    for y in (.24, .66): A.box((x - .035, y - .035, 0), (x + .035, y + .035, .80), bois_, 1.1)
A.box((-2.27, .22, .22), (-1.53, .68, .25), bois_, 1.1); A.hull((-2.30, .20, 0), (-1.50, .71, .84))
for i, (y, a) in enumerate(((.60, .3), (.55, 0), (.50, -.4), (.575, .15))): A.bar((-2.26, y, .26 + .032 * (i % 2 + 1)), (-1.54, y + a * .06, .26 + .032 * (i % 2 + 1)), .015, fer, "near")
O = ready("d14165e9"); into(A, O, T((-1.72, .30, .84)) @ turn(-90 + 90) @ S(.046) @ T((0, 1.4, 0)), memo({"Material": "Forge etau"}, gain=1.), 2600, 160); _m.clear()
A.box((-2.22, .30, .84), (-1.98, .52, .90), olive, .5, layers="near", col=False); A.box((-2.20, .32, .90), (-2.0, .50, .905), brule, .5, layers="near", col=False)
# The pole with its lamp.
lathe([(.06, 0), (.06, .012), (.026, .014), (.022, 2.6), (0, 2.6)], fut_, T((1.92, -.28, 0)), 10, "near far", A); A.bar((1.92, -.28, 2.52), (1.42, -.28, 2.62), .014, fut_); lathe([(.150, 0), (.148, .012), (.060, .085), (.030, .10), (0, .10)], olive, T((1.42, -.28, 2.50)), 18, "near far", A); lathe([(0, 0), (.026, .012), (.032, .035), (.020, .05)], pbr("Stand ampoule", (.95, .80, .55), rough=.3), T((1.42, -.28, 2.485)), 12, "near", A); A.hull((1.88, -.32, 0), (1.96, -.24, 2.6))
write("plus_grenade")
