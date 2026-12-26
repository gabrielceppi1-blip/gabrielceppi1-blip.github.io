import sys,os
from PIL import Image,ImageDraw
M="/tmp/claude-0/s/676820219990/scratchpad/v27/multi/vues/";c=int(os.environ.get("COL",2));N=sys.argv[2:];l=(len(N)+c-1)//c;w=int(os.environ.get("LA",1200))//c;h=w*9//16
a=Image.new("RGB",(w*c,h*l));d=ImageDraw.Draw(a)
for i,n in enumerate(N):
    x,y=(i%c)*w,(i//c)*h
    if os.path.exists(M+n+".jpg"): a.paste(Image.open(M+n+".jpg").resize((w,h),Image.LANCZOS),(x,y))
    d.text((x+6,y+5),n,fill="white",stroke_width=2,stroke_fill="black")
a.save(M+sys.argv[1]+".jpg",quality=88)
