"""Puts the island in one page. python fabriquer.py <out of the generators> <ile folder> <poly haven textures> <sky.webp> <bundle.js> <page out>"""
import base64, json, os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "Plan"))
import numpy as np
from PIL import Image
O, D, TEX, SKY, JS, PAGE = sys.argv[1:7]
E = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "Essai", "ressources"); C = O + "/web"; os.makedirs(C, exist_ok=True)
files = {}
def pic(src, name, size, q=80, grade=None):
    p = f"{C}/{name}"; files[name] = p
    if os.path.exists(p) and os.path.getmtime(p) > os.path.getmtime(src): return
    i = Image.open(src); alpha = i.mode in ("RGBA", "LA", "P") and i.convert("RGBA").getextrema()[3][0] < 250; i = i.convert("RGBA" if alpha else "RGB"); s = min(1, size / max(min(i.size), 1))
    if s < 1: i = i.resize((round(i.width * s), round(i.height * s)), Image.LANCZOS)
    if grade: i = grade(i)
    i.save(p, quality=q)
def filled(i):
    """The black between the leaves takes the colour of the leaves: no dark line around them."""
    from PIL import ImageFilter
    a = np.asarray(i.convert("RGB")).astype(np.float32); m = (a.max(2) > 46).astype(np.float32); m = np.asarray(Image.fromarray((m * 255).astype(np.uint8)).filter(ImageFilter.MinFilter(5))).astype(np.float32)[..., None] / 255; c = a * m; k = m
    for r in (2, 4, 9, 24, 70):
        b = np.asarray(Image.fromarray((c * k).clip(0, 255).astype(np.uint8)).filter(ImageFilter.BoxBlur(r))).astype(np.float32); t = np.asarray(Image.fromarray((k[..., 0] * 255).astype(np.uint8)).filter(ImageFilter.BoxBlur(r))).astype(np.float32)[..., None] / 255
        new = (k < .5) & (t > .04); c = np.where(new, b / np.maximum(t, .04), c); k = np.where(new, 1., k)
    return Image.fromarray(c.clip(0, 255).astype(np.uint8))
def green(c, k):
    """Greener ground: the light of the picture, the colour of fresh grass."""
    def f(i): a = np.asarray(i.convert("RGB")).astype(np.float32); l = a.mean(2, keepdims=True) / a.mean(); g = np.array(c, np.float32) * l ** 1.25; o = a * (np.array(c) / a.mean((0, 1))) ; return Image.fromarray(np.clip(g * (1 - k) + o * k, 0, 255).astype(np.uint8))
    return f
def olive(i): a = np.asarray(i.convert("RGB")).astype(np.float32); l = a.mean(2, keepdims=True); return Image.fromarray(np.clip(l * np.array([.78, .80, .56]) * .85, 0, 255).astype(np.uint8))
def wire(i): a = np.asarray(i.convert("RGB")).astype(np.float32); l = a.max(2); return Image.fromarray(np.dstack([np.maximum(a, 70), np.clip((l - 28) * 7, 0, 255)]).astype(np.uint8), "RGBA")
BIG = ("_loin", "rock_07", "rock_moss", "train_", "crepi", "castle", "granite", "grey_roof", "vitrail", "concrete", "corrugated", "box_profile", "clay", "plaster", "brick", "metal_plate", "rusty_metal", "green_metal", "planks", "wood_floor", "floor_tiles", "roof", "facade", "m4_", "akm_", "ksr_", "service_pistol", "hesco", "container", "An2", "maison_bois", "cabanon", "epicerie", "guet", "chateau", "antenne", "manufacture", "halle", "minoterie", "camion", "car_brule", "bulldozer", "benne", "tente", "chariot", "vieille", "Pompe", "enseigne", "volets", "vitrail", "horloge", *__import__("tailles").PRETES)
for n in ("batiments", "objets", "lieux", "village", "rues0", "rues1", "rues2", "rues3", "train", "armes", "armes2", "soins", "machines"):
    j = json.load(open(f"{O}/{n}.json"))
    if n == "objets": [j["assets"].pop(k, None) for k in ("m4", "m4_chargeur", "akm", "akm_chargeur", "ksr", "pistolet", "pistolet_culasse", "pistolet_chargeur", "viseur")]      # replaced by the pack "armes"
    used = {p["m"] for a in j["assets"].values() for l in a["parts"].values() for p in l}; mats = {}
    for m, d in j["mats"].items():
        if m not in used: continue
        d = dict(d); d.pop("transparence", None)
        for k, q in (("couleur", 80), ("relief", 82), ("rugosite_metal", 72)):
            if k not in d: continue
            src = d[k]; b = os.path.basename(src).rsplit(".", 1)[0].replace("+", "").replace("-", "_") + ".webp"; big = any(x in b for x in BIG); gun = n in ("armes", "armes2") and "Coffre" not in b and "Trousse" not in b
            if gun: pic(src, b, 1024 if k == "rugosite_metal" else 2048, 90); d[k] = b; continue
            pic(src, b, (2048 if "feuilles" in b or big else 1024) if k == "couleur" else 1024 if k == "relief" else 512, 90 if b.startswith(("m4", "akm", "ksr")) or "feuilles" in b or "loin" in b else q, wire if "fence_wire_diff" in b else olive if b == "An2Tex.webp" else filled if b.startswith("searsia_lucida_diff") else None); d[k] = b
        mats[m] = d
    json.dump(dict(assets=j["assets"], mats=mats), open(f"{C}/{n}.json", "w"), separators=(",", ":")); files[n + ".json"] = f"{C}/{n}.json"; files[n + ".bin"] = f"{O}/{n}.bin"
for n, t, s in (("sol_herbe", "forrest_ground_01_d", 2048), ("sol_herbe2", "leafy_grass_d", 2048), ("sol_terre", "brown_mud_leaves_01_d", 2048), ("sol_sable", "coast_sand_02_d", 2048), ("sol_roche", "rock_face_03_d", 2048), ("sol_relief", "brown_mud_leaves_01_n", 1024)): pic(f"{TEX}/{t}.jpg", n + ".webp", s, 80, dict(sol_herbe=green((82, 98, 46), .4), sol_herbe2=green((74, 92, 40), .35)).get(n))
pic(O + "/Textures/Route.jpg", "route.webp", 2048, 82); pic(O + "/Textures/Route_relief.jpg", "route_relief.webp", 1024, 82)
H = np.load(D + "/hauteur.npy"); np.round((np.clip(H, -9, 45) + 9) / 54 * 65535).astype("<u2").tofile(C + "/hauteur.bin"); files["hauteur.bin"] = C + "/hauteur.bin"
files.update({"sol.webp": D + "/sol.webp", "ombre.webp": O + "/ombre.webp", "carte.webp": O + "/carte.webp", "placements.json": O + "/placements.json", "portes.json": O + "/portes.json", "butin.json": O + "/butin.json", "ciel.webp": SKY, "bras.glb": E + "/modeles/bras.glb"})
pic(O + "/Textures/Gants_col.png", "gants.webp", 2048, 90); pic(O + "/Textures/Gants_nor.png", "gants_n.webp", 1024, 90); pic(O + "/Textures/Gants_arm_.png", "gants_r.webp", 1024, 80); files.update({"gants.json": O + "/gants.json", "gants.bin": O + "/gants.bin"})
files.update({f"menu_{n}.webp": f"{D}/../menu/{n}.webp" for n in ("depot", "m4", "akm", "ksr", "pistolet", "zombies")})
files.update({f"lum_{n}.webp": f"{O}/lum_{n}.webp" for n in ("cabane", "maison", "baraque", "etage", "caserne", "immeuble", "residence")})
files.update({n: f"{D}/../pers/{n}" for n in sorted(os.listdir(D + "/../pers"))})
files.update({n + ".mp3": os.path.join(os.path.dirname(os.path.abspath(__file__)), "sons", n + ".mp3") for n in "avion saut chute voile toile atterrit atterrit_herbe".split()})
files.update({n + ".mp3": f"{E}/sons/{n}.mp3" for n in "tir0 tir1 tir2 tir5 pompe recharge recharge0 pas0 pas1 pas2 pas3 herbe0 herbe1".split()})
V = D + "/vignettes"; files.update({n: f"{V}/{n}" for n in sorted(os.listdir(V))} if os.path.isdir(V) else {})
# Everything the later versions add, ready for the page: packs of objects (plus_*.json, .bin and their pictures), voices, sounds, maps. They win over a file of the same name.
P = os.environ.get("PLUS") or D + "/../plus"; files.update({n: f"{P}/{n}" for n in sorted(os.listdir(P))} if os.path.isdir(P) else {})
if os.environ.get('OTER') and os.path.exists(os.environ['OTER']):
    for n in open(os.environ['OTER'], encoding='utf8').read().split('\n'): files.pop(n.strip(), None)
# One element for each file: the browser never has to hold them all as one program, and each is let go once read.
# The shapes are packed (half their weight); the page opens them itself, a few at a time, before the game starts.
import zlib
def tag(n, p):
    d = open(p, "rb").read(); z = n.endswith(".bin") and len(d) > 30000
    return f'<script type="b"{" data-z" if z else ""} data-f="{n}">{base64.b64encode(zlib.compress(d, 9) if z else d).decode()}</script>'
PLI = """window.CZ_PLI=(async()=>{const L=[...document.querySelectorAll('script[data-z]')],un=async()=>{for(let e;e=L.shift();){const s=atob(e.textContent),b=new Uint8Array(s.length);for(let i=0;i<s.length;i++)b[i]=s.charCodeAt(i);e.textContent='';FICHIERS[e.dataset.f]=new Uint8Array(await new Response(new Blob([b]).stream().pipeThrough(new DecompressionStream('deflate'))).arrayBuffer())}};await Promise.all([un(),un(),un(),un()])})();window.CZ_RATE=e=>{const t=document.getElementById('texte');if(t)t.textContent=typeof DecompressionStream==='undefined'?'Ton navigateur est trop vieux. Ouvre le jeu avec Chrome, Edge ou Firefox à jour.':'Le fichier du jeu est abîmé : télécharge-le de nouveau.';console.error(e)};"""
data = "</script>\n" + "\n".join(tag(n, p) for n, p in sorted(files.items(), key=lambda t: not t[0].startswith('film'))) + "\n<script>for(const e of document.querySelectorAll('script[data-f]'))FICHIERS[e.dataset.f]=e;" + PLI
open(PAGE, "w").write(open(os.path.dirname(os.path.abspath(__file__)) + "/page.html").read().replace("LANCEMENT", "data:image/webp;base64," + base64.b64encode(open(os.path.dirname(os.path.abspath(__file__)) + "/images/lancement.webp", "rb").read()).decode()).replace("/*FICHIERS*/", data).replace("/*JEU*/", "window.CZ_JEU=()=>{" + open(JS).read().replace("</script", "<\\/script") + "\n};CZ_PLI.then(CZ_JEU).catch(CZ_RATE)"))
print(len(files), "fichiers", round(os.path.getsize(PAGE) / 1e6, 1), "Mo", sorted(((round(os.path.getsize(p) / 1e3), n) for n, p in files.items()), reverse=True)[:14])
