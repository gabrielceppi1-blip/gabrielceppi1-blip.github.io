from PIL import Image,ImageDraw,ImageFont
I=lambda f:Image.open(f).convert('RGB');W,H=600,338
N1='petit_avant_navire_VIEUX_navire_quai_w_960';N2='petit_apres_navire_NEUF_navire_quai_w_960'
L=[('avant5/clerv_rue','apres8/clerv_rue'),('avant5/baie','apres8/baie'),('avant2/lilas_arme','apres6/lilas_arme'),('avant5/dedans','apres8/dedans'),(N1+'/milieu',N2+'/milieu'),('petit_avant/seuil','petit_apres/seuil'),('x','x')]
o=Image.new('RGB',(W*2,H*len(L)))
for k,(a,b) in enumerate(L):
    for j,f in enumerate((a,b)):
        i=I(('avant5/clerv_rue' if j==0 else 'apres8/clerv_rue')+'.jpg').crop((0,540-H,W,540)) if f=='x' else I(f+'.jpg').resize((W,H),Image.LANCZOS)
        o.paste(i,(j*W,k*H))
d=ImageDraw.Draw(o);T=ImageFont.truetype('DejaVuSans.ttf',15)
for j,t in enumerate(('AVANT (V2.5)','APRÈS (beauté V2.6)')): d.rectangle((j*W,0,j*W+170,22),fill=(20,20,20));d.text((j*W+6,2),t,fill=(255,255,255),font=T)
o.save('AVANT_APRES.jpg',quality=87)
