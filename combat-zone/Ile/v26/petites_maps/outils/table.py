"""python table.py <avant.json> : from what stands on each small map today (plan_node.mjs on the present code) to the table of its new look: ../neuf/petites26.js. Every thing keeps its place to the centimetre; only what it is changes. Then small things of life against the walls, by rules."""
import json, math, os, sys, random, collections, re
O = os.path.dirname(os.path.abspath(__file__)); R = json.load(open(sys.argv[1])); S = {**json.load(open(O + "/../data/neufs.json")), **json.load(open(O + "/../data/solides.json"))}
for k, b in dict(helico_geant=[-1.6, -8.5, 0, 1.6, 8.5, 4.6], helico_geant_avant=[-6, -.4, 0, 6, .4, .3], helico_geant_arriere=[-6, -.4, 0, 6, .4, .3], helico_geant_rampe=[-1.1, -1.6, -.6, 1.1, .2, .2], quatre4=[-1.05, -2.4, 0, 1.05, 2.4, 1.95], quatre4_roue=[-.18, -.42, -.42, .18, .42, .42]).items(): S.setdefault(k, dict(bo=b, col=[0, 0]))
# old kind -> models with the same footprint and the same doors
GENRES = dict(etage="val_01 val_02 val_03 val_04", maison="val_05 val_06 val_07", maison_bourg="val_08 val_09 val_10", maison_basse="val_11 val_12", residence="pet_09 pet_19", maison_bardage="val_16 pet_02", commerce="val_17", immeuble="pet_01 pet_11", immeuble_angle="val_22", cabane="cab_01 cab_02 cab_03 cab_04 cab_05 cab_06 cab_07 val_24", maison_rondins="ron_01 ron_02 ron_03", isba="ron_04 pet_03", chalet="cha_01 cha_02 cha_03", cabanon="ter_01 ter_02 ter_03", baraque_bois="pla_01", cabane_tole="tol_01 pet_04", maison_russe="rus_01", ferme_blanche="fer_01 fer_02", vieille_ferme="fer_03", longere="pet_10", grange_atelier="gra_01 gra_03", grange_verte="gra_02 gra_04", epicerie="epi_01 epi_02", garage="pet_05 pet_15", maison_brulee="bru_01 bru_02", maison_ruine="rui_01 rui_02 rui_04", mairie_ecole="val_23", maison_eventree="rui_03", manufacture="pet_06", kiosque="pet_08")
GENRES = {k: ["maison_" + n for n in v.split()] for k, v in GENRES.items()}
GENRES.update({k: v.split() for k, v in dict(caserne="maison_pet_07 maison_pet_17", halle="halle_pet", serre="serre_pet", chantier="chantier_pet", entrepot="entrepot_ind_1 entrepot_ind_2 entrepot_ind_3", depot="depot_ind_1 depot_ind_2", prefa="prefa_ind_1 prefa_ind_2", prefa_double="prefa_double_ind_1 prefa_double_ind_2 prefa_double_ind_3", controle="controle_ind", conteneur_a="conteneur_ind_a", conteneur_b="conteneur_ind_b", conteneur_c="conteneur_ind_c", conteneur_ouvert="conteneur_ouvert_ind", baraque="baraque_ind_1 baraque_ind_2 baraque_ind_3", bunker="bunker_ind_1 bunker_ind_2", tente="tente_ind_1 tente_ind_2", mirador="mirador_ind", guet="guet_ind", heliport="heliport_ind", gabions="gabions_ind", herissons="herissons_ind", usine="usine_ind", silo="silo_ind_1 silo_ind_2 silo_ind_3 silo_ind_4", cheminee="cheminee_ind", grue_basse="grue_basse_ind", grue_haute="grue_haute_ind", grue_quai="grue_quai_ind", chalutier="chalutier_ind_1", chalutier_rouge="chalutier_ind_2", cargo="cargo_ind", barrage="barrage_ind", hall_acier="hall_acier_ind", citerne="citerne_ind_1 citerne_ind_2 citerne_ind_3", tuyaux_haut="tuyaux_haut_ind", phare="phare_pet", reverbere="lampadaire_rue", lampadaire="lampadaire_route", banc_vert="banc_ville", cabine_tel="cabine_valcendre", barriere_ville="barriere_foule", velo="vie_velo_rouge vie_velo_vert").items()})
FIXE = {}; DEPLACE = {("base", "tente", 12, 29): (-.7, .25)}   # the new tent is 0.75 m longer at each end, the landing place is beside it
SANS = {"bourg"}                                             # redone in V2.2 with its street: only what lies far away changes
JOUR = json.load(open(O + "/lumieres.json"))
OUT = dict(s=(0, -1), n=(0, 1), e=(1, 0), w=(-1, 0)); T_ = lambda x: ("%.2f" % x).rstrip("0").rstrip(".") if "." in "%.2f" % x else "%.2f" % x; T_ = lambda x: re.sub(r"\.?0+$", "", "%.2f" % x).replace("-0.", "-.") if abs(x) >= .005 else "0"
def pied(k): a = S[k]; b = a["bo"]; return a.get("pied") or [b[0], b[1], b[3], b[4]]
def portes(k): return sorted({(round(b["d"][0], 2), round(b["d"][1], 2), b["v"]) for b in S[k].get("battants", [])} | {(round(e[0], 2), round(e[1], 2), e[2]) for e in S[k].get("entrees", []) or []})
THEME = dict(village="vie_pot_fleurs vie_jardiniere_longue vie_velo_rouge vie_banc_peint vie_pot_lavande vie_tas_bois vie_arrosoir vie_boite_lettres_0 vie_plante_haute vie_bac_b vie_table_cafe", ville="vie_jardiniere_longue vie_velo_vert vie_bac_a vie_boite_lettres_1 vie_pot_fleurs vie_plante_haute vie_banc_peint vie_poubelle_fer vie_table_cafe vie_velo_rouge vie_bac_c", bois="vie_tas_bois vie_seau_bois vie_hache vie_bottes vie_tonneau vie_echelle vie_lanterne_bois vie_tas_bois vie_pot_fleurs vie_boite_lettres_2", ferme="vie_tas_bois vie_bac_c vie_sac_terreau vie_arrosoir vie_beche vie_seau_bois vie_echelle vie_pot_lavande vie_bottes vie_boite_lettres_2 tonneau_eau", industrie="vie_gaz_grand vie_boite_outils vie_pneu vie_caisse_plastique vie_cable_enroule vie_coffret_elec vie_echelle vie_bac_roues vie_caisse_bois vie_balai", base="vie_gaz_petit vie_caisse_bois vie_coffret_elec vie_boite_outils vie_bac_roues vie_caisse_plastique vie_balai", port="vie_caisse_plastique vie_seau_bois vie_bottes vie_echelle vie_velo_vert vie_pot_fleurs vie_caisse_bois vie_tuyau_arrosage")
THEME = {k: [n for n in v.split() if n in S] for k, v in THEME.items()}; QUI = dict(quai7="port", depot9="industrie", gare="ville", scierie="bois", hameau="bois", usine="industrie", marche="ville", chantier="industrie", base="base", port="port", cite="ville", ferme="ferme", ruines="village", casse="industrie", cale="port", lilas="village")
def dans(L, x, y):
    d = 1e9; ins = False
    for i in range(len(L)):
        (a, b), (c, e) = L[i - 1], L[i]; dx, dy = c - a, e - b; t = max(0, min(1, ((x - a) * dx + (y - b) * dy) / (dx * dx + dy * dy))); d = min(d, math.hypot(x - a - dx * t, y - b - dy * t))
        if (b > y) != (e > y) and x < (a - c) * (y - e) / (b - e) + c: ins = not ins
    return d if ins else -d
TOUT = {}; USAGE = collections.Counter(); INV = {}
for m, M in R.items():
    if m in SANS: continue
    E = M["etape"]; out = []; pose = []; inv = []
    # the large ones first choose, far from their like
    for i, (k, x, y, d, z, s) in enumerate(E["t"]):
        n = k; c = GENRES.get(k)
        if k == "lampadaire" and m == "cale": c = None
        if c:
            c = [q for q in c if q in S]; g = random.Random(f"{m}{k}{i}")
            if FIXE.get((m, k)): n = FIXE[(m, k)]
            elif c: n = min(c, key=lambda q: (sum(40 / (4 + math.dist((x, y), p[1:3])) for p in pose if p[0] == q), USAGE[q], c.index(q)))
            pose.append((n, x, y)); USAGE[n] += 1; inv.append((k, n))
        u, v = DEPLACE.get((m, k, round(x), round(y)), (0, 0)); out.append([n, x + u, y + v, d, z, s])
    # life: small things against the walls, never before a door, never in a way
    g = random.Random(m); B = []
    for n, x, y, d, z, s in out:
        if z > .3 or n not in S: continue
        p = pied(n); a = math.radians(d); B.append((n, x, y, math.cos(a), math.sin(a), [v * s for v in p]))
    P_ = [(b[1] + (u + w[0] * t) * b[3] - (v + w[1] * t) * b[4], b[2] + (u + w[0] * t) * b[4] + (v + w[1] * t) * b[3]) for b in B for u, v, f in portes(b[0]) for w in (OUT[f],) for t in (.6, 1.8)]
    RE = json.load(open(O + "/retire.json")).get(m, []) if os.path.exists(O + "/retire.json") else []
    libre = lambda x, y, q, sauf=None: all(max(max(b[5][0] - u, u - b[5][2]), max(b[5][1] - v, v - b[5][3])) > q for b in B if b is not sauf for u, v in (((x - b[1]) * b[3] + (y - b[2]) * b[4], -(x - b[1]) * b[4] + (y - b[2]) * b[3]),)); th = THEME[QUI[m]]; nb = 0; k_ = g.randrange(len(th)); H = [b for b in B if re.match(r"maison_|entrepot|depot|garage|baraque|caserne|prefa|bunker|usine|chalet", b[0]) and b[5][2] - b[5][0] > 2.5]; vies = []
    for tour in range(4):
        for b in H:
            for essai in range(14):
                f = "snew"[g.randrange(4)]; o = OUT[f]; t = th[k_ % len(th)]; q = pied(t); w = (q[2] - q[0]) / 2; e = q[3]; L = (b[5][0], b[5][2]) if f in "sn" else (b[5][1], b[5][3])
                if L[1] - L[0] < 2 * w + 1.2: continue
                v = g.uniform(L[0] + w + .45, L[1] - w - .45); bord = dict(s=b[5][1], n=b[5][3], w=b[5][0], e=b[5][2])[f]; de = dict(maison_=.12).get(b[0][:7], .2) + e; u_, v_ = (v, bord + o[1] * de) if f in "sn" else (bord + o[0] * de, v); X, Y = b[1] + u_ * b[3] - v_ * b[4], b[2] + u_ * b[4] + v_ * b[3]; a0 = math.degrees(math.atan2(b[4], b[3])); dn = dict(s=0, n=180, e=90, w=270)[f]
                Fx, Fy = X + (o[0] * b[3] - o[1] * b[4]) * 1.5, Y + (o[0] * b[4] + o[1] * b[3]) * 1.5
                if any(math.dist((X, Y), q_) < .8 for q_ in RE) or dans(M["lim"], X, Y) < 1.6 or not libre(X, Y, w + .5, b) or not libre(Fx, Fy, 1.35, b) or any(math.dist((X, Y), p) < 1.5 + w for p in P_) or any(math.dist((X, Y), p[:2]) < 1.2 for p in vies) or any(math.dist((X, Y), p) < 4 for p in (M["A"], M["B"], *M["sites"])): continue
                vies.append((X, Y)); out.append([t, X, Y, round(a0 + dn) % 360, 0, 1]); B.append((t, X, Y, math.cos(math.radians(a0 + dn)), math.sin(math.radians(a0 + dn)), q)); nb += 1; k_ += 1; break
            if nb >= 26: break
        if nb >= 26: break
    TOUT[m] = dict(g=E["seed"], o=";".join(" ".join([n, T_(x), T_(y), T_((d + 180) % 360 - 180)] + ([T_(z)] if z or s != 1 else []) + ([T_(s)] if s != 1 else [])) for n, x, y, d, z, s in out)); INV[m] = dict(change=collections.Counter(inv).most_common(), vie=nb, garde=sorted({n for n, *_ in out if n not in {v for _, v in inv} and not n.startswith("vie_")}))
LOIN = {k: v[0] for k, v in GENRES.items() if v[0] in S}; noms = sorted({q.split()[0] for v in TOUT.values() for q in v["o"].split(";")}); PO = {n: portes(n) for n in noms if portes(n)}
PO = {k: [list(p) for p in v] for k, v in PO.items()}; js = lambda v: json.dumps(v, ensure_ascii=False, separators=(",", ":"))
open(O + "/../neuf/petites26.js", "w").write("// The new look of the small maps (V2.6), made by v26/petites_maps/outils/table.py: every thing keeps the place it had in V2.5, with the model that stands there now. g: the state of the dice behind the last thing put down, so that the fence and the country around are the same as before.\n/** name x y degrees [height [size]] ; … */\nexport const MAPS26={\n" + ",\n".join(f"{m}:{{g:{v['g']},o:`{v['o']}`}}" for m, v in TOUT.items()) + "};\n/** Where the doors of these houses are: nothing is put down before them. */\nconst PORTES=" + js(PO) + ";\n/** What stands far away. */\nconst LOIN=" + js({k: v for k, v in LOIN.items() if k in "conteneur_a conteneur_b conteneur_c depot silo cheminee grue_basse grue_haute grue_quai cargo chalutier hall_acier citerne tuyaux_haut manufacture phare".split()}) + ";\n/** The light of the maps that change their hour (air.js). */\nexport const HEURES=" + js(JOUR["heures"]) + ";\nconst loin=t=>t?.replace(/(^|;)(\\s*)([a-z_0-9]+)/g,(q,a,b,n)=>a+b+(LOIN[n]??n));\n/** Puts the table in the place of the old lists. */\nexport function visage(CARTES,MULTI){for(const K of CARTES){if(K.zom||K.esc)continue;const v=MAPS26[K.id],u=MULTI[K.id];if(K.loin)K.loin=loin(K.loin);if(u?.loin)u.loin=loin(u.loin);if(!v)continue;K.o=v.o;K.semis=[];K.graine=v.g;K.marge=K.id==='marche'?.15:-.1;K.portes={...PORTES,...K.portes};if(u){u.o='';u.semis=[]}else MULTI[K.id]={o:'',semis:[]}}\n " + "".join(f"{{const K=CARTES.find(k=>k.id==='{m}');Object.assign(K,{js(v)})}}" for m, v in JOUR["mots"].items()) + "}\n")
json.dump(INV, open(O + "/../data/change.json", "w"), ensure_ascii=False); print({m: (len(v["o"]), INV[m]["vie"], sum(n for _, n in INV[m]["change"])) for m, v in TOUT.items()}, os.path.getsize(O + "/../neuf/petites26.js")); print("kept old:", collections.Counter(n for v in INV.values() for n in v["garde"]).most_common(70))
