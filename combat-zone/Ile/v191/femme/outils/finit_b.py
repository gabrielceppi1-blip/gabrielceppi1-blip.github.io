import sys,os,time; from PIL import Image; import numpy as np
F='/tmp/claude-0/s/676820219990/scratchpad/v191/femme/f/'; O='/tmp/claude-0/s/676820219990/scratchpad/v191/femme/'
for n in sys.argv[1:]:
    f=F+f'heros_{n}_b_c.x.webp'
    if os.path.exists(f):
        i=Image.open(f); i.load(); print(n,i.size,i.mode,os.path.getsize(f),flush=True); i.convert('RGB').resize((2048,2048),Image.LANCZOS).save(O+f'sortie/match_{n}_b.png',compress_level=1); os.replace(f,F+f'heros_{n}_b_c.webp')
