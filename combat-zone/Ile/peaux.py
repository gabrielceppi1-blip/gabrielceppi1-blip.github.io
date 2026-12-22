"""Finishes the skins of the dead after personnages.py: no pale line at the seams, more light and relief.
python: peaux.py <folder of the p_*.webp> ; the originals are kept in <folder>_brut and always read from there."""
import sys, os, shutil
import numpy as np
from PIL import Image, ImageFilter
D = sys.argv[1]; B = D.rstrip('/') + '_brut'; os.makedirs(B, exist_ok=True)
def raw(n):
    if not os.path.exists(f'{B}/{n}'): shutil.copy(f'{D}/{n}', B)
    return Image.open(f'{B}/{n}').convert('RGB')
def fill(a, ok, turns=40):  # spreads the good colours into the holes
    a = a * ok[..., None]; w = ok.astype(np.float32)
    for _ in range(turns):
        s, k = np.zeros_like(a), np.zeros_like(w)
        for ax, d in ((0, 1), (0, -1), (1, 1), (1, -1)): s += np.roll(a, d, ax); k += np.roll(w, d, ax)
        new = (w == 0) & (k > 0); a[new] = s[new] / k[new, None]; w[new] = 1
    return a
for i, gain, gamma in ((1, 1.5, .88), (2, 1.55, .9), (3, 1.25, .95), (4, 1.45, .9)):
    im = raw(f'p_zombie{i}.webp'); a = np.asarray(im, np.float32)
    if i == 3:
        m = Image.fromarray(((a.max(2) > 26) * 255).astype(np.uint8)).filter(ImageFilter.MaxFilter(9)).filter(ImageFilter.MinFilter(23)); a = fill(a, np.asarray(m) > 128, 60)
        # flesh instead of the regular pale net: soften, keep the red
        soft = np.asarray(Image.fromarray(a.astype(np.uint8)).filter(ImageFilter.GaussianBlur(5)), np.float32); a = soft + (a - soft) * .45
    a = 255 * (np.clip(a / 255 * gain, 0, 1) ** gamma)
    if i == 3:  # relief from the picture itself: this one came without any
        h = np.asarray(Image.fromarray(a.mean(2).clip(0, 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(1.6)), np.float32) / 255
        dx, dy = (np.roll(h, 1, 1) - np.roll(h, -1, 1)) * 7, (np.roll(h, 1, 0) - np.roll(h, -1, 0)) * 7; k = 1 / np.sqrt(dx * dx + dy * dy + 1)
        raw(f'p_zombie{i}_n.webp'); Image.fromarray(np.uint8(np.stack([dx * k, -dy * k, k], 2) * 127.5 + 127.5)).save(f'{D}/p_zombie{i}_n.webp', quality=88)
    Image.fromarray(a.clip(0, 255).astype(np.uint8)).save(f'{D}/p_zombie{i}.webp', quality=88)
