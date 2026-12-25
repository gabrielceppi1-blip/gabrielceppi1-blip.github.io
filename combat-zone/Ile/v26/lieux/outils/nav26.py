"""python nav26.py : the 2 m squares of the soldiers (nav.py of V2.5) round the dam, with the old piece and with the new one"""
import sys, numpy as np
sys.path.insert(0, "/tmp/claude-0/s/676820219990/scratchpad/v25/industrie/outils"); import marche, controle26 as ct, plan_avant as pa
marche.lit = lambda n: (None, None, ct.lit(n)[2]); vieux = pa.tri; import nav
def tri(k):
    try: return vieux(k)
    except Exception: return np.zeros((1, 3, 3))
pa.tri = tri
for p in (None, "barrage_malrive"): print("==", p or "old digue"); nav.simule(p, verbose=False)
