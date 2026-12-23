"""Objects of the zombie mode: the vending machine of the perks, the generator, the radio of the plane stand.
python machines.py <models> <textures> <out> <folder of the downloaded files>    Every asset in metres, feet on the ground, front towards -y."""
import os, sys
HERE_ = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE_)
exec(compile(open(HERE_ + "/armes2.py").read().split("\n# --- ")[0], "armes2", "exec"))
def middle(L):
    P = [o.matrix_world @ v.co for o in L for v in o.data.vertices]; lo, hi = [Vector([f(p[i] for p in P) for i in range(3)]) for f in (min, max)]; return (lo + hi) / 2, hi - lo
def grey(m, name):
    """The paint without its colour, so that each machine gets its own."""
    r = look(m, name); p = f"{GEN}/{name.replace(' ', '')}_col.png"
    if not os.path.exists(p): return r
    a = np.asarray(Image.open(p).convert("RGB")).astype(np.float32); l = a.mean(2, keepdims=True); s = a.max(2, keepdims=True) - a.min(2, keepdims=True); k = np.clip(s / 40, 0, 1); a = a * (1 - k) + (l * 1.75 + 26) * k; Image.fromarray(a.clip(0, 255).astype(np.uint8)).save(p); return _pbr(m, name, p)
def _pbr(m, name, p):
    q = p.replace("_col.png", ""); e = os.path.exists; return pbr(name, p, q + "_nor.png" if e(q + "_nor.png") else None, .5, None, 1, q + "_arm_.png" if e(q + "_arm_.png") else None)
def one(f, name, height, near, far, turn_=0, paint=None, lie=None):
    O = ready(f); c, d = middle(O); k = height / d.z; M = Matrix.Rotation(np.radians(turn_), 4, "Z") @ S(k) @ T((-c.x, -c.y, -(c.z - d.z / 2))); mats = {}
    def mat(o):
        m = o.data.materials[0]
        if m.name not in mats: mats[m.name] = (paint or look)(m, "Machine " + name + str(len(mats)))
        return mats[m.name]
    A = put(name, O, M, mat, near, far); w, l = (d.x * k / 2, d.y * k / 2) if turn_ % 180 == 0 else (d.y * k / 2, d.x * k / 2); A.hull((-w, -l, 0), (w, l, height)); print("TAILLE", name, (d * k)[:])
    return A
one("eb605bea", "automate", 1.86, 7600, 900, 0, grey)
one("c07a679e", "generateur", 1.75, 6000, 900)
one("20ac5f5c", "radio", .34, 6000, 700)
# Worn by the heavy squad: the helmet over the head, the armour over the chest. Front towards -y, the bottom at zero.
one("3b73b06b", "casque_lourd", .33, 9000, 1400, -90)
one("9c796d79", "gilet_lourd", .78, 2900, 900)
write("machines")
