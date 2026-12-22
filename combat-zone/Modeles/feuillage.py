"""One transparent picture with all the leaves, plus the new ground and roof pictures.
usage: python feuillage.py <pictures from arbres.py> <pictures of the firs> <textures> <output folder>"""
import json, random, sys
import numpy as np
from PIL import Image, ImageDraw, ImageFilter

TREES, FIRS, TEX, OUT = sys.argv[1:5]
random.seed(3)
rng = np.random.default_rng(3)
atlas = np.zeros((1024, 1024, 4))


def put(image, x, y, w, h, bright, tint=(1, 1, 1), round_=False, power=.8):
    a = np.asarray(image.convert("RGBA").resize((w, h), Image.LANCZOS)).astype(float) / 255
    solid = a[..., 3] > .6
    mean = a[solid][:, :3].mean()
    light = np.clip(a[..., :3] / mean, 0, 3.2) ** power * bright * np.array(tint)
    a[..., :3] = np.clip(light, 0, 1)
    if round_:
        # An uneven round edge: a square clump would show.
        yy, xx = np.mgrid[0:h, 0:w]
        angle = np.arctan2(yy - h / 2, xx - w / 2)
        edge = .86 + .1 * np.sin(angle * 5 + x) + .06 * np.sin(angle * 11 + y)
        a[..., 3] *= np.hypot((xx - w / 2) / (w / 2), (yy - h / 2) / (h / 2)) < edge
    else:
        a[:2, :, 3] = 0
        a[:, :2, 3] = a[:, -2:, 3] = 0
    # Under the transparent parts, the colour of the leaves around: no dark outline.
    fill = a[a[..., 3] > .6][:, :3].mean(0)
    a[..., :3] = np.where(a[..., 3:] > .05, a[..., :3], fill)
    atlas[y:y + h, x:x + w] = a


def fir(name):
    im = Image.open(name)
    w = im.width
    return im.crop((w // 4, 0, w * 3 // 4, im.height))


green, warm = (.96, 1.03, .70), (1.0, 1.02, .68)
put(fir(f"{FIRS}/fir_sapling_medium_haut0.png"), 0, 0, 256, 512, .25, (.92, 1.02, .78))
put(fir(f"{FIRS}/fir_sapling_medium_haut1.png"), 256, 0, 256, 512, .25, (.92, 1.02, .78))
for i in range(2):
    put(Image.open(f"{TREES}/island_tree_02_touffe{i}.png"), 512 + i * 256, 0, 256, 256, .33, warm, True)
    put(Image.open(f"{TREES}/jacaranda_tree_touffe{i}.png"), 512 + i * 256, 256, 256, 256, .40, green, True, .40)
    put(Image.open(f"{TREES}/searsia_lucida_loin{i}.png"), 512 + i * 256, 512, 256, 256, .31, warm)
put(Image.open(f"{TREES}/island_tree_02_loin0.png"), 0, 512, 256, 256, .31, warm)
put(Image.open(f"{TREES}/jacaranda_tree_loin0.png"), 256, 512, 256, 256, .27, green, False, .5)
# Tufts of grass, painted blade by blade: green, then dry.
for k, (base, tip) in enumerate((((64, 76, 42), (112, 126, 72)), ((92, 88, 58), (152, 144, 102)))):
    big = Image.new("RGBA", (1024, 512), base + (0,))
    d = ImageDraw.Draw(big)
    for _ in range(105):
        x, h, lean = random.gauss(512, 190), random.uniform(120, 480), random.uniform(-190, 190)
        w, light = random.uniform(5, 10), random.uniform(.75, 1.15)
        last = None
        for s in range(9):
            t = s / 8
            p = (x + lean * t * t, 512 - h * (t - .12 * t * t * abs(lean) / 150), w * (1 - t) + .8)
            if last:
                c = tuple(int(min(255, (b + (e - b) * t) * light)) for b, e in zip(base, tip))
                d.polygon([(last[0] - last[2], last[1]), (last[0] + last[2], last[1]), (p[0] + p[2], p[1]), (p[0] - p[2], p[1])], fill=c + (255,))
            last = p
    a = np.asarray(big.resize((512, 256), Image.LANCZOS)).astype(float) / 255
    fill = a[a[..., 3] > .6][:, :3].mean(0)
    a[..., :3] = np.where(a[..., 3:] > .3, a[..., :3], fill)
    atlas[768:1024, k * 512:k * 512 + 512] = a
Image.fromarray((np.clip(atlas, 0, 1) * 255).astype("uint8")).save(f"{OUT}/textures/feuilles.webp", quality=84, alpha_quality=80, method=6)

# Trees: positions of the leaf clumps and of the trunk.
trees = {}
for name in ("island_tree_02", "jacaranda_tree"):
    trees[name] = json.load(open(f"{TREES}/{name}.json"))
    Image.open(f"{TREES}/{name}_ecorce.png").convert("RGB").save(f"{OUT}/textures/{name}_ecorce.jpg", quality=80)
json.dump(trees, open(f"{OUT}/modeles/arbres.json", "w"), separators=(",", ":"))


def tile(number, name, saturation=1., gain=(1, 1, 1), bright=None, contrast=1.):
    a = np.asarray(Image.open(f"{TEX}/{name}_d.jpg").convert("RGB").resize((512, 512), Image.LANCZOS)).astype(float) / 255
    grey = a.mean(2, keepdims=True)
    a = (grey + (a - grey) * saturation) * np.array(gain)
    a = a.mean() + (a - a.mean()) * contrast
    if bright:
        a *= bright / a.mean()
    Image.fromarray((np.clip(a, 0, 1) * 255).astype("uint8")).save(f"{OUT}/textures/{number:02d}.jpg", quality=86)


tile(20, "clay_roof_tiles_02", .52, (1, .95, .9), .40)
tile(21, "grey_roof_tiles_02", .8, (1, 1, 1), .36)
tile(22, "castle_wall_slates", .8, (1, .98, .94), .50, .9)
tile(23, "mossy_rock", .55, (1, .99, .95), .42)
tile(24, "forest_ground_04", .8, (1, .97, .9), .36)
tile(25, "coast_sand_01", .9, (1.08, 1, .84), .56, .7)
tile(26, "leafy_grass", .55, (.92, 1.05, .74), .31, 1.1)
tile(27, "aerial_grass_rock", .36, (.96, 1.03, .82), .31, 1.)
