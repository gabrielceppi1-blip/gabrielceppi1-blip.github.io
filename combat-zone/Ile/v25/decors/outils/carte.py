"""The map Montambre: heights, what stands where, roads, rails."""
import json, math, sys, numpy as np
S = "/tmp/claude-0/s/676820219990/scratchpad"; PL = json.load(open(S + "/plus21/placements_2.json")); INST = PL["inst"]; AS = json.load(open(S + "/v25/decors/assets_jeu.json"))
import glob, os
_h = np.fromfile(S + "/plus21/hauteur_2.bin" if os.path.exists(S + "/plus21/hauteur_2.bin") else S + "/plus21/hauteur.bin", np.uint16).reshape(897, 897) / 65535. * (PL["haut"] - PL["bas"]) + PL["bas"]
def sol(x, y): c, r = min(max(x + 448, 0), 895.99), min(max(448 - y, 0), 895.99); i, j = int(r), int(c); a, b = r - i, c - j; return float((_h[i, j] * (1 - b) + _h[i, j + 1] * b) * (1 - a) + (_h[i + 1, j] * (1 - b) + _h[i + 1, j + 1] * b) * a)
ROUTES = [np.array(r) for r in PL["routes"]]; RAIL = np.array(PL["rail"]["voie"])
def segd(P, x, y): a, b = P[:-1, :2], P[1:, :2]; v = b - a; t = np.clip(((x - a[:, 0]) * v[:, 0] + (y - a[:, 1]) * v[:, 1]) / np.maximum((v ** 2).sum(1), 1e-9), 0, 1); return float(np.hypot(x - a[:, 0] - v[:, 0] * t, y - a[:, 1] - v[:, 1] * t).min())
def route(x, y): return min(segd(r, x, y) for r in ROUTES)
def rail(x, y): return segd(RAIL, x, y)
PTS = [(n, *q[:4], max(abs(v) for v in (AS[n][2][:2] + AS[n][3][:2])) if n in AS else 1) for n, L in INST.items() for q in L]; _P = np.array([(p[1], p[2], p[5]) for p in PTS])
VEG = ("sapin", "arbre_", "buisson", "rocher", "bois_mort", "voie", "viaduc", "mat_route", "grillage")
def pres(x, y, r, veg=False): d = np.hypot(_P[:, 0] - x, _P[:, 1] - y); return sorted((round(float(d[i]), 1), PTS[i][0], round(PTS[i][1], 1), round(PTS[i][2], 1), PTS[i][4]) for i in np.where(d < r)[0] if veg or not PTS[i][0].startswith(VEG))
def plat(x, y, w, h, a=0):
    c, s = math.cos(math.radians(a)), math.sin(math.radians(a)); Z = [sol(x + u * c - v * s, y + u * s + v * c) for u in np.linspace(-w / 2, w / 2, 9) for v in np.linspace(-h / 2, h / 2, 9)]; return round(min(Z), 2), round(max(Z), 2), round(sol(x, y), 2)
