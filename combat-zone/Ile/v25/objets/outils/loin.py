"""What one sees of a building from more than 100 m."""
import numpy as np
from mlib import *
B = {}
def loin(nom, S0):
    G = Forme(2); G.couche = "far"
    if nom == "supermarche":
        with G(0, 0, S0):
            def mur(m, p, k, t): G.quad(m, p, None, (20, 0, 0), uv=[(np.linalg.norm(np.array(q[:2]) - np.array(p[0][:2])) / k, -q[2] / k) for q in p]); G.T[("far", m)][-1][..., 11] = t
            for a, b in (((-12, -16), (12, -16)), ((12, -16), (12, 16)), ((12, 16), (-12, 16)), ((-12, 16), (-12, -16))): mur("kit_brique", [(*a, -.6), (*b, -.6), (*b, .95), (*a, .95)], 2, 0); mur("kit_crepi", [(*a, .95), (*b, .95), (*b, 4.62), (*a, 4.62)], 3, 8)
            mur("kit_zinc", [(-12, -16, 4.0), (12, -16, 4.0), (12, 16, 4.0), (-12, 16, 4.0)], 2, 0)
            G.boite((-10, -18.3, 3.), (11.4, -16, 3.22), "vert", "xXyYZz", (110, 0, 40), 6); G.quad("mag_fiche", [(-4.8, -16.29, 3.3), (4.8, -16.29, 3.3), (4.8, -16.29, 4.52), (-4.8, -16.29, 4.52)], FICHE["enseigne"], (110, 0, 20))
            G.boite((-5.6, -16.04, .45), (11.2, -16., 2.75), "anthracite", "y", (40, 60, 0), 30); G.boite((-8.8, -16.04, 0), (-6.2, -16., 2.5), "anthracite", "y", (40, 60, 0), 30); G.boite((1.6, 16., 0), (4.8, 16.04, 2.75), "noir", "Y", (180, 0, 0), 9)
            for x, y in ((-7, 6), (-3.6, 6), (5, -4)): G.boite((x, y, 3.8), (x + 1.5, y + 1.1, 4.9), "gris", "xXyYZ", (130, 60, 60), 2)
            for x in (-9.6, 11.): G.boite((x - .06, -18.06, 0), (x + .06, -17.94, 3), "anthracite", "xXyY", (100, 120, 40))
    if nom in B:
        b = B[nom]; W, D, he, r = b.W, b.D, 5.9, .38; zt = lambda y: he + (D / 2 - abs(y)) * .6
        with G(0, 0, S0):
            def mur(m, p, k, t): G.quad(m, p, None, (20, 0, 0), uv=[(np.linalg.norm(np.array(q[:2]) - np.array(p[0][:2])) / k, -q[2] / k) for q in p]); G.T[("far", m)][-1][..., 11] = t
            for a, c in (((-W / 2, -D / 2), (W / 2, -D / 2)), ((W / 2, -D / 2), (W / 2, D / 2)), ((W / 2, D / 2), (-W / 2, D / 2)), ((-W / 2, D / 2), (-W / 2, -D / 2))): mur("kit_brique", [(*a, -.6), (*c, -.6), (*c, .95), (*a, .95)], 2, 0); mur("kit_crepi", [(*a, .95), (*c, .95), (*c, he), (*a, he)], 3, b.crepi)
            for q in (-1, 1):
                p = [(-W / 2 - r, q * (D / 2 + r), zt(D / 2 + r)), (W / 2 + r, q * (D / 2 + r), zt(D / 2 + r)), (W / 2 + r, 0, zt(0)), (-W / 2 - r, 0, zt(0))]; p = p if q < 0 else [p[1], p[0], p[3], p[2]]; G.quad("kit_tuile", p, None, (30, 0, 0), uv=[(a[0] / 2, -((D / 2 + r - abs(a[1])) * 1.166) / 2) for a in p]); G.T[("far", "kit_tuile")][-1][..., 11] = 0; x = q * W / 2; t = [(x, -D / 2, he), (x, D / 2, he), (x, 0, zt(0))]; t = t if q > 0 else t[::-1]; G.tri("kit_crepi", t, (q, 0, 0), [(a[1] / 3, -a[2] / 3) for a in t], None, (20, 0, 0)); G.T[("far", "kit_crepi")][-1][..., 11] = b.crepi
            y = -D / 2 - .03; n = max(2, round(W / 3.4)); [G.boite((-W / 2 + W * (k + .5) / n - .48, y, 3.95), (-W / 2 + W * (k + .5) / n + .48, y + .02, 5.25), "noir", "y", (40, 60, 0), 9) for k in range(n)]; [G.boite((a, y, .6), (c, y + .02, 2.4), "anthracite", "y", (40, 60, 0), 9) for a, c in b.vit]; G.boite((b.porte - .5, y, 0), (b.porte + .5, y + .02, 2.4), "brun", "y", (120, 0, 0), 9); G.quad("mag_fiche", [(-2.55, y - .1, 2.5), (2.55, y - .1, 2.5), (2.55, y - .1, 2.98), (-2.55, y - .1, 2.98)], FICHE[b.nom_] if False else FICHE[{"epicerie": "e_epicerie", "cafe": "e_cafe", "boulangerie": "e_boulange", "quincaillerie": "e_quinca"}[nom.split("_")[1]]], (120, 0, 15))
    return {m: np.concatenate(v) for (l, m), v in G.T.items()}
