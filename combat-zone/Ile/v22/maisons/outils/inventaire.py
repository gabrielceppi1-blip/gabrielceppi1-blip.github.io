"""What stands on Montambre today: kinds of buildings, their boxes at the height of a man, floors, doors, places."""
import json, glob, re, numpy as np
S = "/tmp/claude-0/s/676820219990/scratchpad/"; P = json.load(open(S + "plus21/placements_2.json")); HOUSE = re.compile(r"^(digue|viaduc|hall_acier|poste_radar|citerne|gare_|chalet|isba|manoir|villa|ferme_|longere|mairie|grange|auvent|bricole|chapelle|phare|serre|bunker|kiosque|shop|centre|depot|garage|commerce|controle|cabanon|epicerie|chateau|manufacture|halle|minoterie|vieille|immeuble|residence|prefa|station|eglise|usine|silo|cabane|maison|etage|baraque|caserne|entrepot|hangar)")
A = {}
for f in sorted(glob.glob(S + "plus21/*.json")):
    j = json.load(open(f))
    if isinstance(j, dict) and "assets" in j:
        for k, v in j["assets"].items(): A.setdefault(k, (v, f[:-5] + ".bin", f.rsplit("/", 1)[1]))
PO = json.load(open(S + "plus21/portes_2.json")); BU = json.load(open(S + "plus21/butin_2.json")); out = {}
for k, L in sorted(P["inst"].items(), key=lambda q: -len(q[1])):
    if not HOUSE.match(k) or k not in A: continue
    a, b, f = A[k]; b = np.fromfile(b, np.uint8); lo, hi = np.array([9e9] * 3), np.array([-9e9] * 3); W = []; tri = 0
    for p in a["parts"].get("near") or a["parts"]["far"]:
        lo = np.minimum(lo, p["mn"]); hi = np.maximum(hi, np.array(p["mn"]) + p["sz"]); tri += p["i"] // 3; Q = b[p["p"]:p["p"] + p["n"] * 8].view(np.uint16).reshape(-1, 4)[:, :3] / 65535. * np.array(p["sz"]) + np.array(p["mn"]); W.append(Q[(Q[:, 2] > .5) & (Q[:, 2] < 2.6)])
    c = a.get("col"); col = None
    if c and c.get("n"): C = b[c["p"]:c["p"] + c["n"] * 36].view(np.float32).reshape(-1, 3); q = C[(C[:, 2] > .3) & (C[:, 2] < 2.6)]; col = [round(float(v), 2) for v in (*q.min(0)[:2], *q.max(0)[:2])] if len(q) else None
    W = np.concatenate(W); m = [round(float(v), 2) for v in (*np.percentile(W, 1, 0)[:2], *np.percentile(W, 99, 0)[:2])] if len(W) else None
    out[k] = dict(n=len(L), box=[round(float(v), 2) for v in (*lo, *hi)], mur=m, col=col, sols=a.get("sols"), battants=[(q["d"], q["v"], q["z"], q["w"]) for q in a.get("battants", [])], tri=tri, f=f, inst=L, portes=PO.get(k) if isinstance(PO, dict) else None)
json.dump(out, open(S + "v22/maisons/inventaire.json", "w")); print(len(out), sum(v["n"] for v in out.values()), type(PO), list(PO)[:5], type(BU), str(BU)[:200])
for k, v in out.items(): print(k, "x%d" % v["n"], "col", v["col"], "box", [round(q, 1) for q in v["box"]], "sols", v["sols"] and [[round(x, 1) for x in q] for q in v["sols"]][:3], "P", [(q[0], q[1], q[2]) for q in v["battants"]][:4])
