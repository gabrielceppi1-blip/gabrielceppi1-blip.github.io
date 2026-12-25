"""The version of the web link: one page, the program, and the files beside it, whole (full quality), each under the name of its content.
python lien25.py <sources> <data> <bundle.js> <folder out>. No big page in between: the files go straight in (the disk is small)."""
import hashlib, io, json, os, re, shutil, sys, zlib
from concurrent.futures import ProcessPoolExecutor
S = "/tmp/claude-0/s/676820219990/scratchpad/"; SRC, DATA, JS, OUT = (os.path.abspath(p) for p in sys.argv[1:5]); FAB = S + "v21/Final/"
def fichiers():
    """The same files as the big page: the first half of fabriquer.py, as it is."""
    t = open(FAB + "fabriquer.py", encoding="utf8").read(); t = t[:t.index("# One element for each file")]
    os.environ["PLUS"] = DATA; os.environ["OTER"] = S + "v18/oter18.txt"; was = sys.argv; sys.argv = ["", S + "ile/sortie", S + "ile", S + "libre/tex", S + "web/ciel.webp", JS, "/dev/null"]; g = {"__file__": FAB + "fabriquer.py", "__name__": "fab"}
    exec(compile(t, "fabriquer", "exec"), g); sys.argv = was; f = g["files"]
    if os.path.exists(DATA + "/film_tel.webm"): f["film_tel.webm"] = DATA + "/film_tel.webm"
    return f
AVANT = {"executions.json", "executions.bin", "p_garde_sable.webp", "p_garde_vert_n.webp"}
UI = re.compile(r"piste_ciel|film|menu_|carte|sol(_2)?\.webp|ombre|lum_|pack_|fond_|ile_")
def petit(n, d):
    """The picture for a phone: the sizes of the 2.1 link; None when the whole one will do."""
    if not n.endswith(".webp") or UI.match(n): return None
    from PIL import Image
    i = Image.open(io.BytesIO(d)); cap = 2048 if n.startswith("plus_dedans_meubles") else 1024 if n.startswith(("p_", "heros", "piste_", "gants", "ciel", "sol_", "heros_")) or "loin" in n or "feuilles" in n.lower() else 512
    if max(i.size) <= cap: return None
    s = cap / max(i.size); o = io.BytesIO(); i.resize((round(i.width * s), round(i.height * s)), Image.LANCZOS).save(o, "webp", quality=78); return o.getvalue() if len(o.getvalue()) < len(d) * .8 else None
def pose(d): h = hashlib.sha1(d).hexdigest()[:14]; p = f"{OUT}/f/{h}"; os.path.exists(p) or open(p, "wb").write(d); return h
def un(t):
    n, p = t; d = open(p, "rb").read(); z = n.endswith(".bin") and len(d) > 30000; q = petit(n, d); w = zlib.compress(d, 9) if z else d
    return n, [n, len(w), int(z), pose(w)] + ([len(q), pose(q)] if q else [])
if __name__ == "__main__":
    F = fichiers(); os.makedirs(OUT + "/f", exist_ok=True); sys.path.insert(0, FAB)
    # what a phone does without: the relief, save on the weapons (as in 2.1)
    drop, keep = {n for n in F if re.fullmatch(r"piste_.*_[nr]\.webp", n) and n != "piste_sol_n.webp"}, {"gants_n.webp", "gants_r.webp", "sol_relief.webp"}
    for n, p in F.items():
        if not n.endswith(".json"): continue
        d = open(p, "rb").read()
        if not d.startswith(b'{"assets"'): continue
        for nom, m in json.loads(d)["mats"].items():
            for k in ("relief", "rugosite_metal"):
                if k in m: (keep if n in ("armes.json", "armes2.json") or re.match("Arme|Gants", nom) else drop).add(m[k])
            if "couleur" in m: keep.add(m["couleur"])
    drop |= {n for n in F if re.fullmatch(r"p_.*_n\.webp", n)} | {"route_relief.webp", "film.webm"}; drop -= keep | {n for n in F if n.startswith("sol_")}
    # what was packed the last time and has not changed is kept
    MEM = OUT + ".json"; clef = lambda p: f"{os.path.realpath(p)}|{os.path.getsize(p)}|{os.path.getmtime(p)}"; mem = json.load(open(MEM)) if os.path.exists(MEM) else {}; la = set(os.listdir(OUT + "/f"))
    R = {n: mem[clef(p)] for n, p in F.items() if mem.get(clef(p), [""])[0] == n and set(mem[clef(p)][3::2]) <= la}; print("gardés", len(R), flush=True)
    with ProcessPoolExecutor(3) as p: R.update(p.map(un, sorted(x for x in F.items() if x[0] not in R), chunksize=12))
    json.dump({clef(F[n]): r for n, r in R.items()}, open(MEM, "w")); vus = {h for r in R.values() for h in r[3::2]}
    for f in la - vus: f == "liste.json" or os.remove(f"{OUT}/f/{f}")
    src = open(FAB + "ordre.py", encoding="utf8").read().replace("os.path.dirname(os.path.abspath(__file__))", repr(SRC)); g = {}; exec(compile(src, "ordre", "exec"), g)
    names, K = g["ordre"](F, lambda n: open(F[n], "rb").read())
    # only fetched when somebody waits for them: the other bodies, the arenas, the skins of nothing that stands in the valley. monde25.txt: what the menu and the valley have read (page25.cjs, LUS=)
    LUM = set(open(S + "v25/monde25.txt", encoding="utf8").read().split("\n")); peaux = {m[k] for n, p in F.items() if n.endswith(".json") and open(p, "rb").read(10) == b'{"assets":' for m in json.load(open(p, encoding="utf8"))["mats"].values() for k in ("couleur", "relief", "rugosite_metal") if k in m}
    tard = {n for n in F if n not in LUM and (re.fullmatch(r"heros_.*_[ab]_[cnr]\.webp|perso_heros_(?!bouge).*\.bin|plus_esc.*\.bin", n) or n in peaux and n.endswith(".webp") and not n.startswith(("p_", "arme", "Arme", "gants")))}
    # charge_lots.json (charge_outils/lots.py): what the big map alone needs, fetched when one goes there (2); the skins of the small maps, behind the rest (3)
    LOTS = json.load(open(S + "v25/charge_lots.json")) if os.path.exists(S + "v25/charge_lots.json") else {"vallee": [], "lieux": [], "personne": []}; VAL, LIEUX = set(LOTS["vallee"]), set(LOTS["lieux"]); tard |= set(LOTS["personne"]) & set(F)
    quand = lambda n, i: 0 if i < K else 2 if n in VAL else 3 if n in LIEUX else int(n in tard)
    # [name, weight, packed, file, menu, not for a phone, only when asked for] + [weight, file] of the picture for a phone
    # read at once by the program before the menu, without waiting (executions.js): with the menu, whatever the line does
    tot = [n for n in names[K:] if n in AVANT]; names = names[:K] + tot + [n for n in names[K:] if n not in AVANT]; K += len(tot)
    # the bodies the menu does not show by itself come right after it: whoever chooses one waits for it (heros.js)
    LU = set(open(S + "v25/menu25.txt", encoding="utf8").read().split("\n")); apres = [n for n in names[:K] if n not in LU and re.fullmatch(r"heros_.*_[ab]_[cnr]\.webp|perso_heros_(?!bouge).*\.bin|p_.*\.webp", n)]; t = set(apres); names = [n for n in names[:K] if n not in t] + apres + names[K:]; K -= len(apres)
    # the match waits neither for the sounds nor for the places of two against two (toutLa, avant.js): last
    der = lambda n: 2 if n in LIEUX else int(bool(re.search(r"\.(mp3|glb)$|^(plus_)?esc", n))); names = names[:K] + sorted(names[K:], key=der)
    # presse25.txt: the pictures the world gives to the card by tex() (page25r4.cjs, PRESSES=): on a first visit they come small, the whole ones follow once the game is there
    PETITS = set(open(S + "v25/presse25.txt", encoding="utf8").read().split("\n")) if os.path.exists(S + "v25/presse25.txt") else set()
    PETITS |= {n for n in VAL | LIEUX if n.endswith(".webp") and not n.startswith("lum_")}; PETITS -= {n for n in PETITS if n.replace(".", "_2.") in R or "_2." in n}  # two islands, one name: those stay whole
    L = [R[n][:4] + [int(i < K), int(n in drop), quand(n, i)] + R[n][4:] + ([1] if len(R[n]) > 5 and i >= K and n in PETITS and (n not in tard or n in LIEUX) else []) for i, n in enumerate(names)]
    js = open(JS, "rb").read(); l = json.dumps(L, separators=(",", ":"), ensure_ascii=False).encode(); open(OUT + "/jeu.js", "wb").write(js); open(OUT + "/f/liste.json", "wb").write(l)
    import base64
    page = open(SRC + "/page.html", encoding="utf8").read().replace("LANCEMENT", "data:image/webp;base64," + base64.b64encode(open(SRC + "/images/lancement.webp", "rb").read()).decode()); a, b = page.split("/*FICHIERS*/"); mid, tail = b.split("/*JEU*/")
    load = "window.CZ_LIEN=1;window.FICHIERS={};" + open(SRC + "/arrivee.js", encoding="utf8").read() + open(S + "v25/lien25.js", encoding="utf8").read().replace("LISTE", "f/liste.json?" + hashlib.sha1(l).hexdigest()[:10]).replace("PROGRAMME", "jeu.js?" + hashlib.sha1(js).hexdigest()[:10])
    open(OUT + "/index.html", "w", encoding="utf8").write(a.replace("window.FICHIERS={};", load) + mid.replace("</script><script>", "</script>") + tail.replace("</script>", "", 1))
    w = lambda c: round(sum(x[1] for x in L if c(x)) / 1e6, 1); T = lambda x: x[7] if len(x) > 7 else x[1]
    tout = [os.path.getsize(os.path.join(d, f)) for d, _, fs in os.walk(OUT) for f in fs]
    print(len(L), "fichiers ; PC :", w(lambda x: x[0] != "film_tel.webm"), "Mo, avant le menu", w(lambda x: x[4] and x[0] != "film_tel.webm"), ", sur demande", w(lambda x: x[6] in (1, 2)), "dont la grande map", w(lambda x: x[6] == 2), ", derrière", w(lambda x: x[6] == 3), "; téléphone :", round(sum(T(x) for x in L if not x[5]) / 1e6, 1), "; dossier", round(sum(tout) / 1e6, 1), "Mo, le plus gros", round(max(tout) / 1e6, 1), "Mo")
