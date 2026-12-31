"""vue.py : montagnes.jpg (ombre du ciel, vue de cote en relief, profils) et les mesures"""
import sys;sys.path.insert(0,'/tmp/claude-0/s/676820219990/scratchpad/equipes/remplit/montagnes')
from lit import *
from relief import *
from numba import njit
from PIL import Image,ImageDraw,ImageFont
import math
@njit
def oeil(H,CO,cx,cy,cz,cap,plo,W_,H_,foc,fin):
    im=np.zeros((H_,W_,3));im[:,:,0]=168;im[:,:,1]=190;im[:,:,2]=208;fx,fy=math.cos(cap),math.sin(cap)
    for u in range(W_):
        s=(u-W_/2)/foc;dx,dy=fx+s*fy,fy-s*fx;bas=H_;t=2.
        while t<fin and bas>0:
            x,y=cx+dx*t+1280,1280-(cy+dy*t)
            if x<1 or y<1 or x>2558 or y>2558: break
            i,j=int(y),int(x);f,g=y-i,x-j;h=(H[i,j]*(1-g)+H[i,j+1]*g)*(1-f)+(H[i+1,j]*(1-g)+H[i+1,j+1]*g)*f;v=int(H_/2-(((h-cz)/t)-plo)*foc)
            if v<bas:
                b=min(1.,t/2600)
                for k in range(max(v,0),bas):
                    for c in range(3): im[k,u,c]=CO[i,j,c]*(1-b)+(168,190,208)[c]*b
                bas=max(v,0)
            t+=max(.3,t*.002)
    return im
def couleur(HF,K):
    C_={8:(96,122,58),5:(70,84,44),0:(128,104,74),11:(150,140,122),2:(134,128,118),6:(236,240,244),7:(84,82,80)};S=np.full(HF.shape+(3,),(112,118,72),'f4')
    for i in (8,5,0,11,2,6,7): w=(K[i]/255.)[...,None].astype('f4');S=S*(1-w)+np.array(C_[i],'f4')*w
    gy,gx=np.gradient(gf(HF.astype('f4'),.6));l=np.clip((.62+gx*.55+gy*.45)/np.sqrt(1+gx**2+gy**2)*1.15+.22,.25,1.5);return S*l[...,None]
if __name__=='__main__':
    HF,K,bs,W=charge();H0=HF.copy();inf=monte(HF,K,bs,W);CO=couleur(HF,K);F=lambda s:ImageFont.truetype('/usr/share/fonts/opentype/inter/InterDisplay-Bold.otf',s);G=Image.new('RGB',(2400,1560),(24,26,24));D=ImageDraw.Draw(G)
    VUES=dict(grande=((560,-250,60),(700,-478),46),douce=((-330,480,62),(-507,417),46),chalet=((790,240,72),(900,342),62))
    for i,(n,q) in enumerate(inf.items()):
        a,b,c,d=q['cadre'];m=20;s=np.s_[1280-d-m:1280-c+m,a+1280-m:b+1280+m];Z=HF[s];T=780/max(Z.shape);im=CO[s].copy();ct=(np.floor(Z/5)!=np.floor(np.roll(Z,1,0)/5))|(np.floor(Z/5)!=np.floor(np.roll(Z,1,1)/5));im[ct]*=.72;I=Image.fromarray(im.clip(0,255).astype('u1')).resize((int(Z.shape[1]*T),int(Z.shape[0]*T)));e=ImageDraw.Draw(I);f=lambda x,y:((x-a+m)*T,(d+m-y)*T)
        for w in W: e.line([f(x,-y) for x,y in w['P']],fill=(15,15,15) if w['rail'] else (245,245,235),width=4)
        e.ellipse((*f(165-822,892),*f(987,-752)),outline=(255,50,40),width=2);e.line([f(*p) for p in q['P']],fill=(255,220,60),width=1);I2=I.crop((0,0,790,780));G.paste(I2,(i*800+5,5))
        (x,y,z),(u,v),ang=VUES[n];cap=math.atan2(v-y,u-x);z=max(z,HF[1280-y,x+1280]+3);r=oeil(HF,CO,x,y,z,cap,-.02 if n!='grande' else .06,790,470,790/2/math.tan(math.radians(ang)/2*1.25),2200.);G.paste(Image.fromarray(r.clip(0,255).astype('u1')),(i*800+5,790))
        X,Y,hs=q['s'];t=np.arange(-160,161);y0=1540;x0=i*800+5
        for col,ax in (((255,170,60),(1,0)),((110,200,255),(0,1))):
            xs,ys=X+t*ax[0],Y+t*ax[1]
            for S_,cc in ((H0,(110,110,110)),(HF,col)):
                g=mc(S_,[1280-ys,xs+1280],order=1);D.line([(x0+(k+160)*2.45,y0-(v_-15)*1.9) for k,v_ in zip(t,g)],fill=cc,width=2 if cc==col else 1)
        ds=np.r_[0,np.cumsum(np.hypot(*np.diff(q['P'],axis=0).T))];p5=abs(np.interp(ds+5,ds,q['h'])-q['h'])[ds<ds[-1]-5]/5;R=HF[s]-H0[s];sl=np.hypot(*np.gradient(gf(Z,1.)));XX,YY=a-m+np.arange(Z.shape[1])[None],d+m-np.arange(Z.shape[0])[:,None];w=R>1;est=(R>1)&((n!='douce')|((XX>-494)&(YY>390-.12*(XX+500))&(YY<433-.42*(XX+497))))
        print(n,'sommet %.1f'%hs,'plus haut %.1f'%(Z[w].max()),'releve max %.1f'%R.max(),'pentes 50/90/98 %',(np.percentile(sl[w],[50,90,98])*100).round(),'versant est 50/90/98/99.5',(np.percentile(sl[est],[50,90,98,99.5])*100).round(),'| sentier %d m, pente max %.0f %%, moyenne %.0f %%, de %.1f a %.1f m'%(ds[-1],p5.max()*100,p5.mean()*100,q['h'][0],q['h'][-1]))
        D.text((i*800+15,1268),'%s  sommet %.0f m'%(n.upper(),hs),font=F(26),fill=(255,255,255))
    G.save(E+'remplit/montagnes/montagnes.jpg',quality=88);np.savez('essai/sol_apres.npz',H=HF.astype('f4'))
