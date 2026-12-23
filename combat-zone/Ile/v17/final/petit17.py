# A light copy of the page, for the tests of rules: tiny pictures. python petit.py
import base64,io,re
from concurrent.futures import ThreadPoolExecutor
from PIL import Image
h=open('web/Ile17.html').read()
def f(m):
    n,b=m
    if not n.endswith('.webp') or len(b)<9000 or n in('sol.webp','ombre.webp','carte.webp','sol_2.webp','ombre_2.webp','carte_2.webp'): return b
    im=Image.open(io.BytesIO(base64.b64decode(b))); s=96/max(im.size); im=im.resize((max(4,round(im.width*s)),max(4,round(im.height*s)))); o=io.BytesIO(); im.save(o,'webp',quality=60); return base64.b64encode(o.getvalue()).decode()
R=re.compile(r'(?<=<script type="b" data-f=")([^"]*)">([^<]*)(?=</script>)'); L=[m.groups() for m in R.finditer(h)]
with ThreadPoolExecutor(2) as p: d=iter(list(p.map(f,L)))
o=R.sub(lambda m:m[1]+'">'+next(d),h); open('web/Petit17.html','w').write(o); print(len(L),len(h)>>20,'->',len(o)>>20)
