# planche.py <out.jpg> <cols> <width> <pictures…> : a sheet of small pictures with their names
import sys;from PIL import Image,ImageDraw
o,c,w=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]);F=sys.argv[4:];h=w*9//16;S=Image.new('RGB',(c*w,-(-len(F)//c)*h))
for i,f in enumerate(F):
    m=Image.open(f).convert('RGB').resize((w,h),Image.LANCZOS);ImageDraw.Draw(m).text((8,6),f.split('/')[-1][:-4],fill=(255,255,0));S.paste(m,(i%c*w,i//c*h))
S.save(o,quality=88)
