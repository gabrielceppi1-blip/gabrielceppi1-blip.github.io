"""python planche.py <out.jpg> <title> <columns> file=caption … : a sheet 1920 wide"""
import sys
from PIL import Image, ImageDraw, ImageFont
out, titre, c = sys.argv[1], sys.argv[2], int(sys.argv[3]); L = [a.split("=", 1) for a in sys.argv[4:]]; W = 1920; g = 8; w = (W - g * (c + 1)) // c; F = "/usr/share/fonts/truetype/crosextra/Carlito-Bold.ttf"; im = [Image.open(f) for f, _ in L]; h = int(w * im[0].height / im[0].width); n = (len(L) + c - 1) // c; H = 70 + n * (h + 40 + g) + g; P = Image.new("RGB", (W, H), (28, 30, 32)); d = ImageDraw.Draw(P); d.text((18, 14), titre, font=ImageFont.truetype(F, 40), fill=(238, 230, 208))
for i, ((f, t), a) in enumerate(zip(L, im)): x, y = g + (i % c) * (w + g), 70 + (i // c) * (h + 40 + g); P.paste(a.resize((w, h), Image.LANCZOS), (x, y)); d.text((x + 8, y + h + 6), t, font=ImageFont.truetype(F, 26), fill=(226, 222, 210))
P.save(out, quality=90); print(P.size)
