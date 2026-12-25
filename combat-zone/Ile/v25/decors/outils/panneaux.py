"""All the signs of the places, invented: one picture of 2048 (dec_panneaux) and panneaux.json (name -> piece of the picture and size in pixels)."""
from PIL import Image, ImageDraw, ImageFont
import numpy as np, random, math, sys, json
D = sys.argv[1]; F0 = "/usr/share/fonts/truetype/"; F1 = "/tmp/claude-0/s/676820219990/scratchpad/v25/objets/dl/polices/"
FN = dict(sa=F0 + "crosextra/Carlito-Bold.ttf", sr=F0 + "crosextra/Carlito-Regular.ttf", be=F1 + "BebasNeue-Regular.ttf", se=F0 + "dejavu/DejaVuSerif-Bold.ttf", ol=F1 + "OleoScript-Bold.ttf", al=F1 + "AlfaSlabOne-Regular.ttf", ri=F1 + "Righteous-Regular.ttf", ye=F1 + "Yellowtail-Regular.ttf", mo=F0 + "dejavu/DejaVuSansMono-Bold.ttf", pa=F1 + "PatuaOne-Regular.ttf"); K = 2
def f(n, s): return ImageFont.truetype(FN[n], int(s * K))
L = {}
class I:
    def __init__(s, nom, w, h, fond): s.w, s.h = w, h; s.im = Image.new("RGB", (w * K, h * K), fond); s.d = ImageDraw.Draw(s.im); L[nom] = s
    def t(s, x, y, a, po, taille, c, large=None, an="mm"):
        q = f(po, taille)
        while large and s.d.textlength(a, q) > large * K: taille -= 1; q = f(po, taille)
        s.d.text((x * K, y * K), a, fill=c, font=q, anchor=an)
    def r(s, x0, y0, x1, y1, c, trait=0, ray=0): s.d.rounded_rectangle((x0 * K, y0 * K, x1 * K - 1, y1 * K - 1), ray * K, **(dict(outline=c, width=int(trait * K)) if trait else dict(fill=c)))
    def p(s, P, c): s.d.polygon([(x * K, y * K) for x, y in P], fill=c)
    def l(s, P, c, e): s.d.line([(x * K, y * K) for x, y in P], fill=c, width=int(e * K), joint="curve"); [s.o(x, y, e / 2, c) for x, y in P]
    def o(s, x, y, r, c, trait=0, ry=None): ry = ry or r; s.d.ellipse(((x - r) * K, (y - ry) * K, (x + r) * K, (y + ry) * K), **(dict(outline=c, width=int(trait * K)) if trait else dict(fill=c)))
VERT, CREME, ROUGE, NOIR, JAUNE, BLEU, BLANC = (24, 66, 54), (238, 230, 208), (176, 34, 26), (26, 26, 28), (240, 178, 30), (28, 72, 120), (240, 238, 230)
# ---------- names of the places and distances ----------
NOMS = ["Port-Méral", "Aciérie Corvanne", "Batterie du Cap", "L’Anse-Grise", "Camp Valtour", "Scierie de Bois-Doré", "Les Trois-Granges", "Viaduc des Brumes", "Chapelle Saint-Elme", "Riveverte", "Barrage de Malrive", "Vieux-Malrive", "Blanchecombe", "Radar du Grand-Duc", "Manoir des Hautbois", "Clervallon", "Carrière de Rochegrise"]
for n in NOMS: q = I("nom_" + n, 400, 56, VERT); q.t(12, 29, n, "pa", 38, CREME, 378, "lm")
for c in "0123456789": q = I("ch_" + c, 24, 40, VERT); q.t(12, 20, c, "pa", 34, CREME)
q = I("ch_m", 34, 40, VERT); q.t(17, 20, "m", "pa", 32, CREME); q = I("ch_km", 52, 40, VERT); q.t(26, 20, "km", "pa", 32, CREME); q = I("ch_,", 12, 40, VERT); q.t(6, 20, ",", "pa", 34, CREME)
q = I("uni_vert", 16, 16, VERT); q = I("uni_creme", 16, 16, CREME); q = I("uni_blanc", 16, 16, BLANC); q = I("uni_noir", 16, 16, NOIR); q = I("uni_rouge", 16, 16, ROUGE)
q = I("valcendre", 400, 72, CREME); q.t(200, 37, "VAL-CENDRÉ", "pa", 56, VERT, 380)
q = I("valcendre_s", 400, 40, VERT); q.t(200, 21, "vallée de Montambre · 1 240 habitants", "sa", 24, CREME, 380)
# ---------- road signs: 176 each ----------
def tri(n, dessin):
    q = I("r_" + n, 176, 160, JAUNE); q.p([(88, 2), (174, 156), (2, 156)], ROUGE); q.p([(88, 30), (149, 141), (27, 141)], (246, 236, 200)); dessin(q); return q
def rnd(n, fond, bord=None):
    q = I("r_" + n, 176, 176, fond)
    if bord: q.r(0, 0, 176, 176, bord); q.o(88, 88, 70, fond)
    return q
def bonhomme(q, x, y, k, c=NOIR, pas=1): q.o(x, y - 26 * k, 6.5 * k, c); q.l([(x, y - 17 * k), (x - 1 * k, y + 4 * k)], c, 9 * k); q.l([(x, y + 3 * k), (x + 9 * k * pas, y + 27 * k)], c, 5.5 * k); q.l([(x, y + 3 * k), (x - 10 * k * pas, y + 26 * k)], c, 5.5 * k); q.l([(x, y - 15 * k), (x + 11 * k * pas, y - 2 * k)], c, 4.5 * k); q.l([(x, y - 15 * k), (x - 11 * k * pas, y - 3 * k)], c, 4.5 * k)
def d_ecole(q): bonhomme(q, 76, 108, .95); bonhomme(q, 104, 114, .72)
def d_train(q):
    q.r(56, 82, 112, 122, NOIR, ray=4); q.r(112, 96, 128, 122, NOIR); [q.o(x, 126, 6.5, NOIR) for x in (66, 84, 102, 120)]; q.r(64, 88, 78, 102, (246, 236, 200)); q.r(86, 88, 100, 102, (246, 236, 200))
def d_pierres(q): q.p([(48, 134), (48, 118), (74, 74), (88, 84), (92, 104), (108, 120), (112, 134)], NOIR); [q.p([(x + a * r, y + b * r) for a, b in ((-1, -.4), (-.2, -1), (.9, -.5), (1, .5), (.1, 1), (-.9, .6))], NOIR) for x, y, r in ((104, 88, 7), (116, 106, 6), (122, 124, 8))]
def d_glisse(q): q.r(70, 84, 106, 104, NOIR, ray=5); q.p([(76, 84), (80, 70), (96, 70), (100, 84)], NOIR); [q.l([(x + 8 * math.sin(t * .9), 108 + t * 4.4) for t in range(7)], NOIR, 5) for x in (76, 98)]
def d_cerf(q):
    q.p([(58, 96), (98, 90), (110, 76), (120, 80), (112, 92), (106, 108), (110, 134), (104, 134), (98, 112), (74, 114), (66, 134), (60, 134), (64, 112)], NOIR); q.l([(112, 78), (106, 62), (98, 54)], NOIR, 4); q.l([(106, 64), (114, 54)], NOIR, 4); q.l([(116, 78), (124, 64), (122, 54)], NOIR, 4)
def d_travaux(q): bonhomme(q, 76, 106, .95); q.l([(82, 94), (112, 124)], NOIR, 5); q.p([(100, 134), (112, 112), (132, 134)], NOIR)
def d_virage(q): q.l([(78, 134), (78, 108), (84, 94), (100, 88)], NOIR, 11); q.p([(98, 72), (124, 88), (98, 104)], NOIR)
def d_pente(q): q.p([(40, 136), (136, 136), (40, 112)], NOIR); q.t(90, 96, "12%", "pa", 36, NOIR)
def d_mines(q): q.t(88, 106, "!", "al", 84, NOIR)
def d_tracteur(q): q.o(76, 116, 17, NOIR); q.o(76, 116, 7, (246, 236, 200)); q.o(114, 124, 9, NOIR); q.r(78, 92, 122, 114, NOIR, ray=2); q.r(66, 74, 72, 100, NOIR); q.r(66, 72, 96, 78, NOIR); q.l([(92, 78), (96, 92)], NOIR, 4)
for n, g in dict(ecole=d_ecole, train=d_train, pierres=d_pierres, glisse=d_glisse, cerf=d_cerf, travaux=d_travaux, virage=d_virage, pente=d_pente, danger=d_mines, tracteur=d_tracteur).items(): tri(n, g)
q = rnd("arret", ROUGE); q.t(88, 92, "ARRÊT", "pa", 54, BLANC, 158)
for v in ("30", "50"): q = rnd("vit" + v, BLANC, ROUGE); q.t(88, 92, v, "pa", 92, NOIR)
q = rnd("interdit", ROUGE); q.r(30, 72, 146, 104, BLANC, ray=4)
q = rnd("poids", BLANC, ROUGE); q.t(88, 90, "3,5 t", "pa", 54, NOIR, 124)
q = rnd("station", BLEU, ROUGE); q.l([(40, 40), (136, 136)], ROUGE, 16)
q = I("r_parking", 160, 160, BLEU); q.r(7, 7, 153, 153, BLANC, 4, 10); q.t(80, 86, "P", "pa", 124, BLANC)
q = I("r_secours", 160, 160, BLEU); q.r(7, 7, 153, 153, BLANC, 4, 10); q.r(62, 34, 98, 126, BLANC); q.r(34, 62, 126, 98, BLANC)
q = I("r_pieton", 160, 160, BLEU); q.r(7, 7, 153, 153, BLANC, 4, 10); q.p([(80, 22), (138, 134), (22, 134)], BLANC); bonhomme(q, 80, 98, 1.0, NOIR); [q.r(30 + 22 * i, 128, 42 + 22 * i, 134, NOIR) for i in range(5)]
q = I("r_impasse", 160, 160, BLEU); q.r(7, 7, 153, 153, BLANC, 4, 10); q.r(68, 58, 92, 136, BLANC); q.r(40, 34, 120, 58, ROUGE)
q = I("r_essence", 160, 160, BLEU); q.r(7, 7, 153, 153, BLANC, 4, 10); q.r(46, 40, 92, 128, BLANC, ray=6); q.r(54, 50, 84, 74, BLEU); q.l([(92, 78), (104, 82), (104, 112), (112, 116), (118, 108), (118, 66), (106, 50)], BLANC, 6)
q = I("r_arretbus", 160, 208, BLEU); q.r(7, 7, 153, 201, BLANC, 4, 10); q.r(34, 34, 126, 104, BLANC, ray=8); q.r(42, 44, 118, 72, BLEU); q.r(42, 88, 52, 96, JAUNE); q.r(108, 88, 118, 96, JAUNE); q.o(54, 108, 9, BLANC); q.o(106, 108, 9, BLANC); q.t(80, 146, "LIGNE 4", "pa", 34, BLANC); q.t(80, 178, "Val-Cendré", "sa", 26, BLANC)
q = I("r_militaire", 256, 160, JAUNE); q.r(5, 5, 251, 155, NOIR, 4); q.t(128, 40, "ZONE MILITAIRE", "pa", 34, NOIR, 236); q.t(128, 86, "DÉFENSE D’ENTRER", "pa", 28, ROUGE, 236); q.t(128, 124, "Camp Valtour · tir sans sommation", "sa", 17, NOIR, 236)
q = I("r_chantier", 256, 96, (226, 120, 24)); q.t(128, 34, "ROUTE BARRÉE", "pa", 36, NOIR, 236); q.t(128, 70, "à 100 m · déviation par le quai", "sa", 18, NOIR, 236)
q = I("bandes", 256, 64, BLANC); [q.p([(x, 64), (x + 32, 64), (x + 64, 0), (x + 32, 0)], ROUGE) for x in range(-64, 300, 64)]
q = I("bandes_j", 256, 64, JAUNE); [q.p([(x, 64), (x + 32, 64), (x + 64, 0), (x + 32, 0)], NOIR) for x in range(-64, 300, 64)]
# ---------- railway: « Voies de Montambre » ----------
def logo(q, x, y, r, c, fond):
    q.o(x, y, r, c, r * .11); q.p([(x - r * .74, y + r * .42), (x - r * .22, y - r * .42), (x + r * .04, y - r * .02), (x + r * .26, y - r * .30), (x + r * .74, y + r * .42)], c); q.p([(x - r * .36, y - r * .19), (x - r * .22, y - r * .42), (x - r * .07, y - r * .19), (x - r * .16, y - r * .11), (x - r * .24, y - r * .17)], fond); q.r(x - r * .84, y + r * .50, x + r * .84, y + r * .60, c)
q = I("vm_logo_v", 160, 160, (19, 62, 47)); logo(q, 80, 80, 70, (232, 214, 160), (19, 62, 47)); q = I("vm_logo_o", 160, 160, (104, 46, 34)); logo(q, 80, 80, 70, (230, 222, 204), (104, 46, 34)); q = I("vm_logo_g", 160, 160, (96, 100, 100)); logo(q, 80, 80, 70, (236, 234, 226), (96, 100, 100)); q = I("vm_logo_c", 128, 128, CREME); logo(q, 64, 64, 56, VERT, CREME)
for k, fo, c in (("v", (19, 62, 47), (232, 214, 160)), ("o", (104, 46, 34), (230, 222, 204)), ("c", CREME, VERT)): q = I("vm_long_" + k, 560, 56, fo); q.t(280, 30, "VOIES DE MONTAMBRE", "pa", 50, c, 540)
q = I("vm_1204", 256, 72, (150, 30, 24)); q.r(4, 4, 252, 68, (236, 214, 150), 3); q.t(128, 37, "VM 1204", "pa", 50, (236, 214, 150), 230)
q = I("vm_charge", 256, 176, (104, 46, 34)); [q.t(10, 20 + 25 * i, a, "sa", 21, (228, 220, 202), 240, "lm") for i, a in enumerate(("VM  21 4 207 118-3", "MONTAMBRE   Gs", "tare 13 400 kg", "charge 26,0 t", "9,58 m  hors tampons", "rév. 04 Val-Cendré"))]; q.r(4, 4, 252, 172, (228, 220, 202), 2)
q = I("vm_plat", 256, 88, (52, 56, 58)); [q.t(8, 18 + 26 * i, a, "sa", 22, (228, 224, 212), 240, "lm") for i, a in enumerate(("VM  31 4 390 052-7   Rs", "tare 11 900 kg   28,1 t", "12,04 m   freins G/P"))]
q = I("vm_citerne", 256, 176, (96, 100, 100)); [q.t(10, 22 + 28 * i, a, "sa", 23, (24, 24, 24), 240, "lm") for i, a in enumerate(("VM  33 4 781 009-1", "GAZOLE · 48 000 litres", "tare 14 200 kg", "NE PAS FUMER", "épreuve 03 · 4 bars"))]; q.r(4, 4, 252, 172, (24, 24, 24), 2)
q = I("feu_plaque", 96, 72, (226, 120, 24)); q.r(3, 3, 93, 69, NOIR, 3); q.r(3, 34, 93, 38, NOIR); q.t(48, 19, "30", "pa", 28, NOIR); q.t(48, 55, "1202", "pa", 28, NOIR)
q = I("vm_classe", 160, 56, (232, 214, 160)); q.t(80, 29, "2e classe", "ol", 36, VERT, 150)
q = I("vm_sortie", 160, 48, (24, 104, 60)); q.t(80, 25, "SORTIE DE SECOURS", "pa", 24, BLANC, 150)
q = I("vm_penche", 256, 32, (232, 226, 206)); q.t(128, 17, "NE PAS SE PENCHER AU-DEHORS", "sa", 18, ROUGE, 246)
q = I("horloge", 176, 176, NOIR); q.o(88, 88, 86, BLANC); [q.l([(88 + (72 if i % 5 else 62) * math.sin(i * math.pi / 30), 88 - (72 if i % 5 else 62) * math.cos(i * math.pi / 30)), (88 + 78 * math.sin(i * math.pi / 30), 88 - 78 * math.cos(i * math.pi / 30))], NOIR, 2 if i % 5 else 7) for i in range(60)]; q.t(88, 128, "V · M", "pa", 18, VERT)
q = I("horaires", 176, 256, (236, 228, 204)); q.r(0, 0, 176, 40, VERT); q.t(88, 21, "HORAIRES · HIVER", "pa", 21, CREME, 168); r0 = random.Random(5)
for i in range(11): q.t(8, 54 + i * 17, r0.choice(NOMS), "sr", 13, NOIR, 100, "lm"); [q.t(118 + 24 * k, 54 + i * 17, f"{6 + i // 2 + k * 5:02d}:{r0.randrange(60):02d}", "sr", 12, NOIR) for k in range(2)]; q.r(6, 62 + i * 17, 170, 63 + i * 17, (150, 140, 120))
q.p([(20, 90), (150, 196), (156, 188), (28, 82)], ROUGE); q.t(88, 246, "SERVICE INTERROMPU", "pa", 15, ROUGE, 168)
# the map of the valley, drawn from the true roads and rails
PL = json.load(open("/tmp/claude-0/s/676820219990/scratchpad/plus21/placements_2.json")); q = I("carte", 256, 256, (214, 208, 176)); X = lambda x, y: (128 + x * .27, 134 - y * .27); q.r(0, 0, 256, 20, VERT); q.t(128, 11, "VALLÉE DE MONTAMBRE", "pa", 16, CREME, 240)
for r_ in PL["routes"]: q.l([X(*p[:2]) for p in r_], (250, 246, 230), 4)
for r_ in PL["routes"]: q.l([X(*p[:2]) for p in r_], (196, 120, 60), 2)
v = [X(*p[:2]) for p in PL["rail"]["voie"][::8]]; q.l(v, NOIR, 2); [q.o(*p, 2, NOIR) for p in v[::3]]
for n, x, y in PL["noms"]: a, b = X(x, y); q.o(a, b, 3.2, ROUGE); q.t(a, b - 8, n.title(), "sa", 9, NOIR)
# ---------- petrol: « Corvanne » (today) and « Huiles Granval » (yesterday) ----------
ORA, NUIT = (232, 104, 24), (18, 44, 62)
def goutte(q, x, y, r, c, c2): q.p([(x + r * math.sin(a) * (1 - .0) * (1 if a > math.pi / 2 or a < -math.pi / 2 else .72 + .28 * abs(a) / 1.57), y - r * .25 - r * 1.05 * math.cos(a) - (r * .55 * max(0, math.cos(a)) ** 6)) for a in np.linspace(-math.pi, math.pi, 60)], c); q.p([(x - r * .62, y + r * .20), (x - r * .15, y - r * .42), (x + r * .08, y - r * .08), (x + r * .25, y - r * .30), (x + r * .64, y + r * .20)], c2)
q = I("cor_fronton", 768, 88, ORA); q.r(0, 74, 768, 88, NUIT); goutte(q, 60, 46, 26, BLANC, ORA); q.t(110, 39, "CORVANNE", "ri", 62, BLANC, 420, "lm"); q.t(750, 40, "carburants des vallées", "ye", 40, BLANC, 330, "rm")
q = I("cor_bande", 256, 88, ORA); q.r(0, 74, 256, 88, NUIT)
q = I("cor_logo", 176, 256, NUIT); goutte(q, 88, 104, 58, ORA, NUIT); q.t(88, 206, "CORVANNE", "ri", 34, BLANC, 164); q.t(88, 236, "24 h / 24", "sa", 20, (250, 190, 90))
q = I("cor_prix", 256, 256, (16, 20, 24))
for i, (a, b, c) in enumerate((("SANS PLOMB 95", "1.89", ORA), ("SANS PLOMB 98", "1.97", (60, 160, 90)), ("GAZOLE", "1.78", (230, 190, 40)), ("GAZ LIQUIDE", "0.99", (70, 130, 200)))): y = i * 64; q.r(6, y + 6, 250, y + 58, (30, 36, 42), ray=5); q.r(6, y + 6, 14, y + 58, c); q.t(24, y + 32, a, "sa", 20, BLANC, 116, "lm"); q.t(244, y + 34, b, "mo", 42, (255, 150, 40), 104, "rm")
q = I("cor_pompe", 208, 336, (232, 232, 226)); q.r(0, 0, 208, 40, ORA); goutte(q, 26, 24, 12, BLANC, ORA); q.t(116, 21, "CORVANNE", "ri", 26, BLANC, 140); q.r(14, 50, 194, 170, (22, 26, 28), ray=6)
for i, (a, b) in enumerate((("à payer", "043.62"), ("litres", "023.08"), ("prix du litre", "1.890"))): q.r(22, 57 + i * 37, 186, 88 + i * 37, (150, 168, 140), ray=3); q.t(180, 75 + i * 37, b, "mo", 25, (28, 36, 28), 110, "rm"); q.t(27, 81 + i * 37, a, "sa", 10, (28, 36, 28), 60, "lm")
for i, (a, c) in enumerate((("95", ORA), ("98", (60, 150, 84)), ("GO", (226, 182, 36)))): q.r(16 + i * 62, 184, 70 + i * 62, 236, c, ray=6); q.t(43 + i * 62, 211, a, "pa", 32, BLANC)
q.r(16, 250, 192, 326, (246, 244, 236), ray=4); [q.t(22, 262 + 16 * i, a, "sr", 11.5, NOIR, 166, "lm") for i, a in enumerate(("1. Coupez le moteur.", "2. Choisissez le carburant.", "3. Remplissez, sans fumer.", "4. Payez à la caisse n° 2."))]
q = I("cor_boutique", 400, 64, NUIT); q.t(200, 34, "boutique · café · dépannage", "ye", 44, (250, 200, 120), 385)
q = I("cor_affiche", 176, 256, (250, 190, 90)); q.r(0, 150, 176, 256, NUIT); goutte(q, 88, 80, 46, ORA, (250, 190, 90)); q.t(88, 172, "L’HIVER ARRIVE", "pa", 22, BLANC, 164); q.t(88, 200, "antigel, 5 litres", "ye", 26, (250, 200, 120), 160); q.t(88, 232, "6,90", "al", 32, ORA)
q = I("cor_ouvert", 128, 56, (30, 110, 60)); q.t(64, 30, "OUVERT", "pa", 34, BLANC, 118)
q = I("air_eau", 128, 128, BLEU); q.r(5, 5, 123, 123, BLANC, 3, 8); q.t(64, 42, "AIR", "pa", 46, BLANC); q.t(64, 90, "EAU", "pa", 46, BLANC)
q = I("fumer", 128, 128, BLANC); q.o(64, 64, 60, ROUGE, 11); q.r(26, 58, 88, 70, NOIR); q.r(90, 58, 98, 70, (220, 100, 40)); q.l([(23, 23), (105, 105)], ROUGE, 10)
VI, OC = (60, 24, 26), (222, 176, 84)
q = I("gra_fronton", 640, 96, VI); q.r(6, 6, 634, 90, OC, 3); q.t(320, 50, "Huiles Granval", "ol", 72, OC, 600)
q = I("gra_rond", 208, 208, VI); q.o(104, 104, 98, OC); q.o(104, 104, 86, VI); q.t(104, 78, "Granval", "ol", 50, OC, 160); q.t(104, 122, "ESSENCES", "pa", 26, BLANC, 150); q.t(104, 150, "depuis 1931", "ye", 24, OC, 130)
q = I("gra_pompe", 176, 256, (206, 194, 160)); q.o(88, 78, 66, (240, 234, 214)); q.o(88, 78, 66, NOIR, 3); [q.t(88 + 52 * math.sin(i * math.pi / 5), 78 - 52 * math.cos(i * math.pi / 5), str(i * 2), "pa", 16, NOIR) for i in range(10)]; q.l([(88, 78), (120, 48)], ROUGE, 4); q.l([(88, 78), (74, 112)], NOIR, 5); q.r(24, 160, 152, 196, NOIR, ray=3); q.t(146, 179, "0 0 1 7 4", "mo", 22, BLANC, 120, "rm"); q.t(88, 226, "ORDINAIRE", "pa", 28, VI, 160)
q = I("a_vendre", 208, 128, BLANC); q.r(4, 4, 204, 124, ROUGE, 4); q.t(104, 46, "À VENDRE", "pa", 42, ROUGE, 190); q.t(104, 94, "s’adresser à la mairie", "sa", 19, NOIR, 190)
# ---------- garage « Trévanne » ----------
q = I("gar_fronton", 768, 96, (32, 62, 92)); q.r(6, 6, 762, 90, (240, 222, 170), 3); q.t(300, 51, "GARAGE TRÉVANNE", "al", 58, (240, 222, 170), 500); q.t(664, 34, "mécanique · pneus", "sa", 22, BLANC, 176); q.t(664, 64, "dépannage jour et nuit", "sa", 20, BLANC, 176)
q = I("gar_porte", 256, 56, (240, 222, 170)); q.t(128, 30, "KLAXONNEZ, ON ARRIVE", "pa", 24, (32, 62, 92), 240)
q = I("gar_heures", 176, 160, BLANC); q.r(0, 0, 176, 34, (32, 62, 92)); q.t(88, 18, "ATELIER", "pa", 24, BLANC); [q.t(12, 52 + 22 * i, a, "sa", 17, NOIR, 156, "lm") for i, a in enumerate(("lundi au vendredi", "8 h – 12 h / 14 h – 19 h", "samedi  8 h – 12 h", "vidange sans rendez-vous"))]
q = I("outils", 448, 256, (178, 144, 96)); r0 = random.Random(3)
for i in range(9): x = 24 + i * 25; h = 96 - i * 7; q.l([(x, 26), (x, 26 + h)], (120, 124, 128), 6); q.o(x, 24, 9, (120, 124, 128)); q.o(x, 22, 4.5, (178, 144, 96)); q.o(x, 28 + h, 7, (120, 124, 128)); q.o(x, 28 + h, 3.5, (178, 144, 96))
for i in range(7): x = 262 + i * 26; q.l([(x, 60), (x, 118 - i * 4)], (140, 144, 148), 3.5); q.r(x - 6, 18, x + 6, 62, [ROUGE, JAUNE, BLEU][i % 3], ray=4)
for x, y in ((40, 150), (110, 150)): q.l([(x, y), (x + 44, y + 78)], (120, 84, 48), 8); q.p([(x - 20, y + 4), (x + 6, y - 18), (x + 22, y - 4), (x - 4, y + 18)], (70, 74, 78))
for i in range(2): x = 210 + 60 * i; q.l([(x, 170), (x + 8, 238)], ROUGE, 9); q.l([(x + 30, 170), (x + 18, 238)], ROUGE, 9); q.p([(x + 2, 172), (x + 14, 142), (x + 28, 172)], (90, 94, 98))
q.r(336, 150, 440, 162, (110, 114, 118), ray=3); q.r(336, 178, 428, 186, (110, 114, 118), ray=3); q.l([(344, 240), (430, 206)], (60, 62, 66), 6); q.r(424, 196, 442, 216, (110, 114, 118))
q = I("calendrier", 112, 160, BLANC); q.r(0, 0, 112, 74, (120, 158, 190)); q.p([(0, 74), (30, 30), (52, 56), (76, 22), (112, 74)], (70, 92, 104)); q.t(56, 88, "DÉCEMBRE", "pa", 16, ROUGE); [q.t(12 + (i % 7) * 15, 106 + (i // 7) * 12, str(i + 1), "sr", 9.5, NOIR) for i in range(31)]
# ---------- others ----------
q = I("stade", 512, 80, BLEU); q.r(4, 4, 508, 76, BLANC, 3); q.t(256, 42, "STADE DES TILLEULS · VAL-CENDRÉ", "pa", 34, BLANC, 490)
q = I("score", 256, 144, (22, 34, 28)); q.t(74, 26, "LOCAUX", "pa", 24, BLANC, 110); q.t(184, 26, "VISITEURS", "pa", 24, BLANC, 110); q.t(74, 86, "2", "mo", 84, (250, 190, 40)); q.t(184, 86, "2", "mo", 84, (250, 190, 40)); q.t(128, 132, "88ᵉ minute", "sa", 17, BLANC)
q = I("jeux", 256, 192, (246, 236, 206)); q.r(0, 0, 256, 44, (222, 96, 40)); q.t(128, 23, "SQUARE DES MÉSANGES", "pa", 27, BLANC, 244); [q.t(14, 64 + 24 * i, a, "sa", 18, NOIR, 230, "lm") for i, a in enumerate(("Jeux pour les 3 à 12 ans", "sous le regard d’un adulte.", "Chiens interdits, même gentils.", "Fermeture à la nuit.", "Ville de Val-Cendré"))]
q = I("refuge", 256, 128, BLANC); q.r(0, 0, 64, 128, BLEU); q.r(26, 34, 38, 94, BLANC); q.r(8, 58, 56, 70, BLANC); q.t(158, 36, "POINT D’ACCUEIL", "pa", 26, BLEU, 180); q.t(158, 70, "eau · soupe · couvertures", "sa", 18, NOIR, 180); q.t(158, 98, "présentez-vous à la tente 1", "sa", 15, NOIR, 180)
q = I("controle", 256, 96, BLANC); q.r(4, 4, 252, 92, ROUGE, 6); q.t(128, 36, "CONTRÔLE", "pa", 44, NOIR, 230); q.t(128, 72, "moteur coupé · papiers", "sa", 20, NOIR, 230)
q = I("avis", 176, 256, (238, 232, 214)); q.r(0, 0, 176, 36, ROUGE); q.t(88, 19, "AVIS À LA POPULATION", "pa", 17, BLANC, 168); [q.t(10, 54 + 19 * i, a, "sr", 13.5, NOIR, 158, "lm") for i, a in enumerate(("Le marché du samedi", "est suspendu jusqu’à", "nouvel ordre.", "L’eau est distribuée", "au lavoir de 8 h à 10 h.", "Les volets seront clos", "dès la nuit tombée.", "", "Le maire de Val-Cendré"))]; q.o(134, 226, 20, (120, 40, 60), 2)
q = I("chat", 176, 224, (244, 240, 228)); q.t(88, 24, "PERDU", "al", 30, ROUGE); q.r(24, 46, 152, 146, (150, 160, 150)); q.o(88, 106, 28, (222, 150, 70)); q.p([(64, 92), (68, 62), (84, 80)], (222, 150, 70)); q.p([(112, 92), (108, 62), (92, 80)], (222, 150, 70)); q.o(78, 102, 4, NOIR); q.o(98, 102, 4, NOIR); q.t(88, 166, "Biscotte, chat roux", "sa", 18, NOIR, 160); q.t(88, 190, "répond quand elle veut", "sr", 14, NOIR, 160)
for i, (a, b) in enumerate((("Pommes", "2,20 le kg"), ("Tomme", "18 le kg"), ("Choux", "1,50 pièce"), ("Miel", "9 le pot"), ("Œufs", "3 la douz."), ("Soupe", "gratuite"))): q = I(f"ardoise_{i}", 112, 72, (34, 38, 38)); q.r(0, 0, 112, 72, (130, 92, 56), 4); q.t(56, 27, a, "ye", 27, BLANC, 98); q.t(56, 52, b, "sa", 17, (250, 220, 120), 98)
q = I("pharmacie", 160, 160, (16, 92, 52)); q.r(58, 18, 102, 142, BLANC); q.r(18, 58, 142, 102, BLANC)
for n, a, b, fo, c, po in (("cafe", "Café de Blanchecombe", "bière · repas · chambres", (96, 30, 26), (240, 216, 150), "ol"), ("coiffeur", "Coiffure Maryse", "dames et messieurs", (44, 78, 88), (240, 232, 214), "ol"), ("tabac", "TABAC DU PORT", "journaux · timbres · appâts", (140, 28, 24), (244, 236, 214), "pa"), ("poissons", "LA MARÉE GRISE", "poissonnerie", (24, 66, 92), (226, 236, 236), "al"), ("velos", "Cycles Orvent", "vente et réparation", (226, 180, 60), (40, 40, 44), "ri")): q = I("ens_" + n, 400, 112, fo); q.r(5, 5, 395, 107, c, 3); q.t(200, 46, a, po, 50, c, 370); q.t(200, 86, b, "sa", 22, c, 370)
q = I("telephone", 128, 144, (232, 178, 40)); q.l([(38, 96), (44, 60), (64, 48), (86, 60), (90, 96)], NOIR, 0.1); q.d.arc((34 * K, 34 * K, 94 * K, 110 * K), 190, 350, fill=NOIR, width=13 * K); q.r(26, 62, 50, 82, NOIR, ray=5); q.r(78, 62, 102, 82, NOIR, ray=5); q.t(64, 122, "téléphone", "sa", 23, NOIR, 118)
q = I("immat_1", 192, 44, BLANC); q.t(96, 23, "VC 418 MT", "pa", 34, NOIR, 180); q = I("immat_2", 192, 44, BLANC); q.t(96, 23, "VC 073 RB", "pa", 34, NOIR, 180)
q = I("defense", 128, 160, (222, 200, 60)); q.p([(64, 14), (118, 106), (10, 106)], NOIR); q.p([(64, 32), (102, 98), (26, 98)], (222, 200, 60)); q.p([(70, 44), (50, 74), (63, 74), (56, 94), (80, 66), (66, 66)], NOIR); q.t(64, 134, "DANGER", "pa", 26, NOIR, 116)
# ---------- faces of the products of team O, for what stands on the shelves ----------
OB = "/tmp/claude-0/s/676820219990/scratchpad/v25/objets/images/"; PJ = json.load(open(OB + "produits.json")); PI = Image.open(OB + "produits.png").convert("RGB"); PZ = {}
for n in "lait jus_p cereales cereales_c chips chips_o biscuits gouter choco choco_l cafe the riz spag farine sucre croq_chien papier lessive javel".split():
    p = PJ["prod"][n]; x, y, w, h = [int(v * PI.size[i % 2]) for i, v in enumerate(p["front"])]; H_ = 104; W_ = max(24, round(H_ * p["w"] / p["h"])); q = I("pr_" + n, W_, H_, (0, 0, 0)); q.im = PI.crop((x, y, x + w, y + h)).resize((W_ * K, H_ * K), Image.LANCZOS); PZ[n] = [p["w"] / 100, p["d"] / 100, p["h"] / 100, 0]
for n in "eau eau_p soda_c soda_o soda_k canette canette_g tomates haricots huile confit_f".split():
    p = PJ["prod"][n]; x, y, w, h = [int(v * PI.size[i % 2]) for i, v in enumerate(p["wrap"])]; W_ = 128; H_ = max(20, round(W_ * h / w)); q = I("pr_" + n, W_, H_, (0, 0, 0)); q.im = PI.crop((x, y, x + w, y + h)).resize((W_ * K, H_ * K), Image.LANCZOS); PZ[n] = [p["w"] / 100, p["d"] / 100, p["h"] / 100, 1 if p["k"] == "conserve" else 2]
json.dump(PZ, open(D + "/outils/produits.json", "w"))
# ---------- laid on shelves ----------
N = 2048; at = Image.new("RGB", (N * K, N * K), (120, 116, 106)); x = y = h = 0; J = {}; aire = 0; M = 4
libres = [(0, 0, N)]                                        # sky line: (x, y, width)
def place(w, h):
    best = None
    for i in range(len(libres)):
        x0, _, _ = libres[i]; r, yy, j = w, 0, i
        while r > 0 and j < len(libres): yy = max(yy, libres[j][1]); r -= libres[j][2]; j += 1
        if r > 0 or yy + h > N: continue
        if best is None or (yy, x0) < best[:2]: best = (yy, x0, i)
    if best is None: return None
    yy, x0, i = best; new = [(x0, yy + h, w)]; r = w; j = i
    while r > 0: a, b, c = libres[j]; r -= c; j += 1
    if r < 0: a, b, c = libres[j - 1]; new.append((a + c + r, b, -r))
    libres[i:j] = new; return x0, yy
for n in sorted(L, key=lambda n: (-L[n].h, -L[n].w)):
    q = L[n]; p = place(q.w + M, q.h + M)
    if p is None: print("PLUS DE PLACE", n, q.w, q.h); continue
    e = 2 * K; big = Image.new("RGB", (q.w * K + 2 * e, q.h * K + 2 * e)); big.paste(q.im.resize(big.size), (0, 0)); big.paste(q.im, (e, e)); at.paste(big, (p[0] * K, p[1] * K)); J[n] = [round((p[0] + 2) / N, 6), round((p[1] + 2) / N, 6), round((p[0] + 2 + q.w) / N, 6), round((p[1] + 2 + q.h) / N, 6), q.w, q.h]; aire += q.w * q.h
a = np.asarray(at.resize((N, N), Image.LANCZOS)).astype(np.float32); rng = np.random.default_rng(4); g = lambda n, m=None: np.asarray(Image.fromarray((rng.random((n, m or n)) * 255).astype(np.uint8)).resize((N, N), Image.BICUBIC)).astype(np.float32)[..., None] / 255
a = a * (.90 + .14 * g(90)) * (.95 + .09 * g(700)); a = a * .97 + 5; Image.fromarray(np.clip(a, 0, 255).astype(np.uint8)).save(D + "/tex/dec_panneaux_col.webp", quality=92, method=5); json.dump(J, open(D + "/outils/panneaux.json", "w"), ensure_ascii=False); print(len(J), "images,", round(aire / N / N, 2), "plein, haut", max(b for _, b, _ in libres))
