"""The second map drawn from the sky: shaded relief, kinds of ground, roads, names."""
import math
import numpy as np
from PIL import Image, ImageDraw, ImageFont
from scipy.ndimage import gaussian_filter as blur
def shade(H, sun=(-.696, .37, .616), z=1.):
    gy, gx = np.gradient(blur(H, .6)); n = np.dstack([-gx * z, gy * z, np.ones_like(H)]); n /= np.linalg.norm(n, axis=2, keepdims=True); return (n @ (np.array((sun[0], -sun[1], sun[2])) / np.linalg.norm(sun))).clip(0, 1)
def cast(H, sun=(-.696, .37, .616), n=120):
    """The shadows thrown by the mountains."""
    d = np.array((sun[0], -sun[1])); l = np.hypot(*d); d = d / l; t = sun[2] / l; N = H.shape[0]; out = np.zeros_like(H); I, J = np.mgrid[0:N, 0:N]
    for k in range(2, n * 2, 3): i, j = (I - d[1] * k).round().astype(int), (J + d[0] * k).round().astype(int); ok = (i >= 0) & (i < N) & (j >= 0) & (j < N); h = np.where(ok, H[i.clip(0, N - 1), j.clip(0, N - 1)], -99); out = np.maximum(out, h - H - t * k)
    return blur((out > .3).astype(float), 1.2)
def paint(H, K, dr=None, dp=None):
    c = np.ones((*H.shape, 3)) * np.array((92, 108, 58)); m = lambda c, col, k: c * (1 - k[..., None]) + np.array(col) * k[..., None]
    c = m(c, (168, 118, 48), K["or_"] * .75); c = m(c, (134, 110, 78), K["dirt"] * .8); c = m(c, (198, 182, 142), K["sand"] * (H > -.3)); c = m(c, (122, 120, 116), K["rock"]); c = m(c, (232, 238, 244), K["snow"])
    w = H < 0; t = np.clip(-H / 9, 0, 1)[..., None]; water = np.array((88, 170, 168)) * (1 - t) + np.array((22, 92, 112)) * t; return np.where(w[..., None], water, c), w
def relief(OUT, H, K, dr, dp, P, roads, rail, scale=2, names=True):
    c, w = paint(H, K); L = .50 + .72 * shade(H, z=1.15) - .30 * cast(H); L = np.where(w, 1, L)[..., None]; c = c * L * 1.05
    im = Image.fromarray(c.clip(0, 255).astype(np.uint8)).resize((H.shape[0] * scale,) * 2, Image.LANCZOS); d = ImageDraw.Draw(im); h = H.shape[0] / 2; T = lambda p: [((q[0] + h) * scale, (h - q[1]) * scale) for q in p]
    for p in P["chemin"]: d.line(T(p), fill=(150, 116, 74), width=2 * scale)
    for r in roads: d.line(T(r), fill=(58, 58, 60), width=int(6.6 * scale), joint="curve")
    for r in roads: d.line(T(r), fill=(150, 150, 146), width=1)
    d.line(T(rail), fill=(44, 36, 32), width=4 * scale); q = T(rail); [d.line([q[i], q[i + 1]], fill=(220, 210, 196), width=2 * scale) for i in range(0, len(q) - 1, 3)]
    from tailles_2 import SIZE
    for k, x, y, a in P.get("batiments", []): W, L = SIZE[k]; c_, s_ = math.cos(math.radians(a)), math.sin(math.radians(a)); d.polygon(T([(x + u * c_ - v * s_, y + u * s_ + v * c_) for u, v in ((-W / 2, -L / 2), (W / 2, -L / 2), (W / 2, L / 2), (-W / 2, L / 2))]), fill=(206, 190, 168), outline=(20, 20, 20))
    if names:
        try: f = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 9 * scale)
        except OSError: f = None
        for v in range(-400, 401, 100): d.line(T([(v, -448), (v, 448)]), fill=(255, 255, 255), width=1); d.line(T([(-448, v), (448, v)]), fill=(255, 255, 255), width=1); d.text(T([(v + 2, 446)])[0], str(v), fill=(255, 255, 0)); d.text(T([(-446, v)])[0], str(v), fill=(255, 255, 0))
        for n, x, y, r in P["lieux"]:
            X, Y = T([(x, y)])[0]; b = d.textbbox((0, 0), n, font=f); d.text((X - b[2] / 2, Y - b[3] / 2), n, font=f, fill=(255, 255, 255), stroke_width=scale, stroke_fill=(0, 0, 0))
    return im
