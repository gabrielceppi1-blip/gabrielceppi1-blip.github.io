"""Our own signs, all invented: 12 wide boards (two across, 1024 x 256) and 4 round ones (512) in one picture of 2048."""
from PIL import Image, ImageDraw, ImageFont, ImageFilter
import numpy as np, random, math, sys
F = "/usr/share/fonts/truetype/"; f = lambda n, s: ImageFont.truetype(F + n, s); rng = np.random.default_rng(4); random.seed(4)
SE, SA, IT = "dejavu/DejaVuSerif-Bold.ttf", "crosextra/Carlito-Bold.ttf", "liberation/LiberationSerif-BoldItalic.ttf"
im = Image.new("RGB", (2048, 2048), (60, 50, 40)); d = ImageDraw.Draw(im)
L = [("BOULANGERIE", "du Vieux Four", (38, 58, 44), (226, 200, 140), SE), ("ÉPICERIE", "du Petit Pont", (120, 34, 28), (240, 226, 196), SE), ("Au Mélèze Bleu", "café · repas · chambres", (40, 62, 84), (232, 222, 200), IT), ("QUINCAILLERIE", "Sauvrac & filles", (96, 28, 24), (236, 208, 140), SE), ("Fil & Laine", "mercerie", (222, 212, 188), (92, 40, 48), IT), ("ATELIER MORVENS", "tôlerie · soudure · charpente", (204, 196, 178), (44, 50, 56), SA), ("HORLOGERIE", "Tavenol", (48, 40, 34), (222, 184, 110), SE), ("LIBRAIRIE", "de la Place", (52, 78, 80), (238, 230, 208), SE), ("CORDONNIER", "talons · clés · cuir", (130, 92, 44), (246, 236, 212), SA), ("Fromages du Col", "lait cru · miel", (232, 222, 196), (60, 84, 52), IT), ("SCIERIE BRANOT", "planches & poutres", (74, 84, 70), (236, 226, 196), SA), ("Le Vieux Pressoir", "vins · cidre", (84, 30, 44), (232, 206, 160), IT)]
for i, (a, b, fo, le, po) in enumerate(L):
    x, y = (i % 2) * 1024, (i // 2) * 256; d.rectangle((x, y, x + 1023, y + 255), fill=fo); d.rectangle((x + 16, y + 16, x + 1007, y + 239), outline=le, width=5); d.rectangle((x + 27, y + 27, x + 996, y + 228), outline=le, width=2); s = 132
    while d.textlength(a, f(po, s)) > 880: s -= 3
    q = f(po, s); d.text((x + 515, y + 104 + 4), a, fill=tuple(int(c * .45) for c in fo), font=q, anchor="mm"); d.text((x + 512, y + 104), a, fill=le, font=q, anchor="mm"); d.text((x + 512, y + 193), b, fill=le, font=f(IT, 50), anchor="mm")
R = [((44, 66, 50), (228, 200, 138)), ((104, 32, 28), (236, 220, 180)), ((44, 60, 82), (232, 214, 170)), ((206, 196, 172), (62, 52, 44))]
for i, (fo, le) in enumerate(R):
    x, y = i * 512 + 256, 1792; d.rectangle((x - 256, y - 256, x + 255, y + 255), fill=fo); d.ellipse((x - 216, y - 216, x + 216, y + 216), outline=le, width=10)
    if i == 0:                                               # ears of wheat round a loaf
        d.ellipse((x - 120, y - 60, x + 120, y + 70), fill=le); [d.line((x - 80 + 45 * k, y - 45, x - 50 + 45 * k, y + 20), fill=fo, width=10) for k in range(4)]
        for s in (-1, 1): [d.ellipse((x + s * (150 - k * 9) - 13, y + 110 - k * 42 - 22, x + s * (150 - k * 9) + 13, y + 110 - k * 42 + 22), fill=le) for k in range(6)]
    if i == 1:                                               # a cup that smokes
        d.pieslice((x - 100, y - 90, x + 100, y + 110), 0, 180, fill=le); d.arc((x + 70, y - 5, x + 150, y + 75), -90, 110, fill=le, width=18); d.rectangle((x - 130, y + 118, x + 130, y + 132), fill=le); [d.line([(x + k + 12 * math.sin(t / 3), y - 30 - t * 9) for t in range(12)], fill=le, width=10) for k in (-45, 0, 45)]
    if i == 2:                                               # a clock
        d.ellipse((x - 140, y - 140, x + 140, y + 140), outline=le, width=12); [d.line((x + 112 * math.sin(k * math.pi / 6), y - 112 * math.cos(k * math.pi / 6), x + 130 * math.sin(k * math.pi / 6), y - 130 * math.cos(k * math.pi / 6)), fill=le, width=9) for k in range(12)]; d.line((x, y, x + 50, y - 58), fill=le, width=14); d.line((x, y, x - 34, y - 98), fill=le, width=10); d.ellipse((x - 12, y - 12, x + 12, y + 12), fill=le)
    if i == 3:                                               # a hammer over an anvil
        d.polygon([(x - 130, y + 20), (x + 120, y + 20), (x + 60, y + 62), (x + 40, y + 120), (x + 90, y + 145), (x - 90, y + 145), (x - 40, y + 120), (x - 40, y + 70)], fill=le); d.line((x - 90, y - 20, x + 80, y - 120), fill=le, width=18); d.polygon([(x + 50, y - 150), (x + 96, y - 175), (x + 130, y - 112), (x + 84, y - 86)], fill=le)
a = np.asarray(im).astype(np.float32); n = np.asarray(Image.fromarray((rng.random((64, 64)) * 255).astype(np.uint8)).resize((2048, 2048), Image.BICUBIC)).astype(np.float32) / 255; m = np.asarray(Image.fromarray((rng.random((420, 420)) * 255).astype(np.uint8)).resize((2048, 2048), Image.BICUBIC)).astype(np.float32) / 255; v = np.asarray(Image.fromarray((rng.random((40, 1024)) * 255).astype(np.uint8)).resize((2048, 2048), Image.BICUBIC)).astype(np.float32) / 255
k = np.clip((n * .5 + m * .5 - .66) * 9, 0, 1)[..., None]; a = a * (.84 + .22 * n[..., None]) * (.93 + .12 * v[..., None]); a = a * (1 - k) + np.array([104, 86, 66]) * (.75 + .5 * v[..., None]) * k; Image.fromarray(np.clip(a, 0, 255).astype(np.uint8)).save(sys.argv[1] + "/kit_enseigne_col.webp", quality=90)
h = (m * .5 + v * .5 - k[..., 0] * .5); gx, gy = np.gradient(h, axis=1) * 3, np.gradient(h, axis=0) * 3; N = np.stack([-gx, gy, np.ones_like(gx)], -1); N /= np.linalg.norm(N, axis=-1, keepdims=True); Image.fromarray(((N * .5 + .5) * 255).astype(np.uint8)).save(sys.argv[1] + "/kit_enseigne_nor.webp", quality=88)
Image.fromarray(np.stack([np.full_like(h, 255), np.clip(150 + 70 * k[..., 0] + 30 * n, 0, 255), np.zeros_like(h), np.full_like(h, 160)], -1).astype(np.uint8), "RGBA").save(sys.argv[1] + "/kit_enseigne_arm.webp", quality=88)
