"""python voisins26.py : do the drawings of our pieces cut those of their large neighbours, at their true places?"""
import json, math, sys, numpy as np
import controle26 as ct
sys.path.insert(0, "/tmp/claude-0/s/676820219990/scratchpad/v25/industrie/outils"); import plan_avant as pa
V25 = ct.ICI + "/../../v25/pret/industrie"; POSE = {q["neuf"]: q for q in json.load(open(ct.ICI + "/pose_lieux.json"))["pieces"]}; NEW = {}; [NEW.setdefault((q["vieux"], q["i"]), q["neuf"]) for q in json.load(open(V25 + "/remplace.json"))]
def monde(T, x, y, z, g, e=1): c, s = math.cos(math.radians(g)), math.sin(math.radians(g)); return np.stack([x + (T[..., 0] * c - T[..., 1] * s) * e, y + (T[..., 0] * s + T[..., 1] * c) * e, z + T[..., 2] * e], -1)
for n, L in dict(navire_quai=[("cargo", 0), ("quai", 1), ("quai", 0), ("grue_quai", 1), ("grue_quai", 2), ("controle", None), ("groupe", None), ("conteneur_b", None)], chantier_2=[("grue_basse", 0)], mat_radio=[("gare_haute", 0), ("poste_radar", 0), ("grillage", None)], barrage_malrive=[("lampadaire", None), ("break_armee", None), ("caisse_armee", None)]).items():
    q = POSE[n]; W = monde(ct.lit(n)[3], q["x"], q["y"], q["z"], q["tour"]); b = ct.mk(W); c0 = W.reshape(-1, 3).mean(0)
    for k, i in L:
        for j, p in enumerate(ct.P2["inst"][k]):
            if (i is not None and i != j) or math.hypot(p[0] - c0[0], p[1] - c0[1]) > 70: continue
            m = NEW.get((k, j)); M = ct.MOD
            try:
                if m: ct.MOD = V25; T = ct.lit(m)[3]
                else: T = pa.tri(k)
            except Exception as e: print(n, k, j, "no shape here"); continue
            finally: ct.MOD = M
            O = monde(T, *p[:4], p[4] if len(p) > 4 else 1); h = ct.mk(O).overlap(b)
            if h or i is not None: P = W[[v[1] for v in h[:400]]].reshape(-1, 3) if h else None; print(n, "/", k, j, m or "", f"cuts {len(h)}", "" if not h else f"round {np.round(P.mean(0), 1)}")
