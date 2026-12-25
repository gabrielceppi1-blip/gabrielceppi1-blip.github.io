"""python3 planche26.py <out.jpg> <columns> <width of one> <house[:az[:dist[:tz[:height[:layer]]]]]> … : a contact sheet, six houses a page at once in parallel."""
import subprocess, sys, math, os, json
from concurrent.futures import ThreadPoolExecutor
from PIL import Image, ImageDraw, ImageFont
S = "/tmp/claude-0/s/676820219990/scratchpad/"; out, cols, w = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]); h = int(w * .78); V = [(v.split(":") + [""] * 5)[:6] for v in sys.argv[4:]]
sys.path[:0] = [__file__.rsplit("/", 1)[0] or ".", S + "v22/maisons/outils"]
try: import liste26; ENS = {n: L + [("cour_" + n.replace("ferme", "fer"), 0, 0, 0)] for n, L in liste26.FERMES.items()}
except Exception: ENS = {}
ENS["domaine"] = [("maison_man_21", 0, 10, 0), ("parc_man_21", 0, 0, 0)]
def une(k):
    L = V[k:k + 4]; a = ["node", S + "v22/maisons/outils/voir.cjs", f"{S}v22/maisons/vues/e/q{os.getpid()}_{k}", str(w), str(h)]
    for i, v in enumerate(L):
        n, az, d, tz, z, la = v
        if n in ENS:                                         # a whole farm, a whole park
            x = i * 90 + 200; L_ = ENS[n]; g = math.radians(float(az or 28)); d = float(d or 40); a += [f"{m}@{x + u},{w_},{t},near" for m, u, w_, t in L_] + [f"vue={x + math.sin(g) * d},{2 - math.cos(g) * d},{z or 15}>{x},{2},{tz or 2},50"]; continue
        j = json.load(open(f"{S}v22/maisons/sortie/{n}.json"))["assets"][n]; p = j["pied"]; t = j["taille"]; g = math.radians(float(az or (-32 if (i + k) % 2 else 32))); cx, cy = (p[0] + p[2]) / 2, (p[1] + p[3]) / 2; r = max(p[2] - p[0], p[3] - p[1], t[5] * 1.1); d = float(d or r * 1.25 + 4.5); x = i * 90; tz = float(tz or t[5] * .42)
        a += [f"{n}@{x},0,0,{la or 'near'}", f"vue={x + cx + math.sin(g) * d},{cy - math.cos(g) * d},{z or 4.6}>{x + cx},{cy},{tz},50"]
    q = subprocess.run(a + ["js=window.SE=" + ("34" if any(v[0] in ENS for v in L) else "16")], capture_output=True, text=True); "ECHEC" in q.stdout + q.stderr and print(q.stdout[-300:], q.stderr[-200:]); return [Image.open(f"{S}v22/maisons/vues/e/q{os.getpid()}_{k}_{i + 1}.jpg") for i in range(len(L))]
with ThreadPoolExecutor(3) as T: im = [p for q in T.map(une, range(0, len(V), 4)) for p in q]
s = Image.new("RGB", (cols * w, h * -(-len(V) // cols)), (24, 28, 32)); d = ImageDraw.Draw(s); f = ImageFont.truetype("/usr/share/fonts/truetype/crosextra/Carlito-Bold.ttf", 20)
for i, p in enumerate(im): x, y = (i % cols) * w, (i // cols) * h; s.paste(p, (x, y)); d.text((x + 7, y + 4), V[i][0].replace("maison_", "") + (" " + V[i][5] if V[i][5] else ""), fill=(16, 22, 28), font=f)
s.save(out, quality=86); print(out, s.size)
