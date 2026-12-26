"""How heavy the game is once everything is opened: pictures as plain pixels, sounds as plain waves, shapes unpacked."""
import base64, io, re, sys, zlib, subprocess, collections
from PIL import Image
T = collections.Counter(); C = collections.Counter(); N = collections.Counter(); D = 0
for l in open(sys.argv[1], encoding='utf8', errors='ignore'):
    m = re.match(r'<script type="b"( data-z)? data-f="([^"]*)">', l)
    if not m: continue
    d = base64.b64decode(l[m.end():l.index('</script>', m.end())]); n = m[2]; k = n.rsplit('.', 1)[-1]; C[k] += len(d); N[k] += 1
    if m[1]: T[k] += len(zlib.decompress(d))
    elif k in ('webp', 'jpg', 'png'): w, h = Image.open(io.BytesIO(d)).size; T[k] += w * h * 4; D += w * h
    elif k in ('mp3', 'ogg'):
        s = subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', '-'], input=d, capture_output=True).stdout.strip(); T[k] += int(float(s or 0) * 44100 * 4)
    else: T[k] += len(d)
for k in T: print(k, N[k], 'fichiers', round(C[k] / 1e6, 1), 'Mo ->', round(T[k] / 1e6, 1), 'Mo')
print('TOTAL', round(sum(C.values()) / 1e9, 2), 'Go dans le fichier ->', round(sum(T.values()) / 1e9, 2), 'Go ouvert ;', round(D / 1e6), 'millions de pixels')
