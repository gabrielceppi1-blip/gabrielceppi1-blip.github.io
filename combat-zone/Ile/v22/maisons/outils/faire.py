"""python faire.py <name> [<name> …] : builds the houses of liste.py and writes sortie/<name>.json + .bin"""
import time, sys; sys.path.insert(0, __file__.rsplit("/", 1)[0])
from familles import *
import liste
MATS = {m: dict(couleur=f"{m}_col.webp", relief=f"{m}_nor.webp", rugosite_metal=f"{m}_arm.webp", teinte=[1, 1, 1], rugosite=.85, metal=0., verre=False) for m in COTE}
MATS["kit_vitre"] = dict(teinte=[.05, .06, .07], rugosite=.08, metal=0., verre=True); MATS["kit_enseigne"] = dict(couleur="kit_enseigne_col.webp", relief="kit_enseigne_nor.webp", rugosite_metal="kit_enseigne_arm.webp", teinte=[1, 1, 1], rugosite=.6, metal=0., verre=False); MATS["Vitrage glass"] = dict(teinte=[.1, .14, .15], rugosite=.04, metal=0., verre=True)
def fait(nom, P=None):
    t0 = time.time(); fam, seed, kw = liste.L[nom]; P_ = P or Paquet(); a = dict(parts={}, lamps=[], plein=1); C = None
    for loin, couche in ((False, "near"), (None, "moyen"), (True, "far")):
        B = Bati(seed, bool(loin), loin is None); c = FAMILLES[fam](B, seed, **kw); K, coul = couleurs(B, seed, 18 if loin is False else 12); a["parts"][couche] = [P_.part(m, T, coul[(l, m)]) for (l, m), T in sorted(K.items(), key=lambda q: q[0][1])]
        if loin is False: C = c; N = B; col = np.array(B.col, np.float32)
    a["col"] = dict(n=len(col), p=P_.store(col.reshape(-1))); F = C.W, C.D; a["pied"] = [round(C.cx - C.W / 2, 2), round(C.cy - C.D / 2, 2), round(C.cx + C.W / 2, 2), round(C.cy + C.D / 2, 2)]; P_.assets[nom] = a
    n, mo, f = [sum(p["i"] // 3 for p in a["parts"][l]) for l in ("near", "moyen", "far")]; P3 = np.concatenate([v[..., :3].reshape(-1, 3) for v in map(np.concatenate, N.T.values())]); a["taille"] = [round(float(v), 2) for v in (*P3.min(0), *P3.max(0))]
    print(f"{nom}: {fam} {C.W:.1f} x {C.D:.1f} m, near {n}, middle {mo}, far {f}, parts {len(a['parts']['near'])}, col {len(col)}, windows {N.nvit}, {len(P_.blob) / 1e6:.2f} Mo, {time.time() - t0:.1f} s", {m: sum(len(x) for x in v) for (l, m), v in N.T.items()} if "-v" in sys.argv else "", flush=True)
    if P is None: P_.ecrit(f"{SORTIE}/{nom}", MATS)
    return P_, C
if __name__ == "__main__":
    for n in [a for a in sys.argv[1:] if a[0] != "-"] or liste.L: fait(n)
