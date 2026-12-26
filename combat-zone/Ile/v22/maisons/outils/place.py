"""python place.py : every new house at its true place on Montambre. Ground at the doors, roads, neighbours, compared with the building it replaces. Writes log/place.json."""
import json, math, sys, os, numpy as np
S = "/tmp/claude-0/s/676820219990/scratchpad/"; R = json.load(open(S + "v22/maisons/remplace.json")); I = json.load(open(S + "v22/maisons/inventaire.json")); P = json.load(open(S + "plus21/placements_2.json")); N = 897; H = np.fromfile(S + "plus21/hauteur_2.bin", np.uint16).reshape(N, N) / 65535. * (P["haut"] - P["bas"]) + P["bas"]
def sol(x, y):
    a, b = x + 448, 448 - y; i, j = int(a), int(b); u, v = a - i; v = b - j; return 0
def sol(x, y): a, b = x + 448., 448. - y; i, j = int(a), int(b); u, v = a - i, b - j; return float(H[j, i] * (1 - u) * (1 - v) + H[j, i + 1] * u * (1 - v) + H[j + 1, i] * (1 - u) * v + H[j + 1, i + 1] * u * v)
RT = np.array([(p[0], p[1]) for r, f in zip(P["routes"], P["ponts"]) for p, b in zip(r, f) if not b]); cache = {}
def bas(n, vieux=False):
    """Points of what stops people between 0.25 and 2 m, on the model."""
    k = (n, vieux)
    if k in cache: return cache[k]
    f = S + (f"plus21/{I[n]['f'][:-5]}" if vieux else f"v22/pret/{n}" if os.path.exists(S + f"v22/pret/{n}.json") else f"v22/maisons/sortie/{n}"); a = json.load(open(f + ".json"))["assets"][n]; b = np.fromfile(f + ".bin", np.uint8); c = a["col"]; T = b[c["p"]:c["p"] + c["n"] * 36].view(np.float32).reshape(-1, 3, 3).astype(float); Q = []
    for t in T[(T[..., 2].max(1) > .25) & (T[..., 2].min(1) < 2.)]:
        m = max(2, min(40, int(max(np.linalg.norm(t[1] - t[0]), np.linalg.norm(t[2] - t[0]), np.linalg.norm(t[2] - t[1])) / .35))); u, v = np.meshgrid(np.linspace(0, 1, m), np.linspace(0, 1, m)); k_ = u + v <= 1.001; q = t[0] + u[k_][:, None] * (t[1] - t[0]) + v[k_][:, None] * (t[2] - t[0]); Q.append(q[(q[:, 2] > .25) & (q[:, 2] < 2.)][:, :2])
    Q = np.unique(np.round(np.concatenate(Q) * 4) / 4, axis=0); cache[k] = (Q, a); return cache[k]
monde = lambda Q, p: np.stack([p[0] + (Q[:, 0] * math.cos(math.radians(p[3])) - Q[:, 1] * math.sin(math.radians(p[3]))) * p[4], p[1] + (Q[:, 0] * math.sin(math.radians(p[3])) + Q[:, 1] * math.cos(math.radians(p[3]))) * p[4]], 1)
AUTRES = [(k, q) for k, L in P["inst"].items() if not k.startswith(("mat_route", "bois_mort", "buisson")) for q in L]; XY = np.array([q[:2] for _, q in AUTRES]); pb = {}; oter = []; n_ok = 0; remplaces = {(t["vieux"], t["i"]) for t in R}
for t in R:
    p = P["inst"][t["vieux"]][t["i"]]; (Q, a), (Qv, _) = bas(t["neuf"]), bas(t["vieux"], True); W, Wv = monde(Q, p), monde(Qv, p); L = []
    near = RT[np.hypot(RT[:, 0] - p[0], RT[:, 1] - p[1]) < 40]
    if len(near):
        d = np.sqrt(((W[:, None] - near[None]) ** 2).sum(2)).min(); dv = np.sqrt(((Wv[:, None] - near[None]) ** 2).sum(2)).min()
        if d < 3.2 and d < dv - .25: L.append(f"ROAD {d:.1f} m from the middle (before {dv:.1f})")
    for i in np.where(np.hypot(XY[:, 0] - p[0], XY[:, 1] - p[1]) < 26)[0]:
        k, q = AUTRES[i]
        if k == t["vieux"] and q is p: continue
        d = np.hypot(W[:, 0] - q[0], W[:, 1] - q[1]).min(); dv = np.hypot(Wv[:, 0] - q[0], Wv[:, 1] - q[1]).min(); loc = np.array([[(q[0] - p[0]), (q[1] - p[1])]]); c, s = math.cos(math.radians(-p[3])), math.sin(math.radians(-p[3])); u, v = loc[0][0] * c - loc[0][1] * s, loc[0][0] * s + loc[0][1] * c; f = a["pied"]; b = I[t["vieux"]]["col"]; dans = f[0] < u < f[2] and f[1] < v < f[3]; avant = b[0] < u < b[2] and b[1] < v < b[3]
        if (dans and not avant) or (d < .45 and dv > .75): oter.append([k, P["inst"][k].index(q)]); L.append(f"THING {k} at {u:.1f},{v:.1f}" + (" inside" if dans else ""))
    D = a.get("battants") or [dict(d=e[:2], v=e[2], z=e[3]) for e in a.get("entrees", [])]; seen = set()
    for q in D:
        if q["z"] > 2 or tuple(q["d"]) in seen: continue
        seen.add(tuple(q["d"])); n = dict(s=(0, -1), n=(0, 1), e=(1, 0), w=(-1, 0))[q["v"]]; av = q.get("av", 0) or .3; e = []
        for r in (.7, av, av + .7, av + 1.4): g = monde(np.array([[q["d"][0] + n[0] * r, q["d"][1] + n[1] * r]]), p)[0]; e.append(sol(*g) - p[2])
        if e[0] > q["z"] + .32: L.append(f"BURIED door {q['v']} {q['d']} ground {e[0] - q['z']:.2f} above the sill")
        # where the steps meet the ground: the slope of the steps goes from the sill to 1 m under the floor of the model, then 44 cm of soft slope
        ok = q["z"] <= .06 and min(e[1:3]) > q["z"] - .45
        for r in np.arange(.6, 7., .1):
            g = sol(*monde(np.array([[q["d"][0] + n[0] * r, q["d"][1] + n[1] * r]]), p)[0]) - p[2]; bas_ = max(q["z"] - max(0, r - .62 - max(0, av - .62 - (q["z"] + .55) / .55)) * .55, -.99)
            if g > bas_ - .42: ok = True; break
            if bas_ <= -.98: break
        ok or L.append(f"HANGING door {q['v']} {q['d']} ground {g - bas_:.2f} under the end of the steps")
    if L: pb[f"{t['neuf']} <- {t['vieux']}#{t['i']} {t['lieu']}"] = L
    else: n_ok += 1
json.dump(sorted(map(list, {tuple(v) for v in oter})), open(S + "v22/maisons/oter.json", "w")); json.dump(pb, open(S + "v22/maisons/log/place.json", "w"), indent=0, ensure_ascii=False); print(len(R), "places,", n_ok, "without remark"); import collections
print(collections.Counter(x.split()[0] for L in pb.values() for x in L))
for k, L in pb.items(): print(k, "|", "; ".join(L)[:230])
