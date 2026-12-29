"""affiches.py : les 24 vraies affiches (WPA Posters, Library of Congress) coupees a leur papier, un peu passees au soleil -> pret/ca_affiches_a_col.webp (16, campagne), ca_affiches_b_col.webp (8, ville), et affiches/planche_nette.jpg"""
import json,numpy as np
from PIL import Image,ImageFilter,ImageDraw
D='/tmp/claude-0/s/676820219990/scratchpad/equipes/campagne/';rng=np.random.default_rng(4)
R={1:(.02,.985,.01,.985),6:(.028,.968,.022,.978),9:(.032,.972,.03,.978),11:(.155,.835,.075,.91),12:(.085,.92,.055,.955),13:(.175,.85,.125,.945),15:(.012,.988,.02,.98),18:(.028,.972,.018,.982),20:(.03,.98,.025,.965),22:(.03,.962,.02,.965),25:(.012,.982,.012,.982),28:(.14,.88,.105,.865),30:(.15,.845,.095,.86),34:(.04,.96,.024,.976),35:(.04,.96,.02,.975),40:(.028,.975,.014,.98),41:(.026,.97,.03,.975),43:(.02,.975,.028,.98),44:(.04,.965,.03,.975),47:(.05,.94,.05,.965),48:(.035,.965,.024,.976),49:(.12,.885,.12,.80),50:(.06,.94,.05,.91),58:(.05,.98,.02,.98)}
A=[(6,9),(11,12),(18,43),(28,30),(34,47),(41,44),(48,13),(25,22)];VIL=[1,20,15,35,40,49,50,58];W,H=512,768
def bruit(h,w,f):
    o=np.zeros((h,w));k=1.
    for i in range(4): n=f*2**i;o+=np.asarray(Image.fromarray(rng.random((n*3//2,n)).astype('f4')).resize((w,h),Image.BICUBIC))*k;k*=.55
    return (o-o.min())/np.ptp(o)
def nette(n):
    im=Image.open(D+'affiches/brut/%02d.jpg'%n).convert('RGB');w,h=im.size;a,b,c,d=R[n];im=im.crop((int(a*w),int(c*h),int(b*w),int(d*h)))
    if im.width>im.height: im=im.rotate(90,expand=True)      # the only wide one lies on its side in the sheet
    p=np.asarray(im.resize((W,H),Image.LANCZOS),float)/255
    g=p.mean(2,keepdims=True);p=p*.95+g*.05;p=p*.94+np.array([.045,.04,.028])                      # sun-bleached, blacks lifted
    b1,b2=bruit(H,W,3)[...,None],bruit(H,W,40)[...,None];p=p*(.90+.14*b1)*(.965+.07*b2)
    yy,xx=np.mgrid[0:H,0:W];
    for y in(H//2,): p*=1-.13*np.exp(-((yy-y-2*np.sin(xx/60))/1.6)**2)[...,None];p+=.05*np.exp(-((yy-y-4)/2.)**2)[...,None]
    p*=1-.13*np.exp(-((xx-W/2-2*np.sin(yy/70))/1.6)**2)[...,None]                                                  # folds of the paper
    e=np.minimum(np.minimum(xx,W-1-xx),np.minimum(yy,H-1-yy));u=np.clip((9*b1[...,0]+2-e)/5,0,1)[...,None];p=p*(1-u)+np.array([.83,.79,.68])*(.85+.2*b2)*u     # worn white edge
    return Image.fromarray((p.clip(0,1)*255).astype('u1'))
N={n:nette(n) for n in R};a=Image.new('RGB',(4*W,4*H));ORD=[n for q in A for n in q];CASE={}
for i,n in enumerate(ORD): a.paste(N[n],(i%4*W,i//4*H));CASE[n]=('a',i%4/4,(i%4+1)/4,(i//4)/4,(i//4+1)/4)
b=Image.new('RGB',(4*W,2*H))
for i,n in enumerate(VIL): b.paste(N[n],(i%4*W,i//4*H));CASE[n]=('b',i%4/4,(i%4+1)/4,(i//4)/2,(i//4+1)/2)
a.save(D+'pret/ca_affiches_a_col.webp',quality=76,method=6);b.save(D+'pret/ca_affiches_b_col.webp',quality=76,method=6);json.dump(dict(cases=CASE,duos=A,ville=VIL+[18,34]),open(D+'donnees/cases.json','w'))
o=Image.new('RGB',(8*200,3*300),(200,200,200));[o.paste((N[n] if n!=15 else N[n]).resize((190,285),Image.LANCZOS),(i%8*200+5,i//8*300+7)) for i,n in enumerate(ORD+VIL)];o.save(D+'affiches/planche_nette.jpg',quality=88)
