"""planche9.py <dossier> [sortie] : les 9 vues prises en jeu, 1200 px."""
import sys,os
from PIL import Image
M='/tmp/claude-0/s/676820219990/scratchpad/v27/tout/vues/';d=M+sys.argv[1]+'/';L=['avion','chute','voile','train','tyrolienne','pont','etage','nuit','pluie'];P=Image.new('RGB',(1200,675))
for i,n in enumerate(L):
    if os.path.exists(d+n+'.jpg'): P.paste(Image.open(d+n+'.jpg').resize((400,225),Image.LANCZOS),(i%3*400,i//3*225))
P=P if len(sys.argv)<4 else P
P.save(M+(sys.argv[2] if len(sys.argv)>2 else 'PLANCHE.jpg'),quality=90)
