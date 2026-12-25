"""python3 coupe26.py <out.jpg> <columns> <width> <house:level> … : dolls' house views, cut 2.1 m over a floor."""
import sys, json, subprocess, os
from concurrent.futures import ThreadPoolExecutor
from PIL import Image, ImageDraw, ImageFont
S = "/tmp/claude-0/s/676820219990/scratchpad/"; O = os.path.dirname(os.path.abspath(__file__)); out, cols, w = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]); h = int(w * .82); V = [v.split(":") for v in sys.argv[4:]]
def une(k):
    L = V[k:k + 3]; a = ["node", S + "v22/maisons/outils/voir.cjs", f"{S}v22/maisons/vues/e/d{k}", str(w), str(h)]; CU, BA, GA, VU = [], [], [], []
    for i, (n, lv) in enumerate(L):
        A = json.load(open(f"{S}v22/maisons/sortie/{n}.json"))["assets"][n]; zs = sorted({r[4] for r in json.load(open(f"{S}v22/maisons/controle/pieces_{n}.json"))}); z = zs[int(lv)]; p = A["taille"]; p = A["pied"]; x = i * 90; cx, cy = (p[0] + p[2]) / 2, (p[1] + p[3]) / 2; d = max(p[2] - p[0], (p[3] - p[1]) * 1.2) * .85 + 3; a.append(f"{n}@{x},0,0,tout"); CU.append(z + 1.75); BA.append(z); GA.append(A["garni"]["l"]); VU.append(f"vue={x + cx},{cy - d * .62},{z + d * .95}>{x + cx},{cy - .3},{z},50")
    f = f"{S}v22/maisons/vues/e/d{k}.js"; js = f"window.SE=16;window.CUTS={CU};window.BAS={BA};window.GAR={json.dumps(GA)};" + open(O + "/dedans26.js").read().split("\n", 1)[1]; q = subprocess.run(a + ["js=" + js] + VU, capture_output=True, text=True); q.stdout.strip() and print(q.stdout[-300:]); return [Image.open(f"{S}v22/maisons/vues/e/d{k}_{i + 1}.jpg") for i in range(len(L))]
with ThreadPoolExecutor(2) as T: im = [p for q in T.map(une, range(0, len(V), 3)) for p in q]
s = Image.new("RGB", (cols * w, h * -(-len(V) // cols))); d = ImageDraw.Draw(s); f = ImageFont.truetype("/usr/share/fonts/truetype/crosextra/Carlito-Bold.ttf", 20)
for i, p in enumerate(im): x, y = (i % cols) * w, (i // cols) * h; s.paste(p, (x, y)); d.text((x + 7, y + 4), " ".join(V[i]).replace("maison_", ""), fill=(16, 22, 28), font=f)
s.save(out, quality=86); print(out, s.size)
