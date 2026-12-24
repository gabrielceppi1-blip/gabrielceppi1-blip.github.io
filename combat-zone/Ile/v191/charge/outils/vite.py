"""python3 vite.py <Ile folder> <light folder> <bundle.js> : the program, the page and the order of an existing light copy, without touching its pictures again."""
import json, os, re, sys, base64
I, OUT, JS = sys.argv[1:4]; sys.path.insert(0, I); from ordre import ordre
H = I + "/"; src = open(H + "leger.py", encoding="utf8").read(); g = {}
exec("import base64\nHERE=%r\n" % I + src[src.index("LOAD = "):src.index('if __name__')], g)
page = open(H + "page.html").read().replace("LANCEMENT", "data:image/webp;base64," + base64.b64encode(open(H + "images/lancement.webp", "rb").read()).decode()); a, b = page.split("/*FICHIERS*/"); mid, tail = b.split("/*JEU*/")
open(OUT + "/index.html", "w").write(a.replace("window.FICHIERS={};", g["LOAD"]) + mid.replace("</script><script>", "</script>") + tail.replace("</script>", "", 1)); open(OUT + "/jeu.js", "w").write(open(JS).read())
L = json.load(open(OUT + "/f/liste.json")); num = {x[0]: i for i, x in enumerate(L)}; info = {x[0]: x for x in L}; import zlib
lire = lambda n: (lambda d: zlib.decompress(d) if info[n][2] else d)(open(f"{OUT}/f/{num[n]}", "rb").read())
names, K = ordre([x[0] for x in L], lire)
if names != [x[0] for x in L] or any(info[n][3] != int(i < K) for i, n in enumerate(names)):
    for n in names: os.rename(f"{OUT}/f/{num[n]}", f"{OUT}/f/t{num[n]}")
    for i, n in enumerate(names): os.rename(f"{OUT}/f/t{num[n]}", f"{OUT}/f/{i}")
    json.dump([[n, info[n][1], info[n][2], int(i < K)] for i, n in enumerate(names)], open(OUT + "/f/liste.json", "w"), separators=(",", ":"))
print(len(names), "fichiers", K, "pour le menu", round(sum(info[n][1] for n in names[:K]) / 1e6, 1), "Mo sur", round(sum(x[1] for x in L) / 1e6, 1))
