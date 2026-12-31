"""images5.py : refait plus fines les images dont la source plus grande est gardee (memes couleurs) -> images/*.webp. On garde l'image du jeu agrandie et on y remet seulement le detail fin de la source ; rien la ou la source differe (marque effacee, rouille ajoutee)."""
import os,sys,json;import numpy as np;from PIL import Image,ImageFilter;Image.MAX_IMAGE_PIXELS=None
E='/tmp/claude-0/s/676820219990/scratchpad/equipes/';P=E+'final/etat/pret/';S=json.load(open(E+'remplit/flou5/sources.json'));O=E+'remplit/flou5/images/';os.makedirs(O,exist_ok=True)
CAR=E+'batir/sorties/car_col.png';BL=E+'transport/sorties/tv_break_bleu_col.png'
L={'tv_station':(E+'libres/sk/pompe2/textures/material_baseColor.png',3072),'idm_sousmarin':(0,2560),'pk_ep_bleu':(BL,1024),'pk_ep_brun':(0,1024),'tv_cf_car':(CAR,1024),'tv_cf_car2':(CAR,1024),'bf_bull':(0,2048),'idm_tour_garde':(0,2048),'er_m_tablecantine':(0,1024)}
R={}
for q,(s,c) in L.items():
    q+='_col.webp';s=s or S[q][4];im=Image.open(P+q);A=im.getchannel('A') if 'A' in im.getbands() else None;J=im.convert('RGB');W,H=J.size;T=(c,c*H//W);X=Image.open(s).convert('RGB').resize(T,Image.LANCZOS);v=lambda a:np.asarray(a).astype('f4')
    pe,j=v(X.resize((W,H),Image.BOX)),v(J);p0,j0=(z.astype('f8')-z.mean((0,1),dtype='f8') for z in(pe,j));a=((p0*j0).sum((0,1))/(p0*p0).sum((0,1))).clip(.2,1.5).astype('f4')
    fl=lambda a,r:v(Image.fromarray(a.clip(0,255).astype('u1')).filter(ImageFilter.GaussianBlur(r)));dj,dp=(j-fl(j,3)).mean(2),((pe-fl(pe,3))*a).mean(2);d=np.abs(dj-dp);m=1-np.clip((fl(d,2)-5)/6,0,1)      # 1 : meme dessin fin, 0 : la source n'est plus la meme ici
    g=v(X)-v(X.resize((W,H),Image.BOX).resize(T,Image.BICUBIC));n=v(J.resize(T,Image.BICUBIC))+g*a*v(Image.fromarray((m*255).astype('u1')).resize(T,Image.BILINEAR))[...,None]/255
    N=Image.fromarray(n.clip(0,255).astype('u1'));A and N.putalpha(A.resize(T,Image.LANCZOS));N.save(O+q,quality=82,method=4);b=v(N.convert('RGB').resize((W,H),Image.BOX))
    R[q]=[W,H];print(q,(W,H),T,'ecart de couleur',round(float(np.abs(b-j).mean()),2),'detail remis sur',round(float(m.mean()),2),'gain',np.round(a,2),os.path.getsize(P+q)//1024,'->',os.path.getsize(O+q)//1024,'Ko')
json.dump(R,open(O+'avant.json','w'))
