"""planche_pv.py NOM : 4 vues par lieu (ciel, a pied, dedans, dedans ou detail), puis une seule planche essai/NOM.jpg, une colonne par lieu"""
import subprocess,sys,os,glob
from PIL import Image
D='/tmp/claude-0/s/676820219990/scratchpad/equipes/petits3/';n=sys.argv[1]
V=dict(pont="-27,-41,27>1,-2,-1,32;1.2,-15.5,-.1>-.3,-2,-.6,82;-8.6,-2.6,3.05>5,-1.4,1.5,74;22.9,6.3,1.85>17.6,3.7,1.3,86;13.2,-9.5,1.8>20.4,4,3.4,64",
 potager="-22,-37,27>0,-1,0,36;1.5,-20.5,1.75>.6,2,2.3,70;-7.2,7.7,1.75>3,8.2,1.9,84;4.6,.6,1.75>13.6,8,3.5,66;-16.7,-1.2,1.8>-6,-8,.5,74",
 tuyaux="-25,-37,27>2,-1,0,36;-1.8,-12.4,1.75>-10.,4,1.7,76;2.2,-10.6,1.35>11,-8.9,-.6,78;2.4,-1.5,1.75>9.8,9,3.2,68;-6.6,9.6,4.3>-13,9.1,3.6,80")
I=[]
for q,v in V.items():
    r=subprocess.run([sys.executable,D+'donnees/vue_pv.py',n+q[0],v],env=dict(os.environ,PV=q),capture_output=True,text=True);print(q,(r.stdout+r.stderr)[-200:].strip());I.append([Image.open(D+'essai/%s%s_%d.jpg'%(n,q[0],i)) for i in range(5)])
w,h=644,382;o=Image.new('RGB',(3*w+12,5*h+24),(255,255,255));[o.paste(im.resize((w,h),Image.LANCZOS),(c*(w+6),l*(h+6))) for c,L in enumerate(I) for l,im in enumerate(L)];o.save(D+'essai/'+n+'.jpg',quality=88)
