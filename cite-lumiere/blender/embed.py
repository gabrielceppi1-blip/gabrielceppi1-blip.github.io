# Cité Lumière : met les modèles Blender (model.bin + meta.json + ao.jpg) et les tuiles dans src/assetdata.js
# usage : python embed.py MODELS_DIR TILES_DIR  (MODELS_DIR contient un dossier par modèle : hauss4/, hauss5/…)
import base64, json, os, sys
MD, TD = sys.argv[1], sys.argv[2]
here = os.path.dirname(os.path.abspath(__file__)); out = os.path.join(here, '..', 'src', 'assetdata.js')
b64 = lambda p: base64.b64encode(open(p, 'rb').read()).decode()
A = {}
for k in sorted(os.listdir(MD)):
    d = os.path.join(MD, k)
    if not os.path.isfile(os.path.join(d, 'model.bin')): continue
    A[k] = {'bin': b64(os.path.join(d, 'model.bin')), 'meta': json.load(open(os.path.join(d, 'meta.json'))), 'ao': 'data:image/jpeg;base64,' + b64(os.path.join(d, 'ao.jpg'))}
SIZES = {'stone': (2.7, 2.08), 'rustic': (2.7, 2.0), 'chim': (1.8, 1.6), 'zinc': (2.2, 2.0)}
T = {}
for k, (w, h) in SIZES.items():
    T[k] = {'c': 'data:image/jpeg;base64,' + b64(os.path.join(TD, k + '_c.jpg')), 'n': 'data:image/jpeg;base64,' + b64(os.path.join(TD, k + '_n.jpg')), 'w': w, 'h': h}
with open(out, 'w') as f:
    f.write("'use strict';\n/* modèles 3D modélisés et cuits dans Blender (scripts dans blender/), textures de matière sans couture faites dans Blender — fichier généré par blender/embed.py */\n")
    f.write('const ASSET_SRC = ' + json.dumps(A, separators=(',', ':')) + ';\n')
    f.write('const TILE_SRC = ' + json.dumps(T, separators=(',', ':')) + ';\n')
print('écrit', out, os.path.getsize(out) // 1024, 'Ko', list(A))
