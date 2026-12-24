"""The light copy of the page, for phones and for a web link: a folder with the page, the program and the files beside it.
python leger.py <big page> <folder out>"""
import base64, io, json, os, re, shutil, sys
from concurrent.futures import ProcessPoolExecutor
from PIL import Image
SRC, OUT = sys.argv[1:3]; HERE = os.path.dirname(os.path.abspath(__file__))
h = open(SRC).read(); page = open(HERE + "/page.html").read().replace("LANCEMENT", "data:image/webp;base64," + __import__("base64").b64encode(open(HERE + "/images/lancement.webp", "rb").read()).decode()); a, b = page.split("/*FICHIERS*/"); mid, tail = b.split("/*JEU*/")
js = h[h.index("window.CZ_JEU=()=>{") + len("window.CZ_JEU=()=>{"):h.rindex("\n};CZ_PLI.then(")].replace("<\\/script", "</script")
F = {n: __import__("zlib").decompress(base64.b64decode(t)) if z else base64.b64decode(t) for z, n, t in re.findall(r'<script type="b"( data-z)? data-f="([^"]*)">([^<]*)</script>', h)}
# The relief stays on the weapons only.
drop, keep = {n for n in F if re.fullmatch(r'piste_.*_[nr]\.webp', n) and n != 'piste_sol_n.webp'}, {"gants_n.webp", "gants_r.webp", "sol_relief.webp"}
for n in F:
    if not n.endswith(".json") or not F[n].startswith(b'{"assets"'): continue
    for nom, m in json.loads(F[n])["mats"].items():
        for k in ("relief", "rugosite_metal"):
            if k in m: (keep if n in ("armes.json", "armes2.json") or re.match("Arme|Gants", nom) else drop).add(m[k])
        if "couleur" in m: keep.add(m["couleur"])
drop |= {n for n in F if re.fullmatch(r"p_.*_n\.webp", n)} | {"route_relief.webp"}; drop -= keep; drop |= {'film.webm'} if 'film_tel.webm' in F else set()
UI = re.compile(r"piste_ciel|film|menu_|carte|sol(_2)?\.webp|ombre|lum_|pack_|fond_|ile_")
def small(t):
    n, d = t
    if not n.endswith(".webp") or UI.match(n): return n, d
    i = Image.open(io.BytesIO(d)); cap = 2048 if n.startswith("plus_dedans_meubles") else 1024 if n.startswith(("p_", "heros", "piste_", "gants", "ciel", "sol_", "heros_")) or "loin" in n or "feuilles" in n.lower() else 512
    if max(i.size) <= cap: return n, d
    s = cap / max(i.size); o = io.BytesIO(); i.resize((round(i.width * s), round(i.height * s)), Image.LANCZOS).save(o, "webp", quality=80); return n, o.getvalue()
LOAD = """window.CZ_LEGER=1;window.FICHIERS={};(async()=>{const L=await(await fetch('f/liste.json')).json(),b=document.getElementById('barre'),t=document.getElementById('texte');let n=0,all=L.reduce((s,x)=>s+x[1],0),i=0;
const one=async()=>{while(i<L.length){const m=i,[k,z]=L[i++];for(let e=0;;e++)try{const r=await fetch('f/'+m);if(!r.ok)throw 0;FICHIERS[k]=new Uint8Array(await r.arrayBuffer());break}catch(x){if(e>4){t.textContent='Téléchargement coupé : recharge la page.';throw x}await new Promise(r=>setTimeout(r,800*(e+1)))}n+=z;b.style.width=n/all*40+'%';t.textContent='Téléchargement… '+Math.round(n/1e6)+' / '+Math.round(all/1e6)+' Mo'}};
await Promise.all(Array.from({length:8},one));const s=document.createElement('script');s.src='jeu.js';document.body.append(s)})()"""
if __name__ == "__main__":
    shutil.rmtree(OUT, ignore_errors=True); os.makedirs(OUT + "/f")
    with ProcessPoolExecutor(4) as p: files = dict(p.map(small, [(n, d) for n, d in F.items() if n not in drop], chunksize=16))
    order = sorted(files.items(), key=lambda t: (t[0] != 'film_tel.webm', -len(t[1])))      # numbers as names: no accent or space to trip on
    for i, (n, d) in enumerate(order): open(f"{OUT}/f/{i}", "wb").write(d)
    json.dump([[n, len(d)] for n, d in order], open(OUT + "/f/liste.json", "w"), separators=(",", ":")); open(OUT + "/jeu.js", "w").write(js)
    open(OUT + "/index.html", "w").write(a.replace("window.FICHIERS={};", LOAD) + mid.replace("</script><script>", "</script>") + tail.replace("</script>", "", 1))
    print(len(files), "fichiers", round(sum(map(len, files.values())) / 1e6, 1), "Mo,", len(drop), "laissés")
