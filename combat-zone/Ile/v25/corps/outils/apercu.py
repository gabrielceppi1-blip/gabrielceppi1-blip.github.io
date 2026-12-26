import sys
from PIL import Image
C='/tmp/claude-0/s/676820219990/scratchpad/v25/corps/rendus/'
L=sys.argv[1:];S=Image.new('RGB',(1344,966*len(L)))
for q,k in enumerate(L):
    R=lambda n:Image.open(C+f'{k}_{n}.png').convert('RGB')
    W=Image.new('RGB',(1920,1380));x=0
    for n in('face','profil','dos','visage'): W.paste(R(n),(x,0));x+=384
    x=0
    for n in('accroupi','genou','leves','plie','ouverte'): W.paste(R(n),(x,760));x+=384
    W.paste(R('poing'),(1536,1070));S.paste(W.resize((1344,966)),(0,966*q))
S.save(C+'apercu.jpg',quality=86)
