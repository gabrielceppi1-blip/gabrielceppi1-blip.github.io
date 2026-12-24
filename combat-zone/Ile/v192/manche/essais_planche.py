import sys
from PIL import Image
D='/tmp/claude-0/s/676820219990/scratchpad/v192/manche/vues/'
o=sys.argv[1];L=sys.argv[2:];w,h=960,540
n=len(L);c=2;r=(n+1)//2
P=Image.new('RGB',(w*c,h*r))
for i,a in enumerate(L):
    m=Image.open(D+a+'.jpg').convert('RGB').resize((w,h),Image.LANCZOS);P.paste(m,((i%c)*w,(i//c)*h))
P.save(D+o+'.jpg',quality=84)
