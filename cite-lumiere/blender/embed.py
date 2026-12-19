# Cité Lumière : met les modèles Blender (model.bin + meta.json + ao.jpg) et les tuiles dans src/assetdata.js
# usage : python embed.py MODELS_DIR TILES_DIR  (MODELS_DIR contient un dossier par modèle : hauss4/, hauss5/…)
import base64, json, os, sys, io
from PIL import Image, ImageFilter
MD, TD = sys.argv[1], sys.argv[2]
here = os.path.dirname(os.path.abspath(__file__)); out = os.path.join(here, '..', 'src', 'assetdata.js')
b64 = lambda p: base64.b64encode(open(p, 'rb').read()).decode()
A = {}
for k in sorted(os.listdir(MD)):
    d = os.path.join(MD, k)
    if not os.path.isfile(os.path.join(d, 'model.bin')): continue
    meta = json.load(open(os.path.join(d, 'meta.json')))
    # ombre douce : gris, lissée (le bruit du calcul coûte cher en JPEG), 256 px pour les petits modèles
    tris = sum(p['ni'] for p in (meta['parts'] if isinstance(meta, dict) else meta)) // 3
    im = Image.open(os.path.join(d, 'ao.jpg')).convert('L').filter(ImageFilter.GaussianBlur(.9))
    if tris < 5000: im = im.resize((256, 256), Image.LANCZOS)
    bio = io.BytesIO(); im.save(bio, 'JPEG', quality=80, optimize=True)
    A[k] = {'bin': b64(os.path.join(d, 'model.bin')), 'meta': meta, 'ao': 'data:image/jpeg;base64,' + base64.b64encode(bio.getvalue()).decode()}
    print(k, 'tris', tris, 'ombre', len(bio.getvalue()) // 1024, 'Ko')
SIZES = {'stone': (2.7, 2.08), 'rustic': (2.7, 2.0), 'chim': (1.8, 1.6), 'zinc': (2.2, 2.0), 'plaster': (3.0, 3.0), 'brick': (2.3, 1.5), 'tuile': (2.1, 2.04), 'ardoise': (2.4, 1.8), 'beton': (3.0, 3.0), 'tole': (2.0, 2.0)}
T = {}
for k, (w, h) in SIZES.items():
    T[k] = {'c': 'data:image/jpeg;base64,' + b64(os.path.join(TD, k + '_c.jpg')), 'n': 'data:image/jpeg;base64,' + b64(os.path.join(TD, k + '_n.jpg')), 'w': w, 'h': h}
with open(out, 'w') as f:
    f.write("'use strict';\n/* modèles 3D modélisés et cuits dans Blender (scripts dans blender/), textures de matière sans couture faites dans Blender — fichier généré par blender/embed.py */\n")
    f.write('const ASSET_SRC = ' + json.dumps(A, separators=(',', ':')) + ';\n')
    f.write('const TILE_SRC = ' + json.dumps(T, separators=(',', ':')) + ';\n')
print('écrit', out, os.path.getsize(out) // 1024, 'Ko', list(A))
