import glob,sys
from PIL import Image
a=sys.argv[1] if len(sys.argv)>1 else 'p';F=sorted(glob.glob('img/%s_[0-9]*.jpg'%a))
for i in range(0,len(F),6):
    G=Image.new('RGB',(1920,3*323))
    for k,f in enumerate(F[i:i+6]): G.paste(Image.open(f).resize((958,321),Image.LANCZOS),((k%2)*961,(k//2)*323))
    G.save('img/planche_%s%d.jpg'%(a,i//6),quality=80)
print(len(F))
