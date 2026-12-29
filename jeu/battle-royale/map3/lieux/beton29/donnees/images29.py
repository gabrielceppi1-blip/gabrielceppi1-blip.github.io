"""images29.py : enseignes gravees, cadran, images du kit de facades, a cote des modeles. Se relance sans degat."""
import glob,re,os,shutil
from PIL import Image,ImageDraw,ImageFont
S='/tmp/claude-0/s/676820219990/scratchpad/equipes/';D=S+'beton29/pret/'
im=Image.effect_noise((1024,512),9).convert('L');im=Image.merge('RGB',[im.point(lambda v,k=k:int(k+(v-128)*.5)) for k in(222,210,184)]);d=ImageDraw.Draw(im)
for i,t in enumerate(('HÔTEL DE VILLE','BÉTON-FRAIS','CENTRALE À BÉTON','BASE VIE')):
    y=i*128;F='/usr/share/fonts/truetype/liberation/LiberationSerif-Bold.ttf';s=112
    while ImageFont.truetype(F,s).getlength(t)>960: s-=2
    f=ImageFont.truetype(F,s);d.rectangle((8,y+8,1015,y+119),outline=(96,70,50),width=4);d.text((513,y+66),t,font=f,fill=(245,238,220),anchor='mm');d.text((511,y+63),t,font=f,fill=(38,22,14),anchor='mm')
im.save(D+'bf_enseigne_col.webp',quality=92);shutil.copyfile(S+'port29/pret/pr_horloge_col.webp',D+'bf_horloge_col.webp')
s=set()
for f in glob.glob(D+'*.json'): s|=set(re.findall(r'\w+\.webp',open(f).read()))
for f in sorted(s):
    if not os.path.exists(D+f):
        if f.startswith('im_'): shutil.copyfile(S+'batir/pret/'+f,D+f)
        elif f.startswith('vt_'): print('image du jeu',f,[d for d in('vertige','rue','final') if os.path.exists(S+d+'/pret/'+f)],os.path.exists(S+'final/pret3/'+f))
