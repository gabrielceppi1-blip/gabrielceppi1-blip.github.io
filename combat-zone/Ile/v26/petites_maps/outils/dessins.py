"""python dessins.py <avant.json> <apres.json> : ../vues/avant_apres_{1,2,3}.png, every map from above, before on the left, after on the right."""
import json, math, os, sys, zlib
from PIL import Image, ImageDraw, ImageFont
O = os.path.dirname(os.path.abspath(__file__)); A, B = json.load(open(sys.argv[1])), json.load(open(sys.argv[2])); S = {**json.load(open(O + "/../data/neufs.json")), **json.load(open(O + "/../data/solides.json"))}; os.makedirs(O + "/../vues", exist_ok=True)
F = lambda n: ImageFont.truetype("/usr/share/fonts/truetype/crosextra/Carlito-Bold.ttf", n); W = 620; K = 2; T = dict(quai7="Quai 7", bourg="Vieux Bourg", depot9="Dépôt 9", gare="La Gare", scierie="La Scierie", hameau="Le Hameau", usine="L’Usine", marche="Le Marché", chantier="Le Chantier", base="Base Nord", port="Port des Brumes", cite="La Cité", ferme="La Vieille Ferme", ruines="Les Ruines", casse="La Casse", cale="La Cale", lilas="Les Lilas")
VIEUX = {k for m in A.values() for k in m["inst"]}; GROS = lambda p: p[2] - p[0] > 3.4 and p[3] - p[1] > 2.3
PAL = [(214, 122, 92), (92, 152, 170), (222, 178, 84), (128, 168, 108), (190, 116, 150), (110, 124, 186), (206, 146, 96), (96, 170, 146), (232, 146, 122), (150, 132, 198)]
def carte(M, neuf):
    n = max(max(abs(x), abs(y)) for x, y in M["lim"]) + 7; s = W * K / (2 * n); im = Image.new("RGB", (W * K, W * K), (226, 231, 214)); d = ImageDraw.Draw(im); P = lambda x, y: ((x + n) * s, (n - y) * s)
    def rect(x, y, a, b, **k): e = math.radians(a); c, z = math.cos(e), math.sin(e); d.polygon([P(x + u * c - v * z, y + u * z + v * c) for u, v in b], **k)
    d.polygon([P(*p) for p in M["lim"]], fill=(240, 240, 228), outline=(120, 90, 70), width=3 * K)
    for q in M["dalles"]: k, x, y, w, h = q[:5]; rect(x, y, q[5] if len(q) > 5 else 0, [(-w / 2, -h / 2), (w / 2, -h / 2), (w / 2, h / 2), (-w / 2, h / 2)], fill=dict(bitume=(206, 208, 210), pave=(220, 212, 200)).get(k, (216, 216, 210)))
    for r in M["routes"]: d.line([P(*p[:2]) for p in r], fill=(204, 206, 208), width=int(5 * s))
    L = []
    for k, V in M["inst"].items():
        a = S.get(k)
        if not a: continue
        p = a.get("pied") or [a["bo"][i] for i in (0, 1, 3, 4)]
        for x, y, z, g, q, *_ in V:
            if max(abs(x), abs(y)) < n + 6: L.append((not GROS(p), k, x, y, g, [v * q for v in p]))
    for petit, k, x, y, g, p in sorted(L, key=lambda v: v[0]):
        b = [(p[0], p[1]), (p[2], p[1]), (p[2], p[3]), (p[0], p[3])]; nv = neuf and k not in VIEUX; arbre = k.startswith(("sapin", "arbre", "buisson"))
        if arbre: c = P(x, y); r = (1.6 if k[0] in "sa" else .6) * s; d.ellipse((c[0] - r, c[1] - r, c[0] + r, c[1] + r), fill=(176, 200, 150)); continue
        rect(x, y, g, b, fill=(222, 78, 60) if nv and k.startswith(("vie_", "tonneau")) else PAL[zlib.crc32(k.encode()) % 10] if nv and not petit else (120, 150, 160) if nv else (150, 146, 140) if not petit else (176, 172, 164), outline=(60, 56, 52), width=K)
        if not petit: e = math.radians(g); u = (p[0] + p[2]) / 2; m = P(x + u * math.cos(e) - p[1] * math.sin(e), y + u * math.sin(e) + p[1] * math.cos(e)); d.ellipse((m[0] - 3 * K, m[1] - 3 * K, m[0] + 3 * K, m[1] + 3 * K), fill=(40, 40, 40)); t = k.replace("maison_", "").replace("_ind", ""); c = P(x + u * math.cos(e) - (p[1] + p[3]) / 2 * math.sin(e), y + u * math.sin(e) + (p[1] + p[3]) / 2 * math.cos(e)); d.text(c, t, fill=(20, 20, 20), font=F(11 * K), anchor="mm")
    for n_, q in (("A", M["A"]), ("B", M["B"]), *((str(i + 1), q) for i, q in enumerate(M["sites"]))): c = P(*q); r = 8 * K; d.ellipse((c[0] - r, c[1] - r, c[0] + r, c[1] + r), fill=(40, 90, 170) if n_ in "AB" else (200, 60, 40)); d.text(c, n_, fill=(255, 255, 255), font=F(11 * K), anchor="mm")
    return im.resize((W, W), Image.LANCZOS)
N = [m for m in T if m in A]
for f in range(3):
    L = N[f * 6:f * 6 + 6]; im = Image.new("RGB", (4 * (W + 8), -(-len(L) // 2) * (W + 34)), (34, 38, 42)); d = ImageDraw.Draw(im)
    for i, m in enumerate(L): x, y = (i % 2) * 2 * (W + 8), (i // 2) * (W + 34); d.text((x + 8, y + 5), T[m] + " : avant", fill=(240, 236, 226), font=F(22)); d.text((x + W + 16, y + 5), "après", fill=(240, 236, 226), font=F(22)); im.paste(carte(A[m], 0), (x, y + 32)); im.paste(carte(B[m], 1), (x + W + 8, y + 32))
    im.save(O + f"/../vues/avant_apres_{f + 1}.png", optimize=True); print(f + 1, im.size, os.path.getsize(O + f"/../vues/avant_apres_{f + 1}.png") // 1000, "ko")
