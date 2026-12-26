import sys
from PIL import Image
D='/tmp/claude-0/s/676820219990/scratchpad/v25/decors/';o=sys.argv[1];c=int(sys.argv[2]);L=[Image.open(f if '/' in f else D+f'log/vues/{f}.jpg') for f in sys.argv[3:]];w=1800//c;h=int(w*L[0].height/L[0].width);W=Image.new('RGB',(w*c,h*((len(L)+c-1)//c)))
for i,a in enumerate(L):W.paste(a.resize((w,h),Image.LANCZOS),((i%c)*w,(i//c)*h))
W.save(D+'log/'+o+'.jpg',quality=88)
