"""python3 unfichier.py <Ile folder> <light folder> <bundle.js> <page out> : one single page as fabriquer.py makes it (same code), but with the small pictures of the light copy: to try the double click without the 8 GB of the real one."""
import base64, json, os, shutil, sys, zlib
I, OUT, JS, PAGE = sys.argv[1:5]; sys.path.insert(0, I); L0 = json.load(open(OUT + "/f/liste.json")); D = "/tmp/claude-0/s/676820219990/scratchpad/v191/charge/petit_f"; shutil.rmtree(D, ignore_errors=True); os.makedirs(D); files = {}
for i, (n, z, plie, m) in enumerate(L0):
    p = f"{OUT}/f/{i}"
    if plie: q = f"{D}/{i}"; open(q, "wb").write(zlib.decompress(open(p, "rb").read())); p = q
    files[n] = p
src = open(I + "/fabriquer.py", encoding="utf8").read(); __file__ = I + "/fabriquer.py"; exec(src[src.index("import zlib\nsys.path"):]); shutil.rmtree(D); b = open(PAGE, "rb").read(); assert b.count(b"window.FICHIERS={};") == 1; open(PAGE, "wb").write(b.replace(b"window.FICHIERS={};", b"window.CZ_LEGER=1;window.FICHIERS={};"))
