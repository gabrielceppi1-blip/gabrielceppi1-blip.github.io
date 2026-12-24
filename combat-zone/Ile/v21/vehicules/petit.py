import sys,glob,os
from PIL import Image
Image.MAX_IMAGE_PIXELS=None
for d in sys.argv[2:]:
    for f in sorted(glob.glob(d+'/textures/*')):
        i=Image.open(f);s=i.size
        if max(s)>int(sys.argv[1]):i=i.convert('RGBA' if i.mode=='RGBA' and i.getextrema()[3][0]<250 else 'RGB').resize((s[0]*2048//max(s),s[1]*2048//max(s)),Image.LANCZOS);i.save(f)
        print(os.path.basename(f),s,i.size,i.mode)
L=[f for d in sys.argv[2:] for f in sorted(glob.glob(d+'/textures/*baseColor*'))];W=Image.new('RGB',(960*2,960*(-(-len(L)//2))))
for k,f in enumerate(L):W.paste(Image.open(f).convert('RGB').resize((960,960)),(k%2*960,k//2*960))
W.save('vues/tex.jpg',quality=85)
