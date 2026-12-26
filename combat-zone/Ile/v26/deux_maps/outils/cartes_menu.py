# cartes_menu.py : the two pictures of the menu from vues/apres, and the sheets before / after
import sys,os
from PIL import Image,ImageDraw,ImageFont,ImageStat
D=sys.path[0]+'/../'
for n in('fonderie','moulin'):
    i=Image.open(D+f'vues/apres/carte_{n}.jpg').convert('RGB').resize((640,360),Image.LANCZOS);m=ImageStat.Stat(i.convert('L')).mean[0];assert m>70,(n,m)
    i.save(D+f'data/carte_{n}.webp',quality=86,method=6);print('image du menu',n,i.size,'clarté',round(m),os.path.getsize(D+f'data/carte_{n}.webp')//1024,'Ko')
    L=['f1','f2','f3','f4'] if n=='fonderie' else ['m1','m2','m3','m4'];S=Image.new('RGB',(1920,540*5),'black');d=ImageDraw.Draw(S);F=ImageFont.load_default(28)
    for k,v in enumerate([f'carte_{n}',*L]):
        for c,s in enumerate(('avant','apres')):
            S.paste(Image.open(D+f'vues/{s}/{v}.jpg').convert('RGB').resize((956,536),Image.LANCZOS),(964*c,540*k));d.rectangle((964*c,540*k,964*c+118,540*k+40),fill='black');d.text((964*c+14,540*k+4),'AVANT' if c==0 else 'APRÈS',fill='white',font=F)
    S.save(D+f'vues/avant_apres_{n}.jpg',quality=86);print(D+f'vues/avant_apres_{n}.jpg')
