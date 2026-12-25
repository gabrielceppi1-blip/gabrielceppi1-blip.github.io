"""What the rooms of V2.6 hold besides those of plan.py: shops, stables, garage. Same rules: against walls, away from doors, never one in the other."""
import plan as PL, maisons as V18
from plan import OUT, OPP, croise
def _stalle(M, x0, y0, x1, y1, z, h, mat="Lambris"):
    """A low wall of boards, or a bale of straw: seen, lit and solid."""
    M.box((x0, y0, z), (x1, y1, z + h), mat, "snwet", "meuble", True)
V18.Maison.stalle = _stalle
def boite(F, q, h, mat="Lambris", m=.0):
    if not F.libre((q[0] - m, q[1] - m, q[2] + m, q[3] + m)): return False
    F.M.L.append(("stalle", (*q, F.r["z"], h, mat), {}, q, "stalle", ((q[0] + q[2]) / 2, (q[1] + q[3]) / 2))); F.pris.append(q); F.meubles.append(q); return True
def paille(F, n):
    """Bales of straw against the walls and in the corners."""
    r = F.rect; g = F.g; k = 0
    for _ in range(90):
        if k >= n: return
        a = g.random() < .5; w, d = (.95, .5) if a else (.5, .95); s = g.choice("snew"); x = g.uniform(r[0] + .05, r[2] - w - .05) if s in "sn" else (r[0] + .04 if s == "w" else r[2] - w - .04); y = g.uniform(r[1] + .05, r[3] - d - .05) if s in "ew" else (r[1] + .04 if s == "s" else r[3] - d - .04)
        k += boite(F, (x, y, x + w, y + d), g.choice((.42, .42, .84)), "Rideau lin" if 0 else "Bois clair", .04)
def tables(F, nb, tab, chaise, sur):
    """Tables with their chairs spread over the room, not all wanting its middle."""
    r = F.rect; W, D = r[2] - r[0], r[3] - r[1]; nx = max(1, round(W / 2.9)); ny = max(1, round(D / 2.9)); P = [(r[0] + W * (i + .5) / nx, r[1] + D * (k + .5) / ny) for i in range(nx) for k in range(ny)]; F.g.shuffle(P); c = F.centre
    for i, p in enumerate(P[:nb]): F.centre = lambda n, m=.55, sc=1., pres=None, p=p: c(n, m, sc, p); F.table(tab[i % len(tab)], chaise[i % len(chaise)], 4 if i % 3 < 2 else 2, .55, sur[i % len(sur)])
    F.centre = c
PLUS = dict(sejour=["biblio_a", "fauteuil_b", "plante_a", "buffet_b", "vitrine", "bascule", "pupitre"], palier=["biblio_a", "banc", "plante_b", "commode_a", "fauteuil_a", "etagere_b", "malle"], chambre=["fauteuil_a", "malle", "etagere_b", "plante_a", "bureau_bois", "bascule", "console"], cuisine=["buffet_b", "banc", "cuisine_vaisselier", "etagere_c", "tonneau", "plante_a"], bureau=["biblio_a", "banc", "commode_a", "plante_b", "console"], cabane=["malle", "etagere_c", "banc", "tonneau", "coffre_outils"], dortoir=["malle", "etagere_c", "lit_fer", "banc", "caisse_a"], boutique=["rayon_a", "etagere_a", "vitrine", "bac_fleurs", "rayon_b"], atelier=["fut", "caisse_b", "rayon_a", "etabli"], conseil=["fauteuil_a", "commode_a", "plante_b", "banc"], bain=["commode_c", "chaise_a", "plante_a", "etagere_c"], entree=["fauteuil_a", "biblio_a", "plante_a", "commode_a"], remise=["rayon_a", "caisse_b", "tonneau", "etabli", "carton"], enfant=["malle", "etagere_c", "pupitre"])
def meuble(F, role):
    meuble_(F, role); A = F.aire(); L = PLUS.get(role, [])
    for n in L[:max(0, int((A - 11) / 4))]: F.mur(n, coin=n.startswith(("plante", "fauteuil", "bascule")), devant=.1 if n.startswith("plante") else .5)
def meuble_(F, role):
    g = F.g; T = lambda *L: L[g.randrange(len(L))]; A = F.aire(); r = F.rect; W, D = r[2] - r[0], r[3] - r[1]
    cadre = lambda k=1: [F.mur(T("cadre_a", "cadre_b"), z=g.uniform(1.35, 1.6)) for _ in range(k)]
    if role == "boulangerie":
        c = F.centre("table_a", .75) if A > 20 else F.mur("console"); c and len(c) == 5 and [F.pose(n, c[0] + dx * (c[2] == 0), c[1] + dx * (c[2] != 0), 0, z=c[4], sc=s, col=False) for n, dx, s in (("panier", -.6, .9), ("panier", -.1, .8), ("poste_radio", .55, .7))]
        F.mur("vitrine", devant=.7); F.mur("vitrine", devant=.7); F.mur("etagere_a", coin=True); F.mur("rayon_a", devant=.6); F.mur("rayon_b", devant=.6); A > 16 and F.mur("cheminee_b", devant=.9); F.sur(F.mur("commode_b", devant=.6), "service_the"); F.mur("horloge_mur", z=1.95); cadre(2); F.mur("bac_fleurs", coin=True, devant=.2); F.lampe("lustre_c")
    elif role == "coiffeur":
        for _ in range(3 if A > 18 else 2):
            c = F.mur("console", devant=1.0)
            if c:
                m = ((c[2][0] + c[2][2]) / 2, (c[2][1] + c[2][3]) / 2); o = OUT[OPP[c[0]]]; F.mur("miroir", z=1.15, cotes=c[0], pres=m); F.sur(c, T("vase_a", "plante_c", "radio")); a = dict(s=0, n=180, e=90, w=270)[c[0]]; x, y = m[0] + o[0] * .82, m[1] + o[1] * .82; q = (x - .3, y - .3, x + .3, y + .3)
                if F.libre(q): F.pose("chaise_d", x, y, a); F.pris.append(q); F.meubles.append(q)
        F.mur("lavabo", devant=.6); F.mur("lavabo", devant=.6); F.mur("banc", devant=.5); F.mur("fauteuil_a", coin=True); F.mur("etagere_b", coin=True); F.sur(F.mur("table_h"), "livres_a"); F.mur("plante_a", coin=True, devant=.1); F.mur("horloge_mur", z=1.95); cadre(2); F.lampe("plafonnier")
    elif role == "pharmacie":
        for n in ("vitrine", "vitrine", "etagere_a", "etagere_a", "commode_c", "etagere_a", "vitrine")[:3 + int(A / 7)]: F.mur(n, devant=.6)
        c = F.centre("bureau", .75) if A > 15 else F.mur("console"); c and len(c) == 5 and F.pose("lampe_bureau", c[0], c[1], 0, z=c[4], sc=.6, col=False); F.mur("banc", devant=.5); F.mur("plante_a", coin=True, devant=.1); F.mur("plante_b", coin=True, devant=.1); F.mur("horloge_mur", z=1.95); cadre(1); F.lampe("plafonnier")
    elif role == "librairie":
        for i in range(3 + int(A / 5)): F.mur(("biblio_a", "biblio_a", "etagere_b", "biblio_a", "etagere_a")[i % 5], devant=.65)
        c = F.centre("table_a", .75) if A > 20 else F.centre("table_f", .6); c and [F.pose("livres_a", c[0] + dx * (c[2] == 0), c[1] + dx * (c[2] != 0), g.randrange(360), z=c[4], col=False) for dx in (-.35, .3)]
        F.mur("fauteuil_b", coin=True); F.mur("lampadaire", coin=True, devant=.1); F.sur(F.mur("console"), "poste_radio"); F.mur("pupitre"); cadre(2); F.lampe("lustre_c")
    elif role == "garage":
        for n in ["etabli", "servante", "etabli", "rayon_c", "coffre_outils", "perceuse", "fut", "fut", "groupe", "caisse_b", "poubelle", "bidon", "bidon"][:5 + int(A / 4)]: F.mur(n, coin=True, devant=.6 if n in ("etabli", "servante") else .2)
        A > 26 and F.centre("chariot", 1.0); A > 44 and F.centre("caisse_mil", .9); F.mur("horloge_mur", z=2.0); F.lampe("lampe_indus")
    elif role == "cafe":
        F.mur("bar" if A > 26 and F.r["h"] > 2.45 else "buffet_a", devant=.5, coin=True); tables(F, int(min(7, A / 6.5)), ["table_b", "table_b", "gueridon"], ["chaise_a", "chaise_c"], ["bol", "cruche", "service_the"]); F.mur("horloge_mur", z=1.9); F.mur(T("poele", "horloge"), coin=True); F.mur("flechettes", z=1.5); F.mur("plante_a", coin=True, devant=.1); F.mur("banc", devant=.4); cadre(3); F.lampe("lustre_c")
    elif role == "relais":
        A > 24 and F.r["h"] > 2.45 and F.mur("bar", devant=.5, coin=True) or F.sur(F.mur("buffet_a", devant=.5), "poste_radio"); tables(F, int(min(7, A / 6.5)), ["table_b", "table_f"], ["chaise_b", "chaise_c"], ["bol", "cruche"])
        F.mur("banc", devant=.4); F.mur("frigo_a", coin=True); F.mur("horloge_mur", z=1.9); F.mur("flechettes", z=1.5); F.mur("plante_a", coin=True, devant=.1); cadre(3); F.lampe("lustre_c")
    elif role in ("etable", "ecurie"):                       # stalls along the longest free wall, straw, a trough
        best = []
        for s in "snew":
            a, b = (r[0], r[2]) if s in "sn" else (r[1], r[3]); L = []; p = 1.9 if (b - a) < 7 else 2.3; n = int((b - a) / p); prof = min(2.1, (D if s in "sn" else W) * .42)
            for i in range(1, n): t = a + (b - a) * i / n; q = dict(s=(t - .05, r[1] + .02, t + .05, r[1] + prof), n=(t - .05, r[3] - prof, t + .05, r[3] - .02), w=(r[0] + .02, t - .05, r[0] + prof, t + .05), e=(r[2] - prof, t - .05, r[2] - .02, t + .05))[s]; F.libre(q) and L.append(q)
            best.append((len(L) + g.random() * .3, s, L))
        for q in max(best)[2]: boite(F, q, 1.25)
        for n in ("tonneau", "caisse_b", "seau", "rayon_b", "caisse_a", "bidon", "coffre_outils", "tonneau", "seau")[:4 + int(A / 8)]: F.mur(n, coin=True, devant=.15)
        paille(F, 2 + int(A / 8)); F.lampe("lampe_indus")
    elif role == "foin":
        paille(F, 4 + int(A / 5)); [F.mur(n, coin=True, devant=.2) for n in ("tonneau", "etabli", "caisse_a", "rayon_a", "chariot", "fut", "seau", "caisse_b", "tonneau", "coffre_outils")[:4 + int(A / 6)]]; A > 24 and F.centre("chariot", .9); F.lampe("lampe_indus")
    elif role == "salon":                                    # the great hall of the manor
        PL.meuble(F, "sejour"); F.mur("vitrine", coin=True); F.mur("biblio_a", coin=True); F.mur("buste", z=0) if 0 else None; F.mur("plante_b", coin=True, devant=.1)
    elif role == "hall":
        c = F.mur("console", devant=.5); F.sur(c, "buste"); F.sur(F.mur("commode_b", devant=.5), "vase_a"); F.mur("banc", devant=.5); F.mur("horloge", coin=True, devant=.1); F.mur("plante_a", coin=True, devant=.1); F.mur("plante_b", coin=True, devant=.1); F.mur("armoire_c"); F.mur("portemanteau", z=1.55); F.mur("miroir", z=1.3); A > 20 and F.table("gueridon", "chaise_d", 2, .6, "vase_a"); cadre(4); F.lampe("lustre_c")
    elif role == "grenier":
        for n in ("malle", "lit_fer", "commode_c", "caisse_a", "malle", "bascule", "carton", "tonneau", "rayon_b", "miroir", "carton", "chaise_a")[:4 + int(A / 4)]: F.mur(n, coin=True, devant=.25, **(dict(z=1.2) if n == "miroir" else {}))
        c = F.centre("table_h", .6); c and F.pose("livres_a", c[0], c[1], 20, z=c[4], sc=.8, col=False); t = "tapis_4"; F.tapis(t, (r[0] + r[2]) / 2, (r[1] + r[3]) / 2, 0, .7); F.lampe("plafonnier")
    else: PL.meuble(F, role)
