"""matieres29.py : gazon clair, bois peints, feuille d'enseignes gravees et tableau d'affichage, cadran. Ecrit pret/cf_*.webp. Se lance apres matieres_cf.py"""
import shutil,numpy as np
from matieres_cf import br,sav,nor,O,nd
from PIL import Image,ImageDraw,ImageFont
S='/tmp/claude-0/s/676820219990/scratchpad/equipes/'
a=np.asarray(Image.open(O+'cf_gazon_col.webp').convert('RGB'),'f4')/255;sav('cf_gazon2_col',a*np.array([1.30,1.20,1.10]),76);sav('cf_gazon_col',a*np.array([.86,.90,.86]),76)
t=1024;x=np.arange(t)/t*8;k=x%1;n=(x.astype(int))%8;rg=np.random.default_rng(5);joint=np.clip(np.minimum(k,1-k)*26,0,1);g=br(t,0,70,(46,.9));pl=nd.gaussian_filter(np.random.default_rng(71).standard_normal((t,t)),(26,3),mode='wrap');pl/=pl.std();use=np.clip((pl-1.55)*2.4,0,1)[...,None]
for i,(nom,c) in enumerate((('bleu',(104,140,162)),('creme',(226,214,186)))):
    v=1+.045*rg.standard_normal(8)[n]+.030*g+.025*br(t,60,72+i);A=np.array(c)/255*v[...,None];bo=np.array([.44,.36,.28])*(1+.16*g)[...,None];A=A*(1-use)+bo*use;A*=(.42+.58*joint)[None,:,None];sav('cf_bois%s_col'%nom,A,80)
nor('cf_bois_nor',np.broadcast_to(joint,(t,t))*.9-use[...,0]*.12+.02*g,1.1,78)
W,H=2048,1536;im=Image.effect_noise((W,H),9).convert('L');im=Image.merge('RGB',[im.point(lambda v,k=k:int(k+(v-128)*.5)) for k in(226,214,188)]);d=ImageDraw.Draw(im);F='/usr/share/fonts/truetype/liberation/LiberationSerif-Bold.ttf';FS='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
def ecr(x,y,w,h,s,f=(34,62,92),fond=None,cad=(52,92,132),po=F,m=.80):
    if fond: d.rectangle((x,y,x+w-1,y+h-1),fill=fond)
    d.rectangle((x+8,y+8,x+w-9,y+h-9),outline=cad,width=max(4,h//40));k=int(h*m)
    while ImageFont.truetype(po,k).getlength(s)>w*.90: k-=2
    q=ImageFont.truetype(po,k);d.text((x+w/2+k//50+1,y+h/2+k//40+1),s,font=q,fill=(248,242,226) if not fond else tuple(int(v*.6) for v in fond),anchor='mm');d.text((x+w/2,y+h/2),s,font=q,fill=f,anchor='mm')
ecr(0,0,2048,256,'STADE COUP-FRANC')
for i,s in enumerate(('CLUB-HOUSE','GYMNASE','BAR DES SUPPORTERS','VESTIAIRES','TRIBUNE NORD','BUVETTE','COUP-FRANC','SALON DU CLUB','SORTIE','DOMICILE','VISITEURS','DEPUIS 1924')): ecr(i%2*1024,256+i//2*128,1024,128,s)
B_,C_,R_,J_=(58,98,134),(240,230,206),(146,62,46),(236,196,96)
d.rectangle((0,1024,1023,1535),fill=(44,74,104));d.rectangle((10,1034,1013,1525),outline=C_,width=6);d.rectangle((10,1034,1013,1112),fill=C_);tx=lambda p,s,k,f,po=FS:d.text(p,s,font=ImageFont.truetype(po,k),fill=f,anchor='mm')
tx((512,1073),'STADE COUP-FRANC',58,(34,62,92),F);tx((270,1160),'COUP-FRANC',52,C_);tx((754,1160),'VISITEURS',52,C_)
for x,s in((270,'2'),(754,'1')): d.rectangle((x-90,1200,x+90,1420),fill=(22,34,48),outline=C_,width=4);tx((x,1312),s,200,J_)
tx((512,1310),"73'",92,C_);tx((512,1475),'DEUXIEME MI-TEMPS',46,J_)
for i,(s,f,e) in enumerate((('OSTREVAL ÉNERGIE',B_,C_),('BOISSONS LUMÉO',R_,C_),('KOBA LA SUPÉRETTE',C_,R_),('CYCLES ROVAN',C_,B_),('RADIO DES TOITS',B_,J_),('BRIQUETERIE DU LAC',R_,C_),('GARAGE TELLIN',C_,B_),('PAIN DORÉ',J_,(60,40,30)))): ecr(1024+i%2*512,1024+i//2*128,512,128,s,e,f,e,FS,.52)
im.save(O+'cf_enseigne_col.webp',quality=88);shutil.copyfile(S+'port29/pret/pr_horloge_col.webp',O+'cf_horloge_col.webp');print('images ok')
