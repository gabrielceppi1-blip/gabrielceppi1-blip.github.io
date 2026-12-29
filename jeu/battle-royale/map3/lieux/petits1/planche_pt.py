"""planche_pt.py NOM : 4 vues par lieu (ciel, a pied, dedans, dedans ou detail), puis une seule planche essai/NOM.jpg, une colonne par lieu"""
import subprocess,sys,os,glob
from PIL import Image
D='/tmp/claude-0/s/676820219990/scratchpad/equipes/petits1/';n=sys.argv[1]
V=dict(moulin="16,-42,27>-1,-8,3,46;-3,-25.5,1.8>-3,-7,6.0,72;-8.6,-8.2,2.0>-10.8,-2.5,2.0,82;-13.4,-5.6,5.2>-7.,-3.4,4.8,84;3.5,-15.5,1.7>8.6,-7.5,1.5,66",
 bergerie="-34,-28,25>1,0,1,46;-4.,-14,1.7>3,6,3.2,72;2.4,7.4,1.8>9.5,-2.,1.6,80;4.1,2.7,4.75>11.8,-3.9,4.3,84;20.5,-14.5,1.8>12,-3.5,2.0,66",
 kiosque="-16,-24,21>10,4,1,46;7,-13.5,1.7>7.5,4,3.6,66;14.5,-.5,1.7>24,4.4,2.0,54;8.4,2.4,2.6>3,9,3.8,82;17.5,-3.5,1.7>24.5,3.4,1.5,60")
I=[]
for q,v in V.items():
    r=subprocess.run([sys.executable,D+'donnees/vue_pt.py',n+q[0],v],env=dict(os.environ,PT=q),capture_output=True,text=True);print(q,(r.stdout+r.stderr)[-200:].strip());I.append([Image.open(D+'essai/%s%s_%d.jpg'%(n,q[0],i)) for i in range(5)])
w,h=644,382;o=Image.new('RGB',(3*w+12,5*h+24),(255,255,255));[o.paste(im.resize((w,h),Image.LANCZOS),(c*(w+6),l*(h+6))) for c,L in enumerate(I) for l,im in enumerate(L)];o.save(D+'essai/'+n+'.jpg',quality=88)
