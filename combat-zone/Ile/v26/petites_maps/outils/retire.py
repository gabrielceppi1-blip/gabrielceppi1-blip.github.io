"""python retire.py : the things of life that touch something in the last controls: table.py leaves these places free (retire.json)."""
import json, glob, os
O = os.path.dirname(os.path.abspath(__file__)); f = O + "/retire.json"; R = json.load(open(f)) if os.path.exists(f) else {}; n = 0
for g in glob.glob(O + "/../data/controle_*.json"):
    C = json.load(open(g))
    for a, b, x, y, u, v, *_ in C["croises"]:
        for k, p, q in ((a, x, y), (b, u, v)):
            if k.startswith(("vie_", "tonneau_eau")): L = R.setdefault(C["map"], []); [p, q] in L or (L.append([p, q]), globals().__setitem__("n", n + 1)); break
json.dump(R, open(f, "w")); print(n, "places more left free")
