"""prises.py : les 6 vues de controle (ciel, place, boutiques, mairie, rue du Lavoir, dans le cafe) -> ../planche.jpg"""
import subprocess,plan_cm as PB
from PIL import Image
E=PB.D+'essai/';F=PB.F;u=lambda n,x,y:PB.tourne([(x,y)],*[PB.BAT[n][q] for q in'uva'])[0];s=lambda p,z,q,t,f:'%.2f,%.2f,%.2f>%.2f,%.2f,%.2f,%d'%(*p,z,*q,t,f)
r=lambda o,v,*a:print(subprocess.run(['python3','scene.py',E+o,v,*a],capture_output=True,text=True).stdout.split('\n')[0])
r('a.jpg','8,-118,58>8,-14,4,50','moyen')
r('b.jpg',';'.join([s((8,-59),1.75,(6,20),8.5,70),s(F('O',0,-21,-20.5),1.75,F('O',0,-33,-10),2.6,68),s((8,37.),12.1,(8.5,54),16.6,74),s(F('O',1,-5.2,-15.6),5.15,F('O',1,-13,-9.5),6.2,74),s(u('poste',-9,12.5),1.75,u('poste',0,5),3.2,70)]))
A=[Image.open(E+f) for f in('a_0.jpg','b_0.jpg','b_1.jpg','b_2.jpg','b_3.jpg','b_4.jpg')];W,H=1000,500;o=Image.new('RGB',(2*W+8,3*H+16),(255,255,255))
for i,a in enumerate(A):
    a=a.resize((W,a.height*W//a.width),Image.LANCZOS);d=(a.height-H)//2;o.paste(a.crop((0,d,W,d+H)),(i%2*(W+8),i//2*(H+8)))
o.save(PB.D+'planche.jpg',quality=90)
