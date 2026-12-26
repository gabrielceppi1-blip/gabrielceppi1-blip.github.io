"""python faire_armes.py <number 0-5> <folder>: one weapon as .glb, and a picture of it."""
import sys
import bpy
import armes
import cuisson
import outils

number, folder = int(sys.argv[1]), sys.argv[2]
outils.reset()
root = armes.ALL[number]()
name = root.name
o = cuisson.merge(name)
bpy.data.objects.remove(root)
cuisson.unwrap(o)
image = cuisson.bake(o, 1024, f"{folder}/{name}.jpg")
cuisson.single_material(o, image)
print(name, "triangles", outils.triangles())
cuisson.export(f"{folder}/{name}.glb")
outils.studio((1.05, .62, .42), (0, .12, 0), 62, f"{folder}/{name}.png", (800, 450), 24)
# Light version, seen in the hands of the others.
k = o.modifiers.new("Loin", "DECIMATE")
k.ratio = 900 / outils.triangles()
image.scale(256, 256)
cuisson.export(f"{folder}/{name}_loin.glb", 70)
