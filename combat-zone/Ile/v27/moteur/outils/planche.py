import sys
from PIL import Image
M="/tmp/claude-0/s/676820219990/scratchpad/v27/moteur/vues/";N=sys.argv[2:];c=2;l=(len(N)+1)//2;w,h=800,450
a=Image.new("RGB",(w*c,h*l))
for i,n in enumerate(N): a.paste(Image.open(M+n+".jpg").resize((w,h)),((i%c)*w,(i//c)*h))
a.save(M+sys.argv[1]+".jpg",quality=87)
