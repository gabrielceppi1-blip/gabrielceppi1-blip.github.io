"""python batir26.py [vite|lum] <house> … : v22/maisons/outils/bati.py with the houses of V2.6 (liste26, libre26), our second picture of signs; writes in v22/maisons/sortie/."""
import sys; sys.path.insert(0, __file__.rsplit("/", 1)[0])
import re, libre26, liste26
sys.modules["libre"] = libre26; sys.modules["montambre2"] = liste26; from libre26 import *
import kit
_c = Maison.coque; ECO = {}; GROS = [1]; _t = kit.tuiles; coupe_ = kit.coupe
def tuiles(B, r, poly, mat, *a, **k):
    """Large roofs: two or three rows of the picture on each row in relief, whole rows only; the strip under the ridge is one row cut to measure (a long tile would stand out over it)."""
    g = GROS[0]
    if g == 1 or B.loin or B.moyen or mat not in ("kit_tuile", "kit_tuile_vieille", "kit_planches"): return _t(B, r, poly, mat, *a, **k)
    n = kit.TUILES[mat]["ny"]; H = kit.COTE[mat] / n * g; y0, y1 = min(p[1] for p in poly), max(p[1] for p in poly); m = int((y1 - y0 - .05) / H)
    if m < 1: return _t(B, r, poly, mat, *a, **k)
    c = y0 + m * H; bas, haut = coupe_(poly, 0, 1, c), coupe_(poly, 0, -1, -c)
    try: kit.TUILES[mat]["ny"] = n / g; bas and _t(B, r, bas, mat, *a, **k)
    finally: kit.TUILES[mat]["ny"] = n
    if haut:
        try: kit.TUILES[mat]["ny"] = max(1.0, kit.COTE[mat] / (y1 - c + .004)); _t(B, r, haut, mat, *a, **k)
        finally: kit.TUILES[mat]["ny"] = n
import corps, familles, extras26
for m_ in (kit, corps, familles, libre26, extras26, sys.modules[__name__]): setattr(m_, "tuiles", tuiles)
def limite(nom): return 68000 if "_man_" in nom else 34600
def coque(s, B, near=True):
    """eco: 0 all in relief, 1 the windows upstairs without bevels, 2 two rows of the picture on each row of tiles, 3 every window light: the least that keeps the near shell under its limit."""
    if s.nom not in ECO:
        for e in range(4):
            ECO[s.nom] = e; q = Bati(1); coque(s, q, True); n = q.compte()
            if n < limite(s.nom): break
        print("ECO", s.nom, e, n)
    e = ECO[s.nom]; s.eco = e; GROS[0] = (1, 1, 2, 3)[e]; C = _c(s, B, near)
    if s.d.get("ens26"): [B.T.__setitem__((l, "kit_enseigne26"), B.T.pop((l, m))) for l, m in list(B.T) if m == "kit_enseigne"]
    return C
_i = Maison.interieur
def interieur(s):
    M = _i(s); os.makedirs(ICI + "/controle", exist_ok=True); json.dump([[*map(float, p), float(r["z"]), float(r["h"]), role] for r, et, role, p in s.rooms], open(f"{ICI}/controle/pieces_{s.nom}.json", "w")); return M
Maison.interieur = interieur; Maison.coque = coque; MATS["kit_enseigne26"] = {k: v.replace("kit_enseigne", "kit_enseigne26") if isinstance(v, str) else v for k, v in MATS["kit_enseigne"].items()}
o = open("/tmp/claude-0/s/676820219990/scratchpad/v22/maisons/outils/bati.py").read(); exec(compile(o, "bati.py", "exec"))
