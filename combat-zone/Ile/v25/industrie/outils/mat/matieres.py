import sys,os,glob
import numpy as np
from PIL import Image
from scipy import ndimage as nd
Image.MAX_IMAGE_PIXELS=None
M=sys.argv[1];O=M+'/sortie/';SEUL=sys.argv[2].split(',') if len(sys.argv)>2 else None
lin=lambda c:np.where(c<=.04045,c/12.92,((c+.055)/1.055)**2.4)
srg=lambda c:np.where(c<=.0031308,c*12.92,1.055*np.clip(c,1e-9,None)**(1/2.4)-.055)
def img(f,n,g=False,box=None):
    im=Image.open(f)
    if im.mode.startswith('I') or im.mode=='F':a=np.asarray(im).astype(np.float32);a/=65535. if a.max()>300 else 255.;im=Image.fromarray(a)
    else:im=im.convert('L' if g else 'RGB')
    if box:im=im.crop(tuple(int(b*im.width) for b in box))
    if im.size!=(n,n):im=im.resize((n,n),Image.LANCZOS)
    a=np.asarray(im).astype(np.float32);return a if im.mode=='F' else a/255.
def ph(i,n,box=None):
    d=f'{M}/dl/ph_{i}/';f=lambda k:(glob.glob(d+k+'.*')+[None])[0]
    if f('arm'):a=img(f('arm'),n,box=box)
    else:
        ao=img(f('ao'),n,True,box) if f('ao') else np.ones((n,n),np.float32);a=np.stack([ao,img(f('rug'),n,True,box),ao*0],2)
    return dict(c=lin(img(f('col'),n,box=box)),n=img(f('nor'),n,box=box)*2-1,a=a,h=img(f('haut'),n,True,box))
def cg(i,n):
    d=f'{M}/dl/cg_{i}/{i}_2K-JPG_';e=lambda k:os.path.exists(d+k+'.jpg');z=np.ones((n,n),np.float32)
    return dict(c=lin(img(d+'Color.jpg',n)),n=img(d+'NormalGL.jpg',n)*2-1,a=np.stack([img(d+'AmbientOcclusion.jpg',n,True) if e('AmbientOcclusion') else z,img(d+'Roughness.jpg',n,True),img(d+'Metalness.jpg',n,True) if e('Metalness') else z*0],2),h=img(d+'Displacement.jpg',n,True))
def ton(m,gain=(1,1,1),sat=1,vers=None,contraste=1):
    c=m['c']*np.array(gain,np.float32);l=c@np.array([.2126,.7152,.0722],np.float32)
    if contraste!=1:k=(np.clip(l,1e-4,None)/l.mean())**(contraste-1);c=c*k[...,None];l=l*k
    c=l[...,None]+(c-l[...,None])*sat
    if vers:c=c*vers/l.mean()
    m['c']=c;return m
def tour(m):# a quarter turn: what ran across runs up
    r=lambda a:np.rot90(a,1).copy();n=r(m['n']);x,y=n[...,0].copy(),n[...,1].copy();n[...,0],n[...,1]=-y,x;return dict(c=r(m['c']),n=n,a=r(m['a']),h=r(m['h']))
def pave(m,k):return {q:np.tile(m[q],(k,k,1) if m[q].ndim==3 else (k,k)) for q in m}
def raccord(m,b):# sides made to meet: the last strip fades into what comes before the first
    # m has size n+b on both axes; gives n
    out={}
    for q,a in m.items():
        n=a.shape[0]-b;w=np.linspace(0,1,b,dtype=np.float32);w=w*w*(3-2*w)
        s=lambda w,ax:w.reshape([-1 if i==ax else 1 for i in range(a.ndim)])
        x=a[b:].copy();x[-b:]=x[-b:]*(1-s(w,0))+a[:b]*s(w,0);y=x[:,b:].copy();y[:,-b:]=y[:,-b:]*(1-s(w,1))+x[:,:b]*s(w,1);out[q]=y
    return out
def red(a,n):
    if a.shape[0]==n:return a
    f=a.shape[0]//n;return a.reshape(n,f,n,f,*a.shape[2:]).mean((1,3))
def sort(nom,m,rel=1,q=88,ao=1,nb=1024,cb=2048):
    c=red(m['c'],min(cb,m['c'].shape[0]));n=red(m['n'],min(nb,m['n'].shape[0])).copy();n[...,:2]*=rel;n[...,2]=np.sqrt(np.clip(1-n[...,0]**2-n[...,1]**2,.02,1));n/=np.linalg.norm(n,axis=2,keepdims=True)
    h=red(m['h'],n.shape[0]);a,b=np.percentile(h,[.4,99.6]);h=np.clip((h-a)/max(b-a,1e-5),0,1)
    arm=np.clip(red(m['a'],n.shape[0]),0,1).copy();arm[...,0]=1-(1-arm[...,0])*ao
    t=lambda a:(np.clip(a,0,1)*255+.5).astype(np.uint8)
    Image.fromarray(t(srg(np.clip(c,0,1)))).save(O+nom+'_col.webp',quality=q,method=5)
    Image.fromarray(t(n*.5+.5)).save(O+nom+'_nor.webp',quality=92,method=5)
    Image.fromarray(np.dstack([t(arm),(64+h*191+.5).astype(np.uint8)])).save(O+nom+'_arm.webp',quality=86,method=5,alpha_quality=95,exact=True)
    l=c@np.array([.2126,.7152,.0722]);print(nom,c.shape[0],'lum %.3f'%l.mean(),'rug %.2f'%arm[...,1].mean(),'ao %.2f'%arm[...,0].mean(),*['%.2f'%(os.path.getsize(O+nom+k)/1e6) for k in('_col.webp','_nor.webp','_arm.webp')],flush=True)
def relief(h,k):# a height (in picture widths * k) turned into a normal, green up
    dx=(np.roll(h,-1,1)-np.roll(h,1,1))*k/2;dy=(np.roll(h,-1,0)-np.roll(h,1,0))*k/2;n=np.dstack([-dx,dy,np.ones_like(h)]);return n/np.linalg.norm(n,axis=2,keepdims=True)
flou=lambda a,s:nd.gaussian_filter(a,s,mode='wrap')
def tole():
    m=ph('factory_wall',2048);c=m['c'];s=srg(np.clip(c,0,1));p=np.clip((s[...,1]-s[...,0]-.02)/.10,0,1);p=flou(p,1.2);l=c@np.array([.2126,.7152,.0722]);det=np.clip(l/np.clip(flou(l,40),1e-4,None),.45,1.9);pe=.62*det**.55
    r=c*np.array([1.25,.82,.62]);lr=r.mean(2,keepdims=True);r=lr+(r-lr)*.85;pale=np.clip((l/np.clip(flou(l,60),1e-4,None)-1.15)/.4,0,1)*(1-p);p=np.maximum(p,pale*.9);p=1-(1-p)*.62*np.clip(flou(np.random.default_rng(3).random((2048,2048)).astype(np.float32),90)*60-29.2,.35,1);pale=pale*.25
    r=r*(1-pale[...,None])+pe[...,None]*.80*pale[...,None];n=m['n'];n[...,0]-=np.median(n[...,0],0)[None];n[...,1]-=np.median(n[...,1],1)[:,None];m['a'][...,0]=1-(1-m['a'][...,0])*.35;m['c']=pe[...,None]*np.array([1,.995,.97])*p[...,None]+r*(1-p[...,None]);m['a'][...,1]=np.clip(.46+.4*(1-p)+.2*(m['a'][...,1]-m['a'][...,1].mean()),.2,1);return m
def peint():
    m=cg('PaintedMetal012',2048);c=m['c'];l=c@np.array([.2126,.7152,.0722]);s=srg(np.clip(c,0,1));sat=s.max(2)-s.min(2);p=np.clip((l-.42)/.16,0,1)*np.clip((.22-sat)/.08,0,1);p=flou(p,.8);det=np.clip(l/np.clip(flou(l,30),1e-4,None),.5,1.5);w=.70*det**.8
    g=np.random.default_rng(11).random((2048,2048)).astype(np.float32);a=flou(g,70);a=(a-a.mean())/a.std();b=flou(g[::-1],14);b=(b-b.mean())/b.std();k=np.clip((a*.75+b*.45-.55)*2.2,0,1);p0=p;p=1-(1-p)*k;calme=flou(np.clip((1-p0)*(1-k)*3,0,1),3);w=w*(1-calme)+(.68+.03*b)*calme;m['n']=m['n']*(1-calme[...,None])+np.array([0,0,1.])*calme[...,None]
    nu=c.copy();nu*=np.array([.92,.88,.84])*.42;rouille=np.clip((sat-.12)/.1,0,1)[...,None];nu=nu*(1-rouille)+c*np.array([.62,.50,.42])*rouille
    m['c']=w[...,None]*np.array([1,.995,.975])*p[...,None]+nu*(1-p[...,None]);m['a'][...,1]=np.clip(.44*p+.72*(1-p)+.03*a*p+.25*(m['a'][...,1]-m['a'][...,1].mean()),.18,1);m['a'][...,2]*=.6;return m
def ondulee():
    n=2048;m=cg('MetalPlates013',n);x=(np.arange(n)+.5)/n;h=np.broadcast_to(np.cos(x*2*np.pi*12)*.5+.5,(n,n)).copy();b=relief(h,n/ (2.0/.018)) # 18 mm deep on 2 m
    c=m['c'];l=c@np.array([.2126,.7152,.0722]);s=srg(np.clip(c,0,1));ro=np.clip((s[...,0]-s[...,2]-.06)/.14,0,1);z=np.clip(l/flou(l,60),.5,1.6)[...,None]*np.array([.30,.315,.325]);r=c*np.array([1.25,.95,.80]);m['c']=(z*(1-ro[...,None])+r*ro[...,None])*(.62+.38*h**.7)[...,None]
    q=b*0;q[...,2]=1;q[...,:2]+=m['n'][...,:2]*.6;q/=np.linalg.norm(q,axis=2,keepdims=True);m['n']=q;m['a'][...,0]=.8+.2*h;m['a'][...,1]=np.clip(.44+.45*ro+.3*(m['a'][...,1]-m['a'][...,1].mean()),0,1);m['a'][...,2]=.6*(1-ro);m['h']=h*.9+m['h']*.1;return m
def plaques():
    m=cg('MetalPlates013',2048);m=ton(m,(1.02,.98,.94),.95,.105,1.1);m['a'][...,2]*=.55;m['a'][...,1]=np.clip(m['a'][...,1]+.12,0,1);return m
def beton():
    m=ton(cg('Concrete031',2048),(1.03,1,.95),.9,.27,1.25);r=ph('concrete_wall_006',2048);l=r['c']@np.array([.2126,.7152,.0722]);d=np.clip(l/flou(l,120),.6,1.4);m['c']*=(d**.6)[...,None];q=m['n']*1.4;q[...,:2]+=r['n'][...,:2]*1.0;q[...,2]=1;m['n']=q/np.linalg.norm(q,axis=2,keepdims=True);m['a'][...,0]=np.minimum(m['a'][...,0],r['a'][...,0]);m['a'][...,1]=np.clip(.80+.4*(m['a'][...,1]-m['a'][...,1].mean()),.5,1);return m
def dalle():
    m=ton(ph('garage_floor',2048),(.96,1.0,1.06),.42,.165,1.15);m['a'][...,1]=np.clip(m['a'][...,1]*.9,.25,1);return m
L={'ind_tole':lambda:sort('ind_tole',tole(),nb=512),'ind_peint':lambda:sort('ind_peint',peint()),'ind_ondulee':lambda:sort('ind_ondulee',ondulee(),nb=512),'ind_plaques':lambda:sort('ind_plaques',plaques(),cb=1024),
'ind_beton':lambda:sort('ind_beton',beton()),'ind_beton_use':lambda:sort('ind_beton_use',ton(ph('dirty_concrete',2048),(1.0,1,.98),.85,.255,1.1)),'ind_dalle':lambda:sort('ind_dalle',dalle(),1.2),
'ind_larmee':lambda:sort('ind_larmee',ton(ph('metal_plate',1024),(1.0,1.0,1.1),.35,.13,.9)),'ind_toile':lambda:sort('ind_toile',ton(cg('Fabric030',1024),(1.02,1,.95),.2,.52,1.3),1.3)}
for k,f in L.items():
    if not SEUL or k in SEUL:
        try:f()
        except Exception as e:
            import traceback;print('RATE',k);traceback.print_exc()
