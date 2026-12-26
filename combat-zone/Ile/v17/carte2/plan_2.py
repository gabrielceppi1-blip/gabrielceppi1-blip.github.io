"""The second map: MONTAMBRE, a valley between snowy mountains that opens on a bay. python plan_2.py <out folder> -> plan2.json
Metres, x east, y north, the water at 0. The first road is the ring."""
import json, math, os, random, sys
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from tailles_2 import SIZE, PRETES
OUT = sys.argv[1]; R = random.Random(12); cos, sin, rad = math.cos, math.sin, math.radians
P = dict(metres=True, half=448, nom="MONTAMBRE")
# The seventeen places: name, middle, reach.
P["lieux"] = [("PORT-MÉRAL", 150, -278, 70), ("ACIÉRIE CORVANNE", 285, -165, 72), ("BATTERIE DU CAP", 335, -345, 42), ("L’ANSE-GRISE", -82, -312, 48), ("CAMP VALTOUR", -292, -262, 110), ("SCIERIE DE BOIS-DORÉ", -272, -66, 56), ("LES TROIS-GRANGES", -148, -76, 52), ("VIADUC DES BRUMES", 0, -108, 60), ("CHAPELLE SAINT-ELME", -42, 66, 26), ("RIVEVERTE", -176, 78, 50), ("BARRAGE DE MALRIVE", -234, 236, 46), ("VIEUX-MALRIVE", -300, 312, 60), ("BLANCHECOMBE", -18, 340, 62), ("RADAR DU GRAND-DUC", 238, 322, 34), ("MANOIR DES HAUTBOIS", 124, 208, 36), ("CLERVALLON", 162, 66, 66), ("CARRIÈRE DE ROCHEGRISE", 338, 96, 54)]
# ---------- Water ----------
P["mer"] = [(-62, -470), (-54, -432), (-66, -398), (-54, -368), (-34, -352), (-30, -336), (-8, -330), (4, -320), (30, -318), (48, -308), (70, -306), (86, -303), (212, -303), (228, -314), (238, -338), (256, -348), (258, -376), (276, -400), (268, -430), (286, -470)]
P["lac"] = [(-34, 130), (-4, 122), (18, 130), (44, 122), (60, 98), (84, 88), (86, 62), (66, 46), (62, 22), (38, 14), (22, -2), (2, -2), (-14, -10), (-34, 2), (-54, -10), (-80, 0), (-90, 20), (-114, 26), (-126, 52), (-114, 72), (-126, 92), (-106, 110), (-84, 104), (-62, 120)]
P["ilot"] = [(-42, 66, 20), (22, 84, 7)]
P["riviere"] = [dict(l=13, p=[(-226, 226), (-206, 214), (-197, 194), (-176, 181), (-166, 160), (-146, 148), (-134, 126), (-108, 106)]), dict(l=14, p=[(-12, 4), (-4, -20), (-12, -46), (-30, -72), (-26, -104), (-6, -128), (-8, -156), (14, -180), (12, -206), (-6, -230), (-4, -254), (12, -276), (10, -300), (20, -330)])]
# ---------- Heights: the ground passes by these points; the last number says how rough it is (0 smooth, 1 wild) ----------
P["points"] = [(x, y, z, r) for x, y, z, r in (
 # edge of the map, from the south west, clockwise
 (-448, -448, 62, 1), (-448, -350, 66, 1), (-448, -250, 68, 1), (-448, -150, 74, 1), (-448, -50, 78, 1), (-448, 50, 84, 1), (-448, 150, 92, 1), (-448, 250, 100, 1), (-448, 350, 112, 1), (-448, 448, 120, 1), (-350, 448, 110, 1), (-250, 448, 104, 1), (-150, 448, 112, 1), (-50, 448, 112, 1), (50, 448, 118, 1), (150, 448, 128, 1), (250, 448, 130, 1), (350, 448, 126, 1), (448, 448, 118, 1), (448, 350, 122, 1), (448, 250, 114, 1), (448, 150, 104, 1), (448, 50, 92, 1), (448, -50, 82, 1), (448, -150, 72, 1), (448, -250, 62, 1), (448, -350, 48, 1), (448, -448, 36, 1), (350, -448, 32, .8), (300, -448, 24, .7),
 (-350, -448, 56, 1), (-250, -448, 48, 1), (-150, -448, 38, .9), (-90, -448, 24, .7), (-56, -448, 8, .3),
 # foot of the mountains
 (-412, -390, 40, .8), (-300, -385, 32, .7), (-200, -385, 28, .7), (-130, -375, 18, .5), (-418, -250, 40, .8), (-412, -170, 40, .8), (-392, -90, 38, .8), (-385, 0, 40, .8), (-378, 90, 48, .8), (-385, 180, 56, .9), (-410, 290, 58, .9), (-390, 400, 62, .9), (-300, 418, 52, .9), (-200, 415, 60, .9), (-110, 410, 70, .9), (0, 408, 74, .9), (90, 405, 84, .9), (160, 395, 100, 1), (330, 330, 98, 1), (372, 250, 82, .9), (392, 170, 74, .9), (410, 95, 72, .8), (385, 30, 56, .8), (372, -20, 44, .8), (392, -62, 42, .8), (378, -130, 32, .7), (372, -210, 24, .6), (392, -290, 34, .7), (385, -380, 34, .7),
 # places
 (100, -262, 3.4, 0), (150, -262, 3.4, 0), (205, -262, 3.4, 0), (285, -165, 9.5, 0), (250, -130, 9.5, 0), (320, -200, 9.5, 0), (330, -130, 10.5, 0), (240, -210, 8, 0), (335, -345, 27, .1), (318, -330, 26, .2), (300, -300, 19, .3), (268, -268, 9, .2), (-85, -315, 4.2, .1), (-60, -345, 3.2, .1), (-110, -290, 7, .2),
 (-300, -260, 14.5, 0), (-230, -215, 14.5, 0), (-370, -300, 15, 0), (-190, -230, 14, .1), (-350, -200, 17, .2), (-275, -66, 17, .1), (-235, -60, 16, .1), (-310, -90, 19, .2), (-300, -30, 22, .3), (-148, -70, 12.5, .1), (-175, -100, 14, .1), (-115, -80, 12, .1), (-150, -20, 12, .2),
 (-175, 78, 6.5, .1), (-150, 60, 4.8, .1), (-205, 60, 9.5, .1), (-160, 105, 7, .1), (-205, 262, 33, .3), (-268, 206, 32, .3), (-190, 240, 32, .5), (-240, 190, 30, .5), (-170, 200, 25, .4), (-200, 150, 21, .4), (-120, 170, 13, .2), (-172, 128, 12, .3), (-268, 272, 13, 0), (-300, 312, 15.5, 0), (-320, 345, 18, .1), (-262, 330, 17, .1),
 (-18, 335, 54, .1), (-55, 350, 56, .2), (20, 330, 54, .2), (-15, 300, 47, .3), (238, 322, 112, .1), (226, 316, 110, .3), (252, 330, 111, .3), (205, 300, 92, .8), (262, 292, 88, .8), (235, 278, 78, .8), (124, 208, 31, .1), (140, 190, 26, .2), (165, 230, 44, .6), (90, 240, 38, .4),
 (162, 66, 13, 0), (130, 95, 11.5, .1), (200, 80, 16, .1), (190, 40, 13.5, .1), (120, 50, 9.5, .1), (150, 20, 11, .1), (338, 96, 29, 0), (318, 80, 27, 0), (300, 118, 27, .1),
 # hills and valleys between them
 (-30, -108, 4.5, .1), (10, -108, 4.5, .1), (-78, -118, 21, .3), (-110, -138, 24, .4), (70, -100, 21, .3), (100, -128, 27, .4), (134, -165, 33, .5), (170, -205, 14, .3), (92, -200, 13, .3), (-60, -190, 25, .5), (-105, -205, 20, .4), (-30, -215, 8, .2), (40, -215, 6, .2), (30, -160, 5, .2), (-48, -160, 9, .3), (-30, -40, 5, .1), (30, -40, 6, .1), (-80, -40, 9, .2), (90, -30, 14, .3), (60, -62, 17, .3), (130, -30, 15, .3), (150, -88, 17.5, .1), (190, -60, 18, .3), (245, 10, 19, .3), (262, -45, 15, .2), (300, -62, 13, .1), (330, -62, 14, .2), (300, 20, 27, .5), (280, 60, 23, .4), (340, 160, 47, .5), (300, 170, 35, .4), (320, 210, 44, .5), (292, 240, 50, .5), (250, 170, 30, .5), (215, 130, 20, .3), (200, 180, 34, .6), (60, 175, 16, .3), (0, 180, 19, .3), (-50, 200, 27, .5), (-60, 150, 6, .1), (20, 145, 6, .1), (90, 150, 11, .2), (-20, 245, 35, .4), (50, 280, 46, .5), (-90, 270, 44, .7), (-130, 300, 46, .7), (-120, 235, 30, .5), (-170, 330, 40, .7), (100, 330, 62, .5), (150, 322, 75, .5), (190, 322, 92, .5), (120, 270, 56, .7),
 (-300, 110, 44, .7), (-330, 40, 40, .7), (-285, 160, 37, .5), (-250, 120, 20, .3), (-262, 30, 26, .5), (-225, 0, 17, .2), (-205, -130, 17, .1), (-150, -138, 18, .2), (-262, -130, 17.5, .1), (-318, -128, 18.5, .2), (-352, -128, 32, .7), (-140, -190, 17, .3), (-250, -170, 16, .1), (-175, -300, 17, .3), (-240, -345, 19, .4))]
# ---------- Roads ----------
ring = [(118, -236), (160, -222), (204, -190), (222, -146), (225, -97), (224, -50), (214, 6), (190, 44), (162, 74), (142, 110), (104, 142), (56, 152), (6, 156), (-48, 164), (-96, 176), (-126, 166), (-150, 142), (-172, 118), (-188, 88), (-196, 56), (-208, 14), (-222, -30), (-225, -80), (-219, -128), (-206, -172), (-178, -208), (-138, -238), (-94, -250), (-46, -250), (0, -252), (50, -246), (90, -242), (118, -236)]
ROADS = [("ring", ring, 0),
 ("lac", [(-222, -30), (-186, -48), (-150, -58), (-110, -52), (-70, -38), (-34, -34), (-6, -36), (34, -36), (82, -28), (128, -8), (166, 14), (190, 44)], 0),
 ("vallee", [(34, -36), (42, -76), (36, -116), (46, -160), (42, -204), (50, -246)], 0),
 ("granges", [(-150, -58), (-160, -98), (-152, -138), (-146, -186), (-138, -238)], 0),
 ("neiges", [(104, 142), (66, 178), (28, 196), (-14, 192), (-44, 206), (-40, 232), (-4, 240), (34, 240), (62, 256), (56, 284), (26, 300), (4, 318)], 0),
 ("barrage", [(-96, 176), (-112, 208), (-146, 240), (-180, 262), (-200, 262), (-234, 235), (-268, 208), (-286, 184), (-284, 152), (-256, 128), (-222, 112), (-188, 88)], 0),
 ("est", [(162, 74), (206, 94), (250, 110), (286, 122), (304, 160), (318, 202), (294, 240)], 0),
 ("douane", [(224, -50), (262, -24), (288, 30), (282, 80), (286, 122)], 0),
 ("cap", [(238, -250), (268, -268), (298, -298), (316, -330), (338, -350)], 0),
 # streets of the places
 ("port", [(118, -236), (104, -262), (150, -266), (206, -266), (238, -250), (238, -216), (204, -190)], 1),
 ("acierie", [(222, -146), (250, -122), (304, -118), (338, -142), (334, -196), (290, -218), (238, -216)], 1),
 ("anse", [(-94, -250), (-112, -284), (-100, -322), (-68, -330), (-56, -300), (-46, -250)], 1),
 ("camp", [(-178, -208), (-210, -196), (-246, -194), (-296, -208), (-336, -224), (-378, -246)], 1),
 ("scierie", [(-222, -30), (-262, -34), (-300, -58), (-296, -98), (-256, -102), (-225, -80)], 1),
 ("riveverte", [(-196, 56), (-162, 44), (-140, 62), (-146, 92), (-172, 118)], 1),
 ("neiges2", [(4, 318), (-30, 312), (-62, 326), (-66, 354), (-34, 368), (4, 358), (18, 336), (4, 318)], 1),
 ("bourg", [(190, 44), (222, 62), (206, 94)], 1), ("bourg2", [(162, 74), (120, 66), (112, 34), (128, -8)], 1), ("bourg3", [(120, 66), (108, 98), (142, 110)], 1), ("bourg4", [(142, 110), (168, 136), (204, 128), (224, 100)], 1),
 ("carriere", [(286, 122), (314, 108), (332, 96)], 1), ("manoir", [(66, 178), (92, 190), (112, 194)], 1)]
P["route"] = [r for _, r, _ in ROADS]; P["nom_route"] = [n for n, _, _ in ROADS]; P["rue"] = [k for _, _, k in ROADS]
# Paths: on foot or on a quad.
P["chemin"] = [[(18, 336), (60, 330), (104, 336), (150, 326), (188, 334), (224, 322)], [(294, 240), (262, 254), (292, 272), (258, 284), (276, 304), (250, 312)], [(-286, 184), (-300, 214), (-318, 246), (-308, 286), (-296, 318)], [(-300, 330), (-262, 352), (-218, 346), (-176, 342), (-130, 334), (-92, 344), (-62, 340)], [(-300, -58), (-332, -20), (-326, 36), (-300, 84), (-268, 112), (-256, 128)], [(-150, -58), (-140, -18), (-158, 16), (-162, 44)], [(36, -116), (70, -112), (102, -96)], [(-152, -138), (-118, -150), (-78, -140), (-52, -118), (-34, -80), (-34, -34)], [(338, -350), (306, -376), (296, -412)], [(-100, -322), (-140, -330), (-190, -318), (-216, -290)], [(-14, 192), (-30, 164)], [(190, 180), (172, 160), (168, 136)], [(118, -236), (128, -196), (140, -160), (150, -110)], [(102, -96), (150, -88), (225, -97)], [(332, 96), (356, 74), (372, 96), (366, 124), (346, 140), (322, 146), (304, 160)], [(112, 194), (100, 212), (116, 232), (150, 236), (178, 212), (190, 180)], [(-112, 208), (-150, 196), (-186, 214), (-204, 226)], [(-60, -46), (-70, -100), (-62, -160), (-94, -250)]]
P["rail"] = [(-424, -128), (-400, -128), (-370, -128), (-338, -128), (-300, -128), (-262, -130), (-219, -128), (-184, -134), (-152, -138), (-118, -134), (-90, -124), (-62, -112), (-32, -108), (0, -104), (32, -100), (62, -96), (100, -92), (140, -92), (182, -96), (225, -97), (262, -88), (298, -72), (334, -62), (366, -62), (396, -62), (424, -62)]
P["tunnel"] = [(-338, -128, 180), (334, -62, 0)]
P["viaduc"] = [(-62, -112), (62, -96)]
P["barrage"] = [(-200, 262), (-268, 208)]
P["bassin"] = [(-206, 272), (-262, 222), (-298, 236), (-340, 266), (-366, 316), (-346, 358), (-304, 372), (-262, 352), (-228, 322)]
P["piste"] = (-288, -274, 236, 17, 21.5)
# ---------- Flat places: x, y, half width, half depth, degrees, height, slope of the edge ----------
P["plats"] = [(-288, -274, 121, 11, 21.5, 14.5, 9), (-300, -245, 60, 24, 21.5, 14.5, 9), (150, -268, 62, 15, 0, 2.92, 6), (286, -166, 46, 46, 0, 9.5, 8), (358, -182, 13, 28, 0, 10.4, 7), (238, 321, 19, 16, 0, 111, 9), (158, 95, 16, 13, 29, 13.8, 8), (184, 109, 17, 11, -58, 15.0, 9), (250, 66, 23, 19, 18, 17.6, 9), (62, -14, 13, 11, 10, 11, 8), (-17, 389, 21, 10, 0, 58.6, 10), (46, 338, 8, 7, 0, 52.5, 7), (131, 207, 14, 12, 0, 31, 9), (-217, 74, 7, 18, 8, 13.4, 9), (-224, 32, 12, 7, -72, 14, 7), (-268, -68, 24, 18, 0, 17, 8), (150, -79, 24, 7, 2, 18.6, 7), (-20, 340, 20, 12, 0, 54, 9)]
P["carriere"] = (340, 96, 28, 28., 7., 12.)      # middle, reach of the floor, its height, height and depth of the steps
HP = [(-226, -252), (206, 262), (96, -166), (-318, 128), (300, -262)]; P["helis"] = HP; P["plats"] += [(x, y, 9, 9, 0, None, 7) for x, y in HP]
P["champs"] = [(-196, -76, 17, 24, 12), (-112, -96, 15, 20, -8), (-122, -22, 20, 13, 6), (-186, -160, 22, 16, 20), (-96, -186, 16, 20, 30), (92, 8, 15, 12, 20)]
P["dalles"] = [["bitume", -288, -274, 236, 17, 21.5], ["beton", -300, -246, 112, 44, 21.5], ["beton", 150, -268, 122, 27, 0], ["beton", 286, -166, 88, 88, 0], ["beton", 358, -182, 24, 54, 0], ["pave", 158, 95, 30, 25, 29], ["beton", 238, 321, 34, 28, 0], ["beton", 150, -79, 46, 12, 2], ["bitume", -268, -48, 40, 16, 0], ["bitume", 250, 47, 40, 12, 18], ["bitume", 62, -14, 25, 22, 10], ["pave", -20, 340, 34, 20, 0]]
# ---------- Woods: x, y, reach, kind (o golden, m mixed, s firs), how dense ----------
P["bois"] = [(-318, -40, 46, "o", 1), (-300, 40, 48, "o", 1), (-262, 80, 40, "o", .9), (-232, -112, 26, "o", .8), (-330, -160, 40, "o", .9), (-246, -20, 26, "o", .8), (-190, 10, 30, "o", .8), (-120, 14, 26, "o", .6), (-78, -20, 22, "o", .5), (0, 150, 30, "o", .7), (72, 128, 24, "o", .7), (108, 190, 34, "o", .9), (170, 170, 34, "o", .9), (40, 215, 30, "m", .9), (-70, 190, 36, "o", .9), (-60, -200, 36, "o", 1), (-100, -140, 24, "o", .8), (134, -165, 40, "o", 1), (78, -84, 30, "o", .8), (60, -190, 22, "o", .6), (104, -60, 24, "o", .7), (170, -40, 34, "m", .8), (250, 20, 28, "o", .8), (238, 150, 36, "o", .8), (-180, -290, 40, "o", 1), (-250, -330, 46, "m", 1), (-140, -330, 30, "m", .8),
 (-130, 280, 50, "s", 1), (-190, 310, 36, "s", 1), (-60, 268, 36, "s", 1), (80, 310, 40, "s", .9), (20, 268, 26, "s", .8), (130, 268, 42, "s", 1), (190, 280, 34, "s", 1), (250, 270, 34, "s", .8), (330, 250, 44, "s", 1), (300, 190, 26, "s", .7), (380, 190, 40, "s", .8), (360, 20, 46, "s", 1), (320, -20, 30, "s", .8), (390, -110, 44, "s", 1), (380, -240, 44, "s", 1), (330, -262, 36, "m", 1), (380, -330, 40, "s", .9), (-380, 60, 46, "s", 1), (-340, 140, 44, "s", 1), (-380, 220, 44, "s", 1), (-400, -40, 40, "s", 1), (-400, -130, 34, "s", 1), (-410, -230, 34, "s", 1), (-390, -340, 44, "s", 1), (-310, -370, 46, "s", 1), (-200, -380, 46, "s", .9), (-110, -400, 34, "s", .8), (-380, 330, 40, "s", .9), (-340, 400, 40, "s", .8), (-230, 400, 44, "s", .9), (-120, 380, 36, "s", .7), (-260, 170, 30, "m", .9), (-190, 230, 24, "s", .7), (-420, 130, 36, "s", .8), (60, 370, 30, "s", .6), (150, 360, 36, "s", .7), (420, -20, 36, "s", .8), (410, -180, 36, "s", .8), (330, -410, 34, "m", .8), (240, -300, 18, "m", .5), (-60, 220, 24, "m", .7), (210, -10, 20, "m", .6), (300, 60, 22, "s", .6)]
# ---------- What was measured on the ground without its houses ----------
H0 = np.load(OUT + "/hauteur0.npy") if os.path.exists(OUT + "/hauteur0.npy") else None
from PIL import Image, ImageDraw
def champ(L):
    """Metres to a set of lines, on the whole map, half a metre near."""
    from scipy.ndimage import distance_transform_edt as edt
    im = Image.new("L", (1794, 1794)); d = ImageDraw.Draw(im); [d.line([((x + 448.5) * 2, (448.5 - y) * 2) for x, y in l], fill=255, width=1) for l in L]; return edt(np.asarray(im) < 127) / 2
def hz(x, y): return float(H0[min(max(int(round(448 - y)), 0), 896), min(max(int(round(x + 448)), 0), 896)]) if H0 is not None else 5.
def smooth(p, step=1.):
    q, n = [], len(p)
    for i in range(n - 1):
        a, b, c, d = [np.array(p[min(max(k, 0), n - 1)], float) for k in (i - 1, i, i + 1, i + 2)]
        for t in np.linspace(0, 1, 12, endpoint=False): q.append(.5 * (2 * b + (c - a) * t + (2 * a - 5 * b + 4 * c - d) * t * t + (-a + 3 * b - 3 * c + d) * t ** 3))
    q.append(np.array(p[-1], float)); q = np.array(q); s = np.r_[0, np.cumsum(np.hypot(*np.diff(q, axis=0).T))]; u = np.arange(0, s[-1], step); return np.c_[np.interp(u, s, q[:, 0]), np.interp(u, s, q[:, 1])]
roads = [smooth(r) for r in P["route"]]; ALL = np.vstack(roads); RAIL = smooth(P["rail"]); PATHS = np.vstack([smooth(r) for r in P["chemin"]])
def corners(x, y, k, a, g=0): W, L = SIZE[k]; c, s = cos(rad(a)), sin(rad(a)); return [np.array((x + u * c - v * s, y + u * s + v * c)) for u, v in ((-W / 2 - g, -L / 2 - g), (W / 2 + g, -L / 2 - g), (W / 2 + g, L / 2 + g), (-W / 2 - g, L / 2 + g))]
def edge(x, y, k, a): c = corners(x, y, k, a); return np.array([c[i] * (1 - t) + c[(i + 1) % 4] * t for i in range(4) for t in (0, .25, .5, .75)])
def hit(p, q):
    for r in (p, q):
        for i in range(2):
            n = r[i + 1] - r[i]; n = np.array((-n[1], n[0])); a, b = [v @ n for v in p], [v @ n for v in q]
            if max(a) < min(b) or max(b) < min(a): return False
    return True
B, box, MID = [], [], []; KEEP = [(x, y, 12.5) for x, y in HP]
DROAD, DRAIL, DPATH = champ(roads), champ([RAIL]), champ([smooth(r) for r in P["chemin"]])
def far(F, p): return float(F[min(max(int((448.5 - p[1]) * 2), 0), 1793), min(max(int((p[0] + 448.5) * 2), 0), 1793)])
def why(x, y, k, a, gap=1., road=5.4, slope=4.4):
    e = edge(x, y, k, a); z = [hz(*p) for p in e]
    if min(z) < .9 and k not in ("bunker",): return "eau"
    if min(far(DROAD, p) for p in e) < road: return "route"
    if min(far(DRAIL, p) for p in e) < 6: return "voie"
    if min(far(DPATH, p) for p in e) < 2.2: return "chemin"
    if any(math.hypot(x - u, y - v) < r + max(SIZE[k]) * .5 for u, v, r in KEEP): return "helico"
    q = corners(x, y, k, a, gap); R0 = max(SIZE[k]) * .75
    if any(hit(q, b) for b, (u, v, r) in zip(box, MID) if math.hypot(x - u, y - v) < R0 + r + gap): return "maison"
    if max(z) - min(z) > slope: return "pente"
    c = np.array((x, y))      # no road goes through the middle of it
    return "route" if min(SIZE[k]) > 8 and far(DROAD, c) < min(SIZE[k]) / 2 + road else ""
def pose(k, x, y, a=None, reach=15, gap=1.5, slope=4.4, road=5.4):
    """One building wanted here, turned like this (None: its front looks at the nearest road); it steps aside if it has to."""
    best = None
    for r in np.arange(0, reach + .1, 1.):
        if best and best[0] < r * .8: break
        for i in range(max(1, int(r * 5))):
            t = 2 * math.pi * i / max(1, int(r * 5)); u, v = x + r * cos(t), y + r * sin(t)
            if a is None: j = np.hypot(*(ALL - (u, v)).T).argmin(); b = math.degrees(math.atan2(ALL[j][0] - u, -(ALL[j][1] - v)))
            else: b = a
            if why(u, v, k, b, gap, road, slope=slope): continue
            z = [hz(*p) for p in edge(u, v, k, b)]; s = r + 2.2 * (max(z) - min(z))
            if best is None or s < best[0]: best = (s, u, v, b)
    if not best: print("PAS DE PLACE", k, x, y, why(x, y, k, a or 0, gap, road, slope=slope)); return
    B.append([k, round(best[1], 2), round(best[2], 2), round(best[3], 1)]); box.append(corners(*best[1:3], k, best[3], .8)); MID.append((best[1], best[2], max(SIZE[k]) * .75))
def fixe(k, x, y, a): B.append([k, x, y, a]); box.append(corners(x, y, k, a, .8)); MID.append((x, y, max(SIZE[k]) * .75))
def groupe(t):
    for q in t.split(";"):
        q = q.split()
        if q: pose(q[0], float(q[1]), float(q[2]), None if len(q) < 4 or q[3] == "r" else float(q[3]), float(q[4]) if len(q) > 4 else 14)
# The great works first: they do not move.
fixe("digue", -234, 235, round(math.degrees(math.atan2(262 - 208, -200 + 268)), 2)); fixe("viaduc", 0, -104, round(math.degrees(math.atan2(16, 124)), 2))
C0 = np.array((-288., -274.)); at_ = lambda t, d: (round(float(C0[0] + t * cos(rad(21.5)) - d * sin(rad(21.5))), 1), round(float(C0[1] + t * sin(rad(21.5)) + d * cos(rad(21.5))), 1))
for k, t, d, a in (("hangar", -52, 38, 21.5), ("hangar", -14, 38, 21.5), ("controle", 16, 30, 21.5), ("caserne", 38, 38, 21.5), ("baraque", 66, 40, 21.5)): fixe(k, *at_(t, d), a)
fixe("hall_acier", 290, -148, 0); fixe("usine", 292, -186, 0); fixe("manufacture", 254, -172, 90); fixe("cheminee", 322, -168, 0); fixe("cheminee", 322, -158, 0)
for y in (-198, -183, -168): fixe("citerne", 358, y, 0)
for i in range(4): fixe("silo", 262 + 6.4 * i, -128.5, 0)
fixe("poste_radar", 246, 325, 0); fixe("gare_haute", 224, 318, -96.3); fixe("antenne", 230, 331, 0); fixe("eglise_ruine", -42, 66, 25) if False else fixe("chapelle_lierre", -42, 66, 25)
fixe("eglise", 158, 106, 200) if False else None
fixe("eglise", 184, 109, -58); fixe("mairie", 134, 90, 119); fixe("centre", 250, 72, 18); fixe("station", 62, -13, 190); fixe("maison_sana", -17, 389, 0); fixe("gare_basse", 46, 338, 96.3); fixe("manoir", 131, 208, -30); fixe("maison_motel", -219, 74, 98); fixe("vieille_station", -226, 31, 108)
j_ = np.hypot(*(roads[7] - (262, -24)).T).argmin(); t_ = roads[7][j_ + 3] - roads[7][j_ - 3]; fixe("halle_peage", *[round(float(v), 2) for v in roads[7][j_]], round(math.degrees(math.atan2(t_[1], t_[0])) - 90, 1))      # the road goes through it
groupe("""
 entrepot 138 -248 0; entrepot 172 -244 0; depot 206 -236 0; prefa_double 98 -250 90; controle 224 -286 0; cabane_tole 92 -276 90; garage 78 -262 90; commerce 66 -272 r; maison_bourg 58 -290 r; epicerie 42 -272 r; baraque 104 -216 r;
 depot 270 -238 r; entrepot 322 -232 r 24; prefa_double 250 -146 0; garage 204 -160 r 20; baraque 300 -100 180; entrepot 344 -104 r 24; prefa 316 -132 90; etage 234 -186 r;
 bunker 316 -352 -70; bunker 326 -378 -60 24; bunker 352 -330 -100; phare 304 -398 0 20; prefa 350 -352 r; baraque 326 -312 r; guet 362 -352 0;
 baraque_bois -116 -306 r; maison_bardage -88 -304 r; cabanon -76 -346 r; maison_basse -112 -334 r; cabane -40 -300 r; chapelle -76 -284 r; chalet -46 -318 r; auvent -58 -344 180; cabane -34 -284 r; epicerie -120 -268 r; maison -70 -266 r;
 baraque -262 -178 r; baraque -300 -188 r; caserne -330 -204 r; prefa_double -232 -178 r; tente -360 -222 r; tente -372 -232 r; mirador -396 -300 21; mirador -186 -250 21; entrepot -356 -206 r; bunker -396 -262 r 26;
 halle_scierie -272 -72 0; grange_atelier -246 -76 90; maison_rondins -314 -36 r; cabane -300 -84 r; auvent -290 -52 0; maison -238 -10 r; cabane_tole -246 -116 r; baraque_bois -318 -86 r;
 grange_verte -168 -68 r; grange_atelier -176 -92 r; vieille_ferme -140 -90 r; ferme_blanche -134 -72 r; longere -166 -116 r; chateau_eau -128 -106 0; serre -190 -58 r; eolienne -120 -58 0; grange_verte -136 -122 r; etage -112 -36 r;
 maison_bardage -178 98 r; villa -160 76 r; maison_verte -160 56 r; epicerie -206 108 r 24; chalet -182 60 r; maison_bardage -126 74 r; etage -158 108 r; maison_bourg -174 34 r; maison_basse -146 34 r; garage -216 128 r 20; chapelle -188 134 r; maison -130 92 r;
 controle -164 276 r; guet -164 246 0; cabane -306 176 r; maison -262 146 r; chalet -270 108 r 20; prefa -186 246 r; prefa_double -192 282 r;
 eglise_creuse -306 300 30; maison_ruine -282 296 60; maison_eventree -288 326 200; maison_ruine -326 316 100; maison_brulee -316 340 20; maison_ruine -268 330 -30; maison_brulee -270 274 40;
 chalet -78 342 r; chalet -76 318 r; maison_rondins -46 336 r; villa -4 336 r; maison_rondins 34 360 r 20; chalet 26 380 r 20; chapelle -52 300 r 20; epicerie -16 296 r 20; maison 40 316 r; maison_rondins -84 368 r; cabanon 58 366 r 24; cabane -108 326 r 26; cabanon 98 312 r 22; cabane 156 350 r 26; cabanon 196 296 r 24; maison_bardage -30 352 r; chalet 18 284 r 20; isba 76 276 r; chalet -58 384 r 20; etage -30 323 r;
 maison_rondins -176 356 0 20; cabane -160 326 0 20; prefa 252 311 90; bunker 118 262 r 34;
 grange_atelier 92 224 r 20; serre 152 206 r 20; maison_verte 78 200 r 20; ferme_blanche 48 168 r;
  immeuble_pierre 191 73.6 204.4 6; commerce_cafe 148 60 r; immeuble_angle 172 46 r;  etage 200 38 r; residence 180 28 r; garage 246 124 r; maison_bourg 150 126 r; etage 122 104 r; residence 98 84 r; maison_bourg 134 48 r; commerce 104 58 r; etage 128 20 r; maison 142 6 r; immeuble 216 144 r; maison 96 28 r; maison_bourg 190 142 r; residence 168 150 r; maison 108 118 r; mairie_ecole 154 26 r 20; maison_basse 84 116 r; residence 216 48 r; immeuble 132 128 r; maison_basse 222 134 r; etage 110 40 r;
 prefa 276 -8 r; bunker 302 6 r 30; maison_brulee 246 -10 r;
 longere 150 -72 182; depot 114 -68 182 20; prefa 176 -80 182; maison_bourg 196 -76 r 20; cabane 86 -76 r;
 concasseur 352 84 100; prefa_double 312 122 r; cabane_tole 320 84 r; bricole 298 96 r 20; chantier 262 142 r 24;
 minoterie 63 -184 90; maison_bois 66 -156 r; cabanon 62 -214 r; maison_ruine 24 -232 r; guet 134 -166 0; guet -62 -192 30; cabane -78 -214 r; vieille_ferme 82 -214 r; grange_verte 66 -230 r; ferme_blanche 154 -196 r 20;
 maison_bois -330 14 90 20; cabane -308 76 90 20; guet -292 100 30; bunker -380 -172 0 34; maison_brulee -180 -282 0 20; cabanon -214 -306 0 20; maison_rondins -130 -338 0 20;
 tente -20 146 r 20; tente 34 142 r 20; bricole 26 176 r 24; cabanon -72 150 r; etage -96 150 r; kiosque -34 146 0; maison_rondins -58 186 r; chalet -28 214 r; maison 12 218 r; villa 34 262 r; baraque_bois -70 236 r;
 maison_bardage 96 -10 r; longere -60 -56 r; maison_verte -38 -14 r; vieille_ferme 98 -42 r; maison 20 -56 r; cabanon -90 -62 r;
 chalet 236 176 r 24; chalet 262 170 r 24; maison_rondins 288 178 r 24; maison_rondins 330 222 r 34; cabane 276 250 r 24; etage 232 158 r;
 bunker 364 -252 0 30; maison_bois 276 -292 r 24; cabanon 330 -276 r 24; tente 346 -238 r 24; villa 256 -288 r 20; manoir -196 -106 r 24; chantier 246 -62 r 24; maison_brulee 236 -120 r; maison_ruine 196 -130 r 20; cabane 176 -160 r 24; cabanon 118 -128 0 24; tente 26 -140 r 20; auvent 20 -92 r 20; maison -196 -190 r; ferme_blanche -156 -214 r; etage -150 -264 r 20; etage -20 -268 r;  baraque_bois -20 -234 r; maison 104 -188 r 24; serre -128 -186 r 20;
 cabanon -296 -318 r 24; guet -254 -318 0 20; cabane 208 240 r 34; maison_bois 354 -22 r 30; maison_rondins -354 238 90 30; cabane -84 -132 r 20; cabane -238 390 r 30; cabanon -306 -354 r 30; maison_ruine -254 -388 r 34; guet -344 -384 0 34; bunker -204 -392 0 34; cabane -392 206 90 34; guet -394 120 0 34; cabane -390 -62 90 34; cabanon 390 -114 -90 34; cabane 396 -28 -90 34; maison_rondins 142 346 r 30; cabane 336 294 r 34; guet 384 326 0 34; cabane 262 388 180 34; cabane -330 392 r 34; maison_bois -110 392 180 34; cabane 398 226 -90 34; guet 62 392 0 34; cabane 118 392 180 34; maison_brulee 40 -40 r 20; cabane 214 -14 r 20; maison_bois 178 214 r 30; cabane -340 -180 r 24; guet 214 -248 0 20""")
P["batiments"] = B; from collections import Counter; print(len(B), "batiments", len({b[0] for b in B}), "sortes")
json.dump(P, open(OUT + "/plan2.json", "w"), ensure_ascii=False)
print("plan", len(P["points"]), "points", len(P["route"]), "routes")
