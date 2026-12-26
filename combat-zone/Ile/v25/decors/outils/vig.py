import sys,glob,os
from PIL import Image,ImageDraw
L=sorted(glob.glob(sys.argv[1]+'/*.png')); n=11; W=Image.new('RGB',(n*150,((len(L)+n-1)//n)*165),(90,90,90)); d=ImageDraw.Draw(W)
for i,f in enumerate(L):
    try: im=Image.open(f).convert('RGBA'); im.thumbnail((148,148)); W.paste(im,((i%n)*150,(i//n)*165),im)
    except Exception as e: print(f,e)
    d.text(((i%n)*150+2,(i//n)*165+150),os.path.basename(f)[:-4][:24],fill=(255,255,0))
W.save(sys.argv[2],quality=85)
