"""Real brands that came painted on a few free models (posters of the covered market, of the bus shelter, of the phone box, the water tower): replaced with posters drawn here."""
import sys, numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter
S = '/tmp/claude-0/s/676820219990/scratchpad/'; W = S + 'ile/sortie/web/'; OUT = S + (sys.argv[1] if len(sys.argv) > 1 else 'plus18') + '/'
FB, FS, FR = '/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf', '/usr/share/fonts/truetype/liberation/LiberationSerif-Bold.ttf', '/usr/share/fonts/truetype/liberation/LiberationSans-Regular.ttf'
FT, FL = Image.FLIP_TOP_BOTTOM, Image.FLIP_LEFT_RIGHT; rng = np.random.default_rng(4)
def text(d, xy, s, size, fill, font=FB, w=None, anchor='mm'):
    f = ImageFont.truetype(font, size)
    while w and d.textlength(s, font=f) > w: size -= 1; f = ImageFont.truetype(font, size)
    d.text(xy, s, fill=fill, font=f, anchor=anchor); return size
def age(i, k=.16, warm=(1., .96, .86)):
    """Old paper: stains, folds, faded inks."""
    w, h = i.size; a = np.asarray(i.convert('RGB')).astype(np.float32); n = np.zeros((h, w), np.float32)
    for q, p in ((6, .5), (18, .3), (70, .2)): n += np.asarray(Image.fromarray((rng.random((max(2, h * q // max(w, h) + 1), max(2, w * q // max(w, h) + 1))) * 255).astype(np.uint8)).resize((w, h), Image.BICUBIC)).astype(np.float32) / 255 * p
    y, x = np.mgrid[0:h, 0:w]; e = np.minimum(np.minimum(x, w - 1 - x) / w, np.minimum(y, h - 1 - y) / h); n = n - .5 - np.exp(-e * 26) * .22
    for u in (.33, .66): n -= .05 * np.exp(-((x / w - u) * w / 1.6) ** 2) + .05 * np.exp(-((y / h - u) * h / 1.6) ** 2)
    a = a * .88 + 14; return Image.fromarray((a * np.float32(warm) * (1 + n * k * 3)[..., None]).clip(0, 255).astype(np.uint8))
def marche(w, h):
    k = 3; i = Image.new('RGB', (w * k, h * k), (24, 58, 44)); d = ImageDraw.Draw(i)
    X = 0
    for n in ('pommes', 'citrons', 'salades', 'oranges'):                                 # four leaning bands of fruit, photographs of the stalls of the game
        p = Image.open(W + n + '.webp').convert('RGB').resize((h * k, h * k)); m = Image.new('L', i.size, 0); u = int(w * k * (.60 + X * .105)); s = int(h * k * .30); b = int(w * k * .105)
        ImageDraw.Draw(m).polygon([(u + s, 0), (u + s + b, 0), (u + b, h * k), (u, h * k)], fill=255); L = Image.new('RGB', i.size); [L.paste(p, (q, 0)) for q in range(0, w * k, h * k)]; i.paste(L, (0, 0), m); X += 1
    n = 14; t = int(h * k * .15)
    for q in range(n): x0, x1 = q * w * k * .62 / n, (q + 1) * w * k * .62 / n; d.rectangle((x0, 0, x1, t), fill=(196, 42, 34) if q % 2 else (240, 232, 214)); d.pieslice((x0, t - (x1 - x0) / 2, x1, t + (x1 - x0) / 2), 0, 180, fill=(196, 42, 34) if q % 2 else (240, 232, 214))
    text(d, (w * k * .305, h * k * .42), 'LE GRAND MARCHÉ', 200, (247, 232, 190), FS, int(w * k * .54)); text(d, (w * k * .305, h * k * .62), 'fruits · légumes · fromages', 80, (236, 196, 84), FS, int(w * k * .46)); d.line((w * k * .1, h * k * .72, w * k * .51, h * k * .72), fill=(236, 196, 84), width=4); text(d, (w * k * .305, h * k * .82), 'TOUS LES SAMEDIS', 80, (247, 232, 190), FB, int(w * k * .36))
    return age(i.resize((w, h), Image.LANCZOS), .10)
def bal(w, h, a, b, c, fond, enc):
    k = 6; i = Image.new('RGB', (w * k, h * k), fond); d = ImageDraw.Draw(i); C = (w * k / 2, h * k * .5)
    for q in range(24): t = q * np.pi / 12; d.polygon([C, (C[0] + np.cos(t) * h * k, C[1] + np.sin(t) * h * k), (C[0] + np.cos(t + np.pi / 24) * h * k, C[1] + np.sin(t + np.pi / 24) * h * k)], fill=tuple(int(v * .82) for v in fond))
    d.ellipse((w * k * .2, h * k * .30, w * k * .8, h * k * .30 + w * k * .6), fill=enc); text(d, (w * k / 2, h * k * .15), a, 120, enc, FS, int(w * k * .86)); text(d, (w * k / 2, h * k * .30 + w * k * .3), b, 120, fond, FB, int(w * k * .46)); text(d, (w * k / 2, h * k * .88), c, 90, enc, FB, int(w * k * .8)); d.rectangle((k * 2, k * 2, w * k - k * 2, h * k - k * 2), outline=enc, width=k)
    return age(i.resize((w, h), Image.LANCZOS), .12)
def cantine(w, h):
    k = 4; i = Image.new('RGB', (w * k, h * k), (206, 84, 34)); d = ImageDraw.Draw(i); c = (247, 236, 208); text(d, (w * k / 2, h * k * .09), "CANTINE DE L'ESCALE", 90, c, FB, int(w * k * .86)); text(d, (w * k / 2, h * k * .18), 'PLAT DU JOUR', 90, (255, 206, 74), FB, int(w * k * .8))
    y = h * k * .46; r = w * k * .40; d.ellipse((w * k / 2 - r, y - r, w * k / 2 + r, y + r), fill=(238, 238, 234)); d.ellipse((w * k / 2 - r * .8, y - r * .8, w * k / 2 + r * .8, y + r * .8), fill=(214, 214, 208)); m = Image.new('L', i.size, 0); ImageDraw.Draw(m).ellipse((w * k / 2 - r * .72, y - r * .72, w * k / 2 + r * .72, y + r * .72), fill=255); p = Image.open(W + 'patates.webp').convert('RGB').resize((w * k, w * k)); L = Image.new('RGB', i.size); L.paste(p, (0, int(y - w * k / 2))); i.paste(L, (0, 0), m)
    text(d, (w * k / 2, h * k * .70), 'pommes de terre', 70, c, FS, int(w * k * .72)); text(d, (w * k / 2, h * k * .76), 'et rôti de campagne', 70, c, FS, int(w * k * .8)); text(d, (w * k / 2, h * k * .91), 'OUVERT TOUS LES JOURS', 70, c, FB, int(w * k * .84)); return age(i.resize((w, h), Image.LANCZOS), .08)
def horaires(w, h):
    k = 2; i = Image.new('RGB', (w * k, h * k), (236, 230, 214)); d = ImageDraw.Draw(i); b = (24, 62, 104); d.rectangle((0, 0, w * k, h * k * .2), fill=b); text(d, (w * k * .5, h * k * .1), 'LIGNE 13   GARE – LAC – CARRIÈRE', 90, (240, 236, 224), FB, int(w * k * .88)); S_ = ['Gare', 'Mairie', 'Écoles', 'Le Lac', 'Moulin', 'Scierie', 'Carrière']
    y = h * k * .31; d.line((w * k * .08, y, w * k * .92, y), fill=(200, 48, 36), width=12)
    for q, s in enumerate(S_): x = w * k * (.08 + .14 * q); d.ellipse((x - 15, y - 15, x + 15, y + 15), fill=(240, 236, 224), outline=(200, 48, 36), width=7); text(d, (x, y + 46), s, 30, b, FB)
    for r in range(8):
        for c in range(8): x, y = w * k * (.06 + .11 * c), h * k * (.47 + .062 * r); d.rectangle((x, y, x + w * k * .10, y + h * k * .053), fill=(222, 214, 194) if (r + c) % 2 else (244, 240, 228)); m = (6 * 60 + 12 + r * 95 + c * 11); text(d, (x + w * k * .05, y + h * k * .027), f'{m // 60:02d}.{m % 60:02d}', 30, (46, 46, 50), FR)
    return age(i.resize((w, h), Image.LANCZOS), .16)
def put(i, box, u, T):
    for t in T: u = u.transpose(t)
    assert u.size == (box[2] - box[0], box[3] - box[1]), (u.size, box); i.paste(u, box[:2])
def both(n, f):
    i = Image.open(f'{W}{n}_col.webp').convert('RGB'); f(i); i.save(f'{OUT}{n}_col.webp', quality=88, method=6); print(n, i.size); return i
R90, R270 = Image.ROTATE_90, Image.ROTATE_270
def halle(i):
    put(i, (625, 19, 867, 548), marche(529, 242), (R270, FT)); put(i, (40, 961, 126, 1022), bal(61, 86, 'GRAND BAL', 'SAMEDI', 'place de la halle', (120, 34, 40), (244, 226, 186)), (R270, FT)); put(i, (248, 908, 368, 1000), bal(92, 120, 'FOIRE AUX VINS', 'OCTOBRE', 'entrée libre', (214, 160, 44), (70, 26, 34)), (R270, FT)); put(i, (455, 963, 531, 1022), bal(59, 76, 'AUTOCARS', '13', 'gare – lac', (38, 78, 112), (238, 230, 206)), (R270, FT))
def tour(i):
    a = np.asarray(i).astype(np.float32).copy(); x0, y0, x1, y1 = 128, 572, 382, 958; dx = 262; h, w = y1 - y0, x1 - x0; m = np.zeros((h, w), np.float32); m[8:-8, 8:-8] = 1; m = np.asarray(Image.fromarray((m * 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(4))).astype(np.float32)[..., None] / 255; a[y0:y1, x0:x1] = a[y0:y1, x0:x1] * (1 - m) + a[y0:y1, x0 + dx:x1 + dx] * m; i.paste(Image.fromarray(a.clip(0, 255).astype(np.uint8)))
D = Image.open(S + 'plus18/murs_decals.webp').convert('RGB')
def abri(i):
    put(i, (10, 1024 - 426, 588, 1024 - 16), age(D.crop((4, 4, 250, 380)).resize((410, 578), Image.LANCZOS), .10), (R90, FT)); put(i, (10, 1024 - 996, 826, 1024 - 450), horaires(816, 546), (FL,))
def cabine(i): put(i, (174, 563, 294, 855), cantine(120, 292), ()) if 0 else put(i, (173, 145, 293, 437), cantine(120, 292), (FT,))
if __name__ == '__main__':
    V = [both('halleMaterial_139', halle), both('chateau_eauTower', tour), both('abribuslambert1_001', abri), both('cabine_telMaterial_004', cabine)]
    o = Image.new('RGB', (2048, 1200), (50, 50, 60)); u = V[0].crop((625, 19, 867, 548)).transpose(FT).transpose(R90); o.paste(u.resize((1058, 484)), (0, 0)); o.paste(V[0].crop((0, 860, 700, 1024)), (1070, 0)); o.paste(V[1].resize((512, 512)), (0, 490)); o.paste(V[2].transpose(FL).resize((680, 680)), (520, 490)); o.paste(V[3].transpose(FT).resize((680, 680)), (1210, 490)); [o.paste(V[0].crop(b).transpose(FT).transpose(R90).resize((s, 260)), (x, 180)) for b, x, s in (((40, 961, 126, 1022), 1080, 184), ((248, 908, 368, 1000), 1280, 200), ((455, 963, 531, 1022), 1500, 200))]; o.save(S + 'v18/vues/tex/affiches.jpg', quality=90)
