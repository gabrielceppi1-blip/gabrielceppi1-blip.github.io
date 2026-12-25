"""python batir26.py <piece> … [vite] : builds the pieces of V2.6 with the writer of the V2.5 pack, into modeles/"""
import os, sys
ICI26 = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
import base26, json
import batir as b
b.MODULES = []; b.SORTIE = os.environ.get("SORTIE26", ICI26 + "/modeles"); b.MATS["sol_asphalte"] = dict(teinte=[.1, .1, .1], rugosite=.9, metal=0., verre=False) if 0 else b.MATS.get("ind_peint")
b.MATS.pop("sol_asphalte", None)
import importlib
C = {}
for m in ("chantiers", "bateau", "radio", "barrage"):
    if os.path.exists(f"{ICI26}/outils/{m}.py"): C.update(importlib.import_module(m).PIECES)
b.catalogue = lambda: C
if __name__ == "__main__":
    vite = "vite" in sys.argv
    for n in sys.argv[1:]:
        if n == "vite": continue
        try:
            base26.OUV.clear(); base26.RAIDES.clear(); b.fabrique(n, vite); O = base26.OUV; print("DOORS", n, "narrowest and lowest", min(O or [0]), min([q[1] for q in O] or [0]), "steep ladders (slope, width)", sorted(set(base26.RAIDES))); f = f"{b.SORTIE}/{n}.json"; j = json.load(open(f)); j["assets"][n].update(C[n].get("plus", {})); json.dump(j, open(f, "w"), separators=(",", ":"))
        except Exception: import traceback; print("RATE", n, traceback.format_exc()[-900:], flush=True)
