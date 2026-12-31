"""planche_jeu.py DOSSIER OUT nom… : assemble les photos en jeu, 2 colonnes"""
import sys;from PIL import Image
d,o,*N=sys.argv[1:];w,h=760,428;s=Image.new('RGB',(2*w,-(-len(N)//2)*h))
for i,n in enumerate(N): s.paste(Image.open('%s/%s.jpg'%(d,n)).convert('RGB').resize((w,h),Image.LANCZOS),(i%2*w,i//2*h))
s.save(o,quality=86)
