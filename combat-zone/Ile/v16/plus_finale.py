"""What arrives at the end of round 100: buggy, armoured car, pick-up with its gun, giant helicopter, fighter, bombs, shield, big bag, and the base that is built.
python plus_finale.py <models> <textures> <out> <folder of the downloaded files> [only,these]    Metres, wheels or feet at zero, front towards +y (north in the game). Parts that move have their origin on their axis."""
import os, sys
HERE_ = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE_)
ONLY = sys.argv[5].split(",") if len(sys.argv) > 5 else None
exec(compile(open(HERE_ + "/armes2.py").read().split("\n# --- ")[0], "armes2", "exec"))
import outils
from mathutils.bvhtree import BVHTree
from PIL import ImageFont
PLACES = {}                                                # what finale_objets.js says, in the axes of the game
def g3(v): return [round(float(v[0]), 3), round(float(v[2]), 3), round(float(-v[1]), 3)]
def want(n): return not ONLY or n in ONLY
RX = lambda a: Matrix.Rotation(math.radians(a), 4, "X")
RY = lambda a: Matrix.Rotation(math.radians(a), 4, "Y")
P_ = lambda n, c, r, k=0: pbr("Finale " + n, c, rough=r, metal=k)
PIC = []
def ready(f):
    p = f"{SK}/{f}/scene.gltf"; p = p if os.path.exists(p) else f"{SK}/{f}.glb"; s = set(bpy.data.objects); t = set(bpy.data.images); bpy.ops.import_scene.gltf(filepath=p); bpy.context.view_layer.update(); PIC.extend(i for i in bpy.data.images if i not in t)
    return [o for o in bpy.data.objects if o not in s and o.type == "MESH" and not o.name.startswith("Icosphere")]
def bounds(L, M=Matrix()):
    V = np.concatenate([verts(o, M) for o in L]); return Vector(V.min(0)), Vector(V.max(0))
def verts(o, M=Matrix()):
    v = np.empty(len(o.data.vertices) * 3); o.data.vertices.foreach_get("co", v); m = np.array(M @ o.matrix_world); return v.reshape(-1, 3) @ m[:3, :3].T + m[:3, 3]
def oust(L):
    """The files are heavy and memory is short: what is used goes away."""
    for o in L: me = o.data; bpy.data.objects.remove(o); me.users or bpy.data.meshes.remove(me)
    while PIC: bpy.data.images.remove(PIC.pop())
_l = {}
def robe(m, name, size=1024, edit=None, flat=False, metal=1.):
    """The clothes of a model: colour (edited), relief, and shade + roughness + metal, at the size asked for."""
    if name in _l: return _l[name]
    b = next(n for n in m.node_tree.nodes if n.type == "BSDF_PRINCIPLED"); out = {}
    for k in ("Base Color", "Normal", "Roughness"):
        todo = [l.from_node for l in b.inputs[k].links]
        while todo:
            n = todo.pop(0)
            if n.type == "TEX_IMAGE" and n.image: w, h = n.image.size; a = np.empty(w * h * 4, np.float32); n.image.pixels.foreach_get(a); out[k] = (np.clip(a.reshape(h, w, 4)[::-1, :, :3], 0, 1) * 255).round(); break
            todo += [l.from_node for i in n.inputs for l in i.links]
    p = f"{GEN}/{name.replace(' ', '')}"; c = out.get("Base Color")
    if c is None: r = pbr(name, tuple(b.inputs["Base Color"].default_value[:3]), rough=b.inputs["Roughness"].default_value, metal=b.inputs["Metallic"].default_value); _l[name] = r; return r
    if edit: c = edit(c)
    def save(a, q, s): i = Image.fromarray(np.clip(a, 0, 255).astype(np.uint8)); i = i.resize((max(1, i.width * s // max(i.size)), max(1, i.height * s // max(i.size))), Image.LANCZOS) if max(i.size) > s else i; i.save(q); return q
    n = save(out["Normal"], p + "_nor.png", min(size, 1024)) if "Normal" in out and not flat else None; r = save(np.dstack([out["Roughness"][..., 0], 255 - (255 - out["Roughness"][..., 1]) * min(1, metal + .25), out["Roughness"][..., 2] * metal]), p + "_arm_.png", 512) if "Roughness" in out else None
    _l[name] = pbr(name, save(c, p + "_col.png", size), n, .7, None, 1 if r else 0, r); return _l[name]
def loin(me, n):
    """The far copy: sewn, then cut down to the number asked for, whatever it takes."""
    outils.sewn(me, n, False)
    for _ in range(3):
        c = sum(len(p.vertices) - 2 for p in me.polygons); print("LOIN", me.materials[0].name if me.materials else "", n, c)
        if c <= n * 1.12: return
        b = bmesh.new(); b.from_mesh(me); bmesh.ops.remove_doubles(b, verts=b.verts[:], dist=max(np.ptp([v.co[:] for v in b.verts], 0)) * .004); b.to_mesh(me); b.free(); o = bpy.data.objects.new("t", me); scene.collection.objects.link(o); m = o.modifiers.new("d", "DECIMATE"); m.ratio = min(1, n / c); q = bpy.data.meshes.new_from_object(o.evaluated_get(bpy.context.evaluated_depsgraph_get())); b = bmesh.new(); b.from_mesh(q); b.to_mesh(me); b.free(); bpy.data.objects.remove(o)
def tri_(me): return sum(len(p.vertices) - 2 for p in me.polygons)
def miettes(me, n):
    """Loose crumbs that no longer simplify go, the smallest first."""
    if tri_(me) <= n * 1.25: return
    b = bmesh.new(); b.from_mesh(me); b.faces.ensure_lookup_table(); seen, I_ = set(), []
    for f in b.faces:
        if f.index in seen: continue
        st, g = [f], []; seen.add(f.index)
        while st:
            x = st.pop(); g.append(x)
            for v in x.verts:
                for y in v.link_faces:
                    if y.index not in seen: seen.add(y.index); st.append(y)
        I_.append((sum(x.calc_area() for x in g), g))
    k, no = len(b.faces), []
    for a, g in sorted(I_, key=lambda t: t[0]):
        if k <= n * 1.2 or len(no) and k - len(g) < n * .5: break
        no += g; k -= len(g)
    bmesh.ops.delete(b, geom=no, context="FACES"); b.to_mesh(me); b.free()
def into(A, L, M, mats, near, far=0, small=0, crumbs=False):
    """Pieces L put in an asset, shared out by their size; small: pieces under this length are left out far away."""
    n = sum(len(o.data.polygons) for o in L); big = [o for o in L if np.ptp(verts(o, M), 0).max() > small]
    for o in L if near else []:
        q = o.data.copy(); light(q, max(8, int(near * len(q.polygons) / n))); A.mesh(q, M @ o.matrix_world, "near", mats(o) if callable(mats) else mats)
    if not far or not big: return
    # Far away: all the pieces of one material are one shape, cut down together.
    G = {}
    for o in big: G.setdefault(mats(o) if callable(mats) else mats, []).append(o)
    nb = sum(len(o.data.polygons) for o in big)
    for m, K in G.items():
        b = bmesh.new(); b.loops.layers.uv.new("UVMap")
        for o in K:
            q = o.data.copy(); q.transform(M @ o.matrix_world); u = q.uv_layers.active
            if u: u.name = "UVMap"
            for x in [x.name for x in q.uv_layers if x.name != "UVMap"]: q.uv_layers.remove(q.uv_layers[x])
            q.materials.clear(); b.from_mesh(q); bpy.data.meshes.remove(q)
        for f in b.faces: f.material_index = 0
        q = bpy.data.meshes.new("loin"); b.to_mesh(q); b.free(); q.materials.append(m); loin(q, max(24, (w_ := int(far * sum(len(o.data.polygons) for o in K) / nb)))); crumbs or miettes(q, max(24, w_)); q.polygons.foreach_set("use_smooth", [True] * len(q.polygons)); q.set_sharp_from_angle(angle=.7); A.mesh(q, Matrix(), "far", m)
def lathe(P, m, M=Matrix(), n=20, layers="near far", A=None, v=3):
    """A turned shape: (radius, height) from the bottom to the top."""
    b = bmesh.new(); R_ = [[b.verts.new((r * math.cos(i * math.tau / n), r * math.sin(i * math.tau / n), z)) for i in range(n)] if r > 1e-6 else [b.verts.new((0, 0, z))] for r, z in P]
    for p, q in zip(R_, R_[1:]):
        for i in range(n):
            f = [p[i % len(p)], p[(i + 1) % len(p)], q[(i + 1) % len(q)], q[i % len(q)]]; f = [x for k, x in enumerate(f) if x not in f[:k]]
            if len(f) > 2: b.faces.new(f)
    me = bpy.data.meshes.new("tour"); b.normal_update(); b.to_mesh(me); b.free(); me.materials.append(m); me.polygons.foreach_set("use_smooth", [True] * len(me.polygons)); me.set_sharp_from_angle(angle=.7)
    u = me.uv_layers.new()
    for l in me.loops: c = me.vertices[l.vertex_index].co; u.data[l.index].uv = (math.atan2(c.y, c.x) / math.tau * 2, c.z * v)
    A.mesh(me, M, layers)
def tube(A, pts, r, m, n=8, layers="near far"):
    """A pipe through points."""
    for a, b in zip(pts, pts[1:]):
        a, b = Vector(a), Vector(b); q = (b - a).to_track_quat("Z", "Y").to_matrix().to_4x4(); lathe([(r, -r * .4), (r, (b - a).length + r * .4)], m, T(a) @ q, n, layers, A)
def sheet(A, f, nu, nv, m, uv, layers="near far", col=False):
    """A cloth: f(u, v) gives the point."""
    b = bmesh.new(); V = [[b.verts.new(f(i / nu, j / nv)) for j in range(nv + 1)] for i in range(nu + 1)]; U = {}
    for i in range(nu + 1):
        for j in range(nv + 1): U[V[i][j]] = uv(i / nu, j / nv)
    k = b.loops.layers.uv.new()
    for i in range(nu):
        for j in range(nv):
            q = b.faces.new((V[i][j], V[i + 1][j], V[i + 1][j + 1], V[i][j + 1])); q.smooth = True
            for l in q.loops: l[k].uv = U[l.vert]
    b.normal_update(); me = bpy.data.meshes.new("toile"); b.to_mesh(me); b.free(); me.materials.append(m); A.mesh(me, Matrix(), layers, None, col)
def ground(A):
    P = np.concatenate([x[0] for (l, _), v in A.g.items() if l == "near" for x in v]); lo, hi = P.min(0), P.max(0); PLACES.setdefault(A.name, {})["taille"] = [round(float(hi[0] - lo[0]), 2), round(float(hi[2] - lo[2]), 2), round(float(hi[1] - lo[1]), 2)]; PLACES[A.name]["bas"] = round(float(lo[2]), 3); return lo, hi
def paint(rgb, keep=.35, mean=None):
    """Army paint on a picture: its light stays, its colour changes."""
    def f(a): l = a.mean(2, keepdims=True); k = (l / (mean or np.median(l))); return np.array(rgb) * np.clip(k, .25, 2.6) * (1 - keep) + a * keep * (np.mean(rgb) / max(1, np.median(l)))
    return f
FONT = "/usr/share/fonts/opentype/inter/Inter-ExtraBold.otf"
def chevrons(d, x, y, s, c):
    """Our mark: two chevrons, one above the other. s: half width."""
    for k in (0, .62): d.polygon([(x, y - s + k * s * 1.5), (x + s, y + k * s * 1.5), (x + s, y + s * .5 + k * s * 1.5), (x, y - s * .5 + k * s * 1.5), (x - s, y + s * .5 + k * s * 1.5), (x - s, y + k * s * 1.5)], fill=c)
ORANGE = (214, 104, 24)
rng = np.random.default_rng(4)
def bruit(h, w, s):
    a = Image.fromarray((rng.random((max(2, h // s), max(2, w // s))) * 255).astype(np.uint8)).resize((w, h), Image.BICUBIC); return np.asarray(a).astype(np.float32) / 255
def save(a, n): p = f"{GEN}/{n}"; (a if isinstance(a, Image.Image) else Image.fromarray(np.clip(a, 0, 255).astype(np.uint8))).save(p); return p
# Materials of what we build ourselves.
_y, _x = np.mgrid[0:512, 0:512]; tissu_ = save((np.array([205, 203, 196]) * (.86 + .07 * ((_x // 2 + _y // 2) % 2) + .10 * bruit(512, 512, 90) + .06 * bruit(512, 512, 14) + .05 * bruit(512, 512, 3))[..., None]), "FinaleTissu.png")
olive = pbr("Finale olive", grey("green_metal_rust", *GREY["green_metal_rust"]), tex("green_metal_rust", "n"), .7, (.27, .30, .18))
acier_ = P_("acier", (.095, .10, .10), .5, .6); noir_ = P_("noir", (.022, .023, .024), .7); zinc = P_("zinc", (.30, .31, .31), .5, .45)
planche = pbr("Finale planches", tex("worn_planks"), tex("worn_planks", "n"), .85, (.80, .74, .62)); beton_ = pbr("Finale beton", tex("concrete_wall_008"), tex("concrete_wall_008", "n"), .92, (.95, .95, .92))
toile_ = pbr("Finale toile", tissu_, None, .95, (.30, .33, .19))
def lampe(n, c): return pbr("Lumiere finale " + n, c, rough=.4)

# ---------- a) The buggy ----------
def roue(name, L, M, mats, near, far):
    """One wheel: its hub at the origin, its outer face towards +x. Returns the four places."""
    A = Asset(name); lo, hi = bounds(L, M); c = (lo + hi) / 2; into(A, L, T(-c) @ M, mats, near, far); ground(A); return c, (hi.z - lo.z) / 2
if want("buggy"):
    O = ready("bfc52ee1"); n = lambda *k: [o for o in O if any(x in o.name for x in k)]
    mt = {"Body": robe(n("HOOD")[0].data.materials[0], "Finale buggy caisse", 2048, lambda a: a * np.array([1.62, 1.66, 1.42])), "Underrcarriage": robe(n("WINCH_Low")[0].data.materials[0], "Finale buggy dessous", 1024, lambda a: a * 1.35), "Interior": robe(n("INTERIOR_Low")[0].data.materials[0], "Finale buggy interieur", 1024, lambda a: a * 1.35), "Glass": pbr("Vitrage finale buggy", (.10, .13, .13), rough=.05)}
    m_ = lambda o: mt[o.data.materials[0].name.split(".")[0]]
    wh = n("ATAV_WHEEL"); k = 1.04; M = S(k) @ T((0, 0, .077)); PL = []
    for o in wh:
        r = part(o, lambda lo, hi: lo[0] > 0); lo, hi = bounds([r], M); c = (lo + hi) / 2; PL.append(c)
        if len(PL) == 1: roue("buggy_roue", [r], M, lambda o: mt["Underrcarriage"], 2100, 170); rr = (hi.z - lo.z) / 2
    det = n("SPRINGS", "SUSPENSION", "WISHBONE", "AXEL", "STEERINGROD", "WHEEL-ROD", "PARTSB_Low.003", "MUFFLER"); see = n("Glass_0", "WINDSHIELD"); seat = n("SEATBASE"); gm = n("GUNMOUNT"); no = wh + det + see + seat + gm + n("BONNETPIN", "PARTSB_Low.005", "PARTSB_Low.006")
    A = Asset("buggy"); into(A, [o for o in O if o not in no], M, m_, 8200); into(A, det, M, m_, 1500); into(A, see + gm, M, m_, 1500); into(A, seat, M, m_, 1700); into(A, n("HOOD", "CHASISBASE", "ROOF", "WINDSHIELD_Low.001_Body", "BAGGAGE", "ENGINECOVERS", "INTERIOR_Low", "FRAME"), M, m_, 0, 900, 0, True); into(A, n("LIGHTS_Low.001_Glass", "WINDSHIELD_Low.001_Glass"), M, m_, 0, 60, 0, True); lo, hi = ground(A)
    A.hull((-.98, lo.y if hasattr(lo, "y") else lo[1], .35), (.98, hi[1], 1.08)); A.hull((-.95, -1.95, 1.0), (.95, .5, 1.5))
    PLACES["buggy"].update(roues=[g3((s * abs(c.x), c.y, c.z)) for c in sorted(PL, key=lambda c: -c.y) for s in (-1, 1)], rayon=round(rr, 3), roue="buggy_roue", sieges=[g3((s * .36 * k, y, .62)) + [0] for y in (.06, -.72) for s in (-1, 1)], arme=g3((0, .02, 1.70 * k + .05)), phares=[g3((s * .60, 2.06, .98)) for s in (-1, 1)]); oust(O)
# ---------- b) The armoured car ----------
if want("quatre4"):
    O = ready("9aea4465"); n = lambda *k: [o for o in O if any(x in o.name for x in k)]
    ext = paint((104, 110, 78), .25, 34); src = n("body_mid_exterior")[0].data.materials[0]
    def ext_(a): l = a.mean(2, keepdims=True); red = (a[..., :1] - a[..., 1:2] > 14); a = np.where(red, 34, a); a = np.where(l > 170, 34, a); return ext(a)
    mt = {"exterior": robe(src, "Finale 4x4 blindage", 2048, ext_, metal=.25), "trim": pbr("Finale 4x4 ferrures", f"{GEN}/Finale4x4blindage_col.png", None, .6, (.34, .34, .37), .2), "wheel": robe(n("wheel_FL")[0].data.materials[0], "Finale 4x4 roues", 1024, lambda a: a.mean(2, keepdims=True) * np.array([1.02, 1.0, .93]), metal=.5), "interior": robe(n("dashboard")[0].data.materials[0], "Finale 4x4 interieur", 1024, lambda a: a * 1.3), "lights": robe(n("lights_front_lights")[0].data.materials[0], "Finale 4x4 feux", 512), "windows": pbr("Vitrage finale 4x4", (.06, .08, .085), rough=.04)}
    trim = n("bumper", "grill", "mirror", "rails", "hinges", "step_", "antennas", "rail_roof", "handle", "lights_front_ext", "roof_lights_ext", "fender")
    m_ = lambda o: mt["trim" if o in trim and "exterior" in o.data.materials[0].name else o.data.materials[0].name.split(".")[0]]
    k = .94; M = turn(180) @ S(k); wh = n("wheel_FL", "wheel_FR", "wheel_RL", "wheel_RR"); PL = [(lambda b: (b[0] + b[1]) / 2)(bounds([o], M)) for o in wh]; r = [o for o in wh if "FR" in o.name]; _, rr = roue("quatre4_roue", r, M, lambda o: mt["wheel"], 1900, 170)
    det = n("shock", "underside", "axle"); rest = [o for o in O if o not in wh + det]; inn = [o for o in rest if "interior" in o.data.materials[0].name or "_in_" in o.name]; out = [o for o in rest if o not in inn]
    A = Asset("quatre4"); into(A, out, M, m_, 10200); into(A, [o for o in out if any(x in o.name for x in ("body_front_ext", "body_mid_ext", "body_rear_ext", "fender", "bumper_ext", "grill", "door_FL_ext", "door_FR_ext", "door_RL_ext", "door_RR_ext", "door_rear_ext", "body_mid_win", "body_rear_win", "step_rear")) and "_in_" not in o.name and "extra" not in o.name], M, m_, 0, 900, 0, True); into(A, inn, M, m_, 1700, 0); into(A, det, M, m_, 900); ground(A)
    A.hull((-1.13, -2.95, .55), (1.13, 2.95, 1.5)); A.hull((-1.05, -2.95, 1.5), (1.05, 1.15, 2.5))
    PLACES["quatre4"].update(roues=[g3(c) for c in sorted(PL, key=lambda c: (-round(c.y), c.x))], rayon=round(rr, 3), roue="quatre4_roue", sieges=[g3((s * .52, y * k, 1.28)) + [0] for y in (.30, -.75) for s in (-1, 1)], portes=[g3((s * 1.0, y, 1.7)) for y in (.36, -.55) for s in (-1, 1)] + [g3((0, -3.0, 1.6))], arme=g3((0, -.05, 2.62)), phares=[g3((s * .98, 2.85, 1.29)) for s in (-1, 1)]); oust(O)
# ---------- c) The pick-up of the allies, and the heavy machine gun ----------
if want("technique"):
    O = ready("90ba9929"); n = lambda *k: [o for o in O if any(x in o.name for x in k)]; ba = n("Barrel")[0]; V = verts(ba); c = V.mean(0); _, _, vt = np.linalg.svd(V - c, full_matrices=False); fw = Vector(vt[0]); fw = fw if fw.y < 0 else -fw
    tilt = math.degrees(math.asin(fw.z)); hub = Vector(((bounds(n("Hinge"))[0] + bounds(n("Hinge"))[1]) / 2)); print("ARME inclinaison", tilt)
    box_ = n("Low_Box_ammo"); gun = [o for o in O if o not in box_ + n("Tripod_body")]
    memo_ = lambda o: (lambda q: robe(q, "Finale arme " + q.name.split(".")[0], 512 if "Set_002" in q.name or "Set_001" in q.name else 1024, lambda a: plain(np.clip(a * 1.25, 0, 255).astype(np.uint8), 9).astype(np.float32) if "Box" in q.name else a * 1.25))(o.data.materials[0])
    # The pivot is the hinge: the gun is laid level around it, the box of rounds stays as it was.
    k = 1.0; C = turn(180); G = C @ RX(tilt) @ T(-hub); B = C @ T(-hub); A = Asset("technique_arme"); into(A, gun, G, memo_, 8200); into(A, box_, B, memo_, 1900); A.box((-.045, -.60, -.07), (.045, .10, .075), noir_, 1, layers="far", col=False); lathe([(.030, 0), (.030, .30), (.016, .31), (.016, .92), (0, .93)], noir_, T((0, .09, .04)) @ RX(-90), 6, "far", A); A.box((-.36, -.16, -.27), (-.10, .02, -.06), olive, 1, layers="far", col=False)
    # The gun shield, cut from old plate.
    old = pbr("Finale plaque", tex("green_metal_rust"), tex("green_metal_rust", "n"), .8, (.52, .50, .40))
    for s in (-1, 1): A.poly([(s * .07, .36, -.16), (s * .46, .30, -.14), (s * .46, .27, .32), (s * .30, .29, .44), (s * .07, .34, .40)][::s], old, 1.2, "near far", False, None, True); A.bar((s * .06, .05, .0), (s * .10, .35, .02), .010, acier_)
    A.poly([(-.07, .355, -.16), (.07, .355, -.16), (.07, .36, -.05), (-.07, .36, -.05)], old, 1.2, "near far", False, None, True); lo, hi = ground(A)
    b0 = bounds([ba], G); PLACES["technique_arme"].update(bouche=g3(((b0[0].x + b0[1].x) / 2, b0[1].y, (b0[0].z + b0[1].z) / 2)), poignees=g3((0, lo[1], .02)), axe=[0, 0, 0]); oust(O)
    O = ready("4da54098"); n = lambda *k: [o for o in O if any(x in o.name for x in k)]
    k = 1.07; M = turn(180) @ S(k) @ T((0, 0, .117)); wh = n("Front_Left_Wheel", "Front_Right_Wheel", "Rear_Left_Wheel", "Rear_Right_Wheel"); PL = [(lambda b: (b[0] + b[1]) / 2)(bounds([o], M)) for o in wh]
    def sale(a): a = lettres(a) * np.array([.50, .48, .41]); l = a.mean(2, keepdims=True); return np.where(l < 9, 14, a)
    def lettres(a):                                        # the name pressed in the tailgate is filled with the rust under it
        if a.shape[0] < 1000 or a[int(.54 * a.shape[0]), int(.70 * a.shape[1])].sum() > 60: return a
        a = a.copy(); H_, W_ = a.shape[:2]; h = int(.062 * H_); y = int(.512 * H_); x0, x1 = int(.600 * W_), int(.692 * W_); a[y:y + h, x0:x1] = a[y + h + int(.02 * H_):y + 2 * h + int(.02 * H_), x0:x1][::-1]; return a
    mt = lambda o: robe(o.data.materials[0], "Finale technique " + o.data.materials[0].name.split(".")[0], {"phong2": 2048, "phong3": 2048, "lambert5": 512}.get(o.data.materials[0].name.split(".")[0], 256), sale if "phong2" in o.data.materials[0].name or "phong3" in o.data.materials[0].name else (lambda a: a * .55) if "lambert5" in o.data.materials[0].name else None, metal=.25)
    _, rr = roue("technique_roue", n("Front_Right_Wheel"), M, mt, 478, 120)
    A = Asset("technique"); into(A, [o for o in O if o not in wh + n("Badge", "Plate")], M, mt, 9000, 900, .12); lo, hi = ground(A)
    for y, z in ((2.40, .56), (-2.345, .36)): A.box((-.12, y - .004, z - .06), (.12, y + .004, z + .06), P_("plaque blanche", (.36, .35, .31), .7), col=False)
    # The mount in the back: a column with four feet, a ring; jerrycans, a net roll and an ammunition box.
    y0, z0 = -1.02, .60; lathe([(.17, 0), (.17, .018), (.055, .02), (.050, .56), (.075, .57), (.075, .62), (.035, .63), (.030, .70)], acier_, T((0, y0, z0)), 14, "near far", A)
    for a in range(4): A.bar((.30 * math.cos(a * 1.571 + .785), y0 + .30 * math.sin(a * 1.571 + .785), z0 + .015), (.05 * math.cos(a * 1.571 + .785), y0 + .05 * math.sin(a * 1.571 + .785), z0 + .30), .016, acier_)
    # A roll bar behind the cab, with two lamps.
    tube(A, [(-.80, -.10, .92), (-.70, -.12, 1.62), (.70, -.12, 1.62), (.80, -.10, .92)], .028, noir_, 8)
    for s in (-1, 1): lathe([(.0, 0), (.055, .004), (.075, .05), (.078, .075)], noir_, T((s * .38, -.11, 1.72)) @ RX(-90), 12, "near", A); lathe([(.074, .0), (0, .012)], P_("optique", (.55, .56, .52), .15, .2), T((s * .38, -.035, 1.72)) @ RX(-90), 12, "near", A)
    load("metal_jerrycan_green"); A.whole("metal_jerrycan_green", T((-.62, -.40, z0)) @ turn(90) @ S(1.), 900, 60); load("old_military_crate"); 
    A.hull((-.92, -2.4, .3), (.92, 2.4, 1.02)); A.hull((-.80, -.1, 1.), (.80, 1.2, 1.5)); ground(A)
    PLACES["technique"].update(roues=[g3(c) for c in sorted(PL, key=lambda c: (-round(c.y), c.x))], rayon=round(rr, 3), roue="technique_roue", sieges=[g3((-.38, .30, .62)) + [0], g3((.38, .30, .62)) + [0]], arme=g3((0, y0, z0 + .74)), tireur=g3((0, y0 - .95, z0)), benne=[g3((s * .52, y, z0)) for y in (-.75, -1.8) for s in (-1, 1)], phares=[g3((s * .68, 2.40, .84)) for s in (-1, 1)]); oust(O)
# ---------- d) The giant helicopter ----------
if want("helico_geant"):
    O = ready("1346cdc6"); by = lambda k: [o for o in O if o.name.startswith(k)]; k = 1.2; M = turn(90) @ S(k)
    def ex(a):                                             # one paint everywhere: the dark trim takes the green of its neighbours
        a = a.copy(); H_, W_ = a.shape[:2]; z = a[int(.688 * H_):int(.782 * H_), :int(.672 * W_)]; z[...] *= np.array([78, 82, 70]) / np.median(z.reshape(-1, 3), 0); return a * np.array([1.02, 1.08, 1.0])
    mt = {"Chinook_Exterior": robe(by("Retopo_Cube.013")[0].data.materials[0], "Finale helico coque", 2048, ex), "Chinook_Interior": robe(by("Plane.067_Chinook Interior")[0].data.materials[0], "Finale helico cabine", 1024, lambda a: a * 1.12, metal=.45), "Material": pbr("Vitrage finale helico", (.07, .09, .09), rough=.05)}
    m_ = lambda o: mt[o.data.materials[0].name.split(".")[0].replace(" ", "_")]
    rot = {"avant": by("Cylinder.009"), "arriere": by("Cylinder.004")}; ramp = by("Retopo_Cube.036"); drop = by("Retopo_Cube.035"); gear = by("Cylinder.008") + by("Cylinder.010"); cab = by("Cube.006") + by("Cube.028") + by("Cube.029"); inn = by("Plane.067_Chinook Interior"); hull_ = by("Retopo_Cube.013")
    A = Asset("helico_geant"); into(A, hull_, M, m_, 8800, 720); into(A, inn, M, m_, 5200); into(A, by("Cube.028") + by("Cube.029"), M, m_, 260, 0); into(A, gear, M, m_, 1200, 60, .5)
    into(A, [o for o in O if o not in hull_ + inn + cab + gear + ramp + drop + rot["avant"] + rot["arriere"]], M, m_, 2300, 120, 1.5); ground(A); F = A
    # The benches along both sides, one net per seat: drawn again, plain and sharp.
    net = mt["Chinook_Interior"]; us = lambda i: [(.115, .145), (.475, .145), (.475, .295), (.115, .295)]; zf = 1.357
    for s in (-1, 1):
        tube(F, [(s * 0.88, -5.9, zf + .44), (s * 0.88, 5.5, zf + .44)], .018, zinc, 6, "near"); tube(F, [(s * 1.31, -5.9, zf + 1.52), (s * 1.31, 5.5, zf + 1.52)], .016, zinc, 6, "near")
        for i in range(12):
            y = -5.88 + i * .95; b_ = y + .90
            F.poly([(s * 0.88, y, zf + .455), (s * 0.88, b_, zf + .455), (s * 1.32, b_, zf + .43), (s * 1.32, y, zf + .43)], net, 1, "near", False, us(i)); F.poly([(s * 1.32, y, zf + .43), (s * 1.32, b_, zf + .43), (s * 1.37, b_, zf + .95), (s * 1.37, y, zf + .95)], net, 1, "near", False, us(i)); F.poly([(s * 1.37, y, zf + .95), (s * 1.37, b_, zf + .95), (s * 1.31, b_, zf + 1.52), (s * 1.31, y, zf + 1.52)], net, 1, "near", False, us(i))
            F.bar((s * 0.88, y + .02, zf), (s * 0.88, y + .02, zf + .44), .012, zinc, "near")
    PL = {}
    for q, L in rot.items():
        V = verts(L[0], M); c = V.mean(0); _, _, vt = np.linalg.svd(V[::7] - c, full_matrices=False); up = Vector(vt[2]); up = up if up.z > 0 else -up
        near_ = V[np.linalg.norm(np.cross(V - c, np.array(up)), axis=1) < .5 * k]; h = (near_ - c) @ np.array(up); print("ROTOR", q, c, up, h.min(), h.max()); I_ = up.to_track_quat("Z", "Y").to_matrix().to_4x4().inverted(); B = Asset("helico_geant_" + q); into(B, L, I_ @ T(-Vector(c)) @ M, m_, 1100, 150); ground(B)
        PL[q] = dict(objet="helico_geant_" + q, place=g3(c), incline=[round(math.asin(max(-1, min(1, float(-up.y)))), 4), 0, round(math.asin(max(-1, min(1, float(-up.x)))), 4)], sens=1 if q == "avant" else -1, pales=3)
    # The ramp turns around the edge of the floor until its lip touches the ground.
    hx, hz = -5.16, 1.10; H = M @ Vector((hx, 0, hz)); V = verts(ramp[0], T(-H) @ M); V = np.concatenate([V] + [verts(o, T(-H) @ M) for o in ramp[1:]]); a = 0
    while a < 100 and (np.array(RX(a).to_3x3()) @ V.T)[2].min() > -H.z + .02: a += .5
    A = Asset("helico_geant_rampe"); into(A, ramp, T(-H) @ M, m_, 900, 60); ground(A); print("RAMPE", a, H)
    fl = min(v[2] for v in (verts(inn[0], M)[:, :].tolist()) if abs(v[0]) < .3 and -3 < v[1] < 3); print("PLANCHER", fl)
    A = F; w = 1.9 * k; A.hull((-w, -6.2 * k, .8 * k), (w, 6.6 * k, 3.6 * k)); A.hull((-.9 * k, -7.7 * k, 2.6 * k), (.9 * k, -4.6 * k, 5.2 * k))
    PLACES["helico_geant"].update(rotors=PL, rampe=dict(objet="helico_geant_rampe", place=g3(H), ferme=0, ouvert=round(math.radians(a), 4), seuil=g3((0, H.y - 2.1, 0))), plancher=round(fl, 3), soute=[g3((s * 1.1, y, fl)) for y in (-4.5, -3, -1.5, 0, 1.5, 3) for s in (-1, 1)], roues=[g3((s * 1.62 * k, y * k, 0)) for y in (2.16, -4.5) for s in (-1, 1)], pilotes=[g3((s * .75 * k, 6.1 * k, 1.75 * k)) for s in (-1, 1)]); oust(O)
# ---------- e) The fighter and what it drops ----------
if want("chasseur"):
    O = ready("01d9a26a"); n = lambda *k: [o for o in O if any(o.name.startswith(x) for x in k)]; k = .0988; M = turn(180) @ S(k) @ T((0, 0, -9.2))
    # National marks, numbers and badges: filled with the paint around them.
    MARKS = ((296, 94, 320, 138), (432, 90, 454, 134), (780, 148, 808, 178), (411, 501, 440, 531), (316, 388, 344, 442), (411, 388, 436, 442), (140, 572, 188, 609), (108, 586, 136, 626), (200, 540, 222, 570), (396, 644, 446, 681), (366, 628, 396, 666), (460, 682, 482, 710), (840, 518, 852, 560), (896, 518, 908, 560), (124, 432, 152, 480))
    def nue(a):
        a = a.copy(); H_, W_ = a.shape[:2]; q = H_ / 1000
        for x0, y0, x1, y1 in MARKS:
            y0, y1, x0, x1 = int(y0 * q), int(y1 * q), int(x0 * q), int(x1 * q); z = a[y0:y1, x0:x1]; e = np.concatenate([a[y0 - 3:y0, x0:x1].reshape(-1, 3), a[y1:y1 + 3, x0:x1].reshape(-1, 3)]); m = np.median(e, 0); l = np.linspace(0, 1, y1 - y0)[:, None, None]; z[...] = np.median(a[y0 - 3:y0, x0:x1].reshape(-1, 3), 0) * (1 - l) + np.median(a[y1:y1 + 3, x0:x1].reshape(-1, 3), 0) * l + rng.normal(0, 2, z.shape[:2] + (1,))
        for x0, y0, x1, y1 in ((76, 522, 222, 618), (334, 634, 476, 728)):   # the white line of the fin
            z = a[int(y0 * q):int(y1 * q), int(x0 * q):int(x1 * q)]; w = np.asarray(Image.fromarray(((z.min(2) > 188) * 255).astype(np.uint8)).filter(ImageFilter.MaxFilter(9))) > 0; z[w] = np.median(z[~w], 0)
        g = (a[..., 1] - np.maximum(a[..., 0], a[..., 2]) > 60) | (a[..., 1] - a[..., 2] > 70) & (a[..., 0] > 120); a[g] = a[g].mean(1, keepdims=True) * np.array([.9, .95, .9]); return a * np.array([.60, .63, .66])
    src = n("MainFuse")[0].data.materials[0]; img = next(x.image for x in src.node_tree.nodes if x.type == "TEX_IMAGE" and "baseColor" in (x.image.filepath + x.image.name)); w_, h_ = img.size; px = np.empty(w_ * h_ * 4, np.float32); img.pixels.foreach_get(px); px = px.reshape(h_, w_, 4); peau = robe(src, "Finale chasseur peau", 2048, nue, metal=.35); verre = pbr("Vitrage finale chasseur", (.14, .11, .05), rough=.04)
    # The canopy: its frame and its glass are told apart by the picture.
    ca = n("Canopy")[0]; me = ca.data; uv = me.uv_layers.active.data; gl = set()
    for f in me.polygons:
        c = sum((uv[l].uv for l in f.loop_indices), Vector((0, 0))) / len(f.loop_indices); c = px[int(c.y % 1 * (h_ - 1)), int(c.x % 1 * (w_ - 1))]
        if c[3] < .9 or c[0] - c[2] > .15: gl.add(f.index)
    A = Asset("chasseur"); print("VERRIERE", len(gl), len(me.polygons))
    for keep, m in ((True, verre), (False, peau)):
        b = bmesh.new(); b.from_mesh(me); b.faces.ensure_lookup_table(); bmesh.ops.delete(b, geom=[f for f in b.faces if (f.index in gl) != keep], context="FACES"); q = bpy.data.meshes.new("v"); b.to_mesh(q); b.free()
        if len(q.polygons): A.mesh(q, M @ ca.matrix_world, "near far", m)
    into(A, [o for o in O if o is not ca], M, peau, 20000); into(A, n("MainFuse", "NoseFuse", "Spine", "Tail_", "LeftCanard", "RightCanard", "LeftTip", "RightTip", "Nozzle"), M, peau, 0, 1000, 0, True)
    A.poly([tuple(M @ Vector(v)) for v in ((-7.0, -21, .7), (7.0, -21, .7), (7.0, -21, 6.4), (-7.0, -21, 6.4))], noir_, 1, "near far", False, None, True)   # the dark of the intakes
    # What hangs under the wings: missiles outside, bombs near the body.
    b, L_ = islands(n("Hardpoints")[0]); b.free(); H_ = sorted([((lo[0] + hi[0]) / 2, (lo[1] + hi[1]) / 2, lo[2], len(f)) for f, lo, hi in L_ if len(f) > 20], key=lambda t: t[0]); print("POINTS", [[round(v, 1) for v in t] for t in H_]); em = []
    for x, y, z, _ in [t for t in H_ if abs(t[0]) > 12]:
        p = M @ Vector((x, y, z)); bo = abs(x) < 27; em.append(dict(objet="bombe" if bo else "missile_air", place=g3(p - Vector((0, 0, .235 if bo else .09)))))
    lo, hi = ground(A); t0 = bounds(n("Nozzle"), M); zt = (t0[0].z + t0[1].z) / 2; PLACES["chasseur"].update(origine="milieu du fuselage", tuyeres=[g3((s * .45, t0[0].y, zt)) for s in (-1, 1)], rayon_tuyere=.38, emports=em, bouts=[g3((s * hi[0], (M @ Vector((0, 44, 0))).y, (M @ Vector((0, 0, 7.2))).z)) for s in (-1, 1)], pilote=g3(M @ Vector((0, -36, 16)))); oust(O)
    O = ready("62b79b0f"); lo, hi = bounds(O); k = 1.83
    def net(a): a = a.copy(); H_, W_ = a.shape[:2]; m = np.median(a.reshape(-1, 3), 0); dark = a.mean(2) < 92; z = np.zeros_like(dark); z[int(.80 * H_):int(.96 * H_), int(.10 * W_):int(.31 * W_)] = 1; z[int(.14 * H_):int(.56 * H_), int(.10 * W_):int(.42 * W_)] = 1; k_ = dark & z; k_ = np.asarray(Image.fromarray((k_ * 255).astype(np.uint8)).filter(ImageFilter.MaxFilter(7))) > 0; a[k_] = m; red = (a[..., 0] - a[..., 1] > 70); a[red] = a[red] * np.array([.42, .9, .9]); return a * np.array([.74, .76, .76])
    A = Asset("missile_air"); mt_ = robe(O[0].data.materials[0], "Finale missile", 1024, net); into(A, O, turn(-90 if True else 90) @ S(k) @ T(-(lo + hi) / 2), mt_, 2006, 260); ground(A); PLACES["missile_air"].update(origine="milieu", feu=g3((0, -1.83, 0))); oust(O)
    O = ready("707162a9"); lo, hi = bounds(O); k = .1136; c = (lo + hi) / 2; cor, ail, nez = P_("bombe corps", (.105, .115, .062), .62, .15), P_("bombe ailettes", (.075, .083, .050), .6, .2), P_("bombe nez", (.05, .052, .05), .4, .5); jau = P_("bombe bague", (.52, .40, .07), .6)
    cl = {"material": cor, "Color_E04": cor, "Color_E07": ail, "Color_E06": ail, "Color_E06_1": ail, "Color_M00": nez}
    A = Asset("bombe"); into(A, O, turn(180) @ S(k) @ T(-c), lambda o: cl.get(o.data.materials[0].name, cor), 4200, 400, 0, True); lathe([(.231, -.02), (.233, -.018), (.233, .018), (.231, .02)], jau, T((0, .30, 0)) @ RX(-90), 24, "near", A)
    for a in (45, 135, 225, 315): u = Vector((math.cos(math.radians(a)), 0, math.sin(math.radians(a)))); A.poly([tuple(u * .10 + Vector((0, -1.55, 0))), tuple(u * .26 + Vector((0, -1.60, 0))), tuple(u * .26 + Vector((0, -1.15, 0))), tuple(u * .14 + Vector((0, -.85, 0)))], ail, 1, "far", False)
    ground(A); PLACES["bombe"].update(origine="milieu"); oust(O)
# ---------- f) Worn by the assault soldiers ----------
if want("bouclier"):
    O = ready("142c4ec4"); lo, hi = bounds(O); K = Matrix.Diagonal((1.02, .95, .86, 1)); M = turn(180) @ K @ T((-(lo.x + hi.x) / 2, 0, -lo.z))
    def terne(a):
        a = a.copy(); r, g, b = a[..., 0], a[..., 1], a[..., 2]; o = (r - b > 38) & (r > 62) & (r - g > 16); l = a.mean(2); H_, W_ = a.shape[:2]
        a[o] = np.stack([l * .70, l * .72, l * .50], -1)[o]; hot = (r > 150) & (g < 90); hot = np.asarray(Image.fromarray((hot * 255).astype(np.uint8)).filter(ImageFilter.MaxFilter(9))) > 0
        y, x = np.nonzero(hot); a[y, x] = a[np.clip(y - int(.075 * H_), 0, H_ - 1), x]; w = (l > 150) & (r - b < 30); a[w] *= .62; return a * np.array([.86, .90, .80])
    nm = lambda o: robe(o.data.materials[0], "Finale bouclier " + o.data.materials[0].name.split(".")[0], 1024 if "shield" in o.data.materials[0].name else 512, terne if "shield" in o.data.materials[0].name else None)
    A = Asset("bouclier"); into(A, O, M, nm, 2640, 420); lo, hi = ground(A); PLACES["bouclier"].update(poignee=g3((0, lo[1] + .02, .80)), fenetre=g3((0, 0, 1.17)), devant="-z"); oust(O)
if want("sac_geant"):
    O = ready("2b4e4303"); num = lambda o: int(o.name.split("_")[1].split(".")[0]); keep = [o for o in O if num(o) not in (73, 82, 85, 64, 79, 70, 76, 22)]; k = .335
    def drap(a): a = a.copy(); H_, W_ = a.shape[:2]; z = a[int(.085 * H_):int(.205 * H_), int(.555 * W_):int(.655 * W_)]; z[...] = np.array([46, 48, 38]) + rng.normal(0, 4, z.shape[:2] + (1,)); return a * 1.02
    nm = lambda o: robe(o.data.materials[0], "Finale sac " + ("sangles" if "Strips" in o.data.materials[0].name else "tissu"), 1024, drap if "Strips" in o.data.materials[0].name else lambda a: a * .80)
    M = S(k) @ T((0, -.40, 0)); A = Asset("sac_geant"); into(A, keep, M, nm, 7600, 520, .12); lo, hi = bounds(keep, M); print("SAC", lo, hi)
    # A sleeping mat across the top, a rolled tent under it, a radio on the side with its aerial and its handset.
    mat_ = pbr("Finale natte", tex("dirty_carpet"), tex("dirty_carpet", "n"), .95, (.42, .48, .32)); sangle = P_("sangle", (.035, .036, .028), .9)
    def roll(x0, x1, y, z, r, m): 
        sp = [(0, 0)] + [(r * .30, .004), (r * .32, .0), (r * .62, .006), (r * .64, 0), (r * .92, .008), (r, .02)] + [(r * (1 + .02 * math.sin(i * 2.1)), .02 + (x1 - x0 - .04) * i / 6) for i in range(1, 7)] + [(r * .92, x1 - x0 - .008), (r * .64, x1 - x0), (r * .62, x1 - x0 - .006), (r * .32, x1 - x0), (0, x1 - x0)]
        lathe(sp, m, T((x0, y, z)) @ RY(90), 18, "near", A, 4); lathe([(0, 0), (r, .01), (r, x1 - x0 - .01), (0, x1 - x0)], m, T((x0, y, z)) @ RY(90), 9, "far", A, 4)
        for f in (.22, .78): lathe([(r * 1.0, 0), (r * 1.05, .002), (r * 1.05, .026), (r * 1.0, .028)], sangle, T((x0 + (x1 - x0) * f, y, z)) @ RY(90), 18, "near", A)
    roll(-.33, .33, -.135, hi.z + .055, .085, mat_); roll(-.27, .27, -.150, lo.z - .055, .072, pbr("Finale toile roulee", tissu_, None, .95, (.085, .095, .055)))
    R_ = ready("bdc91e03"); l2, h2 = bounds(R_); rk = .27; into(A, R_, T((.225, -.13, -.13)) @ turn(90) @ S(rk) @ T((-(l2.x + h2.x) / 2, -(l2.y + h2.y) / 2, -l2.z)) if False else T((.215, -.13, -.16)) @ turn(90) @ S(.95) @ T((-(l2.x + h2.x) / 2, -(l2.y + h2.y) / 2, -l2.z)), lambda o: robe(o.data.materials[0], "Finale radio", 1024, paint((58, 62, 44), .35)), 2200, 160, .1)
    ground(A); PLACES["sac_geant"].update(origine="milieu du dos du sac, contre le dos du soldat ; le sac part vers +z", antenne=g3((.215, -.13, .6)), pose=dict(os=3, y=1.16)); oust(O + R_)
# ---------- g) The base ----------
if want("tente_poste"):
    O = ready("bd3d3d8a"); k = 6.6; M = Matrix.Diagonal((k, k, k * 1.06, 1)) @ T((0, 0, .25)); n = lambda s: [o for o in O if s in o.data.materials[0].name]
    pal = {"Tentroof": ("Finale tente toit", 1024, lambda a: a * np.array([1.05, 1.10, .80]), False, 0.), "Base": ("Finale tente murs", 1024, lambda a: (a * .45 + np.median(a) * .55) * np.array([1.12, 1.15, .80]), False, 0.), "Pillar": ("Finale tente poteaux", 512, lambda a: a * .4 + a.mean(2, keepdims=True) * np.array([1.0, .84, .62])), "Woodsupport": ("Finale tente bois", 512, lambda a: a * .4 + a.mean(2, keepdims=True) * np.array([1.0, .84, .62])), "Ropes": ("Finale tente cordes", 256, None)}
    nm = lambda o: robe(o.data.materials[0], *pal[o.data.materials[0].name.split(".")[0]]); A = Asset("tente_poste"); into(A, n("Tentroof") + n("Base") + n("Woodsupport") + n("Pillar"), M, nm, 1900, 420); into(A, n("Ropes"), M, nm, 1600, 0); lo, hi = ground(A)
    w0, w1 = bounds(n("Base"), M); print("MURS", w0, w1); t = .06; b_, I2 = islands(n("Pillar")[0]); b_.free(); POT = [[round(float(v), 2) for v in M @ ((Vector(lo) + Vector(hi)) / 2)] for f, lo, hi in I2]; print("POTEAUX", POT, [tuple(M @ Vector(lo)) for f, lo, hi in I2])
    A.hull((w0.x, w0.y - t, 0), (w1.x, w0.y + t, w1.z)); A.hull((w0.x - t, w0.y, 0), (w0.x + t, w1.y, w1.z)); A.hull((w1.x - t, w0.y, 0), (w1.x + t, w1.y, w1.z)); r0, r1 = bounds(n("Tentroof"), M); A.hull((r0.x, r0.y, r1.z - .7), (r1.x, r1.y, r1.z - .5))
    # Two lamps on a wire, warm, seen from outside.
    lp = lampe("tente", (1., .74, .42))
    for x in (-2.2, 0, 2.2): A.bar((x, -.1, w1.z + .42), (x, -.1, w1.z + .02), .006, noir_, "near"); lathe([(.15, 0), (.145, .012), (.05, .085), (.02, .10), (0, .10)], olive, T((x, -.1, w1.z - .08)), 16, "near far", A); lathe([(0, 0), (.032, .012), (.04, .04), (.02, .07)], lp, T((x, -.1, w1.z - .115)), 10, "near far", A)
    PLACES["tente_poste"].update(ouverture="-z", interieur=[round(w1.x - w0.x, 2), round(w1.y - w0.y, 2)], lampes=[g3((x, -.1, w1.z - .1)) for x in (-2.2, 0, 2.2)], table=[.98, 0, 0, 1.571]); oust(O)
if want("mat_drapeau"):
    A = Asset("mat_drapeau"); A.box((-.42, -.42, -.25), (.42, .42, .22), beton_, 1.4); lathe([(.15, .22), (.15, .245), (.062, .25), (.055, 3.4), (.050, 3.42), (.044, 7.6), (.05, 7.61), (.05, 7.65), (.0, 7.66)], zinc, Matrix(), 14, "near far", A); lathe([(0, 0), (.05, .02), (.068, .065), (.05, .11), (0, .13)], P_("boule", (.42, .30, .09), .35, .8), T((0, 0, 7.64)), 12, "near far", A)
    for a in range(4): lathe([(.018, 0), (.018, .03), (0, .034)], noir_, T((.11 * math.cos(a * 1.571 + .785), .11 * math.sin(a * 1.571 + .785), .245)), 6, "near", A)
    tube(A, [(.075, 0, 7.56), (.085, 0, 4.4), (.075, 0, 1.35)], .005, P_("drisse", (.42, .40, .34), .9), 4, "near"); A.bar((.04, 0, 1.30), (.10, 0, 1.36), .010, zinc, "near"); A.hull((-.42, -.42, 0), (.42, .42, .22)); A.hull((-.07, -.07, 0), (.07, .07, 7.6)); ground(A)
    # The flag: dark cloth, two orange chevrons, nothing else.
    W_, H_ = 1024, 683; im = Image.new("RGB", (W_, H_), (38, 44, 36)); d = ImageDraw.Draw(im); chevrons(d, W_ // 2, 300, 205, ORANGE); a = np.asarray(im).astype(np.float32); y, x = np.mgrid[0:H_, 0:W_]; a *= (.90 + .10 * bruit(H_, W_, 60) + .05 * ((x // 2 + y // 2) % 2) + .06 * bruit(H_, W_, 5))[..., None]; hem = (x < 26) | (y < 14) | (y > H_ - 15) | (x > W_ - 15); a[hem] *= .8
    fl = pbr("Finale drapeau", save(a, "FinaleDrapeau.png"), None, .92); A = Asset("drapeau"); sheet(A, lambda u, v: (u * 2.1, .0, -v * 1.4), 24, 12, fl, lambda u, v: (u, 1 - v), "near"); sheet(A, lambda u, v: (u * 2.1, .0, -v * 1.4), 8, 4, fl, lambda u, v: (u, 1 - v), "far"); ground(A)
    PLACES["mat_drapeau"].update(drapeau=dict(objet="drapeau", haut=g3((.085, 0, 7.45)), bas=g3((.085, 0, 2.7)))); PLACES["drapeau"].update(origine="coin du haut, côté mât ; la toile part vers +x et descend ; 24 × 12 carreaux", large=2.1, haut=1.4)
RADAR = []
if want("projecteur") or want("radar"):
    O = ready("9addea6a"); k = 2.35; M = S(k) @ T((0, 0, 1.0))
    def vertarmee(a): a = a.copy(); a[:, :, :]; y = (a[..., 0] - a[..., 2] > 60) & (a[..., 1] > 60) & (a[..., 0] - a[..., 1] < 95); l = a.mean(2, keepdims=True); a[y] = (l * np.array([.78, .84, .52]))[y]; H_, W_ = a.shape[:2]; z = a[int(.40 * H_):int(.55 * H_), int(.64 * W_):int(.985 * W_)]; z[...] = np.median(z.reshape(-1, 3), 0) + (bruit(*z.shape[:2], 9)[..., None] - .5) * 14; z = a[int(.10 * H_):int(.175 * H_), int(.63 * W_):int(.72 * W_)]; z[...] = np.median(z.reshape(-1, 3), 0); return a
    mt = robe(O[0].data.materials[0], "Finale remorque", 1024, vertarmee); b, L = islands(O[0]); b.free()
    head = lambda lo, hi: lo[2] > .5 and hi[2] > .7; mast = lambda lo, hi: lo[2] > -.17 and lo[1] > .05 and hi[2] > .0 or (lo[1] > .15 and hi[2] > -.18 and lo[2] > -.67)
    sombre = pbr("Finale olive sombre", (.050, .056, .032), rough=.7)
    def attelage(A):                                      # the trailer seen from far
        A.box((-.63, -1.83, .72), (.63, .37, 1.84), sombre, 1.5, layers="far", col=False); A.box((-.08, .37, .72), (.08, 1.95, .80), noir_, 1.5, layers="far", col=False); A.box((-1.2, .24, .60), (1.2, .36, .72), noir_, 1.5, layers="far", col=False)
        for s in (-1, 1): lathe([(0, 0), (.36, .01), (.36, .24), (0, .25)], noir_, T((s * .87 - .125, -.74, .37)) @ RY(90), 10, "far", A); A.box((s * 1.28 - .04, .26, 0), (s * 1.28 + .04, .34, .75), noir_, 1.5, layers="far", col=False)
    A = Asset("projecteur"); into(A, O, M, mt, 9000); attelage(A); A.bar((0, .55, .75), (0, .55, 4.2), .07, noir_, "far"); A.bar((-.40, .55, 4.05), (.40, .80, 4.05), .05, noir_, "far"); lo, hi = ground(A)
    # The glass of the four lamps shines.
    # Each head is a box: its glass is its largest face among those that look forward.
    lx = lampe("projecteur", (1., .93, .78)); PLL = []
    for f, lo_, hi_ in L:
        if len(f) != 92 or lo_[2] < .5: continue
        q = [(a + b) / 2 for a, b in zip(lo_, hi_)]; le = part(O[0], lambda lo, hi: max(abs((lo[i] + hi[i]) / 2 - q[i]) for i in range(3)) < .003 and hi[0] - lo[0] > .15); me = le.data; big = max((p for p in me.polygons if p.normal.y > .1), key=lambda p: sum(r.area for r in me.polygons if r.normal.dot(p.normal) > .985 and abs((r.center - p.center).dot(p.normal)) < .006)); nn = big.normal.copy(); cc = big.center.copy(); b2 = bmesh.new(); b2.from_mesh(me); bmesh.ops.delete(b2, geom=[x for x in b2.faces if x.normal.dot(nn) < .93 or x.calc_area() < .002], context="FACES"); c = sum((x.calc_center_median() * x.calc_area() for x in b2.faces), Vector()) / sum(x.calc_area() for x in b2.faces); print("VERRE", len(b2.faces), sum(x.calc_area() for x in b2.faces), nn); b2.to_mesh(me); b2.free(); A.mesh(me, T(nn * .006) @ M, "near far", lx); A.mesh(me, T(nn * -.12) @ M, "far", sombre); PLL.append(g3(M @ c + nn * .03) + g3(nn))
    print("LAMPES", PLL)
    A.hull((-.68, -1.85, 0), (.68, .40, 1.85)); A.hull((-.12, .38, 0), (.12, .75, 4.2)); PLACES["projecteur"].update(lampes=PLL, eclaire="-z et vers le bas")
    if want("radar"):
        A = Asset("radar"); body = part(O[0], lambda lo, hi: not mast(lo, hi) and not head(lo, hi)); into(A, [body], M, mt, 5200); attelage(A); top = (M @ Vector((0, 0, -.16))).z
        D = ready("ed6850e6"); base = lambda lo, hi: hi[2] < -.9 or lo[2] < -.9; kd = 1.35
        def gd(a): l = a.mean(2, keepdims=True); return a * .5 + l * np.array([.36, .39, .30])
        md = robe(D[0].data.materials[0], "Finale radar", 1024, gd); y0 = M @ Vector((0, -.32, 0)); c0 = Vector((0, .17, 0)); DM = T((0, y0.y, top + kd * 1.0 - .02)) @ turn(180) @ S(kd) @ T(-c0)
        into(A, [part(D[0], lambda lo, hi: base(lo, hi) and hi[2] < 0)], DM, md, 600, 60); ground(A); A.hull((-.68, -1.85, 0), (.68, .40, 1.95))
        zt = top + kd * (1.0 - .24); B = Asset("radar_parabole"); into(B, [part(D[0], lambda lo, hi: not (base(lo, hi) and hi[2] < 0))], T((0, -y0.y, -zt)) @ DM, md, 2200, 260); ground(B); PLACES["radar"].update(parabole=dict(objet="radar_parabole", place=g3((0, y0.y, zt)))); PLACES["radar_parabole"].update(origine="axe vertical, sur le cône"); oust(D)
    oust(O)
if want("table_carte"):
    # The map: our own drawing, contour lines, roads, a river, arrows that close around the last zone.
    W_, H_ = 1024, 640; h = bruit(H_, W_, 210) * 1.0 + bruit(H_, W_, 90) * .45; f = (h * 14) % 1; a = np.ones((H_, W_, 3), np.float32) * np.array([196, 190, 160]); a[h > .78] = (168, 182, 138); e = np.minimum(f, 1 - f); a[e < .045] = (150, 122, 84); wide = (np.floor(h * 14) % 5 == 0) & (e < .075); a[wide] = (124, 94, 60); a[h < .34] = (150, 176, 184)
    im = Image.fromarray(a.clip(0, 255).astype(np.uint8)); d = ImageDraw.Draw(im); [d.line([(x, 0), (x, H_)], fill=(120, 128, 120), width=1) for x in range(0, W_, 102)]; [d.line([(0, y), (W_, y)], fill=(120, 128, 120), width=1) for y in range(0, H_, 102)]
    d.line([(0, 420), (190, 396), (380, 330), (560, 338), (760, 250), (1024, 236)], fill=(84, 70, 58), width=9); d.line([(0, 420), (190, 396), (380, 330), (560, 338), (760, 250), (1024, 236)], fill=(214, 172, 96), width=5); d.line([(560, 338), (600, 480), (590, 640)], fill=(96, 84, 74), width=4)
    for x, y in ((520, 316), (536, 300), (560, 312), (578, 352), (548, 356), (512, 344), (590, 322)): d.rectangle((x, y, x + 13, y + 9), fill=(70, 62, 56))
    ft = ImageFont.truetype(FONT, 22); d.text((604, 300), "ZONE 100", font=ft, fill=(150, 24, 18)); d.text((150, 356), "VALBRUNE", font=ft, fill=(52, 48, 42)); d.text((770, 262), "POSTE SÉMAPHORE", font=ft, fill=(52, 48, 42)); d.ellipse((470, 262, 640, 406), outline=(176, 26, 18), width=6)
    for p, q in (((250, 150), (450, 262)), ((880, 430), (668, 372)), ((420, 570), (512, 424)), ((840, 120), (660, 256))): p, q = Vector(p), Vector(q); u = (q - p).normalized(); s = Vector((-u.y, u.x)); d.line([tuple(p), tuple(q - u * 20)], fill=(176, 26, 18), width=9); d.polygon([tuple(q), tuple(q - u * 30 + s * 17), tuple(q - u * 30 - s * 17)], fill=(176, 26, 18))
    a = np.asarray(im).astype(np.float32) * (.86 + .16 * bruit(H_, W_, 24))[..., None]
    for x in (256, 512, 768): a[:, x - 1:x + 1] *= .82; a[:, x + 1:x + 4] *= 1.06
    a[318:320] *= .82; carte = pbr("Finale carte", save(a, "FinaleCarte.png"), None, .85)
    im = Image.new("RGB", (256, 340), (206, 204, 192)); d = ImageDraw.Draw(im); [d.rectangle((26, y, 26 + int(rng.integers(120, 205)), y + 5), fill=(74, 76, 78)) for y in range(66, 310, 15)]; chevrons(d, 128, 34, 16, ORANGE); feuille = pbr("Finale feuille", save(im, "FinaleFeuille.png"), None, .9)
    A = Asset("table_carte"); zt = .80
    for i in range(5): A.box((-1.05, -.50 + i * .2, zt - .035), (1.05, -.304 + i * .2, zt), planche, 1.2)
    for x in (-.88, .88):
        for y in (-.42, .42): A.box((x - .03, y - .03, 0), (x + .03, y + .03, zt - .035), planche, 1.2)
        A.box((x - .02, -.42, .22), (x + .02, .42, .27), planche, 1.2)
    for y in (-.42, .42): A.box((-.88, y - .02, zt - .12), (.88, y + .02, zt - .04), planche, 1.2)
    A.hull((-1.05, -.5, 0), (1.05, .5, zt))
    sheet(A, lambda u, v: (-.72 + u * 1.30, -.42 + v * .81, zt + .004 + .010 * abs(math.sin(u * math.pi * 4)) * (1 if 0 < u < 1 else 0) + .012 * max(0, abs(u - .5) - .42) * 6), 16, 6, carte, lambda u, v: (1 - u, 1 - v) if False else (u, v), "near far")
    for x, y, t_, w in ((.76, -.30, 14, .21), (.80, -.20, -9, .21), (-.90, .28, 76, .21)): old = A.M; A.M = T((x, y, zt + .003 + .002 * t_ / 14)) @ turn(t_); A.poly([(-w / 2, -.148, 0), (w / 2, -.148, 0), (w / 2, .148, 0), (-w / 2, .148, 0)], feuille, 1, "near", False, [(0, 0), (1, 0), (1, 1), (0, 1)]); A.M = old
    R_ = ready("bdc91e03"); l2, h2 = bounds(R_); c = (l2 + h2) / 2; into(A, R_, T((.84, .24, zt)) @ turn(196) @ S(1.1) @ T((-c.x, -c.y, -l2.z)), lambda o: robe(o.data.materials[0], "Finale radio", 1024, paint((58, 62, 44), .35)), 5200, 220, .1); oust(R_)
    # Desk lamp, mug, pencils, compass, hand radio.
    lathe([(0, 0), (.075, 0), (.078, .008), (.06, .018), (0, .02)], olive, T((-.88, -.32, zt)), 16, "near far", A); tube(A, [(-.88, -.32, zt + .015), (-.92, -.34, zt + .24), (-.74, -.22, zt + .42)], .008, acier_, 8, "near far"); L_ = T((-.72, -.205, zt + .40)) @ RY(16); lathe([(.078, 0), (.076, .010), (.040, .065), (.022, .085), (0, .09)], olive, L_, 16, "near far", A); lathe([(0, 0), (.026, .008), (.030, .03)], lampe("bureau", (1., .72, .38)), L_ @ T((0, 0, -.004)), 12, "near far", A)
    lathe([(0, .004), (.036, .004), (.036, 0), (.040, 0), (.041, .092), (.037, .092), (.036, .070), (0, .070)], P_("tasse", (.16, .19, .13), .5), T((-.62, .43, zt)), 16, "near", A)
    for x, y, t_, c in ((.42, -.44, 12, (.45, .05, .03)), (.36, -.46, -6, (.05, .09, .22)), (-.30, .435, 4, (.42, .20, .03))): lathe([(0, 0), (.0038, .010), (.0038, .165), (0, .166)], P_("crayon%d" % t_, c, .5), T((x, y, zt + .016)) @ turn(t_) @ RY(90), 6, "near", A)
    lathe([(0, 0), (.030, 0), (.030, .010), (.026, .013), (0, .013)], P_("boussole", (.36, .27, .10), .35, .8), T((-.10, -.10, zt + .012)), 16, "near", A)
    ground(A); PLACES["table_carte"].update(lampe=g3((-.72, -.20, zt + .40)), carte=[0, zt, 0])
if want("pile_munitions"):
    for q in ("wooden_military_crate", "old_military_crate", "ammo_box"): load(q)
    A = Asset("pile_munitions"); siz = {}
    for q in kits:
        if q in ("wooden_military_crate", "old_military_crate", "ammo_box"): P = [(kits[q][x][1] @ v.co) for x in kits[q] for v in kits[q][x][0].vertices]; siz[q] = (Vector([min(p[i] for p in P) for i in range(3)]), Vector([max(p[i] for p in P) for i in range(3)])); print("CAISSE", q, siz[q])
    TOPS = []
    def caisse(q, x, y, z, t_, long, near=700, far=40):
        lo, hi = siz[q]; d = hi - lo; s = long / max(d.x, d.y); c = (lo + hi) / 2; A.whole(q, T((x, y, z)) @ turn(t_) @ S(s) @ T((-c.x, -c.y, -lo.z)), near, 0); w, l = (d.x, d.y) if t_ % 180 < 45 or t_ % 180 > 135 else (d.y, d.x); TOPS.append((x, y, w * s / 2, l * s / 2, z + d.z * s)); A.box((x - w * s / 2, y - l * s / 2, z), (x + w * s / 2, y + l * s / 2, z + d.z * s), olive if q == "ammo_box" else planche, 1.2, layers="far", col=False); A.hull((x - w * s / 2, y - l * s / 2, z), (x + w * s / 2, y + l * s / 2, z + d.z * s)); return z + d.z * s
    for i in range(3): A.box((-1.30, -.62 + i * .56, 0), (1.30, -.50 + i * .56, .10), planche, 1.2)
    for i in range(9): A.box((-1.30 + i * .292, -.66, .10), (-1.30 + i * .292 + .25, .66, .124), planche, 1.2)
    z = .124; a1 = caisse("wooden_military_crate", -.74, .16, z, 0, 1.02); a2 = caisse("wooden_military_crate", .40, .20, z, 2, 1.02); b1 = caisse("wooden_military_crate", -.66, .18, a1, -3, 1.02); c1 = caisse("wooden_military_crate", -.18, .22, b1, 2, 1.02); b2 = caisse("wooden_military_crate", .44, .20, a2, 3, 1.02); caisse("old_military_crate", .78, -.40, z, 8, .80, 800); 
    for x, y, zz, t_ in ((-.98, -.46, z, 90), (-.74, -.47, z, 86), (-.48, -.45, z, 95), (-.22, -.47, z, 90)): caisse("ammo_box", x, y, zz, t_, .30, 420, 24)
    caisse("ammo_box", -.86, -.45, TOPS[-1][4], 84, .30, 420, 24)
    # The net: thrown over the back, held by the crates, open in front.
    S_ = 768; pic = Image.new("RGBA", (S_, S_), (0, 0, 0, 0)); d = ImageDraw.Draw(pic); r_ = random.Random(3)
    for i in range(0, S_, 32): d.line([(i, 0), (i, S_)], fill=(58, 60, 44, 255), width=3); d.line([(0, i), (S_, i)], fill=(58, 60, 44, 255), width=3)
    for _ in range(620):
        x, y, s = r_.uniform(0, S_), r_.uniform(0, S_), r_.uniform(14, 38); c = r_.choice([(74, 82, 48), (52, 62, 36), (94, 90, 60), (64, 56, 40), (84, 94, 56)]); v = r_.uniform(.85, 1.15); n = 9; pt = [(math.cos(i * math.tau / n + s) * s * r_.uniform(.35, 1.), math.sin(i * math.tau / n + s) * s * r_.uniform(.35, 1.) * .7) for i in range(n)]
        for ox in (-S_, 0, S_):
            for oy in (-S_, 0, S_):
                if -50 < x + ox < S_ + 50 and -50 < y + oy < S_ + 50: d.polygon([(x + ox + p, y + oy + q) for p, q in pt], fill=tuple(int(t * v) for t in c) + (255,))
    filet = pbr("Ajour finale filet", save(pic, "FinaleFilet.png"), None, .95)
    def top(x, y): return max([0] + [z - 1.35 * math.hypot(max(0, abs(x - cx) - w), max(0, abs(y - cy) - l)) for cx, cy, w, l, z in TOPS[:5]])
    def cover(u, v): x, y = -1.75 + u * 3.5, 1.45 - v * 1.75; h = np.mean([top(x + a, y + b) for a in (-.09, 0, .09) for b in (-.09, 0, .09)]); q = .05 * math.sin(u * 19 + v * 5) * math.sin(v * 13 + 1.3); return (x + .05 * math.sin(v * 11), y + .06 * math.sin(u * 14), max(.02, h + .055 + q * (1 if h > .2 else .5)))
    sheet(A, cover, 30, 18, filet, lambda u, v: (u * 2.6, v * 1.3), "near"); sheet(A, cover, 10, 6, filet, lambda u, v: (u * 2.6, v * 1.3), "far"); ground(A)
if want("porte_base"):
    A = Asset("porte_base"); load("concrete_road_barrier"); P = [(kits["concrete_road_barrier"][x][1] @ v.co) for x in kits["concrete_road_barrier"] for v in kits["concrete_road_barrier"][x][0].vertices]; lo, hi = [Vector([f(p[i] for p in P) for i in range(3)]) for f in (min, max)]; d = hi - lo; print("BLOC", d); c = (lo + hi) / 2; al = 0 if d.x < d.y else 90
    X = 2.9                                                # half of the way: 5.4 m free between the posts
    for s in (-1, 1):
        for y in (-1.05, 1.05): sc = 1.9 / max(d.x, d.y); A.whole("concrete_road_barrier", T((s * (X + .42), y, 0)) @ turn(al) @ S(sc) @ T((-c.x, -c.y, -lo.z)), 700, 60); A.hull((s * (X + .42) - .3, y - .95, 0), (s * (X + .42) + .3, y + .95, .85))
        lathe([(.15, 0), (.15, .02), (.06, .022), (.06, 3.1), (0, 3.12)], olive, T((s * X, 0, 0)), 12, "near far", A); A.hull((s * X - .08, -.08, 0), (s * X + .08, .08, 3.1))
        # Wing of mesh with three strands of wire.
        x0, x1 = s * X, s * (X + 2.7); lathe([(.05, 0), (.05, 2.5), (0, 2.52)], olive, T((x1, 0, 0)), 10, "near far", A)
        for z in (.12, 1.2, 2.2): tube(A, [(x0, 0, z), (x1, 0, z)], .022, olive, 8, "near far")
        for z in (2.32, 2.46, 2.60): tube(A, [(x0, 0, z + .28), (x1, 0, z - .06)], .005, zinc, 4, "near")
        A.hull((min(x0, x1), -.05, 0), (max(x0, x1), .05, 2.3))
        S_ = 512; pic = Image.new("RGBA", (S_, S_), (88, 92, 92, 0)); dd = ImageDraw.Draw(pic)
        for i in range(-S_, S_ * 2, 64): dd.line([(i, 0), (i + S_, S_)], fill=(118, 122, 122, 255), width=7); dd.line([(i, S_), (i + S_, 0)], fill=(100, 104, 104, 255), width=7)
        gr = globals().get("_gr") or pbr("Ajour finale grillage", save(pic, "FinaleGrillage.png"), None, .5, None, .4); _gr = gr
        A.poly([(x0, 0, .12), (x1, 0, .12), (x1, 0, 2.2), (x0, 0, 2.2)], gr, .55, "near far", False, None)
    # Beam of the entrance, high enough for the trucks, with the plate and its lamp.
    zb = 4.3
    for s in (-1, 1): lathe([(.055, 3.1), (.055, zb), (0, zb + .02)], olive, T((s * X, 0, 0)), 12, "near far", A)
    for z in (zb - .36, zb - .04): tube(A, [(-X, 0, z), (X, 0, z)], .035, olive, 8)
    for i in range(12): x = -X + i * X / 6; tube(A, [(x, 0, zb - .36), (x + X / 6, 0, zb - .04) if i % 2 == 0 else (x + X / 6, 0, zb - .36)], .016, olive, 6, "near") if i % 2 == 0 else tube(A, [(x, 0, zb - .04), (x + X / 6, 0, zb - .36)], .016, olive, 6, "near")
    im = Image.new("RGB", (1024, 200), (44, 50, 38)); dd = ImageDraw.Draw(im); ft = ImageFont.truetype(FONT, 104); w = dd.textlength("POSTE SÉMAPHORE", font=ft); dd.text(((1024 - w) / 2, 34), "POSTE SÉMAPHORE", font=ft, fill=(212, 206, 186)); a = np.asarray(im).astype(np.float32) * (.82 + .26 * bruit(200, 1024, 26))[..., None]; ps = pbr("Finale enseigne", save(a, "FinaleEnseigne.png"), None, .8)
    A.box((-1.62, -.03, zb - .02), (1.62, .03, zb + .62), olive, 2, col=False); A.poly([(1.58, .034, zb + .01), (-1.58, .034, zb + .01), (-1.58, .034, zb + .59), (1.58, .034, zb + .59)], ps, 1, "near far", False, [(0, 0), (1, 0), (1, 1), (0, 1)]); A.poly([(-1.58, -.034, zb + .01), (1.58, -.034, zb + .01), (1.58, -.034, zb + .59), (-1.58, -.034, zb + .59)], ps, 1, "near far", False, [(0, 0), (1, 0), (1, 1), (0, 1)])
    # The barrier: its box and its fork here, the arm apart.
    A.box((-X + .20, -.36, 0), (-X + .56, .0, .98), olive, 1.2); A.box((X - .50, -.24, 0), (X - .42, -.10, .90), olive, 1.2)
    for q in (-.245, -.095): A.box((X - .50, q - .012, .90), (X - .42, q + .012, 1.12), olive, 1.2, col=False)
    ground(A); im = Image.new("RGB", (1024, 64), (196, 190, 178)); dd = ImageDraw.Draw(im); [dd.rectangle((x, 0, x + 127, 64), fill=(150, 26, 20)) for x in range(0, 1024, 256)]; a = np.asarray(im).astype(np.float32) * (.78 + .3 * bruit(64, 1024, 9))[..., None]; ray = pbr("Finale barriere", save(a, "FinaleBarriere.png"), None, .7)
    B = Asset("porte_barriere"); l_ = 2 * X - .82
    for q in range(4): r_ = .045; f_ = [(0, -r_, -r_), (0, -r_, r_), (0, r_, r_), (0, r_, -r_)]; p0, p1 = f_[q], f_[(q + 1) % 4]; B.poly([p0, (l_, p0[1], p0[2]), (l_, p1[1], p1[2]), p1][::1], ray, 1, "near far", False, [(0, 0), (l_ / 3.2, 0), (l_ / 3.2, 1), (0, 1)], True)
    B.box((-.62, -.10, -.13), (-.12, .10, .13), noir_, 1, col=False); B.box((-.13, -.035, -.035), (.02, .035, .035), acier_, 1, col=False); lathe([(.04, 0), (.05, .01), (.05, .07), (0, .10)], lampe("barriere", (1., .10, .04)), T((l_ - .3, 0, .045)), 10, "near far", B); ground(B); PLACES["porte_base"].update(barriere=dict(objet="porte_barriere", place=g3((-X + .38, -.18, 1.04)), ferme=0, ouvert=1.45, axe="z"), passage=round(2 * X - .3, 2), devant="-z")
if want("lit_medical"):
    O = ready("ae40f7c3"); lo, hi = bounds(O); c = (lo + hi) / 2; M = T((0, 0, 0)) @ Matrix.Diagonal((1.22, .93, 1.55, 1)) @ T((-c.x, -c.y, -lo.z)); mm = {"structure": zinc, "fabric": pbr("Finale lit toile", tissu_, None, .95, (.20, .22, .14)), "seam": P_("couture", (.10, .11, .07), .9)}
    A = Asset("lit_medical"); into(A, O, M, lambda o: mm[o.data.materials[0].name.split(".")[0]], 4200, 420); zt = bounds(O, M)[1].z; A.hull((-.37, -.98, 0), (.37, .98, zt)); drap_ = pbr("Finale drap", tissu_, None, .95, (.72, .72, .66))
    def pil(u, v): x, y = -.26 + u * .52, .60 + v * .32; e = (1 - (2 * u - 1) ** 4) * (1 - (2 * v - 1) ** 4); return (x, y, zt + .005 + .085 * e ** .6)
    sheet(A, pil, 12, 8, drap_, lambda u, v: (u * .4, v * .3))
    def cov(u, v): y = -.94 + v * 1.12; s = 2 * u - 1; x = s * .40; return (x + .006 * math.sin(v * 17), y, zt + .022 + .008 * math.sin(v * 23 + u * 9) - (.20 * max(0, abs(s) - .84) / .16) * (1 + .1 * math.sin(v * 15)) + .012 * math.sin(u * 7) * math.sin(v * 6))
    sheet(A, cov, 18, 14, toile_, lambda u, v: (u * .8, v * 1.1), "near"); sheet(A, cov, 8, 4, toile_, lambda u, v: (u * .8, v * 1.1), "far"); sheet(A, lambda u, v: (lambda p: (p[0] * 1.004, p[1], p[2] + .012))(cov(u, .86 + v * .14)), 18, 2, drap_, lambda u, v: (u * .8, v * .15), "near")
    # Drip on its stand, a case of dressings under the bed.
    for a in range(5): t_ = a * math.tau / 5; tube(A, [(.52, .72, .08), (.52 + .24 * math.cos(t_), .72 + .24 * math.sin(t_), .045)], .010, zinc, 6, "near far"); lathe([(0, 0), (.022, .006), (.022, .03), (0, .04)], noir_, T((.52 + .24 * math.cos(t_), .72 + .24 * math.sin(t_), 0)), 8, "near", A)
    tube(A, [(.52, .72, .06), (.52, .72, 1.98)], .011, zinc, 8); tube(A, [(.40, .72, 1.94), (.52, .72, 1.98), (.64, .72, 1.94)], .007, zinc, 6)
    poche = P_("poche", (.50, .50, .42), .25); lathe([(0, 0), (.028, .012), (.062, .05), (.066, .16), (.050, .20), (0, .205)], poche, T((.41, .72, 1.71)) @ Matrix.Diagonal((1, .42, 1, 1)), 14, "near far", A); tube(A, [(.41, .72, 1.71), (.42, .66, 1.30), (.38, .52, .86), (.27, .40, zt + .04)], .0035, P_("tuyau", (.42, .44, .42), .3), 5, "near")
    load("old_military_crate") if False else None; A.box((-.24, -.62, .0), (.24, -.30, .20), olive, 1.); A.box((-.245, -.625, .15), (.245, -.295, .165), acier_, 1., layers="near", col=False); ground(A); PLACES["lit_medical"].update(couche=g3((0, 0, zt + .02)), tete="-z")
if want("panneau"):
    W_, H_ = 1024, 400; im = Image.new("RGB", (W_, H_), (46, 54, 38)); d = ImageDraw.Draw(im); d.rectangle((14, 14, W_ - 15, H_ - 15), outline=(206, 200, 180), width=5); chevrons(d, 512, 88, 52, ORANGE); 
    for t_, y, s in (("POSTE", 176, 78), ("SÉMAPHORE", 252, 110)): ft = ImageFont.truetype(FONT, s); w = d.textlength(t_, font=ft); d.text(((W_ - w) / 2, y - 10), t_, font=ft, fill=(214, 208, 188))
    a = np.asarray(im).astype(np.float32); u_ = bruit(H_, W_, 7) * .6 + bruit(H_, W_, 40) * .4; a = a * (.84 + .24 * bruit(H_, W_, 30))[..., None]; a[u_ > .80] = (74, 60, 44); pn = pbr("Finale panneau", save(a, "FinalePanneau.png"), None, .8)
    A = Asset("panneau")
    for x in (-1.02, 1.02): A.box((x - .05, -.05, -.3), (x + .05, .05, 2.42), planche, 1.2)
    A.box((-1.22, .05, 1.30), (1.22, .085, 2.28), olive, 1.5, col=False); A.poly([(1.20, .089, 1.32), (-1.20, .089, 1.32), (-1.20, .089, 2.26), (1.20, .089, 2.26)], pn, 1, "near far", False, [(0, 0), (1, 0), (1, 1), (0, 1)])
    for x in (-1.02, 1.02):
        for z in (1.45, 2.12): lathe([(.018, 0), (.018, .008), (0, .010)], zinc, T((x, .089, z)) @ RX(-90), 6, "near", A)
        lathe([(.0, 0), (.22, 0), (.18, .07), (.08, .12), (0, .13)], pbr("Finale terre", tex("gravel_floor_02"), tex("gravel_floor_02", "n"), .95, (.45, .42, .36)), T((x, 0, -.02)), 12, "near far", A)
    A.hull((-1.22, -.06, 0), (1.22, .09, 2.4)); ground(A); PLACES["panneau"].update(face="-z")
if want("balise_piste"):
    A = Asset("balise_piste"); jn = P_("balise jaune", (.50, .30, .03), .6); lathe([(0, 0), (.16, 0), (.165, .012), (.155, .03), (.07, .055), (.055, .06), (.055, .10), (.085, .105), (.088, .12), (.085, .135), (.07, .14)], jn, Matrix(), 20, "near far", A); lathe([(.068, .135), (.070, .20), (.052, .245), (.02, .265), (0, .268)], lampe("balise", (.35, 1., .45)), Matrix(), 16, "near far", A)
    for a in range(4): t_ = a * math.tau / 4 + .4; tube(A, [(.082 * math.cos(t_), .082 * math.sin(t_), .13), (.080 * math.cos(t_), .080 * math.sin(t_), .22), (.03 * math.cos(t_), .03 * math.sin(t_), .29)], .005, acier_, 5, "near")
    lathe([(0, 0), (.032, 0), (.032, .006), (0, .008)], acier_, T((0, 0, .286)), 10, "near", A); tube(A, [(.15, 0, .02), (.32, .06, .012), (.52, .02, .010)], .009, noir_, 5, "near"); ground(A); PLACES["balise_piste"].update(lampe=[0, .21, 0])
if want("sacs_mur"):
    # A wall of sandbags, laid like bricks, each one sagging in its own way.
    A = Asset("sacs_mur"); jute = [pbr(f"Finale jute {i}", tissu_, None, .98, c) for i, c in enumerate(((.27, .23, .15), (.23, .205, .135), (.19, .185, .115)))]; r_ = random.Random(8); H_ = .138
    def sac(M, m, nu, nv, layer):
        b = bmesh.new(); f_ = lambda c, e: math.copysign(abs(c) ** e, c); q0, q1 = r_.random() * 6, r_.random() * 6
        def P(i, j):
            u, v = i / nu * math.tau, -math.pi / 2 + j / nv * math.pi; x = f_(math.cos(v), .32) * f_(math.cos(u), .40); y = f_(math.cos(v), .32) * f_(math.sin(u), .46); z = f_(math.sin(v), .55); w = 1 + .05 * math.sin(3 * u + q0) + .03 * math.sin(5 * u + q1); return Vector((x * .298 * w * (1 + .07 * abs(y) ** 3), y * .172 * w, z * (.086 - .030 * abs(x) ** 5) + .007 * math.sin(4 * x + q0) + .005 * math.sin(7 * y + 3 * x + q1)))
        V = [[b.verts.new(P(i, j)) for i in range(nu)] if 0 < j < nv else [b.verts.new(P(0, j))] for j in range(nv + 1)]; k = b.loops.layers.uv.new()
        for p, q in zip(V, V[1:]):
            for i in range(nu):
                f = [p[i % len(p)], p[(i + 1) % len(p)], q[(i + 1) % len(q)], q[i % len(q)]]; f = [x for t, x in enumerate(f) if x not in f[:t]]
                if len(f) > 2:
                    f = b.faces.new(f); f.smooth = True
                    for l in f.loops: l[k].uv = (l.vert.co.x * 3.2 + q0, (l.vert.co.y + l.vert.co.z) * 3.2)
        b.normal_update(); me = bpy.data.meshes.new("sac"); b.to_mesh(me); b.free(); me.materials.append(m); A.mesh(me, M, layer)
    for h in range(6):
        for rang in ((-.165, .165) if h < 4 else (0,)):
            n_ = 5 if h % 2 == 0 else 6                     # every other row ends with a half bag
            for i in range(n_):
                if h == 5 and i in (0, n_ - 1): continue
                half = n_ == 6 and i in (0, 5)
                M = T(((i - (n_ - 1) / 2) * .575 * (1 if not half else .945) + r_.uniform(-.015, .015) * (not half), rang + r_.uniform(-.015, .015), .075 + h * H_ * .93)) @ turn(r_.uniform(-6, 6)) @ RX(r_.uniform(-5, 5)) @ RY(r_.uniform(-3, 3)) @ Matrix.Diagonal((.52 if half else 1, 1, 1, 1)); m = r_.choice(jute); sac(M, m, 14, 7, "near"); sac(M, m, 6, 3, "far") if rang >= 0 or h == 3 else None
    A.hull((-1.42, -.33, 0), (1.42, .33, .60)); A.hull((-1.1, -.18, .60), (1.1, .18, .88)); ground(A)
for A in ASSETS.values():
    if A.name not in PLACES or "taille" not in PLACES[A.name]: ground(A)
json.dump(PLACES, open(f"{OUT}/places" + ("_" + "_".join(ONLY) if ONLY else "") + ".json", "w"), ensure_ascii=False, indent=1)
write("plus_finale" + ("_" + "_".join(ONLY) if ONLY else ""))
