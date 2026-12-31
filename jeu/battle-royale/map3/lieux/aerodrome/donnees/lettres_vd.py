"""lettres_vd.py : lettres, chiffres, damier, rayures, horloge de VENT-DEBOUT -> pret/vd_lettres_col.webp (2048 x 2048, fond vide). Polices libres (OFL) de batir/polices."""
from PIL import Image,ImageDraw,ImageFont
import numpy as np
from scipy import ndimage as nd
S='/tmp/claude-0/s/676820219990/scratchpad/equipes/';K=2;A=Image.new('RGBA',(2048*K,2048*K),(0,0,0,0));d=ImageDraw.Draw(A);CR,RO,BL,NO=(238,226,196),(178,44,34),(238,238,232),(34,36,38)
F=lambda n,s:ImageFont.truetype(S+'batir/polices/'+n+'.ttf',s)
CEL=dict(nom=(0,0,2048,300),gare=(0,300,1024,200),club=(1024,300,1024,200),pomp=(0,500,1024,200),atel=(1024,500,1024,200),tour=(0,700,1024,150),n1=(0,860,300,400),n2=(300,860,300,400),n3=(600,860,300,400),p09=(910,860,560,400),p27=(1480,860,560,400),raie=(0,1280,2048,128),dam=(0,1420,512,512),hor=(520,1420,500,500))
def t(k,s,f,c=CR,m=.94):
    x,y,w,h=[v*K for v in CEL[k]];z=h
    while True:
        q=F(f,z);a=q.getbbox(s)
        if a[2]-a[0]<w*m and a[3]-a[1]<h*.90: break
        z-=3
    d.text((x+w/2-(a[0]+a[2])/2,y+h/2-(a[1]+a[3])/2),s,font=q,fill=(*c,255))
if __name__=='__main__':
    t('nom','VENT-DEBOUT','BebasNeue-Regular');t('gare','AÉROGARE','Limelight-Regular');t('club','AÉROCLUB','Limelight-Regular');t('pomp','POMPIERS','BebasNeue-Regular');t('atel','ATELIER','BebasNeue-Regular');t('tour','TOUR DE CONTRÔLE','BebasNeue-Regular')
    [t('n'+i,i,'BebasNeue-Regular') for i in'123'];t('p09','09','BebasNeue-Regular',BL);t('p27','27','BebasNeue-Regular',BL)
    x,y,w,h=[v*K for v in CEL['raie']];d.rectangle((x,y,x+w,y+h),fill=(*BL,255));[d.polygon([(x+i*w/16,y+h),(x+(i+.5)*w/16,y+h),(x+(i+1)*w/16,y),(x+(i+.5)*w/16,y)],fill=(*RO,255)) for i in range(-1,16)];d.rectangle((x,y+h+1,x+w,y+h+24),fill=(0,0,0,0))
    x,y,w,h=[v*K for v in CEL['dam']];[d.rectangle((x+i*w/4,y+j*h/4,x+(i+1)*w/4,y+(j+1)*h/4),fill=(*(RO if (i+j)%2 else BL),255)) for i in range(4) for j in range(4)]
    x,y,w,h=[v*K for v in CEL['hor']];c=(x+w/2,y+h/2);ro=w/2-6;d.ellipse((c[0]-ro,c[1]-ro,c[0]+ro,c[1]+ro),fill=(*NO,255));ri=ro*.9;d.ellipse((c[0]-ri,c[1]-ri,c[0]+ri,c[1]+ri),fill=(*CR,255))
    for i in range(12): g=i*np.pi/6;d.line([(c[0]+np.sin(g)*ri*f,c[1]-np.cos(g)*ri*f) for f in((.74 if i%3==0 else .84),.94)],fill=(*NO,255),width=26 if i%3==0 else 12)
    for g,l,e in((5.23,.52,30),(1.05,.76,18)): d.line([(c[0]-np.sin(g)*ri*.12,c[1]+np.cos(g)*ri*.12),(c[0]+np.sin(g)*ri*l,c[1]-np.cos(g)*ri*l)],fill=(*NO,255),width=e)
    a=np.asarray(A.resize((2048,2048),Image.LANCZOS)).astype('f4');rg=np.random.default_rng(4);n=nd.gaussian_filter(rg.standard_normal((2048,2048)),1.8);n/=n.std();g=nd.gaussian_filter(rg.standard_normal((2048,2048)),22);g/=g.std();u=np.clip(1.2-1.1*np.clip(n*.7+g*.5-1.35,0,1)*2,.0,1);a[...,3]*=u;a[...,:3]*=(.95+.04*g)[...,None]
    a[...,:3]=np.where(a[...,3:]>0,a[...,:3],np.array(CR));Image.fromarray(np.clip(a,0,255).astype('u1'),'RGBA').save(S+'aerodrome/pret/vd_lettres_col.webp',quality=90,method=5);print('lettres ok')
