import sys
from PIL import Image,ImageDraw
D='/tmp/claude-0/s/676820219990/scratchpad/v191/etabli/vues/';o=sys.argv[1];c=int(sys.argv[2]);F=sys.argv[3:]
I=[Image.open(D+f+'.jpg') for f in F];w=int(1920/c);h=round(w*I[0].height/I[0].width);s=Image.new('RGB',(c*w,h*(-(-len(F)//c))));d=ImageDraw.Draw(s)
for i,(f,m) in enumerate(zip(F,I)): s.paste(m.resize((w,h),Image.LANCZOS),(i%c*w,i//c*h));d.text((i%c*w+6,i//c*h+4),f,(255,230,120))
s.save(D+o+'.jpg',quality=88);print(s.size)
