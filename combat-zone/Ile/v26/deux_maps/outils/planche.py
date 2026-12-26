# planche.py <out.jpg> <cols> <pictures under vues/…> : a sheet, 960×540 each
import sys
from PIL import Image
D=sys.path[0]+'/../vues/';o,n,L=sys.argv[1],int(sys.argv[2]),sys.argv[3:];S=Image.new('RGB',(960*n,540*((len(L)+n-1)//n)))
for k,f in enumerate(L):S.paste(Image.open(D+f+'.jpg').convert('RGB').resize((960,540),Image.LANCZOS),(960*(k%n),540*(k//n)))
S.save(D+o,quality=88)
