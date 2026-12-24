"""python3 tour.py out.jpg cols w h zoom "house:azimuth:height:dist:tz:fov" … : one picture per view, on one sheet"""
import subprocess, sys, math, json
from PIL import Image
S = "/tmp/claude-0/s/676820219990/scratchpad/"; D = S + "v22/maisons/vues/e/"
out, cols, w, h = sys.argv[1], *map(int, sys.argv[2:5]); V = [v.split(":") for v in sys.argv[5:]]; H = []; [H.append(v[0]) for v in V if v[0] not in H]
a = ["node", S + "v22/maisons/outils/voir.cjs", D + "tour", str(w), str(h)] + [f"{n if "_" in n else "maison_kit_" + n}@{i * 60},0,0{',tout' if n in ('02', '04') else ''}" for i, n in enumerate(H)] + ["js=window.SE=13"]
for n, az, z, d, tz, fov in V: x = H.index(n) * 60; g = math.radians(float(az)); a.append(f"vue={x + math.sin(g) * float(d)},{-math.cos(g) * float(d)},{z}>{x},0,{tz},{fov}")
print(subprocess.run(a, capture_output=True, text=True).stdout[-500:]); s = Image.new("RGB", (cols * w, -(-len(V) // cols) * h))
for i in range(len(V)): s.paste(Image.open(D + f"tour_{i + 1}.jpg"), ((i % cols) * w, (i // cols) * h))
s.save(out, quality=88)
