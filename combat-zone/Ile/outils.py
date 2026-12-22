"""Shared tools: pieces gathered by asset, layer and material, then written in one small file."""
import bpy, bmesh, json, math, os, random, sys
import numpy as np
from mathutils import Matrix, Vector
HERE = os.path.dirname(os.path.abspath(__file__))
MOD, TEX, OUT = sys.argv[1:4]
os.makedirs(OUT, exist_ok=True)
src = open(HERE + "/../Modeles/rue_test.py").read().split("\nW, L = 8., 66.")[0]
if os.path.exists(OUT + "/Textures/Route_relief.jpg"): src = src.replace("\nground()\n", "\n")
exec(compile(src, "rue_test", "exec"))
R = random.Random(21)
T = Matrix.Translation
def turn(a): return Matrix.Rotation(math.radians(a), 4, "Z")
ASSETS = {}
def arm(n): return tex(n, "a") if os.path.exists(tex(n, "a")) else None
def grey(n, keep, mean, paint=False):
    """The same picture with less colour and a chosen brightness; paint keeps the rust stains brown."""
    q = f"{OUT}/Textures/{n}_gris.jpg"
    if not os.path.exists(q):
        a = np.asarray(Image.open(tex(n)).convert("RGB")).astype(np.float32); l = a.mean(2, keepdims=True); g = l / l.mean() * mean
        if paint: rust = np.clip((a[..., :1] - a[..., 1:2] - 4) / 22, 0, 1); b = (g * .35 + mean * .65) * (1 - rust) + a * .9 * rust
        else: b = g * (1 - keep) + a / l.mean() * mean * keep
        Image.fromarray(np.clip(b, 0, 255).astype(np.uint8)).save(q, quality=92)
    return q
GREY = dict(box_profile_metal_sheet=(0, 165), green_metal_rust=(0, 200, True), concrete_floor_02=(.25, 150), concrete_wall_008=(.45, 150))
def mat(name, n, tint=None, rough=.9, metal=0., mask=True): return pbr(name, grey(n, *GREY[n]) if n in GREY else tex(n), tex(n, "n"), rough, tint, metal, arm(n) if mask else None)
tole = mat("Tole ondulee", "corrugated_iron_03", (.80, .80, .76))
toleverte = mat("Tole verte", "box_profile_metal_sheet", (.40, .47, .34))
tolegrise = mat("Tole grise", "box_profile_metal_sheet", (.78, .80, .80))
tuiles = mat("Tuiles", "clay_roof_tiles_02", (.85, .78, .72))
beton = mat("Beton", "concrete_wall_008", (.92, .91, .88), mask=False)
dalle = mat("Dalle", "concrete_floor_02", (.95, .95, .93), mask=False)
acier = mat("Acier sombre", "metal_plate", (.42, .44, .44))
rouille = mat("Metal rouille", "rusty_metal_02", (.8, .76, .72))
jaune = mat("Peinture jaune", "green_metal_rust", (1.0, .56, .06))
rouge = mat("Peinture rouge", "green_metal_rust", (.62, .10, .07))
blanc = mat("Peinture blanche", "metal_plate", (1.35, 1.35, 1.28))
vert = mat("Peinture verte", "green_metal_rust", (.20, .24, .14))
bois = mat("Planches", "wood_floor_deck", (.72, .62, .50), mask=False)
bois2 = mat("Planches grises", "worn_planks", (.78, .76, .72), mask=False)
grille = mat("Caillebotis", "metal_plate", (.30, .31, .31))
vitre = pbr("Vitre glass", (.02, .025, .03), rough=.08)
noir = pbr("Noir", (.015, .015, .017), rough=.7)


class Asset:
    def __init__(self, name):
        self.name, self.g, self.col, self.M, self.lamps, self.quads = name, {}, [], Matrix(), [], []
        ASSETS[name] = self

    def add(self, layers, m, P, N, U):
        for l in layers.split():
            self.g.setdefault((l, m), []).append((P, N, U))

    def poly(self, pts, m, metres=3., layers="near far", col=True, uv=None, two=False):
        """A flat face, corners in order; the texture follows its first edge."""
        q = [self.M @ Vector(p) for p in pts]
        n = (q[1] - q[0]).cross(q[2] - q[0]).normalized()
        if uv is None:
            u = (Vector(pts[1]) - Vector(pts[0])).normalized(); nn = (Vector(pts[1]) - Vector(pts[0])).cross(Vector(pts[2]) - Vector(pts[0])).normalized(); v = nn.cross(u)
            uv = [(Vector(p).dot(u) / metres, Vector(p).dot(v) / metres) for p in pts]
        for s in ((1, -1) if two else (1,)):
            idx = [i for k in range(1, len(q) - 1) for i in ((0, k, k + 1) if s > 0 else (0, k + 1, k))]
            if "in" in layers.split() and len(q) == 4:
                self.quads.append((m, [tuple(p) for p in (q if s > 0 else q[::-1])], uv if s > 0 else uv[::-1], tuple(n * s)))
                rest = " ".join(l for l in layers.split() if l != "in")
            else: rest = layers
            if rest: self.add(rest, m, np.array([q[i] for i in idx], np.float32), np.array([n * s] * len(idx), np.float32), np.array([uv[i] for i in idx], np.float32))
        if col:
            for k in range(1, len(q) - 1): self.col.append([q[0], q[k], q[k + 1]])

    def box(self, a, b, m, metres=3., faces="snwetb", layers="near far", col=True):
        (x0, y0, z0), (x1, y1, z1) = [min(p) for p in zip(a, b)], [max(p) for p in zip(a, b)]
        F = {"s": [(x0, y0, z0), (x1, y0, z0), (x1, y0, z1), (x0, y0, z1)], "n": [(x1, y1, z0), (x0, y1, z0), (x0, y1, z1), (x1, y1, z1)],
             "w": [(x0, y1, z0), (x0, y0, z0), (x0, y0, z1), (x0, y1, z1)], "e": [(x1, y0, z0), (x1, y1, z0), (x1, y1, z1), (x1, y0, z1)],
             "t": [(x0, y0, z1), (x1, y0, z1), (x1, y1, z1), (x0, y1, z1)], "b": [(x0, y1, z0), (x1, y1, z0), (x1, y0, z0), (x0, y0, z0)]}
        for k in faces: self.poly(F[k], m, metres, layers, col)

    def bar(self, a, b, r, m, layers="near far", col=False, metres=1.5):
        """A square bar between two points."""
        a, b = Vector(a), Vector(b); u = (b - a).normalized(); s = u.cross(Vector((0, 0, 1)) if abs(u.z) < .9 else Vector((1, 0, 0))).normalized() * r; t = u.cross(s).normalized() * r
        c = [s + t, t - s, -s - t, s - t]
        for i in range(4):
            p, q = c[i], c[(i + 1) % 4]
            self.poly([a + p, b + p, b + q, a + q][::-1], m, metres, layers, col)

    def rail(self, a, b, h=1.05, m=None, posts=True, col=True, layers="near"):
        a, b = Vector(a), Vector(b); m = m or acier; up = Vector((0, 0, 1))
        for k in (h, h * .52): self.bar(a + up * k, b + up * k, .022, m, "near far" if k == h else layers)
        n = max(1, int((b - a).length / 1.6)) if posts else 0
        for i in range(n + 1): self.bar(a.lerp(b, i / max(1, n)), a.lerp(b, i / max(1, n)) + up * h, .022, m, layers)
        if col:
            self.col.append([self.M @ v for v in (a, b, b + up * h)]); self.col.append([self.M @ v for v in (a, b + up * h, a + up * h)])

    def piece(self, kit, piece, at_=None, near=600, far=60, layers="near", own=False, col=None, material=None):
        """A piece of a kit: a simplified copy near, a very simple one far away."""
        if piece not in kits[kit]: missing.add(piece); return
        mesh, world = kits[kit][piece]; world = world.copy()
        if not own: world.translation = (0, 0, 0)
        M = self.M @ (at_ or Matrix()) @ world
        for l, target in ([(l, near) for l in layers.split()] + ([("far", far)] if far else [])):
            key = f"{mesh.name}|{target}"
            if key not in TRI:
                c = mesh.copy(); light(c, target); TRI[key] = triangles(c)
            for mt, P, N, U in TRI[key]:
                m3 = np.array(M.to_3x3()); n3 = N @ np.linalg.inv(m3); n3 /= np.maximum(np.linalg.norm(n3, axis=1, keepdims=True), 1e-9)
                self.add(l, material or mt, P @ m3.T + np.array(M.translation), n3, U)
        if col:
            c = [Vector(v.co) for v in mesh.vertices]; lo, hi = [min(v[i] for v in c) for i in range(3)], [max(v[i] for v in c) for i in range(3)]
            k = self.M; self.M = M; n = len(self.col); g = Asset.box; self.hull(lo, hi); self.M = k

    def hull(self, a, b):
        """Collision only."""
        x0, y0, z0 = a; x1, y1, z1 = b; v = [self.M @ Vector(c) for c in ((x0, y0, z0), (x1, y0, z0), (x1, y1, z0), (x0, y1, z0), (x0, y0, z1), (x1, y0, z1), (x1, y1, z1), (x0, y1, z1))]
        for q in ((0, 3, 2, 1), (4, 5, 6, 7), (0, 1, 5, 4), (1, 2, 6, 5), (2, 3, 7, 6), (3, 0, 4, 7)):
            self.col += [[v[q[0]], v[q[1]], v[q[2]]], [v[q[0]], v[q[2]], v[q[3]]]]

    def whole(self, kit, at_, near=1500, far=80, layers="near", col=None):
        n = len(kits[kit])
        for p in kits[kit]: self.piece(kit, p, at_, max(24, near // n), far // n if far else 0, layers, True, col)

    def mesh(self, me, M, layers="near far", m=None, col=False):
        for mt, P, N, U in triangles(me):
            m3 = np.array((self.M @ M).to_3x3()); n3 = N @ np.linalg.inv(m3); n3 /= np.maximum(np.linalg.norm(n3, axis=1, keepdims=True), 1e-9)
            P = P @ m3.T + np.array((self.M @ M).translation); self.add(layers, m or mt, P, n3, U)
            if col: self.col += [[Vector(v) for v in t] for t in P.reshape(-1, 3, 3)]


TRI = {}
def triangles(m):
    m.calc_loop_triangles(); n, nl = len(m.loop_triangles), len(m.loops)
    li = np.empty(n * 3, np.int32); m.loop_triangles.foreach_get("loops", li); mi = np.empty(n, np.int32); m.loop_triangles.foreach_get("material_index", mi)
    vi = np.empty(nl, np.int32); m.loops.foreach_get("vertex_index", vi); co = np.empty(len(m.vertices) * 3, np.float32); m.vertices.foreach_get("co", co); co = co.reshape(-1, 3)[vi]
    no = np.empty(nl * 3, np.float32); m.corner_normals.foreach_get("vector", no); no = no.reshape(-1, 3); uv = np.zeros(nl * 2, np.float32)
    if m.uv_layers: (m.uv_layers.active or m.uv_layers[0]).data.foreach_get("uv", uv)
    uv = uv.reshape(-1, 2); out = []
    for k in np.unique(mi):
        l = li.reshape(-1, 3)[mi == k].ravel()
        out.append((m.materials[k] if m.materials and m.materials[k] else noir, co[l], no[l], uv[l]))
    return out


def pack(quads, size):
    """Places every inner face in the picture of the light."""
    dims = [((Vector(q[1]) - Vector(q[0])).length, (Vector(q[3]) - Vector(q[0])).length) for _, q, _, _ in quads]
    def go(d):
        r = [(max(1, math.ceil(a * d)), max(1, math.ceil(b * d))) for a, b in dims]; out = [None] * len(r); x = y = h = 0
        for i in sorted(range(len(r)), key=lambda i: -r[i][1]):
            w, k = r[i][0] + 4, r[i][1] + 4
            if x + w > size: x = 0; y += h; h = 0
            if w > size or y + k > size: return None
            out[i] = (x + 2, y + 2, r[i][0], r[i][1]); x += w; h = max(h, k)
        return out
    lo, hi = 1, 60
    while hi - lo > .4:
        m = (lo + hi) / 2
        if go(m): lo = m
        else: hi = m
    return go(lo), lo


blob = bytearray()
def store(a):
    while len(blob) % 4: blob.append(0)
    k = len(blob); blob.extend(a.tobytes()); return k
def pack_part(m, P, N, U, L=None):
    P, N, U = np.asarray(P, np.float32), np.asarray(N, np.float32), np.asarray(U, np.float32)
    q = np.concatenate([np.round(P, 3), np.round(N, 1), np.round(U, 3)] + ([np.round(L, 5)] if L is not None else []), 1)
    _, first, inv = np.unique(q, axis=0, return_index=True, return_inverse=True); inv = inv.ravel(); c = P[first]; u = U[first].copy(); u[:, 1] = 1 - u[:, 1]
    mn, mx = c.min(0), c.max(0); sz = np.maximum(mx - mn, 1e-5); ps = np.zeros((len(c), 4), np.uint16); ps[:, :3] = np.round((c - mn) / sz * 65535)
    nn = np.zeros((len(c), 4), np.int8); nn[:, :3] = np.round(N[first] * 127); ix = inv.astype(np.uint32 if len(c) > 65535 else np.uint16)
    d = dict(m=m, n=len(c), i=len(ix), w=int(ix.dtype == np.uint32), p=store(ps), r=store(nn), u=store(u), x=store(ix), mn=[float(v) for v in mn], sz=[float(v) for v in sz])
    if L is not None: d["l"] = store(np.asarray(L[first], np.float32))
    return d
USED = {}
def write(name, size=1024):
    """Everything of this run in one pair of files."""
    out = {}
    for k, a in ASSETS.items():
        parts = {}
        for (layer, m), v in a.g.items():
            USED[m.name] = m; parts.setdefault(layer, []).append(pack_part(m.name, *[np.concatenate([x[i] for x in v]) for i in range(3)]))
        if a.quads:
            rect, d = pack(a.quads, size); by = {}
            for (m, q, uv, n), (x, y, w, h) in zip(a.quads, rect):
                l = [((x + .5) / size, (y + .5) / size), ((x + w - .5) / size, (y + .5) / size), ((x + w - .5) / size, (y + h - .5) / size), ((x + .5) / size, (y + h - .5) / size)]
                e = by.setdefault(m, ([], [], [], []))
                for i in (0, 1, 2, 0, 2, 3): e[0].append(q[i]); e[1].append(n); e[2].append(uv[i]); e[3].append(l[i])
            for m, e in by.items(): USED[m.name] = m; parts.setdefault("in", []).append(pack_part(m.name, e[0], e[1], e[2], np.array(e[3], np.float32)))
            json.dump(dict(size=size, quads=[[list(map(float, p)) for p in q] for _, q, _, _ in a.quads], rect=rect, lamps=[list(map(float, l)) for l in a.lamps]), open(f"{OUT}/lum_{k}.json", "w"))
            np.save(f"{OUT}/ombre_{k}.npy", np.concatenate([v[0][0] if len(v) == 1 else np.concatenate([x[0] for x in v]) for (l, _), v in a.g.items() if l in ("near", "meuble")]).astype(np.float32))
            print("  lumiere", k, len(a.quads), "faces", round(d, 1), "points/m")
        C = np.array([[[*v] for v in t] for t in a.col], np.float32).reshape(-1, 9)
        e = C.reshape(-1, 3, 3); area = np.linalg.norm(np.cross(e[:, 1] - e[:, 0], e[:, 2] - e[:, 0]), axis=1); C = C[area > 1e-6]
        out[k] = dict(parts=parts, col=dict(n=len(C), p=store(C)), lamps=[[round(float(c), 2) for c in l] for l in a.lamps])
        print("ASSET", k, {l: sum(p["i"] // 3 for p in v) for l, v in parts.items()}, "matieres", {l: len(v) for l, v in parts.items()}, "col", len(C))
    man = {}
    for n, m in USED.items():
        b = m.node_tree.nodes.get("Principled BSDF") or next(x for x in m.node_tree.nodes if x.type == "BSDF_PRINCIPLED"); e = {}
        def source(s):
            todo = [b.inputs[s]]
            while todo:
                for k in todo.pop().links:
                    if k.from_node.type == "TEX_IMAGE": return bpy.path.abspath(k.from_node.image.filepath)
                    todo += [x for x in k.from_node.inputs if x.links]
        for key, s in (("couleur", "Base Color"), ("relief", "Normal"), ("rugosite_metal", "Roughness"), ("transparence", "Alpha")):
            p = source(s)
            if p: e[key] = os.path.realpath(p)
        for x in m.node_tree.nodes:
            if x.type == "MIX" and x.inputs[7].links == () or x.type == "MIX" and not x.inputs[7].is_linked: e["teinte"] = [round(c, 3) for c in x.inputs[7].default_value[:3]]
        if "couleur" not in e: e["teinte"] = [round(c, 4) for c in b.inputs["Base Color"].default_value[:3]]
        e["rugosite"], e["metal"], e["verre"] = round(b.inputs["Roughness"].default_value, 2), round(b.inputs["Metallic"].default_value, 2), "glass" in n
        man[n] = e
    json.dump(dict(assets=out, mats=man), open(f"{OUT}/{name}.json", "w"), separators=(",", ":")); open(f"{OUT}/{name}.bin", "wb").write(blob)
    print("ABSENTS", sorted(missing), "octets", len(blob))
