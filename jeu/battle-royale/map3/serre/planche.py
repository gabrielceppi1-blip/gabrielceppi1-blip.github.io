import sys;sys.argv=['x','p'];exec(open('voir.py').read().split("a=im(")[0])
G0=json.load(open(S+'serre/etat_31/pret/m2_jeu.json'));G1=json.load(open('p/m2_jeu.json'))
import glob
fo=[f for f in glob.glob('/home/user/gabrielceppi1-blip.github.io/**/*.ttf',recursive=True)+glob.glob('/usr/share/fonts/**/*Bold*.ttf',recursive=True) if 'Bold' in f or 'bold' in f][0];F1,F2=ImageFont.truetype(fo,24),ImageFont.truetype(fo,58)
a=im(S+'serre/etat_31/pret/',S+'serre/etat_31/pret/m2_jeu.json',(120,50,1000));b=im('p/','p/m2_jeu.json',(165,70,822));bo=(300,130,2500,2330)
o=Image.new('RGB',(2240,1230),(18,28,40));d=ImageDraw.Draw(o)
GR="VERTIGE,CENT-MARCHES,MORTE-LUNE,VENT-DEBOUT,SANG-FROID,DERNIER-RANG,GRAND-FRISSON,BÉTON-FRAIS,PORT-ROUILLE,FORT-SILENCE,BRAISE-NOIRE,GARE-MINUIT,COUP-FRANC,HAUTE-TENSION,TÔLE-FROIDE".split(',')
for I,G,x0,t,c in((a,G0,0,'AVANT : 2 000 m',(255,255,255)),(b,G1,1140,'APRÈS : 1 640 m',(255,211,77))):
    o.paste(I.crop(bo).resize((1100,1100),Image.LANCZOS),(x0,130));d.text((x0+550,64),t,fill=c,font=F2,anchor='mm')
    for q in G['quartiers']+G['petits']:
        if q['nom'] in GR: x,y=(q['centre'][0]+1280-300)/2+x0,(1280-q['centre'][1]-130)/2+130;d.text((x,y),q['nom'],fill=(255,255,255),font=F1,anchor='mm',stroke_width=4,stroke_fill=(16,30,46))
o.save('AVANT_APRES.jpg',quality=88)
