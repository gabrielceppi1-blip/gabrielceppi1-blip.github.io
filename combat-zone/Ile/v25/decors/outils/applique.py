"""python applique.py <placements_2.json> <pose.json> <new placements> : takes away and puts what pose.json says. The swings go to the key `balancoires` (they move: decors2.js). Things already read from the old list keep their stand-in name (key `wish` only says the wished model).
With three more: <decors_butin.json> <folder of butin_2.json and portes_2.json> <folder of the new ones>: where things lie in the new places, and their doors."""
import json, sys
P, Q = json.load(open(sys.argv[1])), json.load(open(sys.argv[2])); I = P["inst"]; vus = {}
for o in Q["oter"]: vus.setdefault(o["thing"], {})[o["index"]] = o
for n, D in vus.items():
    for i, o in D.items(): assert abs(I[n][i][0] - o["x"]) < .05 and abs(I[n][i][1] - o["y"]) < .05, (n, i, "la liste a changé")
    I[n] = [q for i, q in enumerate(I[n]) if i not in D]
    if not I[n]: del I[n]
P["balancoires"] = []
for q in Q["poser"]:
    e = [q["x"], q["y"], q["z"], q["turn"], 1, 0]
    if q.get("mobile") == "balancoire": P["balancoires"].append(e + [q["thing"]])
    else: I.setdefault(q["thing"], []).append(e)
json.dump(P, open(sys.argv[3], "w"), separators=(",", ":")); print(len(Q["poser"]), "posés,", sum(map(len, vus.values())), "ôtés")
if len(sys.argv) > 6:
    N = json.load(open(sys.argv[4]))
    for f, k in (("butin_2.json", "butin"), ("portes_2.json", "portes")): J = json.load(open(f"{sys.argv[5]}/{f}")); J.update(N[k]); json.dump(J, open(f"{sys.argv[6]}/{f}.t", "w"), separators=(",", ":")); __import__("os").replace(f"{sys.argv[6]}/{f}.t", f"{sys.argv[6]}/{f}"); print(f, len(N[k]), "lieux de plus")
