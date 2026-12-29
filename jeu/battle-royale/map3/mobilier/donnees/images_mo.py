"""images_mo.py : couleurs des modeles (textes anglais effaces, boite repeinte en jaune), planche des panneaux, planche des affiches, fonte des plaques -> ../pret/mo_*.webp"""
import json,os,glob,numpy as np
from PIL import Image,ImageDraw,ImageFont,ImageFilter,ImageOps
import textes_mo as T;from table_mo import M
R=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))+'/';os.makedirs(R+'pret',exist_ok=True);rng=np.random.default_rng(4)
def bruit(w,h,f): return np.asarray(Image.fromarray(sum(np.asarray(Image.fromarray(rng.random((max(2,h//s),max(2,w//s))).astype('f4')).resize((w,h),Image.BICUBIC))*a for s,a in((f,.6),(f//3+1,.3),(3,.15)))/1.05))
sauve=lambda im,n,q=82:im.save(R+'pret/mo_%s.webp'%n,quality=q,method=6)
def med(a,x,y,w,h,t=13): r=Image.fromarray(a[y:y+h,x:x+w]).filter(ImageFilter.MedianFilter(t));a[y:y+h,x:x+w]=np.asarray(r)
faits=set()
for n,c in M.items():
    k=c.get('tex',n)
    if k in faits: continue
    faits.add(k);z=np.load(R+'mod/%s_img.npz'%n);C=z['co'].copy();s=C.shape[0]
    if n=='lettres':
        f=C.astype('f4')/255;l=f.max(2);red=(f[...,0]>f[...,2]*.8)&(f[...,0]>.45);m=np.asarray(Image.fromarray((l*255).astype('u1')).filter(ImageFilter.MedianFilter(15)),'f4')/255;l=np.where(red|(l>m*1.35),m,l);l=np.clip(l/.46,.12,1.15)[...,None];C=(np.clip(np.array([.86,.62,.07])*l,0,1)*255).astype('u1')
    if n=='parcmetre': med(C,36,10,100,34);med(C,36,44,100,90,17);med(C,70,255,165,165,15);d=Image.fromarray(C);q=ImageDraw.Draw(d);q.ellipse((112,298,190,376),outline=(70,70,70),width=2);q.line((151,337,151,304),fill=(150,20,20),width=3);C=np.asarray(d).copy()
    if n=='journaux':
        h=s//2;b=np.asarray(Image.fromarray(C[:h,h:]).filter(ImageFilter.BoxBlur(2)),'f4');b[int(h*.70):]=b[int(h*.70):].mean((0,1))*1.02;C[:h,h:]=np.clip(b*.95+6,0,255).astype('u1');g=C[:h,:h].astype('f4');l=g.mean(2,keepdims=True);C[:h,:h]=np.clip(l*np.array([.52,.95,.72])*1.05,0,255).astype('u1')
    if n=='cabine': med(C,0,20,90,220,11);med(C,256+0,110,120,150,7)
    if n=='poteau': pass
    im=Image.fromarray(C);
    if k=='stop1': im=im.resize((1024,1024))
    sauve(im,k+'_col',80);A=z['ar'];sauve(Image.fromarray(A).resize((max(128,s//2),)*2),k+'_arm',76)
# ---------- panneaux
F=lambda t,g='Bold':ImageFont.truetype('/usr/share/fonts/opentype/inter/Inter-%s.otf'%g,t)
def texte(d,x,y,w,h,s,c,t,g='Bold',m=10):
    while d.textlength(s,F(t,g))>w-2*m: t-=1
    d.text((x+w/2,y+h/2),s,fill=c,font=F(t,g),anchor='mm')
O=Image.new('RGB',(T.W,T.H),(120,122,122));d=ImageDraw.Draw(O);g=json.load(open(R+'sk/panneau3/scene.gltf'));tx={m['name']:R+'sk/panneau3/'+g['images'][g['textures'][m['pbrMetallicRoughness']['baseColorTexture']['index']]['source']]['uri'] for m in g['materials'] if 'baseColorTexture' in m['pbrMetallicRoughness']}
def pan(n,cr=0.):
    im=Image.open(tx[n]).convert('RGBA');b=Image.new('RGBA',im.size,(128,130,130,255));b.alpha_composite(im);im=ImageOps.flip(b.convert('RGB'));w=im.size[0];return im.crop((w*cr,w*cr,w*(1-cr),w*(1-cr))).resize((168,168),Image.LANCZOS)
gb=json.load(open(R+'sk/borne1/scene.gltf'));tb={m['name']:R+'sk/borne1/'+gb['images'][gb['textures'][m['pbrMetallicRoughness']['baseColorTexture']['index']]['source']]['uri'] for m in gb['materials'] if 'baseColorTexture' in m['pbrMetallicRoughness']}
S_=dict(parking=('Parking',0),passage=('RoadCrosing',.145),interdit=('NoEntry',0),enfants=('Kids',0),priorite=('MainRoad',0),rondpoint=('RoundTraffic',0),bus=('BusStop',0),statinterdit=('NoParking',0),vitesse=('SpeedLimit',0))
for i,n in enumerate(T.SIG):
    x,y,w,h=T.case('sig',i)
    if n in S_: O.paste(pan(*S_[n]),(x,y))
    elif n=='danger': O.paste(Image.open(tb['Sign2']).convert('RGB').resize((168,168)),(x,y))
    elif n=='croix': d.rectangle((x,y,x+w,y+h),fill=(238,238,234));[d.rectangle(q,fill=(196,22,28)) for q in((x+64,y+24,x+104,y+144),(x+24,y+64,x+144,y+104))]
    else: d.rectangle((x,y,x+w,y+h),fill=(20,70,160));d.rectangle((x+7,y+7,x+w-8,y+h-8),outline='white',width=4);texte(d,x,y,w,h,'H','white',130,'ExtraBold')
for i,n in enumerate(T.LIEUX):
    x,y,w,h=T.case('ent',i);d.rectangle((x,y,x+w,y+h),fill=(236,235,228));d.rectangle((x+3,y+3,x+w-4,y+h-4),outline=(186,26,30),width=7);texte(d,x,y,w,h,n,(24,24,26),44,'Bold',18)
bo=sorted(glob.glob(R+'../final/etat/pret/*planche*col*.webp')+glob.glob(R+'../final/etat/pret/*bois*col*.webp'));bo=Image.open(bo[0]).convert('RGB') if bo else Image.new('RGB',(512,512),(120,88,58));bw=ImageOps.exif_transpose(bo).resize((1024,1024));gr=ImageOps.autocontrast(bw.convert('L').filter(ImageFilter.GaussianBlur(1)),2)
gr=gr if np.asarray(gr,float).std(0).mean()>np.asarray(gr,float).std(1).mean() else gr.rotate(90);bois=ImageOps.colorize(gr,(58,40,26),(158,122,84))      # the grain runs along the board
for i,n in enumerate(T.LIEUX): x,y,w,h=T.case('dir',i);q=(i*97)%600;O.paste(bois.crop((q,q,q+w,q+h)),(x,y));texte(d,x,y,w,h,n,(238,230,206),31,'Bold',8)
for i in range(20): x,y,w,h=T.case('dist',i);O.paste(bois.crop((i*31,300,i*31+w,300+h)),(x,y));texte(d,x,y,w,h,'%d m'%((i+1)*100) if i<9 else ('%.1f km'%((i+1)/10)).replace('.',',').replace(',0',''),(238,230,206),25,'SemiBold',4)
for i,n in enumerate(T.RUES): x,y,w,h=T.case('rue',i);d.rectangle((x,y,x+w,y+h),fill=(18,96,62));d.rectangle((x+5,y+5,x+w-6,y+h-6),fill=(22,52,116));d.rectangle((x+8,y+8,x+w-9,y+h-9),outline=(230,232,236),width=2);texte(d,x,y,w,h,n,(240,242,246),34,'SemiBold',18)
for i,n in enumerate(T.HOP):
    x,y,w,h=T.case('hop',i);u='URG' in n;d.rectangle((x,y,x+w,y+h),fill=(190,24,28) if u else (20,70,160));d.rectangle((x+4,y+4,x+w-5,y+h-5),outline='white',width=3);dr=n.endswith('>');q=n.strip('<> ');texte(d,x+(0 if dr else 58),y,w-58,h,q,'white',44,'Bold',12);cx=x+w-38 if dr else x+38;s=1 if dr else -1;cy=y+h/2;d.line((cx-18*s,cy,cx+8*s,cy),fill='white',width=9);d.polygon([(cx+22*s,cy),(cx+2*s,cy-17),(cx+2*s,cy+17)],fill='white')
x,y,w,h=T.case('dos',0);O.paste(Image.open(tx['MetalBack']).convert('RGB').resize((w,h)),(x,y));x,y,w,h=T.case('bois',0);O.paste(bois.crop((300,500,300+w,500+h)),(x,y))
a=np.asarray(O,'f4');n1=bruit(T.W,T.H,60);n2=bruit(T.W,T.H,9);a=a*(1-.16*np.clip((n1-.45)*2.4,0,1)[...,None])*(.94+.1*n2[...,None])+np.array([92,74,52])*.10*np.clip((n1-.62)*4,0,1)[...,None];sauve(Image.fromarray(np.clip(a,0,255).astype('u1')),'signes_col',88)
# ---------- affiches : coupees au papier, un peu passees au soleil
P=Image.new('RGB',(T.AW,T.AH),(96,92,84))
for i,n in enumerate(T.AFF):
    im=Image.open(R+'affiches/%02d.jpg'%n).convert('RGB');b=np.asarray(im,'f4');sat=b.max(2)-b.min(2);l=b.mean(2);clair=(l>85)|(sat>70);H_,W_=l.shape
    if n in(11,): x0,x1,y0,y1=int(W_*.145),int(W_*.835),int(H_*.065),int(H_*.945)
    else:
        f=lambda v,s:(next((j for j in range(len(v)//3) if v[j]>s),0),len(v)-1-next((j for j in range(len(v)//3) if v[::-1][j]>s),0));x0,x1=f(clair.mean(0),.45 if n!=20 else 2);y0,y1=f(clair.mean(1),.45 if n!=20 else 2);mx,my=int(W_*.016)+2,int(H_*.012)+2;x0+=mx;x1-=mx;y0+=my;y1-=my
    im=im.crop((x0,y0,x1,y1));im=ImageOps.fit(im,(304,462),Image.LANCZOS,centering=(.5,.5)) if .55<im.size[0]/im.size[1]<.78 else im.resize((304,462),Image.LANCZOS);b=np.asarray(im,'f4');v=bruit(304,462,70)[...,None];b=b*.80+np.array([214,202,176])*.17+8;b=b*(.90+.14*v);b[:,150:153]*=.965;b[230:233]*=.96;P.paste(Image.fromarray(np.clip(b,0,255).astype('u1')),(i%5*306,i//5*466));print('affiche',n,im.size,(x0,y0,x1,y1),(W_,H_))
sauve(P,'affiches_col',84)
# ---------- fonte
for s,q in(('Color','col'),('Roughness','r'),('Metalness','m'),('NormalGL','nor')):
    U=Image.new('RGB',(1024,512));U.paste(Image.open(R+'sk/plaques/ManholeCover004/ManholeCover004_1K-JPG_%s.jpg'%s).convert('RGB').resize((512,512)),(0,0));U.paste(Image.open(R+'sk/plaques/Grate001/Grate001_1K-JPG_%s.jpg'%s).convert('RGB').resize((512,512)),(512,0))
    if q=='col': sauve(U,'fonte_col',82)
    elif q=='nor': sauve(U,'fonte_nor',84)
    elif q=='r': RO=np.asarray(U)[...,0]
    else: sauve(Image.fromarray(np.stack([np.full_like(RO,255),RO,(np.asarray(U)[...,0]*.6).astype('u1')],-1)).resize((512,256)),'fonte_arm',78)
print(round(sum(os.path.getsize(f) for f in glob.glob(R+'pret/*.webp'))/1e6,2),'Mo images')
