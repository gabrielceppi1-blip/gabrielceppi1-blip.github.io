"""images_sf2.py : brique blanche nette (sf_brblanc) tiree de celle du kit, et deux enseignes refaites (hopital, urgences) dans la planche sf_signes. Se relance sans degat."""
import json,os,glob,shutil,numpy as np
from PIL import Image,ImageDraw,ImageFont,ImageFilter
D='/tmp/claude-0/s/676820219990/scratchpad/equipes/hopital29/';I=D+'../batir/pret/'
im=Image.open(I+'im_rouge_col.webp')      # la photo de brique la plus lisible
im=im.convert('RGB');a=np.asarray(im).astype(float);print('blanc',im.size,a.mean((0,1)).round())
n=im.size[0];T=np.tile(a,(3,3,1));f=lambda k:np.asarray(Image.fromarray(T.clip(0,255).astype('uint8')).filter(ImageFilter.GaussianBlur(k))).astype(float)[n:2*n,n:2*n]
b=f(n/14);d=(a-b).mean(2,keepdims=True);d=d/d.std()*17;d=np.clip(d,-62,34);g=(b.mean(2,keepdims=True)-b.mean())*.15;o=np.array([212,203,184.])+d*np.array([1,1.02,1.06])+g;Image.fromarray(o.clip(0,255).astype('uint8')).save(D+'pret/sf_brblanc_col.webp',quality=86)
C=json.load(open(D+'donnees/signes_sf.json'));p=D+'pret/sf_signes_col.webp';sv=D+'donnees/avant/sf_signes_col.webp';os.path.exists(sv) or shutil.copyfile(p,sv);A=Image.open(sv).convert('RGB');k=A.size[0]/C['_'][0]
F=[q for q in glob.glob('/usr/share/fonts/**/*.ttf',recursive=True) if 'Serif' in q and 'Bold' in q and 'Italic' not in q and 'Oblique' not in q] or glob.glob('/usr/share/fonts/**/*Bold*.ttf',recursive=True);F.sort(key=lambda q:('Liberation' not in q,len(q)));print(F[:2])
def cel(n,fond,encre,mot,croix=None):
    x,y,w,h=[int(round(v*k)) for v in C[n]];s=3;c=Image.new('RGB',(w*s,h*s),fond);d=ImageDraw.Draw(c);e=int(h*s*.07);d.rectangle((e,e,w*s-e,h*s-e),outline=encre,width=max(2,e//2));z=int(h*s*.6);gx=int(h*s*.95) if croix else e*3
    while True:
        f=ImageFont.truetype(F[0],z);q=d.textbbox((0,0),mot,font=f)
        if q[2]-q[0]<w*s-gx-e*4 or z<8: break
        z-=2
    d.text((gx+(w*s-gx-e*3-(q[2]-q[0]))/2-q[0],(h*s-(q[3]-q[1]))/2-q[1]),mot,font=f,fill=encre)
    if croix: m=h*s/2;u=h*s*.26;v=h*s*.09;d.rectangle((m-u*1.25,m-u*1.25,m+u*1.25,m+u*1.25),fill=(240,236,226));d.rectangle((m-u,m-v,m+u,m+v),fill=croix);d.rectangle((m-v,m-u,m+v,m+u),fill=croix)
    A.paste(c.resize((w,h),Image.LANCZOS),(x,y));print(n,w,h)
cel('hopital',(24,66,48),(240,232,208),'HÔPITAL SANG-FROID',(176,26,26));cel('urgences',(170,26,26),(246,240,228),'URGENCES',(170,26,26));V,K=(24,66,48),(240,232,208)
for n_,m_ in dict(cafet='CAFÉTÉRIA DU JARDIN',linge='LINGERIE',pharmacie='PHARMACIE',maternite='MATERNITÉ',labo='LABORATOIRE',admin='ADMINISTRATION',ecole='ÉCOLE DE SANTÉ',centrale='CENTRALE',enfants='PAVILLON DES ENFANTS').items(): cel(n_,V,K,m_,(176,26,26) if n_ in('pharmacie','maternite') else None)
cel('garage',(170,26,26),(246,240,228),'GARAGE DES AMBULANCES');A.save(p,quality=90)
