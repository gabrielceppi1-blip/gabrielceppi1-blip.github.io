"""preuve.py : plans.png, avant (final/etat) a gauche, apres (essai) a droite ; les trois batiments et le but"""
import sys,subprocess,os;W=os.path.dirname(os.path.abspath(__file__))+'/'
Z=[('entrepot_ml_manoir',2.0,14,None),('entrepot_ml_manoir',2.0,46,[-5,-7.5,5,7.5]),('entrepot_pu_poste',1.05,46,None),('entrepot_pv_baraque',1.05,46,[-4.5,-3,4.5,2.5]),('entrepot_pv_baraque',3.9,46,[-4.5,-3,4.5,2.5]),('cf_but',1.0,46,[-4.2,-1,4.2,2.5])]
if len(sys.argv)>1:
    from plan import *
    for i,(n,z,e,b) in enumerate(Z): plan(n,z,ech=e,boite=b).save(W+f'pl_{sys.argv[1]}_{i}.png')
else:
    for k,d in(('av',W+'gel'),('ap',W+'essai')): subprocess.run([sys.executable,W+'preuve.py',k],check=True,env=dict(os.environ,PRET=d+'/pret',CARTE=d+'/pret',DATA=d+'/data',SORT=W+'tmp_plan'))
    from PIL import Image,ImageDraw,ImageFont
    f=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',22);L=[[Image.open(W+f'pl_{k}_{i}.png') for k in('av','ap')] for i in range(len(Z))];w=max(a.width for a,_ in L)
    I=Image.new('RGB',(2*w+20,40+sum(a.height+10 for a,_ in L)),'white');d=ImageDraw.Draw(I);d.text((10,6),'AVANT   noir = dessiné, rouge = solide, vert = chemins des bots',fill=(0,0,0),font=f);d.text((w+30,6),'APRÈS',fill=(0,0,0),font=f);y=40
    for a,b in L: I.paste(a,(0,y));I.paste(b,(w+20,y));y+=a.height+10
    I.save(W+'plans.png');print(I.size);[os.remove(W+f'pl_{k}_{i}.png') for k in('av','ap') for i in range(len(Z))]
