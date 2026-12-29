"""images_mr.py : planches rayees bleu/creme et rouge/creme, planches unies, crepi blanc et rouge du phare, bardeaux bleus et rouges, ponton, enseignes -> pret/mr_*.webp. Les autres images viennent de la ferme et du kit batir (noms bo_*, im_*)."""
import numpy as np,math,os
from PIL import Image,ImageDraw,ImageFont
S='/tmp/claude-0/s/676820219990/scratchpad/equipes/';D=S+'plage/';O=D+'pret/';F_=S+'ferme/pret/';W=np.array([.3,.59,.11],'f4');rg=np.random.default_rng(7)
lis=lambda f,t=None:np.asarray((lambda i:i if t is None else i.resize((t,t),Image.LANCZOS))(Image.open(f).convert('RGB')),'f4')
def sort(a,f,q=84): Image.fromarray(np.clip(a,0,255).astype('u1')).save(O+f,quality=q,method=5)
def teint(a,ton,k=.7,c=.25,lo=.55,hi=1.4): l=a@W;l=np.clip(l/l.mean(),lo,hi)**k;m=np.clip(a/a.reshape(-1,3).mean(0),.6,1.5);return np.array(ton,'f4')*l[...,None]*(1-c+c*m)
def doux(t,s): z=np.fft.ifft2(np.fft.fft2(rg.normal(0,1,(t,t)))*np.exp(-((np.fft.fftfreq(t)[:,None]**2+np.fft.fftfreq(t)[None]**2)*(s*s*20)))).real;return z/z.std()
BLEU,ROUG,CRE=np.array((96,142,170),'f4'),np.array((186,62,50),'f4'),np.array((236,222,192),'f4');BOIS=np.array((176,150,116),'f4')
# planches verticales de 20 cm (2 m, 10 planches) : grain du bois, joint sombre, peinture usee par le sel
t=1024;g=lis(F_+'bo_bv_col.webp',t)@W;import PIL.ImageFilter as PF
g=g-np.asarray(Image.fromarray(np.clip(g,0,255).astype('u1')).filter(PF.GaussianBlur(26)),'f4');g=1+np.clip(g/g.std()*.045,-.16,.12);xx=(np.arange(t)[None]+.5)/t*10;k=np.floor(xx).astype(int)%10;f=xx-np.floor(xx);joint=1-.52*np.exp(-(np.minimum(f,1-f)/.022)**2);var=1+rg.uniform(-.05,.05,10)[k]
us=doux(t,3)*.6+doux(t,1.2)*.5+doux(t,20)*.7;us=np.clip(us-1.45,0,1)[...,None]*.75
for n,a,b in(('rb',BLEU,CRE),('rr',ROUG,CRE),('cv',CRE,CRE),('bl',BLEU,BLEU)):
    c=np.where((k%2==0)[...,None],a,b)*np.ones((t,t,1),'f4')*(g*joint*var)[...,None];sort(c*(1-us)+BOIS*g[...,None]*us,'mr_%s_col.webp'%n,85)
h=(joint*g);dx=(np.roll(h,-1,1)-np.roll(h,1,1))*2.2;dy=(np.roll(h,-1,0)-np.roll(h,1,0))*1.2;n=np.stack([-dx,dy,np.ones_like(h)],-1);n/=np.linalg.norm(n,axis=-1,keepdims=True);sort(np.asarray(Image.fromarray(np.clip(n*127.5+127.5,0,255).astype('u1')).resize((512,512)),'f4'),'mr_pl_nor.webp',82);a=np.zeros((64,64,3),'f4');a[...,0]=235;a[...,1]=205;sort(a,'mr_pl_arm.webp')
# crepi du phare (3 m) : taches de sel, petites ecailles qui montrent le mur creme dessous
e=lis(S+'batir/pret/im_enduit_col.webp',t);ec=np.clip(doux(t,4)*.7+doux(t,14)*.8-2.0,0,1)[...,None]
sort(np.array((240,231,210),'f4')*(1+.012*doux(t,1.5)+.006*doux(t,5))[...,None],'mr_cb_col.webp',84)      # blanc casse uni
for n,ton in(('cg',(188,58,46)),): c=teint(e,ton,.8,.15,.6,1.25)*(1+.035*doux(t,40)+.02*doux(t,6))[...,None];sort(c*(1-ec)+np.array((214,196,164),'f4')*ec,'mr_%s_col.webp'%n,84)
sort(teint(lis(F_+'bo_toi_col.webp'),(104,144,168),.85,.12),'mr_tb_col.webp',84);sort(teint(lis(F_+'bo_toi_col.webp'),(184,72,56),.85,.12),'mr_tr_col.webp',84)
# lames du ponton : 16 lames de 15 cm sur 2,4 m, en longueur (verticales dans l'image), un bout de lame par lame, jamais aligne avec sa voisine
nl=16;yy,xx=np.mgrid[0:t,0:t].astype('f4');xx=(xx+.5)/t*nl;k=xx.astype(int)%nl;f=xx-np.floor(xx);bout=((np.arange(nl)*7%nl+rg.uniform(.15,.85,nl))/nl*t)[k];dy=np.abs((yy-bout+t/2)%t-t/2)
fi=lambda sx,sy:(lambda z:z/z.std())(np.fft.ifft2(np.fft.fft2(rg.normal(0,1,(t,t)))*np.exp(-20*((np.fft.fftfreq(t)[:,None]*sy)**2+(np.fft.fftfreq(t)[None]*sx)**2))).real)
gr=fi(1.2,60)*.05+fi(3.5,130)*.055+fi(.7,8)*.02;ton_=(1+rg.uniform(-.085,.085,nl))[k];chaud=rg.uniform(-.03,.03,nl)[k]
rai=1-.72*np.exp(-(np.minimum(f,1-f)/.026)**2);bo=1-.62*np.exp(-(dy/2.4)**2);clou=np.zeros((t,t),'f4')
for c_ in(.22,.78): clou=np.maximum(clou,np.exp(-(((f-c_)*t/nl)**2+(dy-11)**2)/7.))
h=rai*bo;c=np.array((190,152,110),'f4')*(h*ton_*(1+gr)*(1-.5*clou))[...,None]*np.stack([1+chaud,np.ones_like(chaud),1-chaud],-1);sort(c,'mr_po_col.webp',86)
h=h*(1+gr*.5);dx=(np.roll(h,-1,1)-np.roll(h,1,1))*2.;dy=(np.roll(h,-1,0)-np.roll(h,1,0))*2.;n=np.stack([-dx,dy,np.ones_like(h)],-1);n/=np.linalg.norm(n,axis=-1,keepdims=True);sort(np.asarray(Image.fromarray(np.clip(n*127.5+127.5,0,255).astype('u1')).resize((512,512)),'f4'),'mr_po_nor.webp',82)
# enseignes : fond creme, lettres bleues ; numeros des cabines
B=np.zeros((2048,2048,3),'f4')+CRE*.99;B*=(1+.02*doux(2048,30)+.015*doux(2048,4))[...,None];B[900:964]=BLEU;im=Image.fromarray(np.clip(B,0,255).astype('u1'));d=ImageDraw.Draw(im);F='/usr/share/fonts/truetype/liberation/LiberationSerif-Bold.ttf'
CEL={'raie':(0,900,2048,64)};T=dict(nom=('MARÉE-BASSE',0,0,2048,300,(52,96,128)),cafe=('CAFÉ DE LA JETÉE',0,300,2048,300,(52,96,128)),sec=('SECOURS',0,600,1024,200,(178,46,36)),cab=('CABINES',1024,600,1024,200,(52,96,128)),phare=('LE PHARE',0,1200,1024,200,(178,46,36)));T.update({'n%d'%(i+1):(str(i+1),170*i,1000,170,170,(52,96,128)) for i in range(12)})
for k_,(s,x0,y0,w_,h_,co) in T.items():
    CEL[k_]=(x0,y0,w_,h_);m=8 if h_>180 else 6;d.rectangle((x0+m,y0+m,x0+w_-m-1,y0+h_-m-1),outline=co,width=m);z=h_
    while True:
        fo=ImageFont.truetype(F,z);q=d.textbbox((0,0),s,font=fo)
        if q[2]-q[0]<w_*(.84 if h_>180 else .7) and q[3]-q[1]<h_*.60: break
        z-=3
    d.text((x0+w_/2-(q[0]+q[2])/2,y0+h_/2-(q[1]+q[3])/2),s,font=fo,fill=co)
im.save(O+'mr_lettres_col.webp',quality=86,method=5);open(D+'donnees/lettres_mr.py','w').write('CEL='+repr(CEL)+'\n')
# le parasol de la fete, bleu vif -> rouge passe
q=lis(S+'fete/pret/tv_gf_parasol_col.webp');m=(q[...,2]>q[...,0]+22)&(q[...,2]>q[...,1]+8);l=q@W;l=np.clip(l/np.median(l[m]),.55,1.35);q=np.where(m[...,None],ROUG*1.06*l[...,None],q);sort(q,'mr_parasol_col.webp',86)
# seulement pour la visionneuse : l'eau
t=512;c=np.array((74,140,160),'f4')*(1+.07*doux(t,9)+.05*doux(t,3))[...,None];Image.fromarray(np.clip(c,0,255).astype('u1')).save(D+'essai/img/mr_eau_col.webp',quality=80);print('images faites',sum(os.path.getsize(O+f) for f in os.listdir(O))//1024,'Ko')
