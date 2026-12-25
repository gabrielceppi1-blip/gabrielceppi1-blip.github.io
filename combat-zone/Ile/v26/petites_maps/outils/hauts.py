"""python hauts.py <old or new kind> … : alone on flat ground, how many m2 one can stand on, by height."""
import sys; N = sys.argv[1:]; sys.argv = ["x", "/dev/stdin", "/dev/stdin"]
import io, json; _o = open; src = _o(__file__.replace("hauts.py", "controle_maps.py")).read(); src = src.replace('A_, B_ = json.load(open(sys.argv[1])), json.load(open(sys.argv[2])); ', '').split("for m in sys.argv[3:]:")[0]; exec(src.replace("__file__", repr(__file__)))
import collections
for k in N:
    b = fiche(k)[0]["bo"]; n = 24; M = dict(n=n, h=[0.] * (2 * n + 1) ** 2, lim=[[-22, -22], [22, -22], [22, 22], [-22, 22]], A=[-20, -20], B=[20, 20], sites=[], inst={k: [[0, 0, 0, 0, 1, 0]]}); E = Etat(M).marche(); p = fiche(k)[0].get("pied") or [b[0] + .4, b[1] + .4, b[3] - .4, b[4] - .4]; V = E.vu; I = V[(V[:, 0] > p[0]) & (V[:, 0] < p[2]) & (V[:, 1] > p[1]) & (V[:, 1] < p[3])]; H = collections.Counter(round(z * 2) / 2 for z in I[:, 2]); h = V[V[:, 2] > 1.3]; print(k, "inside", {z: round(c / 16) for z, c in sorted(H.items()) if c > 12}, "| out and up", round((len(h) - (I[:, 2] > 1.3).sum()) / 16), "where", [round(float(v), 1) for v in (*h.min(0), *h.max(0))] if len(h) else "")
