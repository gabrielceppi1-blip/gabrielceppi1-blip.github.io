"""The sheet: ten houses, four close pictures."""
import subprocess
from PIL import Image, ImageDraw, ImageFont
S = "/tmp/claude-0/s/676820219990/scratchpad/v22/maisons/"; T = lambda out, c, w, h, *v: subprocess.run(["python3", S + "outils/tour.py", S + "vues/e/" + out, str(c), str(w), str(h), *v], check=True)
T("p10.jpg", 5, 384, 330, "01:-24:3.4:17:5.2:48", "02:22:3.4:17:5.2:48", "03:-22:4:23:7:48", "04:-20:3.2:17:5.2:48", "05:24:3.4:17:5.2:48", "06:20:3.4:20:3.6:46", "07:-22:3.2:17:4.3:48", "08:-22:3.2:18.5:3.4:46", "09:-22:4:21:6.8:48", "10:-22:3.2:16.5:5.2:48")
subprocess.run(["node", S + "outils/voir.cjs", S + "vues/e/q", "960", "600", "maison_kit_01@0,0,0", "maison_kit_03@30,0,0", "maison_kit_07@60,0,0", "maison_kit_10@90,0,0", "js=window.SE=11", "vue=-1.1,-6.2,2.0>.6,-3.8,2.3,58", "vue=26.2,-7.6,2>28.6,-4,5.2,66", "vue=55.6,-6.4,1.7>59,-3,4.4,68", "vue=87.2,-7.2,1.7>90,-3.9,2.7,60"], check=True)
L = ["maison en pierre", "maison au pignon (ouverte)", "immeuble de brique", "boulangerie (ouverte)", "maison bleue", "ferme", "chalet", "atelier", "quincaillerie", "horlogerie"]; s = Image.new("RGB", (1920, 660 + 1200)); s.paste(Image.open(S + "vues/e/p10.jpg"), (0, 0)); d = ImageDraw.Draw(s); f = ImageFont.truetype("/usr/share/fonts/truetype/crosextra/Carlito-Bold.ttf", 23)
for i, t in enumerate(L): d.text((12 + 384 * (i % 5), 330 * (i // 5) + 6), f"{i + 1}. {t}", fill=(20, 26, 32), font=f)
for i in range(4): s.paste(Image.open(S + f"vues/e/q_{i + 1}.jpg"), (960 * (i % 2), 660 + 600 * (i // 2)))
s.save(S + "vues/maisons.jpg", quality=90)
