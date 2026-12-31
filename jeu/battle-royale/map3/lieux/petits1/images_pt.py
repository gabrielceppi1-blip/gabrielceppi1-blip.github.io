"""images_pt.py : enseignes, toile des ailes, lauzes claires -> pret/pt_*.webp (les autres matieres sont copiees de la scierie et du hameau)"""
import numpy as np
from PIL import Image,ImageDraw,ImageFont
O='/tmp/claude-0/s/676820219990/scratchpad/equipes/petits1/pret/';H='/tmp/claude-0/s/676820219990/scratchpad/equipes/hameau/pret/hb_';W=np.array([.3,.59,.11],'f4');F='/usr/share/fonts/truetype/liberation/LiberationSerif-Bold.ttf'
sort=lambda a,f,q=84:Image.fromarray(np.clip(a,0,255).astype('u1')).save(O+f,quality=q,method=5)
bois=np.asarray(Image.open(O+'pt_br_col.webp').convert('RGB').resize((1024,340)),'f4')@W;bois=np.tile(bois/bois.mean(),(1,2));B=np.zeros((2048,2048,3),'f4')+np.array((40,74,54));FD=[(46,92,66),(66,112,148),(140,66,46)]
for y0,c in zip((0,340,680),FD): B[y0:y0+340]=np.clip(bois,.6,1.35)[...,None]**.8*np.array(c,'f4')
im=Image.fromarray(np.clip(B,0,255).astype('u1'));d=ImageDraw.Draw(im)
for s,(x0,y0,w_,h_) in{'BUVETTE':(0,0,2048,340),'LE VIEUX MOULIN':(0,340,2048,340),'LA BERGERIE':(0,680,2048,340)}.items():
    d.rectangle((x0+16,y0+16,x0+w_-17,y0+h_-17),outline=(236,216,170),width=8);z=h_
    while True:
        fo=ImageFont.truetype(F,z);b=d.textbbox((0,0),s,font=fo)
        if b[2]-b[0]<w_*.86 and b[3]-b[1]<h_*.62: break
        z-=4
    d.text((x0+w_/2-(b[0]+b[2])/2,y0+h_/2-(b[1]+b[3])/2),s,font=fo,fill=(248,234,200))
im.resize((1024,1024),Image.LANCZOS).save(O+'pt_lettres_col.webp',quality=86,method=5);open(O+'../donnees/lettres_pt.py','w').write("CEL={'buv':(0,0,2048,340),'mou':(0,340,2048,340),'ber':(0,680,2048,340),'raie':(0,900,2048,64)}\n")
t=512;y,x=np.mgrid[:t,:t];rg=np.random.default_rng(3);g=np.fft.ifft2(np.fft.fft2(rg.normal(0,1,(t,t)))*np.exp(-((np.fft.fftfreq(t)[:,None]**2+np.fft.fftfreq(t)[None]**2)*9000))).real;g/=g.std()
l=1+.035*np.sin(x*np.pi/2)*np.sin(y*np.pi/2)+.025*g+rg.normal(0,.02,(t,t));l-=.13*(np.abs(x%256-128)<2)+.08*(np.abs(y%256-128)<1.5);sort(l[...,None]*np.array((236,224,196)),'pt_toi_col.webp',80)
import shutil
a=np.asarray(Image.open(H+'ard_col.webp').convert('RGB'),'f4');m=(a@W)[...,None];mo=m.mean();lig=m.mean(1,keepdims=True);m2=m/np.clip(lig/mo,.6,1.6)**.8;c=np.clip(1+(m2/mo-1)*1.35,.35,1.7);g2=np.kron(g[::2,::2],np.ones((4,4)))[:a.shape[0],:a.shape[1],None]
sort((a/np.maximum(m,1))**.8*c*(1+.05*g2)*np.array((168,148,120)),'pt_lau_col.webp',84);sort(c*(1+.05*g2)*np.array((132,144,154)),'pt_ard_col.webp',84);print('images')
shutil.copyfile('/tmp/claude-0/s/676820219990/scratchpad/equipes/ferme/pret/bo_crm_col.webp',O+'pt_crm_col.webp')
