"""fait6.py : les matieres neuves -> images/f6_*.webp (1024 de cote au plus). Pierre du phare, tole de la cuve, inox de la citerne, camion repeint, roues et feux, plaques et numeros. Sources : src/ (Poly Haven, CC0) et libres/sk/citerne2 (ROGUE, CC-BY)."""
import os,sys;import numpy as np;from PIL import Image,ImageDraw,ImageFont,ImageFilter;from scipy.ndimage import gaussian_filter as G,gaussian_filter1d as G1
I_=os.path.dirname(os.path.realpath(__file__))+'/';O=I_+'images/';SK=I_+'../../libres/sk/citerne2/textures/';N=1024;Y,X=np.mgrid[:N,:N].astype('f4');r=np.random.default_rng(6)
o=lambda f,m='RGB':np.asarray(Image.open(f).convert(m)).astype('f4');gris=lambda a:a@np.array([.3,.59,.11],'f4')
def br(sy,sx=None,g=None): a=G((g or r).standard_normal((N,N)).astype('f4'),(sy,sx or sy),mode='wrap');return a/a.std()
def nor(h): return np.stack([-(np.roll(h,-1,1)-np.roll(h,1,1))/2,(np.roll(h,-1,0)-np.roll(h,1,0))/2,np.ones_like(h)],-1)      # vert = vers le haut de l'image (OpenGL)
def img(n,a,q=84): Image.fromarray(np.clip(a,0,255).astype('u1')).save(O+n+'.webp',quality=q,method=6);print(n,a.shape[1::-1],os.path.getsize(O+n+'.webp')//1024,'Ko, moyenne',np.round(a.reshape(-1,a.shape[-1]).mean(0)).astype(int))
def pose(n,c,h,ru,me,q=84):
    v=nor(h);v/=np.linalg.norm(v,axis=-1,keepdims=True);img(n+'_col',c,q);img(n+'_nor',v*127.5+127.5,86);img(n+'_arm',np.stack([np.full_like(ru,255),ru*255,me*255],-1),80)
mix=lambda a,b,t:a+(np.asarray(b,'f4')-a)*t[...,None]
FO='/usr/share/fonts/truetype/liberation/LiberationSans-%s.ttf';FC='/usr/share/fonts/truetype/crosextra/Carlito-Bold.ttf'
def pierre():      # grandes assises grises du phare : meme gris, joints clairs, coulures d'embruns et un peu de mousse
    c=o(I_+'src/sandstone_blocks_05_diff.jpg');g=gris(c);g=(g-g.mean())/g.std();t=c-gris(c)[...,None];c=112+g[...,None]*25+(t-t.mean((0,1)))*.55+np.array([1,0,-3]);s=br(90,5)*.5+br(40)*.5;c*=1-.16*np.clip(s,0,2)[...,None];m=np.clip(br(26)*.6+br(4)*.4-1.15,0,1)*.55;c=mix(c,[88,96,74],m);c+=(o(I_+'src/sandstone_blocks_05_diff.jpg')-np.stack([G(o(I_+'src/sandstone_blocks_05_diff.jpg')[...,k],1.2,mode='wrap') for k in range(3)],-1))*.5
    img('f6_pierre_col',c);n=o(I_+'src/sandstone_blocks_05_nor_gl.jpg');n[...,:2]+=128-n[...,:2].mean((0,1));img('f6_pierre_nor',n,80);img('f6_pierre_arm',o(I_+'src/sandstone_blocks_05_arm.jpg'),72)
def rivets(L,R=6.5):      # calottes : relief et masque
    h=np.zeros((N,N),'f4')
    for x,y in L: d=np.hypot((X-x+N/2)%N-N/2,(Y-y+N/2)%N-N/2);h=np.maximum(h,np.sqrt(np.clip(1-(d/R)**2,0,1)))
    return h
ligne=lambda A,c,l:np.clip(1-np.abs((A-c+N/2)%N-N/2)/l,0,1)      # bande adoucie autour d'une ligne, qui boucle
def coule(m,l):      # trainee qui descend (vers le bas de l'image), longueur l, qui boucle
    k=np.exp(-np.arange(N)/l);f=np.fft.rfft(k/k.max());return np.fft.irfft(np.fft.rfft(m,axis=0)*f[:,None],n=N,axis=0).astype('f4')
def tole():      # cuve : 1024 points = 2,4 m ; largeur = longueur de la cuve, hauteur = tour. Tole peinte gris bleu, soudures, rivets, eclats et coulures de rouille
    p=o(I_+'src/green_metal_rust_diff.jpg');g=gris(p);g=(g-G(g,40,mode='wrap'))/g.std();ro=o(I_+'src/rusty_metal_02_diff.jpg');rg=gris(ro);tr=ro[...,0]-ro[...,2];tr=(tr-tr.mean())/tr.std()
    j=np.maximum(ligne(X,512,26),ligne(Y,300,26));sv,sh=np.exp(-((X-512)/5)**2),np.exp(-((Y-300)/5)**2);cor=(sv*(1+.35*np.sin(Y/2.6))+sh*(1+.35*np.sin(X/2.6)))      # cordons de soudure
    L=[(512+s*22,y) for s in(-1,1) for y in np.arange(16,N,32)]+[(x,300+s*22) for s in(-1,1) for x in np.arange(16,N,32) if abs(x-512)>30];ri=rivets(L);bord=np.maximum(ligne(X,512,44)>0,ligne(Y,300,44)>0).astype('f4');bo=G(bord,1.2,mode='wrap')
    c=np.stack([np.full((N,N),v,'f4') for v in(134,139,146)],-1);c+=(g*3.5+br(70)*5+br(120,9)*3+br(1.0)*1.6)[...,None];c=mix(c,[104,110,119],bo*.35);c*=(1-.22*(np.abs(G(bord,1.5,mode='wrap')-.5)<.35))[...,None]
    pres=np.clip(ligne(X,512,90)*.9+ligne(Y,300,90)*.9,0,1);e=np.clip((tr*.55+br(9)*.6+pres*1.25-1.95)*2.6,0,1);bi=np.clip((tr*.55+br(9)*.6+pres*1.25-1.72)*3,0,1)*(1-e)      # eclat de peinture : rouille au coeur, metal au bord
    src=np.clip(e*.10+ (ri>.3)*np.repeat(np.repeat((r.random((32,32))>.62),32,0),32,1)*.22,0,1).astype('f4');co=np.clip(G1(coule(src,120),1.3,axis=1,mode='wrap')*.36,0,.62)*np.clip(1+br(30,2)*.35,0,2)
    c=mix(c,[126,78,45],np.clip(co,0,.7));c=mix(c,[172,176,180],bi*.8);c=c*(1-e[...,None])+(ro*np.array([.72,.6,.5]))*e[...,None];ra=np.clip(br(.7,60)*.5+br(1.2,30)*.5-1.9,0,1)*.8;c=mix(c,[186,190,193],ra);c*=(1-.35*np.clip(G(ri,2.4,mode='wrap')-ri*.8,0,1)-.10*(cor>.5))[...,None];c+=(ri*10)[...,None]
    h=ri*4.2+cor*2.6+bo*2.2-e*1.5+rg/60*e+br(60)*3+G(g,.8,mode='wrap')*.10+br(1.1)*.05;pose('f6_tole',c,h,np.clip(.50+.35*e+.18*co+g*.02+br(20)*.03-.12*bi,.2,.98),np.clip(bi*.7,0,1))
def inox():      # citerne : 1024 points = 2,6 m ; largeur = longueur, hauteur = tour. Inox brosse, bande rivetee a chaque virole, reflets et salissures de route
    bo=G((ligne(X,512,52)>0).astype('f4'),1.3,mode='wrap');cor=np.exp(-((X-512)/4)**2)*(1+.3*np.sin(Y/2.4));ri=rivets([(512+s*36,y) for s in(-1,1) for y in np.arange(16,N,32)],6);f=br(40,.55)*.5+br(12,.8)*.5
    c=np.stack([np.full((N,N),v,'f4') for v in(168,170,171)],-1);c+=(f*5+G1(br(300,7),1,axis=0,mode='wrap')*6+br(60)*3.5)[...,None];c=mix(c,[150,153,156],bo*.6);c*=(1-.30*(np.abs(bo-.5)<.3))[...,None];sa=np.clip(coule(np.clip(br(1.6,2.5)-2.4,0,1),170)*.05,0,.5)+.09*np.clip(br(50,20),0,2);c=mix(c,[112,104,92],np.clip(sa,0,.55));gr=rivets([(int(x),int(y)) for x,y in r.integers(0,N,(26,2))],2.2);c=mix(c,[86,80,72],gr*.6);c*=(1-.4*np.clip(G(ri,2.2,mode='wrap')-ri*.8,0,1)-.25*(cor>.55))[...,None];c+=(ri*14)[...,None]
    pose('f6_inox',c,ri*4+cor*1.8+bo*2.4+br(70)*4+f*.05,np.clip(.36+f*.025+br(30)*.03+sa*.6,.2,.9),np.clip(.88-sa*1.2,.2,1))
def camion():      # la source 4096 du camion, zone de la cabine, flammes et bleu repeints en vert
    b=o(SK+'Body_baseColor.jpeg')[1024:2048,3072:4096];s=b.max(2)-b.min(2);q=Image.fromarray(((s>58)*255).astype('u1')).filter(ImageFilter.MaxFilter(9)).filter(ImageFilter.MinFilter(5));m=np.asarray(q).astype('f4')/255
    z=np.zeros((N,N),'f4');z[378:1024,310:980]=1;z[575:830,122:312]=1;z[420:490,875:960]=0;m=np.clip((G(m*z,3)-.45)*4+.5,0,1);bleu=((b[...,2]>b[...,0]*1.6)&(b[...,2]>70)).astype('f4');l=b[...,2]/255.;w=G(bleu,7)+1e-3;L=G(l*bleu,7)/w;L=np.where(bleu>.5,l*.6+L*.4,np.where(w>.05,L,.72));L=np.clip(L/.72,.45,1.2);v=np.array([44,104,74],'f4')*L[...,None];g=r.standard_normal((N,N)).astype('f4');v+=(g*1.2+G(g,3)*8)[...,None];c=b*(1-m[...,None])+v*m[...,None]
    lum=gris(c)[...,None];c=np.where((s[...,None]<=58)|(np.minimum(c[...,0],c[...,2])>c[...,1]*1.25)[...,None],lum+(c-lum)*.55,c);c=c+(c-np.stack([G(c[...,k],1.6) for k in range(3)],-1))*.55;img('f6_camion_col',c,88)
    me=np.zeros((N,N),'f4');me[575:845,8:130]=.7;me[485:575,0:180]=.7;ru=np.full((N,N),.62,'f4')-.27*m;ru[378:1024,310:980]=np.minimum(ru[378:1024,310:980],.42);lu=G(gris(c),1.4);img('f6_camion_arm',np.stack([ru*0+255,ru*255,me*255],-1),70);n=nor(lu/55);img('f6_camion_nor',n/np.linalg.norm(n,axis=-1,keepdims=True)*127.5+127.5,82)
    w=Image.open(SK+'Wheels_baseColor.jpeg').convert('RGB');b=Image.open(SK+'Body_baseColor.jpeg').convert('RGB');A=Image.new('RGB',(1024,1024));A.paste(b.crop((1024,256,2048,512)),(0,0));A.paste(w.crop((704,1300,1024,1900)).resize((403,756),Image.LANCZOS),(0,262));a=np.asarray(A).astype('f4');a+=(a-np.stack([G(a[...,k],1.8) for k in range(3)],-1))*.8;a=np.where(a.max(2,keepdims=True)>3,a+r.standard_normal((N,N,1))*2.2,a);img('f6_roues_col',a,86)
def signes():      # plaques opaques collees sur la tole : bande, nom, numero, dangers
    A=Image.new('RGB',(N,N),(200,200,196));D=ImageDraw.Draw(A);f=lambda k,t:ImageFont.truetype(k if '/' in k else FO%k,t);mil=lambda x,y,t,k,c:D.text((x,y),t,font=k,fill=c,anchor='mm')
    D.rectangle((0,0,N,71),fill=(236,184,20))
    for x in range(-128,N+128,128): D.polygon([(x,72),(x+64,72),(x+136,0),(x+72,0)],fill=(26,27,28))
    D.rectangle((0,80,N,287),fill=(34,92,64));D.rectangle((0,84,N,92),fill=(232,232,226));D.rectangle((0,275,N,283),fill=(232,232,226));mil(424,180,'KOLMARN',f('BoldItalic',150),(240,240,234));D.polygon([(908,108),(960,184),(908,260),(856,184)],fill=(236,184,20));D.polygon([(908,140),(938,184),(908,228),(878,184)],fill=(34,92,64))
    D.rectangle((0,296,511,551),fill=(214,217,218));D.rectangle((8,304,503,543),outline=(30,52,104),width=7);mil(256,424,'312',f('Bold',236),(30,52,104))
    for x in(170,340): D.rectangle((x-3,312,x+3,536),fill=(214,217,218))
    D.rectangle((520,296,775,551),fill=(240,120,24));D.rectangle((530,306,765,541),outline=(20,18,16),width=6)
    P=[(648,336),(668,372),(664,398),(690,384),(694,362),(716,404),(720,440),(706,470),(682,486),(614,486),(590,468),(576,438),(582,404),(602,376),(604,402),(620,412),(632,380),(630,356)];D.polygon(P,fill=(20,18,16));D.polygon([(650,424),(668,450),(664,474),(648,482),(632,474),(628,452)],fill=(240,120,24));D.rectangle((580,498,716,510),fill=(20,18,16))
    D.rectangle((784,296,1023,455),fill=(244,132,22));D.rectangle((790,302,1017,449),outline=(18,18,18),width=6);D.rectangle((790,373,1017,378),fill=(18,18,18));mil(904,340,'30',f('Bold',66),(18,18,18));mil(904,414,'1202',f('Bold',66),(18,18,18))
    D.rectangle((0,560,639,719),fill=(28,58,112));mil(320,626,'VELTORN',f('BoldItalic',116),(240,240,236));mil(320,694,'INDUSTRIAL GAS',f('Bold',38),(236,184,20))
    D.rectangle((648,560,1023,719),fill=(196,28,30));mil(836,610,'NO SMOKING',f('Bold',52),(246,246,242));mil(836,668,'FLAMMABLE GAS',f('Bold',42),(246,246,242))
    D.rectangle((784,464,1023,551),fill=(178,180,180));[D.text((794,470+i*19),t,font=f('Bold',17),fill=(38,40,42)) for i,t in enumerate(['TANK 312    40 m3','MAX 17.6 bar','TEST  2031 / 04','No 77-0412 KM'])]
    a=np.asarray(A).astype('f4');a+=(br(1)*1.8+br(40)*3)[...,None];e=np.clip((br(5)*.6+br(1.5)*.5-1.75)*3,0,1);a=mix(a,[150,150,148],e*.8);ra=np.clip(br(.6,40)*.6+br(40,.6)*.35-1.6,0,1);a=mix(a,[206,206,202],ra*.6);a=mix(a,[120,92,68],np.clip(.10*br(60,6),0,.3));img('f6_signes_col',a,88)
for f in sys.argv[1:] or 'pierre tole inox camion signes'.split(): globals()[f]()
