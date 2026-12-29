"""lettres_er.py : lettres et horloge de l'ecole -> pret/er_lettres_col.webp (2048, fond vide). Polices libres (OFL) de batir/polices."""
from PIL import Image,ImageDraw,ImageFont
import numpy as np
from scipy import ndimage as nd
S='/tmp/claude-0/s/676820219990/scratchpad/equipes/';K=2;CR,NO,JA=(238,226,196),(44,42,40),(226,176,56)
CEL=dict(nom=(0,0,2048,260),ecole=(0,260,2048,200),gym=(0,460,1024,200),cant=(1024,460,1024,200),gard=(0,660,1024,200),inter=(1024,660,1024,200),bib=(0,860,1024,150),dir=(1024,860,1024,150),cars=(0,1220,1000,300),hor=(1024,1220,700,700),**{'c%d'%i:(i*200-200,1020,190,190) for i in range(1,8)})
def t(d,k,s,f,c,m=.94):
    x,y,w,h=[v*K for v in CEL[k]];z=h
    while True:
        q=ImageFont.truetype(S+'batir/polices/'+f+'.ttf',z);a=q.getbbox(s)
        if a[2]-a[0]<w*m and a[3]-a[1]<h*.88: break
        z-=3
    d.text((x+w/2-(a[0]+a[2])/2,y+h/2-(a[1]+a[3])/2),s,font=q,fill=(*c,255))
if __name__=='__main__':
    A=Image.new('RGBA',(2048*K,2048*K),(0,0,0,0));d=ImageDraw.Draw(A);Y='YesevaOne-Regular';BN='BebasNeue-Regular'
    t(d,'nom','DERNIER-RANG',Y,CR);t(d,'ecole','ÉCOLE  DERNIER-RANG',Y,CR);t(d,'gym','GYMNASE',Y,CR);t(d,'cant','CANTINE',Y,CR);t(d,'gard','GARDIEN',Y,CR);t(d,'inter','INTERNAT',Y,NO);t(d,'bib','BIBLIOTHÈQUE',Y,CR);t(d,'dir','DIRECTION',Y,CR);t(d,'cars','CARS',BN,JA);[t(d,'c%d'%i,str(i),Y,CR) for i in range(1,8)]
    x,y,w,h=[v*K for v in CEL['hor']];c=(x+w/2,y+h/2);ro=w/2-6;d.ellipse((c[0]-ro,c[1]-ro,c[0]+ro,c[1]+ro),fill=(28,62,48,255));ri=ro*.90;d.ellipse((c[0]-ri,c[1]-ri,c[0]+ri,c[1]+ri),fill=(240,232,208,255));f=ImageFont.truetype(S+'batir/polices/'+Y+'.ttf',int(ri*.24))
    for i in range(12):
        g=i*np.pi/6;s=('XII','I','II','III','IV','V','VI','VII','VIII','IX','X','XI')[i];a=f.getbbox(s);px,py=c[0]+np.sin(g)*ri*.76,c[1]-np.cos(g)*ri*.76;d.text((px-(a[0]+a[2])/2,py-(a[1]+a[3])/2),s,font=f,fill=(*NO,255))
    for i in range(60): g=i*np.pi/30;d.line([(c[0]+np.sin(g)*ri*q,c[1]-np.cos(g)*ri*q) for q in(.92,.97)],fill=(*NO,255),width=14 if i%5==0 else 6)
    for g,l,e in((np.pi*2*(8.4/12),.46,34),(np.pi*2*.4,.70,20)): d.line([(c[0]-np.sin(g)*ri*.12,c[1]+np.cos(g)*ri*.12),(c[0]+np.sin(g)*ri*l,c[1]-np.cos(g)*ri*l)],fill=(*NO,255),width=e)
    a=np.asarray(A.resize((2048,2048),Image.LANCZOS)).astype('f4');rg=np.random.default_rng(4);n=nd.gaussian_filter(rg.standard_normal((2048,2048)),1.8);n/=n.std();u=np.clip(1.1-1.1*np.clip(n*.7-1.5,0,1)*2,0,1);u[1220:1920,1024:1724]=1;a[...,3]*=u
    a[...,:3]=np.where(a[...,3:]>0,a[...,:3],np.array(CR));Image.fromarray(np.clip(a,0,255).astype('u1'),'RGBA').save(S+'ecole/pret/er_lettres_col.webp',quality=90,method=5)
    # la terre battue du terrain de sport
    rg=np.random.default_rng(9);n=1024;z=sum(nd.gaussian_filter(rg.standard_normal((n,n)),s,mode='wrap')/nd.gaussian_filter(rg.standard_normal((n,n)),s,mode='wrap').std()*k for s,k in((.7,.030),(3,.022),(18,.030),(70,.035)));b=np.array((158,88,62))[None,None]*(1+z[...,None]*np.array((1.,1.15,1.2)));Image.fromarray(np.clip(b,0,255).astype('u1')).save(S+'ecole/pret/er_terre_col.webp',quality=88);
    # le carrelage a damier des couloirs : 8 x 8 carreaux de 40 cm, creme et vert gris, joints fins, chaque carreau un peu different
    n=1024;c=n//8;im=np.zeros((n,n,3),'f4');rg=np.random.default_rng(5)
    for i in range(8):
        for j in range(8): im[i*c:(i+1)*c,j*c:(j+1)*c]=np.array((198,188,168) if (i+j)%2 else (104,124,110))*(1+rg.normal(0,.028))
    v=sum((lambda q:q/q.std()*k)(nd.gaussian_filter(rg.standard_normal((n,n)),s,mode='wrap')) for s,k in((1.2,.012),(9,.018),(50,.03)));im*=(1+v)[...,None];g=np.arange(n)%c;jo=(g<2)|(g>=c-2);im[jo,:]=im[jo,:]*.35+np.array((120,114,102))*.65;im[:,jo]=im[:,jo]*.35+np.array((120,114,102))*.65;Image.fromarray(np.clip(im,0,255).astype('u1')).save(S+'ecole/pret/er_damier_col.webp',quality=90);print('images ok')
