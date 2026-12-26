"""python bati.py <house> [<house> …] : shell at three distances, rooms, one pack in sortie/. Option: vite (no shade baked, for a look)."""
import pickle
from libre import *
import montambre2 as montambre
def fabrique(nom, vite=False, lum=False, detail=False):
    """lum: the shell comes from the last full run, only the light of the rooms is new."""
    t0 = time.time(); h = Maison(nom, montambre.maison(nom)); P = Paquet(); a = dict(parts={}, lamps=[], plein=1); C = None; N = {}
    fc = f"{V18.CUIT}/coque_{nom}.pkl"; S_ = pickle.load(open(fc, "rb")) if lum else {}
    for couche, loin, moyen in (("near", 0, 0), ("moyen", 0, 1), ("far", 1, 0)):
        if not lum:
            B = Bati(1, bool(loin), bool(moyen)); c = h.coque(B, couche == "near"); K, coul = couleurs(B, 7, 4 if vite else 18 if couche == "near" else 12); S_[couche] = (K, coul)
            if couche == "near": S_["col"] = np.array(B.col, np.float32); S_["vit"] = B.nvit
        K, coul = S_[couche]; a["parts"][couche] = [P.part(m, T, coul[(l, m)]) for (l, m), T in sorted(K.items(), key=lambda q: q[0][1])]; N[couche] = sum(p["i"] // 3 for p in a["parts"][couche])
        if couche == "near": Q = np.concatenate([v[..., :3].reshape(-1, 3) for v in K.values()]); detail and print({m: len(v) for (l, m), v in K.items() if len(v) > 1500})
    lum or vite or pickle.dump(S_, open(fc, "wb")); col, vit = S_["col"], S_["vit"]
    a["pied"] = [round(v, 2) for v in (h.x0, h.y0, h.x1, h.y1)]; a["taille"] = [round(float(v), 2) for v in (*Q.min(0), *Q.max(0))]; note = []; MM = dict(MATS)
    if h.ouvert:
        M = h.interieur(); M.fini(512 if h.W * h.D * h.ouvert < 230 else 1024); j = json.load(open(f"{V18.PACK}/{nom}.json")); b = np.fromfile(f"{V18.PACK}/{nom}.bin", np.uint8); q = j["assets"][nom]; cp = lambda o, n: P.store(b[o:o + n].copy())
        def part(p):
            d = dict(p); n = p["n"]; d.update(p=cp(p["p"], n * 8), r=cp(p["r"], n * 4), u=cp(p["u"], n * 8), x=cp(p["x"], p["i"] * (4 if p["w"] else 2))); "l" in p and d.__setitem__("l", cp(p["l"], n * 8)); "k" in p and d.__setitem__("k", cp(p["k"], n * 4)); return d
        for l in ("in", "meuble"):
            if l in q["parts"]: a["parts"][l] = [part(p) for p in q["parts"][l]]
        a["col"] = dict(n=q["col"]["n"], p=cp(q["col"]["p"], q["col"]["n"] * 36)); a.update(lamps=q["lamps"], battants=q["battants"], sols=q["sols"])
        if "garni" in q: a["garni"] = dict(l=q["garni"]["l"], k=cp(q["garni"]["k"], sum(len(p) for it in q["garni"]["l"] for m, p, _, _ in V18.points(it[0][2:])) * 4) if q["garni"]["k"] >= 0 else -1)
        for n, v in j["assets"].items():
            if n != nom: P.assets[n] = dict(parts=dict(near=[part(p) for p in v["parts"]["near"]]), col=dict(n=0, p=0), lamps=[])
        P.butin, P.portes = j["butin"], j["portes"]; MM = {**j["mats"], **MATS}; P.mats.update({m: 1 for m in j["mats"] if not m.startswith("kit_")}); note = [n for n in M.note if "unknown material" not in n]
    else: a["col"] = dict(n=len(col), p=P.store(col.reshape(-1)))
    P.assets[nom] = a; P.ecrit(f"{SORTIE}/{nom}", MM)
    print(f"FAIT {nom} ({h.d['vieux']}) near {N['near']} middle {N['moyen']} far {N['far']} col {a['col']['n']} windows {vit} rooms {len(h.rooms) if h.ouvert else 0} floors {h.ouvert}{' stairs' if h.esc else ''} pieces {len(a.get('garni', {}).get('l', []))} places {len(P.butin.get(nom, []))} {len(P.blob) / 1e6:.2f} Mo {time.time() - t0:.0f} s", *(" ! " + n for n in dict.fromkeys(note)), sep="\n" if note else "", flush=True)
if __name__ == "__main__":
    o = [a for a in sys.argv[1:] if a in ("vite", "lum", "detail")]
    for n in [a for a in sys.argv[1:] if a not in o]:
        try: fabrique(n, "vite" in o, "lum" in o, "detail" in o)
        except Exception: import traceback; print("RATE", n, traceback.format_exc()[-900:], flush=True)
