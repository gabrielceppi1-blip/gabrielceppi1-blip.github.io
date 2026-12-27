"""python batir27.py <piece> … [vite] : builds the pieces of V2.7 with the writer of the V2.5 pack, into modeles/ (or $SORTIE27)."""
import os, sys, json, importlib
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); ICI27 = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
import base272, base27, base26, base_d, plus_d, lieux_d
b = base27.b; b.MODULES = []; b.SORTIE = os.environ.get("SORTIE27", ICI27 + "/modeles"); b.MATS.pop("sol_asphalte", None); C = {}
for m in ("village", "pavillons", "gare", "grands", "mairie", "ferme", "lacneige", "tours", "chateau", "cimetiere", "stade", "essai27"):
    if os.path.exists(f"{ICI27}/outils/{m}.py"): C.update(importlib.import_module(m).PIECES)
for d in C.values(): d["f"] = base27.fini(d["f"] if d["f"].__qualname__.startswith("garde_") else base272.garde_(d["f"]))
NOM = ['']; b.catalogue = lambda: C; _co = b.couleurs; REF = {}
def couleurs2(B, *a, **k):
    """The damp, the streaks and the shade of the two far levels are brought to the mean of the near one, by material and tint, seen from outside: no jump of colour."""
    K, O = _co(B, *a, **k); np = base27.np; base_d.matieres(B, K, O, NOM[0])
    if B.pres: REF.clear()
    if B.pres and isinstance(B.__dict__.get("que"), tuple):
        for q in list(K):
            i = (K[q][:, :, 2].mean(1) >= B.que[0]) & (K[q][:, :, 2].mean(1) < B.que[1]) if q[0] == "meuble" else np.zeros(1, bool)
            if i.any(): O[q] = (O[q][0][i], None if O[q][1] is None else O[q][1][i]); K[q] = K[q][i]
            else: K.pop(q); O.pop(q, None)
        if not K: q = ("near", "ind_peint"); K[q] = np.array([[[0, 0, B.que[0], 0, 0, 1, 0, 0, 0], [.02, 0, B.que[0], 0, 0, 1, 0, 0, 0], [0, .02, B.que[0], 0, 0, 1, 0, 0, 0]]], float); O[q] = (np.zeros((1, 3, 4)), None)
        return K, O
    for q, (V, _) in O.items():
        T = K[q]; m = q[1]; P = T[..., :3]; c = P.mean(1); s = np.linalg.norm(np.cross(P[:, 1] - P[:, 0], P[:, 2] - P[:, 0]), axis=1) + 1e-9; de = np.zeros(len(P), bool)
        for d in B.dedans: de |= (c[:, 0] > d[0] - .02) & (c[:, 0] < d[2] + .02) & (c[:, 1] > d[1] - .02) & (c[:, 1] < d[3] + .02) & (c[:, 2] > d[4]) & (c[:, 2] < d[5] + .02)
        de |= T[:, 0, 5] < -.6
        for t in set(T[:, 0, 8].round().astype(int)):
            i = (T[:, 0, 8].round() == t) & ~de
            if not i.any(): continue
            M = (V[i][..., :3].mean(1) * s[i][:, None]).sum(0) / s[i].sum()
            if B.pres: a_ = REF.setdefault((m, t), [np.zeros(3), 0.]); a_[0] += M * s[i].sum(); a_[1] += s[i].sum()
            elif (m, t) in REF: r_ = REF[(m, t)][0] / REF[(m, t)][1]; W = V[i].astype(float); W[..., :3] = np.clip((W[..., :3] - M) * (.35 if B.loin else .7) + r_, 0, 255); V[i] = W
    return K, O
b.couleurs = couleurs2
if __name__ == "__main__":
    vite = "vite" in sys.argv; L = [n for n in sys.argv[1:] if n != "vite"]; L = [k for n in L for k in C if k == n or (n.endswith("*") and k.startswith(n[:-1]))]
    for n in L:
        try:
            base26.OUV.clear(); base26.RAIDES.clear(); base27.MEUB.clear(); base27.PORTES.clear(); base272.vide(); base_d.BILAN.clear(); plus_d.BIL.clear(); base_d.MARCHES.clear(); NOM[0] = base_d.NOM = n; b.fabrique(n, vite); print('NU', n, base_d.BILAN); print('PLUS', n, plus_d.BIL); print('TRI', n, sorted(plus_d.TRI_.items(), key=lambda q: -q[1])[:16]); plus_d.TRI_.clear(); print('SERRE', n, plus_d.SERRE); plus_d.SERRE.clear(); O = base26.OUV; base272.bilan(n); G_ = {}; [G_.__setitem__(q[0], G_.get(q[0], 0) + sum(p["i"] for p in base27.ACTIFS[q[0]][0]["parts"]["near"]) // 3) for q in json.load(open(f"{b.SORTIE}/{n}.json"))["assets"][n].get("garni", {}).get("l", [])]; print("GARNI", n, sum(G_.values()), " ".join(f"{k}:{v}" for k, v in sorted(G_.items(), key=lambda q: -q[1])[:14])); print("DOORS", n, len(O), "narrowest", min(O or [0]), "lowest", min([q[1] for q in O] or [0]), "steepest", max(base26.RAIDES or [0])); f = f"{b.SORTIE}/{n}.json"; j = json.load(open(f)); a = j["assets"][n]; a.update(C[n].get("plus", {})); a["meubles"] = list(base27.MEUB); a["passages"] = list(base27.PORTES); C[n].get("meubles_seuls") and a.update(lamps=[], dedans=[], passages=[], meubles=[m for m in a["meubles"] if any(abs(m[3] - q[3]) < 4 and m[0] == q[0] for q in a.get("garni", {}).get("l", []))] if 0 else [], solidaire=n.rsplit("_m", 1)[0]); json.dump(j, open(f, "w"), separators=(",", ":"))
        except Exception: import traceback; print("RATE", n, traceback.format_exc()[-900:], flush=True)
