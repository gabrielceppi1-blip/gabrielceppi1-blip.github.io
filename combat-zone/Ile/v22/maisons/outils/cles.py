"""Loot places and doors of all the new buildings, ready to be merged in butin_2.json and portes_2.json ; what stays old."""
import json, os, collections
S = "/tmp/claude-0/s/676820219990/scratchpad/"; R = json.load(open(S + "v22/maisons/remplace.json")); I = json.load(open(S + "v22/maisons/inventaire.json")); B, D, manque = {}, {}, []
for n in sorted({t["neuf"] for t in R}):
    f = S + f"v22/pret/{n}.json"
    if not os.path.exists(f): manque.append(n); f = S + f"v22/maisons/sortie/{n}.json"
    j = json.load(open(f)); a = j["assets"][n]; B[n] = [] if n.startswith(("eglise", "chapelle")) else j.get("butin", {}).get(n, []); D[n] = j.get("portes", {}).get(n) or [e[:3] for e in a.get("entrees", [])]
for k, v in (("butin_ajout", B), ("portes_ajout", D)): json.dump({n: q for n, q in v.items() if q}, open(S + f"v22/maisons/{k}.json", "w"), separators=(",", ":"))
fait = collections.Counter(t["vieux"] for t in R); vide = [t["neuf"] for t in R if t["ouvert"] and not B[t["neuf"]] and not t["neuf"].startswith(("eglise", "chapelle"))]; reste = {k: v["n"] - fait.get(k, 0) for k, v in I.items() if v["n"] > fait.get(k, 0)}
print("new places", len(R), "| different", len({t['neuf'] for t in R}), "| open", sum(t["ouvert"] for t in R), "| old left", sum(reste.values()), reste); print("open without loot:", vide, "| not in pret yet:", manque, "| loot places in all:", sum(len(B[t["neuf"]]) for t in R)); print(collections.Counter(t["lieu"] for t in R))
