"""The helicopter of the last winner: wide open doors on both sides. One model, written straight in the format of the packs.
python plus_film.py <854bf0fe.glb> <folder f/>    Metres, wheels at zero, front towards north (-z in the game)."""
import bpy, json, struct, sys, io, os
import numpy as np
from PIL import Image
F, OUT = sys.argv[1:3]; b = open(F, "rb").read(); n = struct.unpack("<I", b[12:16])[0]; j = json.loads(b[20:20 + n]); o = 28 + n
TY = {5121: "u1", 5123: "<u2", 5125: "<u4", 5126: "<f4"}; NC = dict(SCALAR=1, VEC2=2, VEC3=3, VEC4=4)
def acc(i):
    a = j["accessors"][i]; v = j["bufferViews"][a["bufferView"]]; k = NC[a["type"]]; d = np.dtype(TY[a["componentType"]]); s = v.get("byteStride") or d.itemsize * k; p = o + v.get("byteOffset", 0) + a.get("byteOffset", 0)
    return np.lib.stride_tricks.as_strided(np.frombuffer(b, "u1", s * (a["count"] - 1) + d.itemsize * k, p), (a["count"], d.itemsize * k), (s, 1)).copy().view(d).reshape(-1, k)
def pic(i): v = j["bufferViews"][j["images"][i]["bufferView"]]; return Image.open(io.BytesIO(b[o + v.get("byteOffset", 0):o + v.get("byteOffset", 0) + v["byteLength"]]))
# ---------- Pictures: the words go, two orange rings come, the paint is olive drab ----------
C = np.asarray(pic(0).convert("RGB")).astype(np.float32); L = np.asarray(pic(1).convert("LA")).astype(np.float32); spec = L[..., 0]
for x0, y0, x1, y1 in ((395, 66, 700, 200), (850, 130, 962, 206), (846, 716, 950, 762)):
    z = C[y0:y1, x0:x1]; m = np.median(z.reshape(-1, 3), 0); d = np.abs(z - m).max(2, keepdims=True); z[:] = np.where((z.mean(2, keepdims=True) < m.mean() - 3) & (d > 4), m + (z - m) * .06, z)
base = np.median(C.reshape(-1, 3), 0); k = np.clip(1 - np.abs(C - base).max(2, keepdims=True) / 26, 0, 1); C = C * (1.55 - .1 * k) * (1 - k) + k * (C - base + np.array([71, 72, 55], np.float32))
g = np.random.default_rng(3); a = Image.fromarray((g.random((64, 64)) * 255).astype("u1")).resize((1024, 1024), Image.BICUBIC); a = (np.asarray(a).astype(np.float32) / 255 - .5)[..., None]; C += a * 9 * k
C[150:260, 178:310] *= .42                               # the picture of the seats, seen through the window
for x0, y0, x1, y1 in ((302, 398, 346, 482),): C[y0:y1, x0:x1] = np.array([71, 72, 55], np.float32) + a[y0:y1, x0:x1] * 9     # the white notice beside the door goes
l = C.max(2, keepdims=True); C *= np.where(l > 118, (118 + (l - 118) * .16) / np.maximum(l, 1), 1)      # labels and lamps stay discreet
C = np.clip(C, 0, 255); os.makedirs(OUT, exist_ok=True); H = dict(rough=np.where(spec > 30, 112, 158) + a[..., 0] * 34, metal=np.where((spec > 30) & (spec < 150), 120, 8))
Image.fromarray(C.astype("u1")).save(f"{OUT}/plus_film_Film_heli_col.webp", quality=84); Image.fromarray(np.dstack([np.full_like(spec, 255), H["rough"], H["metal"]]).clip(0, 255).astype("u1")).resize((512, 512), Image.LANCZOS).save(f"{OUT}/plus_film_Film_heli_arm_.webp", quality=74); pic(2).convert("RGB").save(f"{OUT}/plus_film_Film_heli_nor.webp", quality=84)
MATS = {"Film heli": dict(couleur="plus_film_Film_heli_col.webp", relief="plus_film_Film_heli_nor.webp", rugosite_metal="plus_film_Film_heli_arm_.webp", rugosite=.6, metal=0, verre=False), "Vitrage heli": dict(teinte=[.05, .06, .06], rugosite=.05, metal=0, verre=True)}
# ---------- Shapes ----------
blob = bytearray()
def store(a):
    while len(blob) % 4: blob.append(0)
    k = len(blob); blob.extend(a.tobytes()); return k
def part(m, P, N, U, X):
    q = np.concatenate([P.round(4), N.round(2), U.round(4)], 1)[X.ravel()]; _, f, inv = np.unique(q, axis=0, return_index=True, return_inverse=True); f = X.ravel()[f]; P, N, U = P[f], N[f], U[f]; mn, sz = P.min(0), np.maximum(np.ptp(P, 0), 1e-5)
    p = np.zeros((len(P), 4), "<u2"); p[:, :3] = ((P - mn) / sz * 65535).round(); r = np.zeros((len(P), 4), "i1"); r[:, :3] = (N * 127).round().clip(-127, 127)
    return dict(m=m, n=len(P), i=int(X.size), w=0, p=store(p), r=store(r), u=store(U.astype("<f4")), x=store(inv.ravel().astype("<u2")), mn=mn.tolist(), sz=sz.tolist())
def lit(i):
    a = j["meshes"][i]["primitives"][0]; q = a["attributes"]; P, N = acc(q["POSITION"]), acc(q["NORMAL"]); t = lambda v: np.stack([-v[:, 0], v[:, 1], -v[:, 2]], 1); return t(P), t(N), acc(q["TEXCOORD_0"]), acc(a["indices"]).reshape(-1, 3).astype(np.int64)
def leger(P, U, X, n):
    """The far copy: sewn, then simplified."""
    me = bpy.data.meshes.new("m"); me.from_pydata(P.tolist(), [], X.tolist()); uv = me.uv_layers.new(name="UVMap"); uv.data.foreach_set("uv", U[X.ravel()].astype(np.float32).ravel()); import bmesh; q = bmesh.new(); q.from_mesh(me); bmesh.ops.remove_doubles(q, verts=q.verts[:], dist=.012); q.to_mesh(me); q.free()
    ob = bpy.data.objects.new("m", me); bpy.context.scene.collection.objects.link(ob); d = ob.modifiers.new("d", "DECIMATE"); d.ratio = min(1, n / max(1, len(me.polygons))); e = bpy.data.meshes.new_from_object(ob.evaluated_get(bpy.context.evaluated_depsgraph_get())); e.calc_loop_triangles(); T = np.array([t.loops[:] for t in e.loop_triangles]); V = np.array([v.co[:] for v in e.vertices]); l = np.array([x.vertex_index for x in e.loops]); no = np.array([x.vector[:] for x in e.corner_normals]); u = np.array([x.uv[:] for x in e.uv_layers[0].data]); return V[l].astype(np.float32), no.astype(np.float32), u.astype(np.float32), T
OUTA = {}
def asset(nom, pieces, au, near=None, far=900):
    parts = dict(near=[], far=[]); verre = []; plein = []
    for i in pieces:
        P, N, U, X = lit(i); P = P - np.array(au, np.float32); c = (U[X].mean(1) % 1 * 1023).astype(int); s = spec[c[:, 1], c[:, 0]]; gl = s > 150; plein.append((P, N, U, X[~gl])); verre.append((P, N, U, X[gl]))
    def joint(L): d = np.cumsum([0] + [len(x[0]) for x in L]); return [np.concatenate([x[k] for x in L]) for k in range(3)] + [np.concatenate([x[3] + d[i] for i, x in enumerate(L)])]
    A, B = joint(plein), joint(verre); parts["near"].append(part("Film heli", *A)); 
    if len(B[3]): parts["near"].append(part("Vitrage heli", *B)); parts["far"].append(part("Film heli", *leger(B[0], B[2], B[3], 120)))
    parts["far"].append(part("Film heli", *leger(A[0], A[2], A[3], far))); box = np.array([[-1, -1, 0], [1, -1, 0], [1, 1, 1]], "<f4").ravel(); OUTA[nom] = dict(parts=parts, col=dict(n=1, p=store(box)), lamps=[]); print(nom, {k: sum(p["i"] // 3 for p in v) for k, v in parts.items()}, A[0].min(0).round(2), A[0].max(0).round(2)); return A, B
P, N, U, X = lit(3); hub = [(P[:, 0].min() + P[:, 0].max()) / 2, (P[:, 1].min() + P[:, 1].max()) / 2, 3.43]; Q = lit(0)[0]; tail = [(Q[:, i].min() + Q[:, i].max()) / 2 for i in range(3)]
A, B = asset("helico_film", [2, 1], (0, 0, 0), far=1500); asset("rotor_film", [3], hub, far=260); asset("rotor_queue_film", [0], tail, far=90)
print("MOYEU (jeu: x, y, z)", [round(float(v), 3) for v in (hub[0], hub[2], -hub[1])], "QUEUE", [round(float(v), 3) for v in (tail[0], tail[2], -tail[1])])
json.dump(dict(assets=OUTA, mats=MATS), open(f"{OUT}/plus_film.json", "w"), separators=(",", ":")); open(f"{OUT}/plus_film.bin", "wb").write(blob); print("octets", len(blob), sum(os.path.getsize(f"{OUT}/{x}") for x in os.listdir(OUT) if x.startswith("plus_film")))
np.savez(os.path.dirname(os.path.abspath(F)) + "/heli.npz", P=A[0], X=A[3], V=B[0], Y=B[3])
