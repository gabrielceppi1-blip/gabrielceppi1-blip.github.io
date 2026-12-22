"""python apercu.py arme|soldat|dos out.png"""
import sys
import outils
import braise71
import soldat

outils.reset()
kind, path = sys.argv[1:3]
if kind == "arme":
    braise71.build()
    print("triangles", outils.triangles())
    outils.studio((.95, .62, .36), (0, .12, -.005), 60, path)
else:
    soldat.build()
    ground = outils.material("Sable", "b5764a", .95, 0, dirt=.5, scale=3)
    outils.box("Sol", (0, 0, -.05), (40, 40, .1), ground, None, 0)
    print("triangles", outils.triangles())
    eye = {"soldat": (1.55, 2.75, 1.55), "dos": (-1.9, -2.6, 1.6), "face": (.50, 1.15, 1.72)}[kind]
    outils.studio(eye, (0, .05, .93) if kind != "face" else (0, .08, 1.52), 50, path, (820, 1100), 40)
