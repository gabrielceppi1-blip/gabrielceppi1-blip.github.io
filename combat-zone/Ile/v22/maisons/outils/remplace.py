"""python3 remplace.py : who takes whose place. Writes S/v22/maisons/remplace.json = [{vieux, i, neuf, dx, dz, tour, x, y, lieu, ouvert}]."""
import json, math, sys; sys.path.insert(0, __file__.rsplit("/", 1)[0])
from montambre2 import D
S = "/tmp/claude-0/s/676820219990/scratchpad/"; I = json.load(open(S + "v22/maisons/inventaire.json")); P = json.load(open(S + "plus21/placements_2.json")); N = P["noms"]; R = [(q[0], q[1]) for r in P["routes"] for q in r]
lieu = lambda x, y: min(N, key=lambda n: math.hypot(n[1] - x, n[2] - y))[0]
FIXE = {("maison_russe", 0): None}; AUSSI = dict(maison_russe=["maison_rus_01"], maison_bardage=["maison_val_16"]); par = {}
for n, (k, d) in D.items(): par.setdefault(k, ([], []))[0 if d.get("ouvert", 1) else 1].append(n)
tout = []; pos = {}; compte = {}
for k, (O, F) in par.items():
    L = I[k]["inst"]; d = [min(math.hypot(a - q[0], b - q[1]) for a, b in R) for q in L]; loin = sorted(range(len(L)), key=lambda i: -d[i]); nf = min(len(F) * 4, round(len(L) * .36)) if F else 0; coin = [i for i in loin if lieu(*L[i][:2]) != "CLERVALLON"][:nf]
    ordre = sorted(range(len(L)), key=lambda i: (lieu(*L[i][:2]) != "CLERVALLON", i in coin))
    for i in ordre:
        x, y = L[i][:2]; C = F if i in coin else O; ecart = lambda n: min([math.hypot(x - a, y - b) for a, b in pos.get(n, [])] or [999])
        n = max(C, key=lambda n: (ecart(n) >= 80, compte.get(n, 0) < 4, -compte.get(n, 0), ecart(n))); pos.setdefault(n, []).append((x, y)); compte[n] = compte.get(n, 0) + 1
        tout.append(dict(vieux=k, i=i, neuf=n, dx=0, dz=0, tour=0, x=x, y=y, lieu=lieu(x, y), ouvert=int(C is O), pres=round(ecart(n))))
for k, n in dict(eglise="eglise_val_01", chapelle="chapelle_val_01", chapelle_lierre="chapelle_val_02", eglise_creuse="eglise_val_02").items():
    for i, q in enumerate(I[k]["inst"]): tout.append(dict(vieux=k, i=i, neuf=n, dx=0, dz=0, tour=0, x=q[0], y=q[1], lieu=lieu(*q[:2]), ouvert=1, pres=999)); compte[n] = compte.get(n, 0) + 1
GARDE = {("cabanon", 1)}                                     # nothing fits: today's model stays (the hill falls away at its only door)
tout = [t for t in tout if (t["vieux"], t["i"]) not in GARDE]
json.dump(tout, open(S + "v22/maisons/remplace.json", "w"), ensure_ascii=False, indent=0); mal = [t for t in tout if any(t is not u and t["neuf"] == u["neuf"] and math.hypot(t["x"] - u["x"], t["y"] - u["y"]) < 80 for u in tout)]
print(len(tout), "buildings replaced by", len(compte), "different ones; open", sum(t["ouvert"] for t in tout), "most used", max(compte.values()), "| same one within 80 m:", [(t["neuf"], t["lieu"], t["x"], t["y"]) for t in mal]); print("unused:", [n for n in D if n not in compte])
