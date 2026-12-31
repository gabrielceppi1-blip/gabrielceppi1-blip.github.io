"""fait7.py : images neuves -> images/f7_*.webp : roues (pneu, jante, phare, calandre, volets, vitre), cuve creme, enseignes et plaques, planche des versions lointaines. Outils de flou6/fait6.py ; tout est dessine ici, sauf la tole de flou6 (Poly Haven, CC0)."""
import os,sys,math
ICI=os.path.dirname(os.path.realpath(__file__))+'/';F6=ICI+'../flou6/images/';_f=__file__;__file__=ICI+'../flou6/fait6.py';exec(open(__file__).read().rsplit('\nfor f in',1)[0]);__file__=_f;O=ICI+'images/'      # ses fonctions, sans refaire ses images
def roues():      # 0..255 : bande de roulement (boucle en hauteur) ; 256..1023 x 0..767 : roue de face (pneu, jante, 8 ecrous) ; dessous : phare, calandre, volets, vitre
    c=np.zeros((N,N,3),'f4')+90;h=np.zeros((N,N),'f4');ru=np.full((N,N),.85,'f4');me=np.zeros((N,N),'f4')
    x=X-127.5;zig=np.abs(((Y/32)%2)-1)*14;sill=np.zeros((N,N),'f4')
    for a in(-72,-24,24,72): sill=np.maximum(sill,np.clip(1-(np.abs(x-a-zig*(1 if a in(-24,24) else -1)+7)-5)/2,0,1))
    sill=np.maximum(sill,np.clip(1-(np.abs((Y+np.abs(x)*.5)%32-16)-3)/2,0,1)*(np.abs(x)>84));g=np.where(X<256,1,0)
    c=np.where((g>0)[...,None],np.array([72,72,73])*(1-.62*sill)[...,None],c);h=np.where(g>0,-sill*7,h)
    R=np.hypot(X-640,Y-384)/384.;an=np.arctan2(Y-384,X-640);d=(X>=256)&(Y<768);b=lambda a,z,l=.006:np.clip((R-a)/l+.5,0,1)*np.clip((z-R)/l+.5,0,1)      # anneau
    pn=np.zeros((N,N),'f4')+66;pn+=b(.70,.735)*9-b(.735,.745)*24+b(.93,.945)*12-b(.945,.955)*20;cr=(np.sin(an*48)>.2)*b(.955,1.1);pn-=cr*24;hp=b(.70,.735)*4-cr*8+b(.80,.90)*1.5
    L=Image.new('L',(N,N));D=ImageDraw.Draw(L)      # lettrage du flanc
    for t0,t in((-90,'OSTREVAL'),(90,'ROAD MASTER')):
        for i,l in enumerate(t):
            q=math.radians(t0+(i-(len(t)-1)/2)*7.2);I2=Image.new('L',(60,60));ImageDraw.Draw(I2).text((30,30),l,font=ImageFont.truetype(FO%'Bold',42),fill=255,anchor='mm');I2=I2.rotate(-math.degrees(q)-90,Image.BICUBIC);L.paste(255,(int(640+math.cos(q)*384*.85)-30,int(384+math.sin(q)*384*.85)-30),I2)
    le=np.asarray(L).astype('f4')/255;pn+=le*34;hp+=le*3
    ja=np.zeros((N,N,3),'f4')+np.array([196,190,176]);hj=b(.60,.675)*7+b(.0,.20)*7;ja*=(1-.42*b(.57,.60,.012)-.35*b(.20,.225,.012)-.3*b(.665,.69))[...,None]
    for i in range(8): q=i*math.pi/4;e=np.hypot(X-640-math.cos(q)*384*.40,Y-384-math.sin(q)*384*.40);t=np.clip(33-e,0,1);ja=ja*(1-t[...,None])+np.array([34,33,32])*t[...,None];ja*=(1-.3*np.exp(-((e-34)/3)**2))[...,None];q+=math.pi/8;e=np.hypot(X-640-math.cos(q)*384*.27,Y-384-math.sin(q)*384*.27);t=np.clip(13-e,0,1);ja=ja*(1-t[...,None])+np.array([128,126,122])*t[...,None]*(1+.3*np.clip((384-Y)/200,-1,1))[...,None];hj+=np.sqrt(np.clip(1-(e/13)**2,0,1))*6
    sale=np.clip(br(18)*.5+br(3)*.35-.55+1.6*b(.50,.68,.1),0,1)*.55;ja=mix(ja,[120,94,70],sale);jt=np.clip((.69-R)/.008+.5,0,1);ro=np.stack([pn]*3,-1)*(1-jt[...,None])+ja*jt[...,None]
    c=np.where(d[...,None],ro,c);h=np.where(d,hp*(1-jt)+hj*jt,h);ru=np.where(d,.86-.36*jt+.3*sale*jt,ru);bo=(np.clip(br(30)*.5+br(5)*.4-.4,0,1)*.45)*((X<256)|d);c=mix(c,[128,116,98],bo*.8)
    def case(x0,y0,w,ht,f): s=np.s_[y0:y0+ht,x0:x0+w];y,x=np.mgrid[:ht,:w];k,r_,m_,hh=f((x+.5)/w,(y+.5)/ht);c[s]=k;ru[s]=r_;me[s]=m_;h[s]=hh
    def phare(x,y): r=np.hypot(x-.5,y-.5)*2;v=np.clip((.86-r)*30,0,1);st=(np.abs((x*14)%1-.5)<.12)|(np.abs((y*5)%1-.5)<.06);k=np.stack([np.full_like(x,a) for a in(236,230,206)],-1)*(1-.16*st-.3*np.clip(r-.35,0,1))[...,None];k+=(60*np.exp(-((x-.36)**2+(y-.34)**2)/.012))[...,None];return k*v[...,None]+np.array([150,152,154])*(1-v)[...,None]*(1-.4*(np.abs(r-.88)<.04))[...,None],.15,.2*(1-v)*4,st*3.+(1-v)*8
    def calandre(x,y): t=(x*9)%1;l=np.clip(.5-np.abs(t-.5)-.16,0,.1)*10;e=np.minimum(np.minimum(x,1-x)*4,np.minimum(y,1-y)*9)<.18;l=np.where(e|(np.abs(y-.5)<.018),1,l);k=np.array([26,27,29])*(1-l)[...,None]+np.array([176,178,180])*(.72+.5*np.clip(1-np.abs(t-.42)*3,0,1))[...,None]*l[...,None];return k,.6-.35*l,.85*l,l*10
    def volets(x,y): t=(y*9)%1;s=(t<.42)&(np.abs((x*3)%1-.5)<.42);k=np.where(s[...,None],np.array([30,31,33]),np.array([112,114,116])*(1+.35*np.clip((t-.42)*1.7,0,1)-.1)[...,None]);return k,.55,.3,np.where(s,0,t*9)
    def vitre(x,y): k=np.array([150,178,196])*(1-y)[...,None]+np.array([62,82,94])*y[...,None];k=k+(26*np.exp(-((x+y*.6-.7)/.10)**2)+14*np.exp(-((x+y*.6-.98)/.04)**2))[...,None];return k,.10,0,0
    case(256,768,256,256,phare);case(512,768,256,256,calandre);case(768,768,256,128,volets);case(768,896,256,128,vitre);c+=(r.standard_normal((N,N))*1.4)[...,None];pose('f7_roues',c,h,np.clip(ru,.08,.95),np.clip(me,0,1),86)
def cuve():      # la tole de flou6 repeinte en creme : la rouille et les eclats restent (relief et rugosite : ceux de flou6)
    a=o(F6+'f6_tole_col.webp');s=a[...,0]-a[...,2];ro=np.clip((s-6)/34,0,1);l=gris(a)[...,None]/139;p=np.clip(np.array([226,213,180])*l**.9,0,250);img('f7_cuve_col',p*(1-ro[...,None])+(a*np.array([1.12,.98,.72]))*ro[...,None],86)
def signes():
    A=Image.new('RGB',(N,N),(200,200,196));D=ImageDraw.Draw(A);f=lambda k,t:ImageFont.truetype(FO%k,t);mil=lambda x,y,t,k,c:D.text((x,y),t,font=k,fill=c,anchor='mm');CR,RG,BL,JA=(240,230,204),(166,40,32),(30,74,140),(238,184,40)
    D.rectangle((0,0,N,207),fill=RG);D.rectangle((0,8,N,14),fill=CR);D.rectangle((0,193,N,199),fill=CR);mil(585,106,'OSTREVAL',f('BoldItalic',148),CR);G_=[(110,28),(150,92),(158,126),(146,156),(110,174),(74,156),(62,126),(70,92)];D.polygon(G_,fill=JA);D.polygon([(110,74),(132,112),(134,132),(110,152),(86,132),(88,112)],fill=RG)      # goutte
    D.rectangle((0,216,N,615),fill=BL)
    for x,y,w in((90,440,120),(230,400,150),(940,410,140),(810,455,110)): D.polygon([(x,y),(x+w,616),(x-w,616)],fill=(214,226,238));D.polygon([(x,y),(x+w,616),(x+w*.15,616),(x+w*.08,y+70)],fill=(150,178,208))
    D.rectangle((0,540,N,615),fill=(18,48,100));mil(512,330,'BRUMAL',f('BoldItalic',196),(250,250,246));mil(512,456,'ICE COLD DRINKS',f('Bold',66),JA);mil(512,578,'DELIVERED EVERY MORNING',f('Bold',46),(246,246,242));D.rectangle((5,221,1018,610),outline=(246,246,242),width=6)
    D.rectangle((0,624,255,879),fill=CR);D.rectangle((8,632,247,871),outline=RG,width=6);mil(128,692,'OSTREVAL',f('BoldItalic',38),RG);D.line((30,722,226,722),fill=RG,width=4);mil(128,758,'FUEL & OIL',f('Bold',36),(40,40,42));mil(128,800,'TRUCK 14',f('Bold',30),(40,40,42));mil(128,838,'MAX 8 000 L',f('Bold',26),(40,40,42))
    D.rectangle((264,624,519,879),fill=(238,236,226));D.rectangle((272,632,511,871),outline=(24,70,70),width=6);mil(392,696,'VELTORN',f('BoldItalic',43),(24,70,70));mil(392,752,'TRANSPORT',f('Bold',31),(24,70,70));mil(392,812,'No 27',f('Bold',56),(196,92,28))
    D.rectangle((528,624,783,879),fill=(92,100,64));mil(655,712,'M-07',f('Bold',88),(232,230,212));mil(655,790,'TRANSPORT',f('Bold',36),(232,230,212));mil(655,836,'4x2   3.5 T',f('Bold',30),(232,230,212));[D.rectangle((x,624,x+5,879),fill=(92,100,64)) for x in(622,686)]
    D.rectangle((792,624,1023,879),fill=(196,28,30));D.polygon([(907,634),(1015,751),(907,869),(799,751)],fill=(244,244,238));D.polygon([(907,664),(946,724),(950,762),(930,790),(884,790),(864,762),(872,718),(890,740)],fill=(20,18,16));mil(907,815,'FLAMMABLE',f('Bold',20),(20,18,16))
    for x,t in((0,'OV 214 K'),(344,'VT 880 C'),(688,'BR 457 D')): D.rectangle((x,888,x+335,955),fill=(238,238,232));D.rectangle((x+4,892,x+331,951),outline=(24,26,30),width=4);mil(x+168,923,t,f('Bold',54),(24,26,30))
    D.rectangle((0,960,N,1023),fill=(240,238,230))
    for x in range(-128,N+128,128): D.polygon([(x,1023),(x+64,1023),(x+128,960),(x+64,960)],fill=RG)
    a=np.asarray(A).astype('f4');a+=(br(1)*1.8+br(40)*3)[...,None];e=np.clip((br(5)*.6+br(1.5)*.5-1.85)*3,0,1);a=mix(a,[150,150,148],e*.8);a=mix(a,[120,92,68],np.clip(.08*br(60,6),0,.25));img('f7_signes_col',a,88)
CONT=dict(creme=(178,158,120),bleu=(44,80,122),orange=(176,80,32),vert=(48,98,66))      # couleurs de l'ancien modele, un rien plus claires
def conteneurs():      # 1024 = 2,59 m de haut (une seule fois), 2,44 m de large (boucle) : peinture marine, eclats et coulures de rouille, plus en bas et en haut
    p=o(I_+'src/green_metal_rust_diff.jpg');g=gris(p);g=(g-G(g,40,mode='wrap'))/g.std();ro=o(I_+'src/rusty_metal_02_diff.jpg');rg=gris(ro);tr=ro[...,0]-ro[...,2];tr=(tr-tr.mean())/tr.std();bord=np.clip((Y-(N-150))/150,0,1)+np.clip((70-Y)/70,0,1)*.7
    f=tr*.5+br(9)*.6+br(2)*.25+bord*1.35;e=np.clip((f-2.05)*2.6,0,1);bi=np.clip((f-1.86)*4,0,1)*(1-e);src=np.clip(e*.12+(br(2.2)>3.1)*.5,0,1).astype('f4');co=np.clip(G1(coule(src,95),1.2,axis=1,mode='wrap')*.34,0,.6)*np.clip(1+br(30,2)*.35,0,2);ra=np.clip(br(.7,55)*.5+br(1.1,24)*.5-2.0,0,1)*.7;vo=br(140,3)*.5+br(70)*.6;gr=br(1.)
    for n,c0 in CONT.items():
        c0=np.array(c0,'f4');c=c0*(1+.045*vo+.03*np.clip(g,-2,2)+.012*gr)[...,None];c=mix(c,c0*.55+80,np.clip(br(60,30)*.18,0,.22));c=mix(c,[122,74,44],np.clip(co,0,.7));c=mix(c,c0*.35+130,bi*.75);c=c*(1-e[...,None])+ro*np.array([.78,.64,.52])*e[...,None];c=mix(c,c0*.4+125,ra*.6);img('f7_cont_%s_col'%n,c,84)
    h=-e*1.6+rg/60*e+br(45)*5+G(g,.8,mode='wrap')*.12;v=nor(h);v/=np.linalg.norm(v,axis=-1,keepdims=True);img('f7_cont_nor',v*127.5+127.5,84);ru=np.clip(.46+.4*e+.2*co+g*.02+br(20)*.03,.2,.95);img('f7_cont_arm',np.stack([ru*0+255,ru*255,np.clip(bi*.4,0,1)*255],-1),78)
def lettres():      # inscriptions peintes : quatre bandes (une par couleur) et quatre plaques de porte
    A=Image.new('RGB',(N,N));D=ImageDraw.Draw(A);f=lambda k,t:ImageFont.truetype(FO%k,t);mil=lambda x,y,t,k,c:D.text((x,y),t,font=k,fill=c,anchor='mm')
    for i,(n,t,c,t2,id_) in enumerate((('creme','VELTORN',(26,58,112),'LINES','VLTU 214 880'),('bleu','BRUMAL',(244,244,240),'COLD CHAIN','BRMU 703 126'),('orange','OSTREVAL',(246,236,214),'ENERGY','OSVU 458 302'),('vert','KOLMARN',(240,240,232),'CARGO','KOLU 390 517'))):
        y=i*200;b=CONT[n];D.rectangle((0,y,N,y+199),fill=b);D.rectangle((6,y+6,1017,y+13),fill=c);D.rectangle((6,y+186,1017,y+193),fill=c);tail=f('BoldItalic',150 if len(t)<8 else 132);mil(400,y+100,t,tail,c);D.rectangle((800,y+36,806,y+164),fill=c);k=f('Bold',44 if len(t2)<8 else 32);mil(912,y+82,t2,k,c);mil(912,y+134,'WORLDWIDE',f('Bold',30),c)
        x=i*256;D.rectangle((x,800,x+255,1023),fill=b);D.text((x+14,808),id_,font=f('Bold',33),fill=c);D.rectangle((x+206,846,x+242,882),outline=c,width=3);mil(x+224,865,str(i*2+1),f('Bold',28),c);D.text((x+14,848),'22G1',font=f('Bold',33),fill=c)
        for j,(a_,b_) in enumerate((('MAX GR','30 480 KG'),('TARE','2 230 KG'),('NET','28 250 KG'),('CU CAP','33.2 M3'))): D.text((x+14,898+j*30),a_,font=f('Bold',23),fill=c);D.text((x+242,898+j*30),b_,font=f('Bold',23),fill=c,anchor='ra')
    a=np.asarray(A).astype('f4');a*=(1+.045*br(60,3)+.012*br(1))[...,None];s=np.zeros((N,N,3),'f4')
    for i,n in enumerate(CONT): s[i*200:i*200+200]=CONT[n];s[800:,i*256:i*256+256]=CONT[n]
    e=np.clip((br(4)*.6+br(1.4)*.5-1.45)*3,0,1);a=mix(a,s,e*.85);a=mix(a,[122,74,44],np.clip(.10*br(60,4),0,.25));img('f7_lettres_col',a,88)
if __name__=='__main__':
    for f in sys.argv[1:] or 'roues cuve signes conteneurs lettres'.split(): globals()[f]()
