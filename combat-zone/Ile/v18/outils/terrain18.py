"""The ground and the steps in front of the doors, on both maps. python3 terrain18.py <folder PLUS>
Lowers the ground that comes up through a floor or in front of a door, lays stone steps where a door is too high above the ground, takes away the small things that stand in front of a door."""
import json, sys, math, numpy as np
S = "/tmp/claude-0/s/676820219990/scratchpad"; P = sys.argv[1].rstrip("/"); D = json.load(open(P + "/plus_dedans.json"))["assets"]
def load(f, bas, haut): return np.fromfile(f, "<u2").astype(np.float64).reshape(897, 897) / 65535 * (haut - bas) + bas
def ter(h, x, y):
    c, r = min(max(x + 448, 0), 895.99), min(max(-y + 448, 0), 895.99); i, j = int(r), int(c); a, b = r - i, c - j; return (h[i, j] * (1 - b) + h[i, j + 1] * b) * (1 - a) + (h[i + 1, j] * (1 - b) + h[i + 1, j + 1] * b) * a
SMALL = ("buisson", "herbe", "caisse", "poubelle", "bac_", "banc", "carton", "sac", "fut", "tonneau", "pneu", "jerrican", "velo", "barriere", "cone", "rocher", "souche", "arbre", "sapin", "bois_", "palissade", "cloture", "muret", "poteau", "chaise", "linge", "benne", "botte", "gabion", "bidons", "valise", "diable", "table_pique", "parasol", "reverbere", "lampadaire", "distributeur", "telephone", "cabine_tel", "borne", "conteneur_", "etagere", "casiers", "munitions", "grillage", "voiture", "auto_", "break_", "tas_", "echelle", "chariot", "servante", "casier", "tricycle", "machine_cafe")
for n, (hf, pf) in enumerate((("hauteur.bin", "placements.json"), ("hauteur_2.bin", "placements_2.json")), 1):
    J = json.load(open(f"{S}/plus17/{pf}")); bas, haut = (J["bas"], J["haut"]) if n == 2 else (-9, 45); h = load(f"{S}/plus17/{hf}", bas, haut); inst = J["inst"]; h0 = h.copy(); low = steps = away = down = 0; far = []; DO = []
    if n == 2 and "maison_russe" not in inst: L = inst["maison_bardage"]; inst["maison_russe"] = [L.pop(3), L.pop(1)]          # same walls, another inside: two of the five become the Russian house
    roads = [(p, q) for r in J["routes"] for p, q in zip(r, r[1:])]
    for k, a in D.items():
        for m in inst.get(k, []):
            g, s = math.radians(m[3]), m[4]; C, Z = math.cos(g), math.sin(g); W = lambda x, y: (m[0] + (x * C - y * Z) * s, m[1] + (x * Z + y * C) * s)
            for x0, y0, x1, y1, z in a.get("sols", []):         # no ground above a floor
                z = m[2] + z * s; e = 1.0; cx, cy = W((x0 + x1) / 2, (y0 + y1) / 2); R = math.hypot(x1 - x0, y1 - y0) / 2 * s + 2
                for i in range(max(0, int(448 - cy - R)), min(897, int(448 - cy + R) + 2)):
                    for j in range(max(0, int(cx + 448 - R)), min(897, int(cx + 448 + R) + 2)):
                        u, v = j - 448 - m[0], 448 - i - m[1]; X, Y = (u * C + v * Z) / s, (-u * Z + v * C) / s
                        if x0 - e < X < x1 + e and y0 - e < Y < y1 + e and h[i, j] > z - .10: h[i, j] = z - .10; low += 1
            for q in a.get("battants", []):
                if q["s"] < 0 or q["z"] > min([r[4] for r in a.get("sols", [])] or [0]) + .7: continue
                mate = next((r for r in a["battants"] if r["s"] < 0 and r["v"] == q["v"] and r["d"] == q["d"]), None); x, y = q["d"]; nx, ny = dict(s=(0, -1), n=(0, 1), e=(1, 0), w=(-1, 0))[q["v"]]; z = m[2] + (q["z"] - .006) * s; w = q["w"] * (2 if mate else 1); DO.append((k, m, q, x, y, nx, ny, z, w, W, C, Z, s))
    for k, m, q, x, y, nx, ny, z, w, W, C, Z, s in DO:
        # In front of the door the ground is never higher than its foot.
        for t in np.arange(.3, 2.6, .4):
            for u in np.arange(-w / 2 - .5, w / 2 + .51, .4):
                X, Y = W(x + nx * t - ny * u, y + ny * t + nx * u); i, j = int(round(448 - Y)), int(round(X + 448)); top = z - .04 + max(0, t - 1.6) * .35
                if 0 <= i < 897 and 0 <= j < 897 and h[i, j] > top: h[i, j] = top; low += 1
    for k, m, q, x, y, nx, ny, z, w, W, C, Z, s in DO:
        if q.get("pas_de_marches"): continue
        d0 = q.get("av", 0) * s; X, Y = W(x + nx * (1.0 + d0), y + ny * (1.0 + d0)); g = ter(h, X, Y); drop = z - q.get("marches", 0) * s - g
        for name in list(inst):                              # nothing small in the way
            if not name.startswith(SMALL): continue
            keep = [o for o in inst[name] if not any(math.hypot(o[0] - a_, o[1] - b_) < (1.5 if name.startswith(("arbre", "sapin", "rocher", "buisson")) else 1.2) and abs(o[2] - z) < 2.5 for a_, b_ in (W(x + nx * .8, y + ny * .8), W(x + nx * 2, y + ny * 2)))]; away += len(inst[name]) - len(keep); inst[name] = keep
        inst["perron"] = [o for o in inst.get("perron", []) if not (min(math.hypot(o[0] - a_, o[1] - b_) for a_, b_ in (W(x, y), W(x + nx * .8, y + ny * .8))) < 1.6 and (o[2] > z + .12 or d0 > .4))]      # made for a ground that is no longer there
        if any(math.hypot(o[0] - W(x, y)[0], o[1] - W(x, y)[1]) < 1.6 and abs(o[2] - z) < .3 for o in inst["perron"]): continue
        if drop > .42:
            c = min(range(1, 9), key=lambda c: abs(c * .34 - drop) + (9 if c * .34 < drop - .2 else 0)); far.append((round(drop, 2), k))
            if c <= 8: ang = m[3] + dict(s=0, n=180, e=90, w=270)[q["v"]]; X, Y = W(x + nx * d0, y + ny * d0); inst.setdefault(f"marches_{c}", []).append([round(X, 3), round(Y, 3), round(z - q.get("marches", 0) * s - .02, 3), round(ang % 360, 2), 1., 0.]); steps += 1
    for name, L in inst.items():                             # what stands on the ground that went down goes down with it
        if name in D or name.startswith("marches"): continue
        for o in L:
            if abs(o[0]) > 446 or abs(o[1]) > 446: continue
            a_, b_ = ter(h0, o[0], o[1]), ter(h, o[0], o[1])
            if a_ - b_ > .03 and abs(o[2] - a_) < 1.2: o[2] = round(o[2] - (a_ - b_), 3); down += 1
    for f in (hf, pf):
        import os; os.path.exists(P + "/" + f) and os.remove(P + "/" + f)
    np.round((np.clip(h, bas, haut) - bas) / (haut - bas) * 65535).astype("<u2").tofile(P + "/" + hf); json.dump(J, open(P + "/" + pf, "w"), separators=(",", ":")); print(f"map {n}: {len(DO)} portes, {low} points du sol abaissés, {steps} escaliers, {away} objets écartés, {down} objets redescendus, plus hauts", sorted(far, reverse=True)[:8])
