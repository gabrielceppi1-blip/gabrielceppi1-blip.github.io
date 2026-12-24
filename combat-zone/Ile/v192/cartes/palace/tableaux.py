"""Four seascapes painted by code (our own): the pictures on the walls of the hotel."""
import numpy as np
from PIL import Image, ImageFilter
N=384; rs=np.random.RandomState(7)
def bruit(w,h,sx,sy,o=5):
    a=np.zeros((h,w),np.float32); k=1.;s=0
    for i in range(o):
        gx,gy=max(2,int(sx*2**i)),max(2,int(sy*2**i)); g=rs.rand(gy,gx).astype(np.float32); a+=np.asarray(Image.fromarray(g).resize((w,h),Image.BICUBIC))*k; s+=k; k*=.55
    return a/s
def mel(a,b,t): t=np.clip(t,0,1)[...,None]; return a*(1-t)+b*t
c=lambda *v: np.array(v,np.float32)
def marine(cielh,cielb,nuage,mer1,mer2,hz,soleil=None,falaise=None,voile=None):
    y,x=np.mgrid[0:N,0:N].astype(np.float32)/N; im=mel(np.ones((N,N,3),np.float32)*cielh,cielb,(y/hz)**1.3); n=bruit(N,N,3,5); n2=bruit(N,N,6,14); im=mel(im,nuage,np.clip((n*.7+n2*.3-.48)*5,0,1)*.85)
    if soleil: d=np.hypot(x-soleil[0],(y-soleil[1])); im=mel(im,c(1.,.88,.62),np.exp(-(d/.10)**2)*.9+np.exp(-(d/.35)**2)*.35)
    m=y>hz; v=bruit(N,N,5,46,4); t=(y-hz)/(1-hz); s=mel(np.ones((N,N,3),np.float32)*mer1,mer2,t); s=mel(s,c(.92,.93,.88),np.clip((v-.60)*7,0,1)*(.35+.6*t)); 
    if soleil: s=mel(s,c(1.,.86,.60),np.exp(-((x-soleil[0])/(.05+.16*t))**2)*np.clip((v-.42)*6,0,1)*.9)
    im=np.where(m[...,None],s,im)
    if falaise:
        x0,sg,h,col=falaise; e=bruit(N,1,4,1)[0]; pr=hz+.02-h*np.clip(1-np.abs(np.arange(N)/N-x0)/.55,0,1)**.6*(.7+.6*e); f=(y>pr[None])&(y<hz+.03+.06*np.clip(1-np.abs(x-x0)/.5,0,1)); g=bruit(N,N,26,7); im=np.where(f[...,None],mel(np.ones((N,N,3),np.float32)*col*.62,col*1.25,(g-.25)*1.7),im)
    if voile:
        for vx,vy,e in voile:
            for (a,b,h) in ((0,.055,.17),(-.045,-.006,.13)):
                k=(vy-y)/(h*e); w=np.clip(1-k,0,1); f=(k>0)&(k<1)&(x>vx+a*e*w)&(x<vx+(a+(b-a)*w)*e if b>a else vx) if b>a else (k>0)&(k<1)&(x<vx)&(x>vx-.05*e*w); im=np.where(f[...,None],c(.93,.88,.76)*(.8+.3*bruit(N,N,20,20)[...,None]),im)
            f=(y>vy)&(y<vy+.025*e)&(np.abs(x-vx)<(.075-.8*(y-vy))*e); im=np.where(f[...,None],c(.24,.15,.10),im)
    p=Image.fromarray((np.clip(im,0,1)*255).astype(np.uint8)).filter(ImageFilter.ModeFilter(5)); a=np.asarray(p).astype(np.float32)/255; t=bruit(N,N,60,150,2)[...,None]; r=np.hypot(x-.5,y-.5)[...,None]; a=a*(.86+.28*t)*(1.05-.5*r**2)*c(1.02,.98,.88)+c(.02,.015,.0); return np.clip(a,0,1)
P=[marine(c(.42,.55,.68),c(.88,.82,.70),c(.93,.90,.84),c(.30,.46,.50),c(.12,.27,.30),.55,None,(.86,1,.30,c(.70,.64,.52)),[(.33,.60,1.)]),
   marine(c(.36,.38,.50),c(.95,.70,.46),c(.72,.55,.52),c(.52,.44,.44),c(.16,.22,.28),.58,(.42,.50),None,[(.66,.62,.8),(.80,.60,.45)]),
   marine(c(.52,.60,.64),c(.78,.80,.76),c(.50,.54,.58),c(.34,.48,.46),c(.14,.26,.26),.46,None,(.10,1,.36,c(.42,.46,.36)),None),
   marine(c(.60,.72,.80),c(.93,.90,.80),c(.98,.96,.92),c(.36,.60,.62),c(.18,.40,.44),.62,(.7,.30),(.5,1,.12,c(.50,.52,.46)),[(.25,.70,1.35)])]
o=np.zeros((2*N,2*N,3),np.float32)
for i,q in enumerate(P): o[i//2*N:(i//2+1)*N,i%2*N:(i%2+1)*N]=q
I=Image.fromarray((o*255).astype(np.uint8)); I.save('/tmp/claude-0/s/676820219990/scratchpad/v192/outils/images/esct_palace_tableaux_d.webp',quality=74,method=6); I.save('/tmp/claude-0/s/676820219990/scratchpad/v192/cartes/palace/tmp/tab.jpg')
