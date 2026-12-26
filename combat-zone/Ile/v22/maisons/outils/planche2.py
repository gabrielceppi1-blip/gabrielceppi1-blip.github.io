"""python3 planche2.py <out.jpg> <title> <cols> <house[:az:dist:tz]> … : a sheet of houses, 1920 wide, numbered, with their names."""
import subprocess, sys
from PIL import Image, ImageDraw, ImageFont
S = "/tmp/claude-0/s/676820219990/scratchpad/v22/maisons/"; out, titre, cols = sys.argv[1], sys.argv[2], int(sys.argv[3]); V = [v.split(":") for v in sys.argv[4:]]; w = 1920 // cols; h = int(w * .8); im = []
for k in range(0, len(V), 6):                                # six at a time: the page stays small
    a = []
    for i, v in enumerate(V[k:k + 6]): n = v[0]; az, d, tz = (v[1:] + [None] * 3)[:3]; a.append(f"{n}:{az or (-25 if (i + k) % 2 else 25)}:3.4:{d or 17}:{tz or 4.4}:50")
    subprocess.run(["python3", S + "outils/tour.py", S + "vues/e/pp.jpg", "1", str(w), str(h), *a], check=True, stdout=subprocess.DEVNULL); p = Image.open(S + "vues/e/pp.jpg"); im += [p.crop((0, h * i, w, h * (i + 1))) for i in range(len(a))]
s = Image.new("RGB", (1920, 44 + h * -(-len(V) // cols)), (24, 28, 32)); d = ImageDraw.Draw(s); f = lambda n: ImageFont.truetype("/usr/share/fonts/truetype/crosextra/Carlito-Bold.ttf", n); d.text((14, 8), titre, fill=(240, 236, 226), font=f(28))
for i, p in enumerate(im): x, y = (i % cols) * w, 44 + (i // cols) * h; s.paste(p, (x, y)); d.text((x + 8, y + 5), V[i][0].replace("maison_", "").replace("_", " "), fill=(16, 22, 28), font=f(20))
s.save(out, quality=88); print(out, s.size)
