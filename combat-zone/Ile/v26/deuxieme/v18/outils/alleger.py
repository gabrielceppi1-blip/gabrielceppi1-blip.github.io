"""The old shapes of the buildings that have a new inside leave the older packs. python3 alleger.py <folder PLUS>"""
import json, os, sys, numpy as np
S = "/tmp/claude-0/s/676820219990/scratchpad"; P = sys.argv[1].rstrip("/"); new = set(json.load(open(P + "/plus_dedans.json"))["assets"]); gain = 0
for n, d in [(n, S + "/ile/sortie/web/") for n in ("batiments", "lieux", "rues0", "rues1", "rues2", "rues3")]:
    j = json.load(open(f"{d}{n}.json")); b = open(f"{S}/ile/sortie/{n}.bin", "rb").read(); out = bytearray(); A = {}
    for k, a in j["assets"].items():
        if k in new: continue
        for L in a["parts"].values():
            for p in L:
                for q, z in (("p", 8), ("r", 4), ("u", 8), ("l", 8), ("x", 0)):
                    if q not in p: continue
                    m = p["i"] * (4 if p["w"] else 2) if q == "x" else p["n"] * z; v = b[p[q]:p[q] + m]
                    while len(out) % 4: out.append(0)
                    p[q] = len(out); out += v
        c = a["col"]
        if c.get("n"):
            v = b[c["p"]:c["p"] + c["n"] * 36]
            while len(out) % 4: out.append(0)
            c["p"] = len(out); out += v
        A[k] = a
    used = {p["m"] for a in A.values() for L in a["parts"].values() for p in L}; j["assets"] = A; j["mats"] = {m: v for m, v in j["mats"].items()}
    for f in (f"{P}/{n}.json", f"{P}/{n}.bin"): os.path.exists(f) and os.remove(f)
    json.dump(j, open(f"{P}/{n}.json", "w"), separators=(",", ":")); open(f"{P}/{n}.bin", "wb").write(out); gain += len(b) - len(out)
print("allégé de", round(gain / 1e6, 1), "Mo (avant compression)")
