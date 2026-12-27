import json, sys
f = "../ensembles27.json"; d = json.load(open(f))
for i in range(1, 5): d[f"maison_jardin_{i}"] = dict(pieces=[[f"pavillon_{i}", 0, 0, 0, 0], [f"jardin_{i}", 0, 0, 0, 0]], sol=0, marge=2.5, depart=[0, -15]); d[f"pavillon_{i}"] = dict(pieces=[[f"pavillon_{i}", 0, 0, 0, 0]], sol=0, marge=2.5, depart=[0, -8.])
d["gare"] = dict(pieces=[[f"gare_{k}", 0, 0, 0, 0] for k in ("hall", "ouest", "est", "quais", "verriere")], sol=0, marge=3, depart=[0, -11], creuser=__import__("gare").CREUSER)
import tours
d["hotel_de_ville"] = dict(pieces=[["hotel_de_ville" + q, 0, 0, 0, 0] for q in ("", "_m0", "_m1", "_m2")], sol=0, marge=4, depart=[-16, -12])
for n in ("immeuble_garage", "immeuble_cinema", "silos_ferme", "grande_serre", "champ_laboure", "guinguette", "loge_ile", "chalet_ski", "belvedere_bois", "ponton_ile", "abri_peche"): d[n] = dict(pieces=[[n, 0, 0, 0, 0]], sol=0, marge=4, depart=[-16, -12])
for n, P in tours.ENS_T.items(): d[n] = dict(pieces=[[p, 0, 0, 0, 0] for p in P], sol=0, marge=4, depart=[0, -10.5])
d["guinguette"].update(sol=-2.5, depart=[0, 2.5, .25]); [d[k].update(depart=v) for k, v in dict(grande_serre=[0, -14], silos_ferme=[-6, -6], loge_ile=[0, -6], chalet_ski=[0, -8.6], belvedere_bois=[-4.4, -4.4], champ_laboure=[-11, 0]).items()]; d["abri_peche"].update(sol=-.6, depart=[4.2, 0, -.5]); d["ponton_ile"].update(depart=[0, 4])
json.dump(d, open(f, "w"), indent=0)
