import sys
from PIL import Image
D=sys.argv[1]+'/vues/'; n=sys.argv[3:]; c=int(sys.argv[2]); w,h=1920//c,1080//c; l=(len(n)+c-1)//c; W=Image.new('RGB',(w*c,h*l))
for i,k in enumerate(n): W.paste(Image.open(D+k+'.jpg').resize((w,h),Image.LANCZOS),(w*(i%c),h*(i//c)))
W.save(D+'planche.jpg',quality=88)
