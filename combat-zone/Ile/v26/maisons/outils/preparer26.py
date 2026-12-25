"""Set-up of the house tools on a machine that has only the repository (after MACHINE.md): the list of the materials of the game, taken from the finished houses, where maisons.py looks for it; links of V2.6."""
import json, glob, os, numpy as np
S = "/tmp/claude-0/s/676820219990/scratchpad"; M = {}
for f in sorted(glob.glob(S + "/v22/pret/maison_*.json")): [M.setdefault(m, v) for m, v in json.load(open(f))["mats"].items()]
os.makedirs(S + "/plus17", exist_ok=True); os.makedirs(S + "/ile/sortie/web", exist_ok=True); [os.makedirs(f"{S}/v22/maisons/{d}", exist_ok=True) for d in ("sortie", "cuisson", "log", "vues/e")]
for f, m in [(S + "/plus17/village", M)] + [(f"{S}/ile/sortie/web/{n}", {}) for n in ("batiments", "lieux", "rues0", "rues1", "rues2", "rues3", "objets")]:
    if not os.path.exists(f + ".json") or f.startswith(S + "/plus17"): json.dump(dict(assets={}, mats=m), open(f + ".json", "w")); np.zeros(4, np.uint8).tofile(f + ".bin")
print(len(M), "materials")
