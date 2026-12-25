"""python3 refaire13.py : the new drawing of the map « Ligne 13 ». Reads v25/code/carte_bus.js, changes the things it places, writes corr.json (old text found once, new text) and neuf/carte_bus.js, and the table of PLAN.md (table.md)."""
import json, os, re
ICI = os.path.dirname(os.path.abspath(__file__)); L13 = os.path.dirname(ICI); CODE = L13 + "/../../v25/code/"; S = open(CODE + "carte_bus.js", encoding="utf8").read()
bords = json.load(open(L13 + "/data/bords.json")) if os.path.exists(L13 + "/data/bords.json") else []
n_ = lambda v: re.sub(r"\.?0+$", "", f"{v:.3f}") or "0"
def lire(t): return [[q.split()[0], *map(float, q.split()[1:])] for q in t.split(";") if q.strip()]
def ecrire(L): return ";".join(" ".join([q[0], *[n_(v) if not (i == 0 and False) else v for i, v in enumerate(q[1:])]]) for q in L)
# ---------- one kind for another, everywhere ----------
GENRE = dict(conteneur_a="conteneur_ind_a", conteneur_b="conteneur_ind_b", conteneur_c="conteneur_ind_c", barrage="barrage_ind", gabions="gabions_ind", herissons="herissons_ind", halle_peage="halle_peage_ind", halle_scierie="halle_scierie_ind", concasseur="concasseur_ind", lampadaire="lampadaire_route", cabine_tel="cabine_valcendre", banc_bois="banc_ville", poubelle_metal="poubelle_ville", table_pique="vie_table_pique_nique", barriere_ville="barriere_chantier", garage="garage_trevanne", maison_motel="maison_mot_01", maison_sana="maison_san_01", abribus="abribus_valcendre", fontaine="fontaine_valcendre")
# ---------- one thing for another: (kind, x, y) -> (new kind, x, y, turn) ----------
UN = {("prefa_double", -20.5, -99.5): ("prefa_double_ind_1",), ("prefa_double", -88.5, -23.5): ("prefa_double_ind_2",), ("prefa", -80, -24.5): ("prefa_ind_1",), ("maison", -26, -61): ("maison_fer_22",), ("maison", 69, -29): ("maison_cha_22", 69.4, -29, 90), ("cabane_tole", 25, -61): ("maison_ron_04", 25, -61.4, 180), ("cabane_tole", -13, 111): ("maison_gra_24", -14.5, 111.4, 0), ("cabane", 100, -4): ("maison_ron_24", 103.4, -3.4, 90), ("cabane", 73.5, 32): ("maison_pla_01", 72.8, 33, 90), ("cabane", 38, 17): ("maison_rus_01", 40.4, 16.2, 190), ("entrepot", 114, 54): ("entrepot_ind_1",), ("entrepot", -104, -33): ("entrepot_ind_3",), ("silo", 18.5, 111): ("silo_ind_1",), ("silo", -117, 38): ("silo_ind_2",), ("silo", -117, 45): ("silo_ind_3",), ("enseigne_motel", 95.5, -50): ("l13_motel",), ("sacs_sable", -40, -98): ("sacs_bas", -40, -98, 200), ("sacs_sable", -18.5, 79.5): ("sacs_angle", -18.5, 79.5, 160),
    ("garage", 22, -97.5): ("garage_trevanne", 22, -97.9, 180), ("grumes", 98, 12): ("grumes", 98.9, 8.6, 92), ("grumes", 101.2, 11.6): ("grumes", 101.6, 8.4, 88), ("grumes", 99.7, 11.8): ("grumes", 100.3, 8.5, 90), ("tracteur_rouge", 100, 6): ("tracteur_rouge", 107.6, 6.4, 200), ("abribus", 13.5, 66.3): ("abribus_valcendre", 14.3, 65.2, 0), ("fut", 104.8, -7): ("fut", 109.4, -8.6, 0), ("fut", 105.4, -6.5): ("fut", 110, -8.1, 0), ("tonneaux", -92, -34): ("tonneaux", -90.6, -36.4, 90), ("arret_13", 16, -83.3): ("l13_arret_1",), ("arret_13", 92.3, -25): ("l13_arret_2",), ("arret_13", 92.5, 23): ("l13_arret_3",), ("arret_13", 8.5, 65.2): ("l13_arret_4",), ("arret_13", -71.8, 1): ("l13_arret_5",)}
OTER = [("grumes", 108, 26.5), ("rayonnage", 114.5, 57), ("rayonnage", 118.5, 50.5), ("rayonnage", -108, -35), ("caisse_b", -99, -35), ("cartons", -101, -30)]      # inside sheds that now have their own things
# ---------- what is new: by place, houses with two doors at least ----------
NEUF = {
 "peage": "maison_rou_21 54 -91 188;maison_fer_24 75 -78 118;vie_boite_lettres_1 50.6 -85.4 0;vie_linge 60.4 -97.4 20;vie_tas_bois 47.4 -95.6 90;vie_velo_rouge 61.9 -86.6 80;l13_borne_13 -27.4 -82.6 0;l13_dir_1 30.4 -73.2 0;l13_brasero 10.6 -89.4 0;l13_brasero -14.6 -87.6 0;l13_glissiere 62.6 -76.6 30;l13_glissiere_b 66.1 -74.4 34;l13_glissiere 69.5 -71.9 38;l13_jalon 47.2 -80.6 0;l13_jalon -33.4 -82.6 0;l13_jalon -42 -80 0;pan_glisse 40.6 -81.4 180;pan_vit30 -36.6 -72.6 0;lampadaire_route 48.6 -71.8 160;lampadaire_route -40.6 -71.4 200",
 "motel": "maison_rou_22 101 -69 235;maison_rou_23 65 -48 80;pan_essence 90.5 -57.5 235;vie_boite_lettres_0 74.4 -33.6 90;vie_linge 63.6 -18.6 80;vie_pot_fleurs 74.4 -27.2 0;vie_jardiniere 107.6 -38.4 90;vie_jardiniere 107.6 -22.6 90;l13_dir_2 91.8 6.2 0;l13_brasero 101.6 -28.6 0;l13_glissiere 91.7 -51.4 100;l13_glissiere 92.4 -46.6 98;l13_jalon 90.6 -31.4 0;l13_jalon 83.4 -8.6 0;l13_borne_31 91.6 -9.4 90;pan_virage 81.6 -66.8 215;lampadaire_route 81.4 -49 105;lampadaire_route 80.2 -20 88;tente_ocre 43.6 -99 30;l13_brasero 40.4 -95.6 0;chaise_plastique 41.8 -94.4 200;caisse_b 47.6 -101.4 10",
 "scierie": "maison_fer_25 100.5 73 245;maison_fer_23 64 77.5 338;maison_gra_22 58.6 41 0;vie_boite_lettres_2 72.6 68.8 20;vie_linge 57.6 85.4 10;vie_tas_bois 70.6 83.4 60;vie_hache 71.6 82.4 0;l13_dir_3 80.4 62.4 0;l13_brasero 98.4 27.6 0;l13_brasero 100.8 44.8 0;l13_glissiere 83.4 61.9 122;l13_glissiere_b 80.2 65.2 136;l13_jalon 92.4 38.4 0;l13_jalon 79.8 14.6 0;l13_borne_13 91.6 14.6 90;pan_travaux 92.8 -2.4 270;pan_virage 91.4 51.6 270;lampadaire_route 83.4 16 92;lampadaire_route 55.4 60.4 190",
 "sana": "maison_val_11 -46 78.8 0;maison_cha_23 -74.5 68.5 45;vie_boite_lettres_1 -39.6 69.6 0;vie_linge -52.6 84.4 0;vie_tas_bois -38.4 80.4 90;l13_dir_4 -17.4 57.6 0;l13_brasero 5.8 70.4 0;l13_brasero -5.4 104.4 0;l13_glissiere -67.8 60.2 128;l13_jalon -34.4 68.4 0;l13_jalon 30.4 67.6 0;l13_borne_31 -2.4 56.6 0;pan_secours 20.6 65.6 0;lampadaire_route -33.4 60 180;lampadaire_route 31.4 58.6 180;tente_bleue -30.6 104.6 100;point_eau -20.6 95.4 90;vie_pot_lavande -2.2 86.2 0;vie_pot_lavande 2.2 86.2 0",
 "carriere": "maison_cha_21 -55.5 34 275;maison_ron_23 -57.5 -22 260;vie_boite_lettres_0 -63.6 -16.6 260;vie_linge -48.6 -16.4 80;vie_tas_bois -50.4 -28.4 0;vie_boite_lettres_2 -62.6 28.6 275;l13_dir_5 -64.8 -1.6 0;l13_brasero -79.6 -8.4 0;l13_brasero -74.8 11.4 0;l13_jalon -74.8 -18.6 0;l13_jalon -65.8 21.4 0;l13_borne_13 -62.4 13.6 90;pan_pierres -74.6 40.6 80;pan_travaux -80.6 -30 100;lampadaire_route -65.4 -20 280;lampadaire_route -64.4 38.6 260",
 "entre": "maison_val_05 -8 34 100;maison_cha_26 20 -45 8;maison_rou_24 33 50 180;vie_boite_lettres_1 26.6 -50.4 0;vie_linge 12.4 -39.6 90;vie_velo_vert 27 -41.4 60;vie_tas_bois -14.6 40.4 10;l13_brasero 2.4 -15.4 0;l13_brasero 34.6 11.6 0;vie_lanterne_bois 32.6 14.4 0;vie_banc_peint -1.6 27.6 100;pan_cerf -20.6 -73.2 90;pan_cerf 26.6 57.4 190"}
# ---------- the strings of the drawing, one after the other ----------
NOMS = ("peage", "motel", "scierie", "sana", "carriere", "entre"); C, TAB, AV, NB = [], [], [], [0, 0]
blocs = [(m.start(1), m.end(1)) for m in re.finditer(r"`((?:[a-z_0-9]+ -?[\d.]+ -?[\d.]+ [^;`]*;)+[^`]*)`", S[:S.index("semis:[")])]; assert len(blocs) == 6, len(blocs)
for nom, (a, b) in zip(NOMS, blocs):
    t = S[a:b]; L, out = lire(t.replace(";guerite", "")), []
    for q in L:
        k = (q[0], q[1], q[2]); av = list(q); u = next((v for c, v in UN.items() if c[0] == k[0] and abs(c[1] - k[1]) < .01 and abs(c[2] - k[2]) < .01), None)
        if any(o[0] == k[0] and abs(o[1] - k[1]) < .01 and abs(o[2] - k[2]) < .01 for o in OTER): TAB.append((nom, av, None)); continue
        if u: q = [u[0], *(u[1:4] if len(u) > 1 else q[1:4]), *q[4:]]; NB[0] += 1
        elif k[0] in GENRE: q[0] = GENRE[k[0]]; NB[0] += 1
        if q != av: TAB.append((nom, av, q))
        out.append(q)
    N = lire(NEUF[nom]); NB[1] += len(N); [TAB.append((nom, None, q)) for q in N]; out += N
    if nom == "entre": out += [[k, x, y, 0.] for k, x, y in bords]
    n = ecrire(out); n = n + ";guerite" if nom == "entre" else n; C.append(["carte_bus.js", t, n])
# ---------- the rest of the sheet ----------
def change(vieux, neuf, f="carte_bus.js"): assert open(CODE + f, encoding="utf8").read().count(vieux) == 1, (f, vieux[:60]); C.append([f, vieux, neuf])
change("\nfurnish('motel'),", ""); change("\nfurnish('sana'),", "")      # the new houses bring their own furniture
F = json.load(open(os.environ["FICHES"])); PO = {}
for nom, av, q in TAB:
    if q and F.get(q[0], {}).get("entrees"): PO[q[0]] = [[round(p[0], 2), round(p[1], 2), p[2]] for p in F[q[0]]["entrees"]]
PO["entrepot_ind_1"] = [[-3, -7.5, "s"], [-4.95, 7.5, "n"], [10.5, 0, "e"], [-10.5, -2.9, "w"]]; PO["entrepot_ind_3"] = PO["entrepot_ind_1"]
change(" semis:[['sapin',540]", " portes:" + json.dumps(PO, separators=(",", ":")) + ",\n semis:[['sapin',540]")
change("air:{brume:[.335,.365,.39],dens:.031,soleil:[1,.84,.66],force:1.35,lum:.86,ciel:.97,teinte:[.84,.90,.98]}", "air:{brume:[.42,.44,.45],dens:.026,soleil:[1,.84,.66],force:1.35,lum:1,ciel:1,teinte:[.90,.94,.98],nuit:.8}")
change("VU.nuit.value=on||p.lum>6?1:Math.min(1,Math.max(0,(1.9-f)/1.5))", "VU.nuit.value=on||p.lum>6?1:p.nuit??Math.min(1,Math.max(0,(1.9-f)/1.5))", "nuit.js")
change("[38,17,3.900,4],", "[39.5,16.5,4.6,4.4],[54,-91,7,5],[75,-78,5,6],[65,-48,5,11],[100,-68,11,9],[100.5,73,6,7],[64,77.5,7,5],[58.6,41,5.5,7],[-46,78.8,7.5,5],[-74.5,68.5,5,5],[-55.5,34,5.5,5.5],[-57.5,-22,5,5.5],[-8,34,4,5.5],[20,-45,5.5,5],[33,50,5.5,5.5],")
change("[38,15,7]];", "[38,15,7],[54,-91,10],[75,-78,8],[65,-48,13],[100,-68,13],[100.5,73,9],[64,77.5,9],[58.6,41,9],[-46,78.8,9],[-74.5,68.5,8],[-55.5,34,8],[-57.5,-22,8],[-8,34,7],[20,-45,8],[33,50,9]];")
change("escabeau 18.600 -92.300 60;", "escabeau 13.500 -95.200 60;", "decor_liste.js")      # the garage is wider at the front
change("chariot_outils 27.200 -92.200 12;", "chariot_outils 31.400 -94.600 12;", "decor_liste.js")
change("if(t>30000)continue;", "if(t>(m.id==='ligne'?90000:30000))continue;", "decor.js")
N = S
D = open(CODE + "decor_liste.js", encoding="utf8").read(); [D := D.replace(v, n) for f, v, n in C if f == "decor_liste.js"]; open(os.environ.get("CODE13", L13 + "/data") + "/decor_liste.js", "w", encoding="utf8").write(D)
for f, v, n in C:
    if f == "carte_bus.js": assert N.count(v) == 1, v[:50]; N = N.replace(v, n)
os.makedirs(L13 + "/neuf", exist_ok=True); open(L13 + "/neuf/carte_bus.js", "w", encoding="utf8").write(N); json.dump(C, open(L13 + "/corr.json", "w", encoding="utf8"), ensure_ascii=False, indent=0); json.dump(TAB, open(L13 + "/data/table.json", "w"), ensure_ascii=False, separators=(",", ":")); print("changed", NB[0], "added", NB[1], "corrections", len(C), "doors", len(PO))
