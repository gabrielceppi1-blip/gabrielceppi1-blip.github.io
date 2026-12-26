"""python3 image.py out.jpg : the pictures of the cloth for image.mjs, then the shapes and the captions on its drawing."""
import json, subprocess, sys, os
from PIL import Image, ImageDraw, ImageFont, ImageFilter
D = os.path.dirname(os.path.abspath(__file__)); W, H = 1600, 900; t = {}
for k in ('soldat', 'soldat2'):
    im = Image.open(f'{D}/../f/p_{k}.webp').convert('RGB'); t[k] = {'w': im.width, 'h': im.height}; open(f'/dev/shm/tex_{k}.rgb', 'wb').write(im.tobytes())
DON = '/tmp/claude-0/s/676820219990/scratchpad/v15/donnees/petit/'; A = json.load(open(DON + 'armes.json')); G = []
for nom, y, z in (('m4', 0, 0), ('m4_chargeur', 0, 0), ('m4_crosse', 0, 0), ('opt_point', .0355, -.02)):
    for q in A['assets'][nom]['parts']['near']:
        f = A['mats'][q['m']]['couleur']; k = 'a' + str(len(G)); im = Image.open(DON + f).convert('RGB'); t[k] = {'w': im.width, 'h': im.height}; open(f'/dev/shm/tex_{k}.rgb', 'wb').write(im.tobytes()); G.append({'q': q, 'y': y, 'z': z, 'k': k})
json.dump({'G': G, 'bin': DON + 'armes.bin'}, open('/dev/shm/arme.json', 'w')); json.dump(t, open('/dev/shm/tex.json', 'w')); print(subprocess.run(['node', D + '/image.mjs', '/dev/shm/im.raw', str(W), str(H)], capture_output=True, text=True))
im = Image.frombytes('RGB', (W, H), open('/dev/shm/im.raw', 'rb').read()); J = json.load(open('/dev/shm/lignes.json')); S = 3; big = im.resize((W * S, H * S), Image.LANCZOS).convert('RGBA')
def hull(P):
    P = sorted(set(map(tuple, P))); c = lambda o, a, b: (a[0]-o[0])*(b[1]-o[1])-(a[1]-o[1])*(b[0]-o[0])
    def half(P):
        h = []
        for p in P:
            while len(h) > 1 and c(h[-2], h[-1], p) <= 0: h.pop()
            h.append(p)
        return h[:-1]
    return half(P) + half(P[::-1])
from PIL import ImageChops
def pose(masque, c, plein, trait, gros):
    global big
    bord = ImageChops.subtract(masque.filter(ImageFilter.MaxFilter(gros)), masque.filter(ImageFilter.MinFilter(3))); o = Image.new('RGBA', big.size, c + (0,)); o.putalpha(ImageChops.lighter(masque.point(lambda v: v * plein // 255), bord.point(lambda v: v * trait // 255))); big = Image.alpha_composite(big, o)
def forme(L):
    m = Image.new('L', big.size, 0); d = ImageDraw.Draw(m)
    for l in L: d.polygon([(x * S, y * S) for x, y in hull(l['p'])], fill=255)
    return m
for v, c in ((None, (255, 62, 50)), (1, (64, 230, 118))):
    for k, plein, trait, gros in (('corps', 40, 200, 5), ('tete', 96, 255, 9)): pose(forme([l for l in J['lignes'] if l.get('vert') == v and l['k'] == k]), c, plein, trait, gros)
im = big.convert('RGB').resize((W, H), Image.LANCZOS); d = ImageDraw.Draw(im); F = '/tmp/claude-0/s/676820219990/scratchpad'
def police(n, gras=1):
    for p in ('/usr/share/fonts/truetype/dejavu/DejaVuSansCondensed-Bold.ttf' if gras else '/usr/share/fonts/truetype/dejavu/DejaVuSansCondensed.ttf', '/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf' if gras else '/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf'):
        if os.path.exists(p): return ImageFont.truetype(p, n)
    return ImageFont.load_default(n)
d.text((W / 2, 44), 'LA TÊTE, C’EST LA TÊTE', font=police(40), fill=(244, 244, 240), anchor='mm')
d.text((W / 2, 86), 'En couleur : là où le jeu compte tes balles. Sur 100 balles tirées dans la tête, il en comptait 54. Maintenant : 99.', font=police(21, 0), fill=(190, 198, 200), anchor='mm')
for i, (x, y) in enumerate(J['X']):
    v = i % 2; c = (92, 232, 138) if v else (255, 92, 80); d.text((x, H - 96), 'APRÈS (1.9.1)' if v else 'AVANT (1.9)', font=police(25), fill=c, anchor='mm'); d.text((x, H - 64), 'la forme suit le corps' if v else 'la tête comptée est à côté', font=police(18, 0), fill=(206, 210, 210), anchor='mm')
for a, b, s in ((0, 1, 'IL COURT'), (2, 3, 'IL SE PENCHE')): d.text(((J['X'][a][0] + J['X'][b][0]) / 2, H - 28), s, font=police(20), fill=(150, 160, 163), anchor='mm')
im.save(sys.argv[1], quality=90); print('écrit', sys.argv[1])

for f in os.listdir('/dev/shm'):
    if f.startswith('tex_') or f in ('tex.json', 'im.raw', 'lignes.json', 'arme.json'): os.remove('/dev/shm/' + f)
