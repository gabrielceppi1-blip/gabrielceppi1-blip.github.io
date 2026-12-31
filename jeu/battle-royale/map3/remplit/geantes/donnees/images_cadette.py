"""images_cadette.py : planche de 128 vitres de bureaux (16 x 8 : la ligne = la part de ciel qui s y reflete) et panneaux d aluminium clair -> pret/gt_bureau_{col,arm}.webp, gt_alu_col.webp"""
import numpy as np
from PIL import Image,ImageDraw
O='/tmp/claude-0/s/676820219990/scratchpad/equipes/remplit/geantes/pret/';rg=np.random.default_rng(7);W,Hh=128,256;NC,NR=16,8
def doux(h,w,s): z=np.fft.ifft2(np.fft.fft2(rg.normal(0,1,(h,w)))*np.exp(-((np.fft.fftfreq(h)[:,None]**2+np.fft.fftfreq(w)[None]**2)*(s*s*20)))).real;return z/z.std()
C=np.zeros((Hh*NR,W*NC,3),'f4');A=np.zeros((Hh*NR,W*NC,3),'f4');yy=np.linspace(0,1,Hh)[:,None]
ya=int(Hh*.05);yb=int(Hh*.79)          # la vitre : de 3,08 m a 0,68 m ; dessous, l allege d email bleu gris
for r in range(NR):
    for c in range(NC):
        im=Image.new('RGB',(W,Hh),(24,38,46));d=ImageDraw.Draw(im);t=(c*5+r*3)%16;lum=t in(2,7,11);h=yb-ya
        if lum:         # bureau allume : plafond clair, deux rampes, mur du fond
            d.rectangle((0,ya,W,yb),fill=(118,104,78));d.polygon([(0,ya),(W,ya),(W*.8,ya+h*.24),(W*.2,ya+h*.24)],fill=(196,180,140));[d.polygon([(W*a,ya+3),(W*(a+.12),ya+3),(W*(.5+(a-.44)*.62+.06),ya+h*.21),(W*(.5+(a-.44)*.62),ya+h*.21)],fill=(255,244,206)) for a in(.16,.70)];d.rectangle((W*.2,ya+h*.24,W*.8,ya+h*.72),fill=(146,128,96))
        else: d.polygon([(0,ya),(W,ya),(W*.78,ya+h*.22),(W*.22,ya+h*.22)],fill=(40,56,62));d.rectangle((W*.22,ya+h*.22,W*.78,ya+h*.7),fill=(32,47,54))
        if t%3!=1:      # mobilier : table, ecran, chaise, plante
            k=(14,22,26);x=W*(.12+.05*(t%5));d.rectangle((x,yb-h*.27,x+W*.52,yb-h*.245),fill=k);d.rectangle((x+W*.12,yb-h*.42,x+W*.34,yb-h*.28),fill=k if not lum else (60,96,120));d.rectangle((x+W*.04,yb-h*.25,x+W*.07,yb),fill=k);d.rectangle((x+W*.45,yb-h*.25,x+W*.48,yb),fill=k)
        if t%5==3: d.ellipse((W*.68,yb-h*.5,W*.95,yb-h*.18),fill=(34,58,40));d.rectangle((W*.77,yb-h*.2,W*.86,yb),fill=(120,110,96))
        v=np.asarray(im,'f4').copy();s=(0,.30,.52,0,.18,.70,.42,0,.60,.26,0,.12,.48,.86,0,.36)[t]      # stores baisses
        if s: n=int(h*s);l=np.arange(n)%7/7;v[ya:ya+n]=np.array((206,206,198))*(.70+.30*l)[:,None,None];v[ya+n:ya+n+3]=(120,122,120)
        f=(.10,.17,.25,.33,.42,.52,.63,.74)[r];q=doux(Hh,W,26)*.05+(.5-yy)*.16;g=np.clip(q+.32+r*.03,0,1)[...,None]
        sky=np.array((112,158,204),'f4')*(1-g)+np.array((232,238,242),'f4')*g;m=np.clip(f+q*.55,.04,.9)[...,None];v=v*(1-m)+sky*m
        v[yb:]=np.array((58,88,104),'f4')*(1-f*.5)+np.array((150,184,208),'f4')*f*.5;v[yb:]*=(1+.05*doux(Hh,W,12)[yb:])[...,None];v[yb:yb+4]=(214,218,220);v[yb+4:yb+6]*=.5;v[:ya]=v[yb+20:yb+20+ya];v[ya-3:ya]=(196,202,205);v[ya:ya+4]*=.55
        v[:,:3]=(206,211,214);v[:,-3:]=(206,211,214);v[:,3:6]*=.72;C[r*Hh:(r+1)*Hh,c*W:(c+1)*W]=v
        a=np.zeros((Hh,W,3),'f4');a[...,0]=255;a[...,1]=26;a[...,2]=92;a[yb:,:,1]=58;a[yb:,:,2]=40;a[:,:3]=(255,110,40);a[:,-3:]=(255,110,40);A[r*Hh:(r+1)*Hh,c*W:(c+1)*W]=a
sv=lambda a,f,q:Image.fromarray(np.clip(a,0,255).astype('u1')).save(O+f,quality=q,method=5)
sv(C,'gt_bureau_col.webp',88);sv(np.asarray(Image.fromarray(A.astype('u1')).resize((1024,1024))),'gt_bureau_arm.webp',80)
t=1024;y,x=np.mgrid[0:t,0:t]/t*3.;fx=np.minimum(x%1.5,1.5-x%1.5);fy=np.minimum(y%1.,1-y%1.);j=np.minimum(fx,fy);p=rg.uniform(-.022,.022,(3,2))[np.floor(y).astype(int)%3,np.floor(x/1.5).astype(int)%2]
c=np.array((206,210,210),'f4')*(1+p+.018*doux(t,t,40)+.012*doux(t,t,3))[...,None];c*=(1-.55*np.exp(-(j/.009)**2))[...,None];sv(c,'gt_alu_col.webp',85)
