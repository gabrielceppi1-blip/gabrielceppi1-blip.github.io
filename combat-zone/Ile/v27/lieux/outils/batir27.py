"""python batir27.py <piece> … [vite] : builds the pieces of V2.7 with the writer of the V2.5 pack, into modeles/ (or $SORTIE27)."""
import os, sys, json, importlib
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); ICI27 = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
import base27, base26
b = base27.b; b.MODULES = []; b.SORTIE = os.environ.get("SORTIE27", ICI27 + "/modeles"); b.MATS.pop("sol_asphalte", None); C = {}
for m in ("chateau", "cimetiere", "stade", "immeubles", "essai27"):
    if os.path.exists(f"{ICI27}/outils/{m}.py"): C.update(importlib.import_module(m).PIECES)
for d in C.values(): d["f"] = base27.fini(d["f"])
b.catalogue = lambda: C
if __name__ == "__main__":
    vite = "vite" in sys.argv; L = [n for n in sys.argv[1:] if n != "vite"]; L = [k for n in L for k in C if k == n or (n.endswith("*") and k.startswith(n[:-1]))]
    for n in L:
        try:
            base26.OUV.clear(); base26.RAIDES.clear(); base27.MEUB.clear(); base27.PORTES.clear(); b.fabrique(n, vite); O = base26.OUV; print("DOORS", n, len(O), "narrowest", min(O or [0]), "lowest", min([q[1] for q in O] or [0]), "steepest", max(base26.RAIDES or [0])); f = f"{b.SORTIE}/{n}.json"; j = json.load(open(f)); a = j["assets"][n]; a.update(C[n].get("plus", {})); a["meubles"] = list(base27.MEUB); a["passages"] = list(base27.PORTES); json.dump(j, open(f, "w"), separators=(",", ":"))
        except Exception: import traceback; print("RATE", n, traceback.format_exc()[-900:], flush=True)
