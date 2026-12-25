"""atlas.png, grain.png → the three pictures of the game"""
from PIL import Image
V='/tmp/claude-0/s/676820219990/scratchpad/v25/vehicules/';import os
i=Image.open(V+'sortie/images/atlas.png');i.convert('RGB').save(V+'sortie/f/autos2_col.webp',quality=86,method=5);r=i.getchannel('A').resize((2048,2048),Image.LANCZOS);Image.merge('RGB',(r,r,r)).save(V+'sortie/f/autos2_rug.webp',quality=80)
Image.open(V+'sortie/images/grain.png').save(V+'sortie/f/autos2_grain.webp',quality=88,exact=True);print({f:os.path.getsize(V+'sortie/f/'+f)//1024 for f in os.listdir(V+'sortie/f') if f.endswith('webp')})
