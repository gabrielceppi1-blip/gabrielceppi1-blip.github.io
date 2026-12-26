"""python fabriquer.py <work folder with rue.json, rue.bin, tex/, ciel.webp, lumiere.webp> <bundle.js> <out.html>"""
import base64, json, os, sys
W, JS, OUT = sys.argv[1:4]
E = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "Essai", "ressources")
files = {n: f"{W}/{n}" for n in ("rue.json", "rue.bin", "ciel.webp", "lumiere.webp")}
used = {v[k].rsplit(".", 1)[0] + ".webp" for v in json.load(open(W + "/rue.json"))["mats"].values() for k in ("couleur", "relief", "rugosite_metal") if k in v}
files.update({n: f"{W}/tex/{n}" for n in used})
files.update({n: f"{E}/modeles/{n}" for n in ("braise71.glb", "bras.glb")})
files.update({n: f"{E}/sons/{n}" for n in ("tir1.mp3", "recharge.mp3", "pas0.mp3", "pas1.mp3", "pas2.mp3", "pas3.mp3")})
data = json.dumps({n: base64.b64encode(open(p, "rb").read()).decode() for n, p in files.items()})
page = open(os.path.dirname(os.path.abspath(__file__)) + "/page.html").read()
page = page.replace("/*FICHIERS*/", data).replace("/*JEU*/", open(JS).read().replace("</script", "<\\/script"))
open(OUT, "w").write(page)
print(round(os.path.getsize(OUT) / 1e6, 1), "Mo")
