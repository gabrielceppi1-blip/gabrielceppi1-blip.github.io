"""In which order the files of the game come: first all that the menu shows (its airfield, its soldier, the weapons, the small pictures), then the pictures and the shapes of the maps, the sounds last."""
import json, os, re
MENU = re.compile(r"^(menu_|aff_|bande_|entree_|carte|ile_|pack_|fond_|montre_|police|piste|heros|perso|anim|ciel|hauteur|p_soldat|p_raid|p_homme|p_femme|corps_|etabli)")
TETE = ("police", "aff_usure", "aff_trait", "film")      # the letters and the paint of the poster, then the film: the first thing one sees
def ordre(files, lire):
    """files: names; lire(n): bytes. Gives (the names in order, how many of them are for the menu)."""
    ici = os.path.dirname(os.path.abspath(__file__)); mots = set()      # every object the list of the weapons speaks of
    for f in os.listdir(ici):
        if re.fullmatch(r"(fusils|armes_neuves|neuves_\w+)\.js", f): mots |= set(re.findall(r"['\"`]([A-Za-z0-9_]+)['\"`]|\b([A-Za-z0-9_]+):", open(ici + "/" + f, encoding="utf8").read()))
    mots = {w for t in mots for w in t if w}; armes = set(); demandes = []      # and whatever the makers of the soldier, of the airfield and of the posters ask for by its name: a new one is never forgotten
    for f in ("heros", "persos", "persos_neufs", "squelette", "humains", "piste", "vitrine", "vivantes", "montres", "arsenal", "arsenal_scene", "affiche", "corps", "montre3", "etabli", "ecussons", "classes_page", "liste", "feuilles", "halte"):
        if os.path.exists(f"{ici}/{f}.js"):
            for m in re.findall(r"[`'\"]([A-Za-z0-9_${}.()?:+ -]{3,70}\.(?:bin|webp|json|woff2))[`'\"]", open(f"{ici}/{f}.js", encoding="utf8").read()):
                q = re.split(r"\$\{[^}]*\}", m)
                if len(q[0]) > 2: demandes.append(re.compile(".*".join(map(re.escape, q))))
    for n in files:
        if not n.endswith(".json"): continue
        d = lire(n)
        if not d.startswith(b'{"assets"'): continue
        j = json.loads(d); vus = [k for k in j["assets"] if k in mots]
        if not vus or not (n.startswith("armes") or n.startswith("plus_")): continue
        armes.add(n[:-5] + ".bin")
        for m in {p["m"] for k in vus for l in j["assets"][k]["parts"].values() for p in l}: armes |= {j["mats"][m][k] for k in ("couleur", "relief", "rugosite_metal") if k in j["mats"].get(m, {})}
    def rang(n):
        if n.startswith(TETE): return n.startswith("film") - 1
        if n.endswith(".json") or n.endswith(".woff2"): return 1
        if n in armes or not n.endswith(".mp3") and (MENU.match(n) or any(q.fullmatch(n) for q in demandes)): return 2
        if n.endswith(".mp3") or n.endswith(".glb"): return 6
        if n in ("objets.bin",): return 3                                                                        # what the airfield borrows from the maps
        return 5 if n.endswith(".bin") else 4
    L = sorted(files, key=lambda n: (rang(n), n)); return L, sum(rang(n) < 3 for n in L)
