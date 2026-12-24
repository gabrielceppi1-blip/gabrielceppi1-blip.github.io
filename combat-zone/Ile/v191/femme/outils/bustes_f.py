"""vues/buste_<id>.png -> f/heros_buste_<id>.webp (300 x 380, nothing behind); a sheet to look at."""
import os; from PIL import Image
D='/tmp/claude-0/s/676820219990/scratchpad/v191/femme/'; L=['louve','banquise','eclipse']; S=Image.new('RGBA',(1800,760),(90,100,110,255))
for i,n in enumerate(L):
    a=Image.open(D+f'vues/buste_{n}.png').convert('RGBA'); S.alpha_composite(a,(i*600,0)); b=a.resize((300,380),Image.LANCZOS); o=D+f'f/heros_buste_{n}.webp'; b.save(o+'.x.webp',quality=86,method=6); os.replace(o+'.x.webp',o); print(n,os.path.getsize(o))
S.convert('RGB').save(D+'vues/bustes.jpg',quality=90)
