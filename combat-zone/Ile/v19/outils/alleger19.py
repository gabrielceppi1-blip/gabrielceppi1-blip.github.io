"""The new pictures a little lighter: the whole file must stay under 400 MiB to be sent. Run after donnees19.sh."""
import os, io
from PIL import Image
P = '/tmp/claude-0/s/676820219990/scratchpad/plus19/'; O = '/tmp/claude-0/s/676820219990/scratchpad/plus18/'; a = b = 0
for n in sorted(os.listdir(P)):
    f = P + n; s = os.path.getsize(f)
    if not n.endswith('.webp') or os.path.exists(O + n) or s < 120000: continue
    i = Image.open(f); o = io.BytesIO(); i.save(o, 'webp', quality=80 if n.endswith('_col.webp') else 78, method=6)
    if len(o.getvalue()) < s * .93: open(P + '.p', 'wb').write(o.getvalue()); os.replace(P + '.p', f); a += s; b += len(o.getvalue())
for n in ('bande_jouer.webp', 'bande_conf.webp', 'bande_esc.webp', 'bande_inf.webp'):
    if os.path.exists(P + n): a += os.path.getsize(P + n); os.remove(P + n)
print('allégé', round(a / 1e6, 1), '->', round(b / 1e6, 1), 'Mo')
