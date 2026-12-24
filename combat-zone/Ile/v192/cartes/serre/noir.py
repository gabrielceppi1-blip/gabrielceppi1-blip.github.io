import sys, numpy as np
from PIL import Image
for f in sys.argv[1:]:
    a = np.asarray(Image.open(f).convert('RGB')).astype(np.float32) / 255; l = np.where(a <= .04045, a / 12.92, ((a + .055) / 1.055) ** 2.4) @ np.array([.2126, .7152, .0722], np.float32); print(f.split('/')[-1], 'sombre (<0.05) %.1f %%' % ((l < .05).mean() * 100), 'très sombre (<0.015) %.1f %%' % ((l < .015).mean() * 100), 'moyenne %.3f' % l.mean())
