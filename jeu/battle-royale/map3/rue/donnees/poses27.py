"""python poses27.py : writes ../poses27.json, where each piece of this lot stands on the plan (x, y, z, tour), in the place of the stand-ins of plan27.json."""
import json, os, math
O = os.path.dirname(os.path.abspath(__file__)); P = json.load(open(O + "/../../plan/plan27.json")); E = json.load(open(O + "/../ensembles27.json")); V = {"mitoyenne_1": ["", "b"], "mitoyenne_2": ["", "b"], "mitoyenne_3": ["", "b", "c"], "mitoyenne_f1": ["", "b", "c"], "mitoyenne_f2": ["", "b", "c"]}; k = {}; out = []
for q in P["quartiers"] + P["petits_lieux"]:
    for b in q.get("batiments", []):
        n = b["n"]; w = (b["x"], b["y"], b["z"], b["tour"])
        if n in V: i = k.get(n, 0); k[n] = i + 1; L = [n + V[n][i % len(V[n])]]
        elif n.startswith("pavillon_"): L = [n, "jardin_" + n[-1]]
        elif n == "gare_centrale": L = [p[0] for p in E["gare"]["pieces"]]
        elif n == "verriere_quais": continue                 # contained in the five pieces of the station
        elif n in E and n != "gare": L = [p[0] for p in E[n]["pieces"]]
        else: continue
        out += [dict(n=p, x=w[0], y=w[1], z=w[2], tour=w[3], quartier=q["nom"], remplace=n) for p in L]
r = P["relief"]; import struct; raw = open(O + "/../../plan/" + r["fichier"], "rb").read()
def sol(x, y): k = (int(round(y)) - r["y0"]) * r["largeur"] + int(round(x)) - r["x0"]; return struct.unpack_from("<H", raw, 2 * k)[0] / 65535 * (r["haut"] - r["bas"]) + r["bas"]
dirn = lambda p, a: (math.sin(math.radians(p["tour"] + a)), -math.cos(math.radians(p["tour"] + a)))                       # the way a front (-y) looks
for p in out:                                            # the deck of the guinguette looks at the water
    if p["n"] == "guinguette" and sum(sol(p["x"] + 11 * dirn(p, 0)[0], p["y"] + 11 * dirn(p, 0)[1]) for _ in (0,)) > sol(p["x"] + 11 * dirn(p, 180)[0], p["y"] + 11 * dirn(p, 180)[1]): p["tour"] = (p["tour"] + 180) % 360
for p in [p for p in out if p["n"] == "loge_ile"]:       # the jetty where the bank of the island meets the water
    n0 = next(l["niveau"] for l in P["eau"]["lacs"] if l["nom"] == p["quartier"]); d = dirn(p, 0); k = next(k for k in range(5, 60) if sol(p["x"] + k * d[0], p["y"] + k * d[1]) < n0 + .5); out.append(dict(n="ponton_ile", x=round(p["x"] + k * d[0], 1), y=round(p["y"] + k * d[1], 1), z=round(n0 + .4, 2), tour=p["tour"], quartier=p["quartier"], remplace=None))
G = json.load(open(O + "/rail_gare.json"))["pose"]        # the station stands where its platforms meet the rail, not where the box of the plan is
for p in out:
    if p["n"].startswith("gare_"): p.update(x=G[0], y=G[1], z=G[2], tour=G[3], a_decider="moved to meet the rail: flatten the ground at this height, move the road gare_rue")
D = [p for p in out if not os.path.exists(f"{O}/../modeles/{p['n']}.json")]; json.dump(dict(poses=out, creuser=dict(repere=G, rectangles=E["gare"]["creuser"])), open(O + "/../poses27.json", "w"), indent=0, ensure_ascii=False); print(len(out), "poses, models missing:", sorted({p["n"] for p in D})); print("still a stand-in in the plan:", sorted(set(P["modeles_a_faire"]) - {p["remplace"] for p in out} - {"verriere_quais"}))
