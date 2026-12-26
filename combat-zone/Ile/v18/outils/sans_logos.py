"""The bunker came with painted emblems and a slogan that belong to somebody else: painted over with its own concrete and its own green paint."""
import sys, numpy as np
from PIL import Image, ImageFilter
S = '/tmp/claude-0/s/676820219990/scratchpad/'; W = S + 'ile/sortie/web/'; OUT = S + (sys.argv[1] if len(sys.argv) > 1 else 'plus18') + '/'
# (box, where the paint is taken: x, y)
R = {'bunkerBunker': [((32, 404, 86, 494), (32, 306)), ((20, 574, 122, 648), (20, 262)), ((42, 777, 100, 835), (42, 832)), ((824, 621, 882, 748), (64, 60))],
     'bunkerVents_system': [((82, 518, 161, 598), (82, 600)), ((274, 518, 354, 598), (274, 600))],
     'bunkerDoors': [((236, 316, 406, 424), (236, 186)), ((674, 316, 844, 424), (674, 186)), ((762, 722, 912, 822), (244, 186))]}
for n, L in R.items():
    for t in ('col', 'nor', 'arm_'):
        try: i = Image.open(f'{W}{n}_{t}.webp')
        except FileNotFoundError: print('absent', n, t); continue
        k = i.width / 1024; a = np.asarray(i.convert('RGB')).astype(np.float32).copy(); src = a.copy()
        for (x0, y0, x1, y1), (u, v) in L:
            x0, y0, x1, y1, u, v = (int(round(q * k)) for q in (x0, y0, x1, y1, u, v)); w, h = x1 - x0, y1 - y0; f = max(3, int(7 * k))
            m = np.zeros((h, w), np.float32); m[f // 2:-(f // 2), f // 2:-(f // 2)] = 1; m = np.asarray(Image.fromarray((m * 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(f / 3))).astype(np.float32)[..., None] / 255
            p = src[v:v + h, u:u + w].copy()
            if t == 'col':                                        # same light as the place it goes to
                e = np.concatenate([src[y0:y0 + f, x0:x1].reshape(-1, 3), src[y1 - f:y1, x0:x1].reshape(-1, 3), src[y0:y1, x0:x0 + f].reshape(-1, 3), src[y0:y1, x1 - f:x1].reshape(-1, 3)]); p += np.median(e, 0) - np.median(p.reshape(-1, 3), 0)
            a[y0:y1, x0:x1] = a[y0:y1, x0:x1] * (1 - m) + p * m
        Image.fromarray(a.clip(0, 255).round().astype(np.uint8)).save(f'{OUT}{n}_{t}.webp', quality=90, method=6); print(n, t, i.size)
