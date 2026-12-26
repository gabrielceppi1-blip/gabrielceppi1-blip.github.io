"""The six modern weapons, of our own design. +Y is the muzzle, the grip is near the origin."""
import math
import bpy
from outils import box, material, rod, side, tube


class Paints:
    def __init__(self):
        self.metal = material("Acier noir", "2a2b2e", .42, 0, wear=.0016, dirt=.10, scale=40)
        self.steel = material("Acier brut", "5a5c60", .35, 0, wear=.0016, dirt=.18, scale=40)
        self.black = material("Polymere", "1b1c1e", .7, 0, wear=.0012, dirt=.10, scale=60)
        self.tan = material("Sable mat", "80694b", .7, 0, wear=.0016, dirt=.22, scale=40)
        self.olive = material("Olive", "4a4d38", .7, 0, wear=.0016, dirt=.22, scale=40)
        self.wood = material("Bois", "6b3d1e", .55, 0, wear=.0014, dirt=.3, scale=60)
        self.rubber = material("Caoutchouc", "111112", .9, 0, dirt=.12, scale=60)
        self.brass = material("Laiton", "a07a32", .4, 0, dirt=.2, scale=60)
        self.glass = material("Verre", "24505e", .1, 0, dirt=0)


def rail(y0, y1, z, p, root, width=.021):
    box("Rail", (0, (y0 + y1) / 2, z), (width * .8, y1 - y0, .006), p.metal, root, 0)
    n = int((y1 - y0) / .0205)
    for i in range(n):
        box("Dent", (0, y0 + .010 + i * .0205, z + .0052), (width, .0105, .005), p.metal, root, .0008)


def grip(y, z, p, root, paint, width=.030, high=.105, lean=.040):
    side("Poignee", [(y + .024, z), (y - .026, z), (y - .030, z - .02), (y - .026 - lean, z - high), (y - .016 - lean, z - high - .010),
                     (y + .020 - lean, z - high - .006), (y + .014 - lean * .4, z - high * .5), (y + .020, z - .022)], width, paint, root, bevel=.006)
    for i in range(5):
        k = .25 + i * .13
        yy, zz = y - lean * k, z - high * k
        box("Relief", (0, yy - .004, zz), (width + .0014, .034, .005), p.rubber, root, .0008, (.35, 0, 0))


def trigger(y, z, p, root):
    side("Pontet", [(y + .036, z), (y + .042, z), (y + .036, z - .036), (y - .022, z - .036), (y - .034, z), (y - .028, z), (y - .019, z - .031), (y + .032, z - .031)], .011, p.black, root, bevel=.001)
    side("Detente", [(y + .008, z + .004), (y + .015, z + .004), (y + .011, z - .012), (y + .014, z - .024), (y + .008, z - .025), (y + .003, z - .012)], .006, p.metal, root, bevel=.0008)


def pins(points, x, p, root, radius=.0035):
    for y, z in points:
        for s in (-1, 1):
            rod("Goupille", (s * x * .8, y, z), (s * (x + .0012), y, z), radius, p.steel, root, 8, 0)


def magazine(y, z, long, bend, width, thick, paint, p, root):
    curve = [(y + bend * t * t, z - long * t) for t in (0, .25, .5, .75, 1)]
    front = [(a + width / 2, b + bend * .10) for a, b in curve]
    back = [(a - width / 2, b - bend * .05) for a, b in curve]
    side("Chargeur", front + back[::-1], thick, paint, root, bevel=.003)
    for i in range(1, 5):
        a, b = curve[i]
        box("Nervure", (0, a - .002, b + long * .09), (thick + .002, width * .72, .005), paint, root, .0008, (bend * 1.4 * i / 5, 0, 0))
    a, b = curve[-1]
    box("Talon", (0, a, b - .003), (thick + .005, width + .008, .011), p.black, root, .002, (bend * 1.6, 0, 0))


def muzzle(y, z, p, root, radius=.0125, long=.055):
    rod("Frein", (0, y, z), (0, y + long, z), radius, p.metal, root, 14, .0015)
    for i in range(3):
        for s in (-1, 1):
            box("Event", (s * radius * .88, y + long * (.35 + i * .2), z), (.004, long * .09, radius * 1.1), p.rubber, root, 0)
    rod("Bouche", (0, y + long - .001, z), (0, y + long + .0006, z), radius * .5, p.rubber, root, 12, 0)


def red_dot(y, z, p, root):
    """Open reflex sight: you look through the frame."""
    box("Embase", (0, y, z + .006), (.028, .058, .012), p.metal, root, .002)
    for s in (-1, 1):
        side("Montant", [(y - .010, z + .010), (y + .028, z + .010), (y + .028, z + .046), (y + .016, z + .050), (y + .006, z + .044)], .0045, p.metal, root, s * .0165, .0012)
    box("Toit", (0, y + .020, z + .0495), (.0370, .015, .004), p.metal, root, .0012)
    box("Emetteur", (0, y - .016, z + .015), (.018, .016, .009), p.metal, root, .002)
    rod("Molette", (.014, y - .012, z + .009), (.0205, y - .012, z + .009), .006, p.black, root, 12, .0008)


def scope(y, z, p, root, long=.30, lens=.027):
    rod("Tube", (0, y - long * .5, z), (0, y + long * .5, z), .0155, p.metal, root, 20, .001)
    tube("Objectif", [((0, y + long * .28, z), .0155, .0155, (0, 1, 0)), ((0, y + long * .36, z), lens, lens, (0, 1, 0)), ((0, y + long * .62, z), lens, lens, (0, 1, 0))], p.metal, root, 24, .001)
    tube("Oculaire", [((0, y - long * .30, z), .0155, .0155, (0, 1, 0)), ((0, y - long * .36, z), .021, .021, (0, 1, 0)), ((0, y - long * .55, z), .021, .021, (0, 1, 0))], p.metal, root, 24, .001)
    rod("Lentille", (0, y + long * .615, z), (0, y + long * .622, z), lens * .88, p.glass, root, 24, 0)
    rod("Lentille", (0, y - long * .555, z), (0, y - long * .548, z), .018, p.glass, root, 24, 0)
    rod("Tourelle", (0, y, z), (0, y, z + .032), .012, p.metal, root, 16, .001)
    rod("Tourelle", (0, y, z), (.032, y, z), .012, p.metal, root, 16, .001)
    for d in (-.09, .09):
        box("Collier", (0, y + d, z - .010), (.036, .018, .034), p.black, root, .003)


def iron(y0, y1, z, p, root, high=.026):
    side("Guidon", [(y1 - .010, z), (y1 + .010, z), (y1 + .003, z + high), (y1 - .003, z + high)], .004, p.metal, root, bevel=.0006)
    for s in (-1, 1):
        side("Oreille", [(y1 - .010, z), (y1 + .010, z), (y1 + .006, z + high + .003), (y1 - .006, z + high + .003)], .003, p.metal, root, s * .010, .0006)
        side("Hausse", [(y0 - .008, z), (y0 + .010, z), (y0 + .006, z + high + .001), (y0 - .003, z + high + .001)], .006, p.metal, root, s * .0075, .0006)


def stock_adjustable(y, z, p, root, paint, long=.20):
    rod("Tube", (0, y, z), (0, y - long * .75, z), .0135, p.metal, root, 16, .001)
    side("Crosse", [(y - long * .32, z + .018), (y - long * .95, z + .020), (y - long, z + .014), (y - long, z - .105), (y - long * .93, z - .110), (y - long * .80, z - .060), (y - long * .42, z - .020)], .034, paint, root, bevel=.005)
    side("Creux", [(y - long * .60, z - .022), (y - long * .90, z - .022), (y - long * .90, z - .066)], .0355, p.black, root, bevel=.001)
    side("Talonnette", [(y - long * .985, z + .022), (y - long * 1.05, z + .018), (y - long * 1.05, z - .112), (y - long * .985, z - .114)], .035, p.rubber, root, bevel=.004)


def start(name):
    root = bpy.data.objects.new(name, None)
    bpy.context.collection.objects.link(root)
    return root, Paints()


def pistolet():
    root, p = start("brume9")
    side("Glissiere", [(-.062, .012), (-.064, .036), (-.058, .043), (.128, .043), (.134, .038), (.134, .012)], .026, p.metal, root, bevel=.003)
    for i in range(6):
        box("Strie", (0, -.054 + i * .0062, .027), (.0272, .0026, .024), p.black, root, 0, (.18, 0, 0))
        box("Strie", (0, .098 + i * .0062, .027), (.0272, .0026, .024), p.black, root, 0, (.18, 0, 0))
    box("Fenetre", (.0118, .042, .036), (.006, .042, .014), p.steel, root, .001)
    side("Carcasse", [(-.058, .012), (.128, .012), (.128, -.006), (.066, -.012), (.050, -.012), (-.030, -.014), (-.066, .004)], .025, p.black, root, bevel=.003)
    rail(.070, .124, -.010, p, root, .018)
    grip(-.030, -.004, p, root, p.black, .029, .108, .030)
    trigger(.026, -.010, p, root)
    box("Talon", (0, -.063, -.120), (.027, .052, .010), p.metal, root, .003, (.22, 0, 0))
    rod("Canon", (0, .130, .028), (0, .139, .028), .0078, p.steel, root, 16, .001)
    rod("Bouche", (0, .1385, .028), (0, .1395, .028), .0046, p.rubber, root, 12, 0)
    iron(-.048, .122, .042, p, root, .008)
    pins([(-.018, .002), (.046, -.002)], .0125, p, root, .003)
    return root


def fusil():
    root, p = start("braise71")
    skin = p.tan
    side("Boitier haut", [(-.110, .010), (-.112, .044), (-.100, .056), (.150, .056), (.160, .046), (.160, .010)], .040, p.metal, root, bevel=.004)
    side("Boitier bas", [(-.110, .012), (.160, .012), (.150, -.018), (.044, -.022), (.020, -.012), (-.085, -.012), (-.110, .000)], .034, p.metal, root, bevel=.003)
    side("Puits", [(.040, .000), (.126, .000), (.128, -.050), (.040, -.056)], .032, p.metal, root, bevel=.003)
    box("Fenetre", (.0196, .070, .036), (.003, .070, .020), p.black, root, .001)
    box("Culasse", (.0204, .074, .036), (.0024, .054, .012), p.steel, root, .0008)
    box("Deflecteur", (.022, .024, .036), (.010, .014, .018), p.metal, root, .003)
    rod("Aide", (.018, .000, .040), (.030, -.018, .040), .0075, p.metal, root, 12, .001)
    box("Armement", (0, -.112, .050), (.052, .018, .009), p.black, root, .002)
    rod("Selecteur", (-.016, -.052, .000), (-.021, -.052, .000), .006, p.black, root, 12, .0008)
    pins([(-.030, .002), (.004, .002), (-.096, .006), (.146, .000)], .017, p, root)
    grip(-.052, -.010, p, root, skin)
    trigger(.006, -.014, p, root)
    magazine(.084, -.040, .150, .032, .062, .023, skin, p, root)
    side("Garde main", [(.158, .056), (.158, .004), (.170, -.004), (.415, .000), (.422, .010), (.422, .050), (.415, .056)], .042, skin, root, bevel=.006)
    for i in range(7):
        for s in (-1, 1):
            box("Fente", (s * .0202, .186 + i * .034, .028), (.0035, .022, .009), p.rubber, root, .0014)
            box("Fente", (s * .0202, .186 + i * .034, .012), (.0035, .022, .005), p.rubber, root, .001)
    rail(-.098, .412, .058, p, root)
    rod("Canon", (0, .420, .030), (0, .520, .030), .0088, p.metal, root, 16, 0)
    rod("Bloc gaz", (0, .438, .030), (0, .460, .030), .0125, p.metal, root, 12, .001)
    muzzle(.505, .030, p, root)
    stock_adjustable(-.112, .034, p, root, skin)
    red_dot(.040, .064, p, root)
    iron(-.080, .392, .064, p, root, .012)
    side("Poignee avant", [(.270, .000), (.306, .000), (.300, -.020), (.292, -.078), (.264, -.080), (.268, -.030)], .025, p.black, root, bevel=.005)
    box("Boitier laser", (-.028, .360, .032), (.018, .060, .020), p.black, root, .003)
    rod("Lampe", (.030, .330, .030), (.030, .400, .030), .0115, p.black, root, 16, .001)
    rod("Verre", (.030, .399, .030), (.030, .4006, .030), .0095, p.glass, root, 16, 0)
    return root


def lourd():
    root, p = start("titan762")
    side("Boitier", [(-.130, -.012), (-.130, .030), (-.118, .046), (.120, .046), (.150, .034), (.150, -.012)], .036, p.metal, root, bevel=.003)
    side("Capot", [(-.122, .036), (-.116, .058), (-.100, .064), (.070, .064), (.082, .050), (.082, .036)], .034, p.metal, root, bevel=.006)
    for i in range(4):
        box("Nervure", (0, -.080 + i * .040, .060), (.0355, .006, .010), p.metal, root, .002)
    box("Fenetre", (.0172, .052, .028), (.003, .066, .018), p.black, root, .001)
    rod("Levier", (.016, .058, .030), (.040, .062, .032), .0042, p.steel, root, 10, .001)
    side("Selecteur", [(-.060, .010), (.030, .014), (.030, .008), (-.066, -.004)], .003, p.steel, root, .0198, .0008)
    grip(-.062, -.010, p, root, p.wood, .028, .098, .038)
    trigger(-.004, -.012, p, root)
    magazine(.078, -.010, .205, .092, .070, .026, p.metal, p, root)
    side("Bois bas", [(.148, .018), (.148, -.016), (.170, -.026), (.330, -.018), (.344, -.004), (.344, .018)], .044, p.wood, root, bevel=.008)
    side("Bois haut", [(.160, .026), (.164, .052), (.330, .050), (.336, .026)], .034, p.wood, root, bevel=.008)
    rod("Canon", (0, .340, .010), (0, .545, .010), .0088, p.metal, root, 16, 0)
    rod("Gaz", (0, .330, .036), (0, .420, .036), .0095, p.metal, root, 14, .001)
    side("Bloc gaz", [(.402, .000), (.430, .000), (.430, .030), (.412, .046), (.402, .044)], .020, p.metal, root, bevel=.002)
    side("Guidon", [(.488, .006), (.512, .006), (.508, .060), (.496, .060)], .010, p.metal, root, bevel=.0015)
    for s in (-1, 1):
        side("Oreille", [(.492, .044), (.508, .044), (.506, .072), (.496, .072)], .003, p.metal, root, s * .009, .0008)
    muzzle(.535, .010, p, root, .0135, .048)
    side("Hausse", [(.096, .046), (.150, .036), (.150, .050), (.100, .064)], .018, p.metal, root, bevel=.0015)
    side("Crosse", [(-.128, .030), (-.160, .030), (-.345, .012), (-.352, -.100), (-.336, -.106), (-.200, -.034), (-.128, -.012)], .036, p.wood, root, bevel=.008)
    side("Plaque", [(-.342, .014), (-.356, .012), (-.362, -.104), (-.346, -.110)], .037, p.metal, root, bevel=.003)
    pins([(-.030, -.002), (.020, -.002), (.130, .000)], .018, p, root)
    return root


def pm():
    root, p = start("frelon9")
    side("Boitier", [(-.120, -.004), (-.120, .040), (-.108, .052), (.150, .052), (.160, .042), (.160, -.004)], .040, p.metal, root, bevel=.005)
    side("Bas", [(-.090, .002), (.110, .002), (.110, -.020), (-.080, -.020)], .032, p.black, root, bevel=.003)
    box("Fenetre", (.0194, .050, .034), (.003, .052, .018), p.black, root, .001)
    box("Culasse", (.0202, .052, .034), (.0024, .040, .011), p.steel, root, .0008)
    grip(-.034, -.014, p, root, p.black, .029, .100, .024)
    trigger(.022, -.016, p, root)
    side("Puits", [(.066, -.014), (.114, -.014), (.114, -.050), (.068, -.052)], .029, p.black, root, bevel=.003)
    magazine(.090, -.040, .170, .022, .038, .022, p.metal, p, root)
    side("Garde main", [(.156, .050), (.156, -.004), (.168, -.010), (.262, -.006), (.268, .004), (.268, .046)], .042, p.black, root, bevel=.006)
    for i in range(3):
        for s in (-1, 1):
            box("Fente", (s * .0202, .182 + i * .030, .024), (.0035, .018, .010), p.rubber, root, .0014)
    side("Poignee avant", [(.196, -.004), (.234, -.004), (.226, -.030), (.218, -.074), (.192, -.076), (.196, -.032)], .024, p.black, root, bevel=.005)
    rail(-.106, .262, .054, p, root)
    rod("Silencieux", (0, .262, .024), (0, .400, .024), .0185, p.metal, root, 20, .003)
    rod("Bouche", (0, .3995, .024), (0, .4006, .024), .006, p.rubber, root, 12, 0)
    for i in range(3):
        rod("Bague", (0, .290 + i * .036, .024), (0, .294 + i * .036, .024), .0192, p.black, root, 20, .0006)
    red_dot(.030, .060, p, root)
    for s in (-1, 1):
        rod("Tige crosse", (s * .014, -.118, .034), (s * .014, -.270, .030), .0045, p.steel, root, 10, 0)
    side("Epauliere", [(-.262, .042), (-.276, .042), (-.282, -.060), (-.266, -.062)], .038, p.rubber, root, bevel=.004)
    pins([(-.070, .010), (.004, -.006), (.130, .008)], .020, p, root)
    return root


def pompe():
    root, p = start("belier12")
    side("Boitier", [(-.110, -.012), (-.116, .024), (-.100, .044), (.110, .044), (.118, .034), (.118, -.016), (-.040, -.018)], .040, p.metal, root, bevel=.005)
    box("Fenetre", (.0196, .046, .022), (.003, .076, .022), p.black, root, .002)
    box("Cartouche", (.0190, .046, .020), (.004, .056, .014), p.brass, root, .003)
    trigger(-.024, -.014, p, root)
    grip(-.080, -.008, p, root, p.black, .030, .100, .040)
    rod("Canon", (0, .112, .030), (0, .560, .030), .0128, p.metal, root, 18, .001)
    rod("Magasin", (0, .112, .000), (0, .500, .000), .0140, p.metal, root, 18, .002)
    rod("Bouchon", (0, .490, .000), (0, .514, .000), .0155, p.steel, root, 14, .002)
    rod("Bouche", (0, .5595, .030), (0, .5608, .030), .0095, p.rubber, root, 14, 0)
    box("Bride", (0, .470, .015), (.026, .018, .046), p.metal, root, .003)
    side("Pompe", [(.190, .018), (.190, -.020), (.204, -.026), (.356, -.026), (.370, -.018), (.370, .018)], .046, p.black, root, bevel=.008)
    for i in range(7):
        box("Relief", (0, .208 + i * .024, -.006), (.0475, .008, .036), p.rubber, root, .002)
    rail(-.090, .110, .046, p, root)
    side("Guidon", [(.540, .040), (.554, .040), (.548, .056)], .004, p.steel, root, bevel=.0006)
    iron(-.070, .080, .052, p, root, .010)
    stock_adjustable(-.112, .020, p, root, p.black, .23)
    for i in range(4):
        rod("Reserve", (-.026, -.070 + i * .036, -.010), (-.026, -.070 + i * .036, .034), .0095, material("Rouge", "7c1c18", .6, 0, dirt=.2), root, 12, .001)
        rod("Culot", (-.026, -.070 + i * .036, -.014), (-.026, -.070 + i * .036, -.004), .0100, p.brass, root, 12, .0008)
    box("Porte cartouche", (-.0215, -.016, .014), (.006, .150, .026), p.black, root, .002)
    pins([(-.060, .008), (.020, -.008)], .020, p, root)
    return root


def precision():
    root, p = start("faucon338")
    skin = p.olive
    side("Chassis", [(-.150, .014), (-.150, -.010), (-.060, -.020), (.100, -.022), (.330, -.014), (.350, -.004), (.350, .016)], .046, skin, root, bevel=.006)
    rod("Boitier", (0, -.110, .034), (0, .150, .034), .0205, p.metal, root, 20, .002)
    rod("Canon", (0, .148, .034), (0, .300, .034), .0165, p.metal, root, 18, .001, .0125)
    rod("Canon", (0, .300, .034), (0, .720, .034), .0125, p.metal, root, 18, 0, .0105)
    for a in range(6):
        t = a * math.pi / 3
        box("Cannelure", (math.cos(t) * .0112, .480, .034 + math.sin(t) * .0112), (.003, .240, .003), p.black, root, 0, (0, -t, 0))
    muzzle(.710, .034, p, root, .0175, .075)
    box("Fenetre", (.0170, .040, .040), (.010, .080, .020), p.black, root, .002)
    rod("Culasse", (0, -.150, .034), (0, -.100, .034), .0120, p.steel, root, 14, .001)
    rod("Levier", (.012, -.066, .030), (.052, -.080, .006), .0050, p.steel, root, 10, 0)
    tube("Boule", [((.050, -.079, .008), .004, .004), ((.056, -.081, .004), .0105, .0105), ((.064, -.084, -.001), .0105, .0105), ((.069, -.086, -.004), .004, .004)], p.black, root, 12)
    side("Chargeur", [(.030, -.014), (.112, -.014), (.112, -.074), (.030, -.078)], .030, p.metal, root, bevel=.003)
    trigger(-.028, -.016, p, root)
    grip(-.084, -.010, p, root, skin, .032, .104, .036)
    side("Crosse", [(-.148, .016), (-.150, -.010), (-.220, -.020), (-.330, -.080), (-.380, -.084), (-.380, .010), (-.340, .020)], .040, skin, root, bevel=.007)
    side("Trou", [(-.200, .000), (-.330, .002), (-.330, -.050), (-.230, -.014)], .0415, p.rubber, root, bevel=.001)
    side("Appui joue", [(-.200, .018), (-.330, .020), (-.326, .044), (-.206, .040)], .034, p.black, root, bevel=.006)
    side("Talonnette", [(-.378, .014), (-.400, .010), (-.402, -.094), (-.378, -.090)], .042, p.rubber, root, bevel=.005)
    rail(-.090, .140, .056, p, root)
    scope(.030, .096, p, root, .30, .030)
    for s in (-1, 1):
        rod("Bipied", (s * .020, .322, -.006), (s * .030, .180, -.016), .0060, p.metal, root, 10, .001)
        rod("Pied", (s * .030, .184, -.016), (s * .031, .160, -.018), .0085, p.rubber, root, 10, .002)
    box("Fixation", (0, .325, -.014), (.050, .026, .018), p.metal, root, .003)
    pins([(-.040, .000), (.150, .000), (.280, .002)], .023, p, root)
    return root


ALL = [pistolet, fusil, lourd, pm, pompe, precision]
