"""The flying lines from roof to roof: nothing on the way of the cable nor of a man hanging 2 m below it, on the placing « quartier »."""
import json, math, controle27 as c
from mathutils import Vector
E = c.ENS["quartier"]["pieces"]; j, a, T, D = c.lit27("quartier"); t = c.ct.mk(T); A = []
for p in E: q = json.load(open(f"{c.MOD}/{p[0]}.json"))["assets"][p[0]]["tyrolienne"]; A.append((p[0], Vector((p[1] + q[0], p[2] + q[1], p[3] + q[2]))))
A.sort(key=lambda q: -q[1].z)
for (n, u), (m, v) in zip(A[:-1], A[1:]):
    d = (v - u); L = d.length; d /= L; r = []
    for h in (0., -1., -1.95):
        q = t.ray_cast(u + d * .6 + Vector((0, 0, h)), d, L - (1.4 if h > -1 else 4.)); r.append("free" if q[0] is None else f"MEETS at {[round(w, 1) for w in q[0]]}")
    print("CABLE", n, "->", m, f"{L:.1f} m, falls {u.z - v.z:.1f} m, {math.degrees(math.asin(-d.z)):.0f} degrees", "cable, middle, feet:", r)
