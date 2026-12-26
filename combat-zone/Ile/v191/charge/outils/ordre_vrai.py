"""The order and the sizes of what the real page reads (nothing is written). From S: OTER=… PLUS=… python3 ordre_vrai.py <Ile folder>"""
import os, sys
I = sys.argv[1]; src = open(I + "/fabriquer.py", encoding="utf8").read(); __file__ = I + "/fabriquer.py"; sys.argv = ["x", "ile/sortie", "ile", "libre/tex", "web/ciel.webp", "", ""]; sys.path.insert(0, I); exec(src[:src.index("films = [n for n in L[:K]")])
import zlib, re
def w(n): d = open(files[n], "rb").read(); return len(zlib.compress(d, 1)) if n.endswith(".bin") and len(d) > 30000 else len(d)
G = {}; tot = 0
for i, n in enumerate(L):
    k = ("lettres et peinture" if n.startswith(("police", "aff_usure", "aff_trait")) else "film" if n.startswith("film") else "listes et formes des objets (json)" if n.endswith(".json") else "formes du menu (armes, soldats, piste)" if n.endswith(".bin") else "images des pages du menu" if re.match("menu_|aff_|bande_|entree_|carte|ile_|pack_|fond_|montre_|heros_buste", n) else "matières du menu (armes, soldats, piste, ciel)") if i < K else "sons" if n.endswith((".mp3", ".glb")) else "formes de la carte et des autres cartes" if n.endswith(".bin") else "images de la carte et des autres cartes"
    a = G.setdefault(k, [0, 0, i]); s = w(n); a[0] += 1; a[1] += s; tot += s
print("avant le menu :", K, "fichiers sur", len(L)); c = 0
for k, (n, s, i) in sorted(G.items(), key=lambda t: t[1][2]): c += s; print(f"  {k:52s} {n:5d} fichiers {s/1e6:7.1f} Mo   (en tout {c/1e6:6.1f})")
