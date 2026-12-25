"""python inventaire_maps.py : ../INVENTAIRE.md from the table (data/change.json), the shapes and the controls."""
import json, os, collections
O = os.path.dirname(os.path.abspath(__file__)); C = json.load(open(O + "/../data/change.json")); S = json.load(open(O + "/../data/solides.json")); N = json.load(open(O + "/../data/neufs.json")); T = ["# What stands on the small maps: old, and what takes its place (V2.6)", "Read: old kind, size on the ground (m), height, `in` = one goes in, floors one walks on -> new model xN. Same place, same turn, same doors unless said. Made by `outils/inventaire_maps.py`.", ""]
def f(k): a = S.get(k) or N.get(k); b = a["bo"]; p = a.get("pied") or [b[0], b[1], b[3], b[4]]; return f"{p[2] - p[0]:.0f} x {p[3] - p[1]:.0f}, {b[5]:.1f} high" + (", in" if a.get("battants") else "")
for m, v in C.items():
    R = json.load(open(O + f"/../data/controle_{m}.json")); g = collections.defaultdict(collections.Counter)
    for (k, n), q in v["change"]: g[k][n] += q
    T.append(f"## {m}"); big = [k for k in g if (lambda b: b[3] - b[0] > 3 and b[4] - b[1] > 2.2)(S[k]["bo"])]
    T += [f"- {k} ({f(k)}) -> " + ", ".join(f"{n}" + (f" x{q}" if q > 1 else "") for n, q in g[k].items()) for k in sorted(big)]
    T.append("- small: " + ", ".join(f"{k} -> " + "/".join(g[k]) + (f" x{sum(g[k].values())}" if sum(g[k].values()) > 1 else "") for k in sorted(g) if k not in big)); vieux = [k for k in v["garde"] if S.get(k) and S[k]["bo"][3] - S[k]["bo"][0] > 2.6 and S[k]["bo"][5] > 1.8 and not k.startswith(("arbre", "sapin", "rocher", "camion", "tas_", "terre", "train", "benne", "bulldozer", "tracteur", "bateau", "fourgon"))]
    T.append("- stays old, nothing fits: " + (", ".join(vieux) or "-")); T.append("")
T += ["## bourg", "- Redone in V2.2 and V2.5 (houses `maison_kit_*`, `rue_*`, street, chapel): nothing changed inside; only the houses seen beyond the wall are new ones.", "", "## The eight places of two against two (cloitre, rotonde, serre, toits, chai, train, palace, theatre)", "- Each is ONE piece drawn for it (`plus_esc_<id>`, 0.9 to 2.3 MB, own pictures and own baked light): no old house, wall or prop of the shared packs stands there. Round them only trees (`ceinture`), already the new ones of nature.js. Nothing to exchange, nothing changed. To make them better one must draw inside the piece itself."]
open(O + "/../INVENTAIRE.md", "w").write("\n".join(T) + "\n"); print(len(T), "lines")
