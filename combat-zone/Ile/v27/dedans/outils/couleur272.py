"""python couleur272.py <piece> … : mean colour of the near, middle and far level of a piece, seen from the front, the side and above, in the same light. Prints the three and the difference (0 = the same, over 12 one sees it change)."""
import subprocess, sys, os
from PIL import Image
import numpy as np
ICI = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); M = os.environ.get("SORTIE27", ICI + "/modeles"); import json
def vues(n):
    j = json.load(open(f"{M}/{n}.json"))["assets"][n]; x0, y0, z0, x1, y1, z1 = j["taille"]; c = ((x0 + x1) / 2, (y0 + y1) / 2, (max(z0, 0) + z1) / 2); d = max(x1 - x0, y1 - y0, z1 - z0) * 1.9; return [f"{c[0] + d * a:.1f},{c[1] + d * b:.1f},{c[2] + d * h:.1f}>{c[0]:.1f},{c[1]:.1f},{c[2]:.1f},38" for a, b, h in ((.15, -1, .10), (.75, -.65, .35), (-.5, .85, .35))]
for n in sys.argv[1:]:
    V = vues(n); C = []; lv = [l for l in ("near+meuble", "moyen", "far")]; f = f"{ICI}/essai/coul"
    for l in lv: subprocess.run([sys.executable, f"{ICI}/outils/rendu27.py", f"{f}.png", "3", "160", "130", f"{n}:{l}", "sol=non", "spp=12", "fond", "--", *V], capture_output=True); C.append(np.asarray(Image.open(f + ".png").convert("RGB")).astype(float))
    fond = np.array([255, 0, 255.]); K = [np.abs(c - fond).sum(-1) > 90 for c in C]; P = [[c[:, i * 160:(i + 1) * 160][k[:, i * 160:(i + 1) * 160]].mean(0) for i in range(3)] for c, k in zip(C, K)]; e = [[round(float(np.linalg.norm(P[0][i] - P[l][i])), 1) for i in range(3)] for l in (1, 2)]; print("COLOUR", n, "near", [tuple(int(v) for v in p) for p in P[0]], "moyen", [tuple(int(v) for v in p) for p in P[1]], "far", [tuple(int(v) for v in p) for p in P[2]], "| gap moyen", e[0], "far", e[1], "CHANGES" if max(e[0] + e[1]) > 12 else "ok", flush=True)
