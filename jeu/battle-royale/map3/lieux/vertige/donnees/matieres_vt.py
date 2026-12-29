"""matieres_vt.py : matieres de VERTIGE, tirees des photos CC0 (Poly Haven) du temoin et du chantier + nos enseignes dessinees. Ecrit pret/vt_*.webp"""
import re
_t=open('/tmp/claude-0/s/676820219990/scratchpad/equipes/temoin/donnees/matieres31.py',encoding='utf8').read().split('# --- the yard')[0]
exec(_t.replace("O=D+'pret/'","O='/tmp/claude-0/s/676820219990/scratchpad/equipes/vertige/pret/'"))
def petit(a,t): return np.asarray(Image.fromarray((np.clip(a,0,1)*255).astype('u1')).resize((t,t),Image.LANCZOS),'f4')/255
t=1024;yy,xx=np.mgrid[0:t,0:t]/t;ch=np.asarray(Image.open(D+'pret/tf_chaux_col.webp').convert('RGB').resize((t,t),Image.LANCZOS),'f4')/255;L_=ch@np.array([.2126,.7152,.0722],'f4');L_=L_/L_.mean()
us=np.clip((bruit(t,5,301)-.60)*7,0,1);co=np.clip(bruit(t,3,302)-.35,0,1);st=np.asarray(Image.fromarray((np.random.default_rng(3).random((8,t))*255).astype('u1')).resize((t,t),Image.BICUBIC).filter(ImageFilter.GaussianBlur(3)),'f4')/255
for k,(n,c,d) in enumerate((('jaune',(232,190,104),(206,196,176)),('corail',(222,138,108),(214,196,180)),('bleu',(142,182,204),(206,204,196)),('menthe',(158,196,164),(204,200,186)),('blanc',(236,231,218),(218,208,190)),('rose',(226,170,160),(210,200,188)))):
    c,d=[np.array(q,'f4')/255 for q in(c,d)];u=np.roll(us,(k*173,k*311),(0,1))[...,None];a=c*(1-u*.42)+d*u*.42;a=a*(L_[...,None]**.85)*(.86+.28*np.roll(bruit(t,3,310+k),k*97,0))[...,None]*(1-.10*np.clip(st*2-1,0,1))[...,None]*np.array([1,.99,.975],'f4');sav('vt_%s_col'%n,petit(a,640),78)
def trame(t,nx,ny,dec=0,j=.03):
    """joints of a laid floor: 1 in the joint, and a number for each piece"""
    y,x=np.mgrid[0:t,0:t]/t;r=np.floor(y*ny);x2=(x*nx+dec*(r%2))%nx;fx,fy=x2%1,(y*ny)%1;e=np.minimum(np.minimum(fx,1-fx)/nx,np.minimum(fy,1-fy)/ny);return np.clip(1.3-e/(j/max(nx,ny)),0,1),(np.floor(x2)*7+r*13).astype(int)
def pose_sol(nom,cs,nx,ny,dec,src,g,q=80,j=.05,sat=.6):
    a=ton(im(src+'_col',t),(200,196,188),sat,.7);jn,n=trame(t,nx,ny,dec,j);rg=np.random.default_rng(g);T=np.array([cs[i%len(cs)] for i in rg.integers(0,99,997)],'f4')/255*rg.uniform(.92,1.07,(997,1)).astype('f4');b=T[n%997];f=fissures(t,2,g,.8)*.6;c=a/a.reshape(-1,3).mean(0)*b*(.86+.28*bruit(t,3,g+1))[...,None];c*=(1-.5*jn)[...,None]*(1-.5*f)[...,None];paquet(nom,c.astype('f4'),src,t,np.clip(jn+f,0,1),q=q)
    for s,z in(('nor',512),('arm',384)): p=O+nom+'_'+s+'.webp';Image.open(p).resize((z,z),Image.LANCZOS).save(p,quality=76,method=5)
pose_sol('vt_dalle',[(206,196,178),(190,182,168),(216,204,182),(198,184,162)],4,6,.5,'tfcour',401)                 # paving of the pavements and of the square
pose_sol('vt_carreau',[(222,216,202),(222,216,202),(150,176,178)],6,6,0,'tfcour',402,j=.03,sat=.3)                     # tiled floor
pose_sol('vt_pave',[(176,120,92),(188,134,100),(162,108,86),(196,150,116)],8,16,.5,'tfcour',403)                    # small red clay pavers
a=ton(im('bfgravier_col' if glob.glob(M+'bfgravier_col.jpg') else 'tfcour_col',t),(168,164,154),.5,.8);sav('vt_toit_col',petit(a*(.84+.32*bruit(t,3,410))[...,None],640),74)
# parquet from the planks of the chantier
b=ton(np.asarray(Image.open(D+'pret/tf_bois_col.webp').convert('RGB').resize((t,t)),'f4')/255,(186,138,92),.9,.85);sav('vt_parquet_col',petit(b,640),78)
# ---- our signs: one sheet, 1024 x 1024, invented names only
F=lambda s,b=1:ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans%s.ttf'%('-Bold' if b else ''),s);FS=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf',60)
I=Image.new('RGBA',(1024,1024),(0,0,0,0));d=ImageDraw.Draw(I)
def ens(x,y,w,h,txt,fond,enc,sous=None,f=None):
    d.rectangle([x+1,y+1,x+w-2,y+h-2],fill=fond+(255,));d.rectangle([x+6,y+6,x+w-7,y+h-7],outline=enc+(255,),width=2);s=int(h*.62)
    while True:
        g=(ImageFont.truetype(FS.path,s) if f else F(s));q=d.textbbox((0,0),txt,font=g)
        if q[2]-q[0]<w-34: break
        s-=2
    d.text((x+w/2,y+h/2-(9 if sous else 2)),txt,font=g,fill=enc+(255,),anchor='mm');sous and d.text((x+w/2,y+h-16),sous,font=F(13),fill=enc+(255,),anchor='mm')
E_=[('BOULANGERIE MIRO',(196,92,48),(255,240,214)),('CAFÉ DU COIN HAUT',(38,92,78),(250,232,190)),('LIBRAIRIE ALTA',(40,84,128),(255,246,226)),('PRIMEUR VALDI',(92,140,60),(255,250,226)),('OPTIQUE LUNEO',(240,236,224),(36,86,120)),('CYCLES ROVAN',(222,170,44),(44,44,48)),('FLEURS ODINE',(206,96,110),(255,246,236)),('PHARMACIE NORELL',(240,242,236),(40,140,84)),('SUPÉRETTE KOBA',(204,58,44),(255,244,220)),('MODE & FILS',(52,58,66),(238,220,180)),('PIZZA TORELLO',(178,48,40),(255,236,200)),('COIFFURE LISSO',(120,186,190),(34,50,60))]
for i,(tx,a,b) in enumerate(E_): ens(i%2*512,i//2*80,512,80,tx,a,b,f=i%3==1)
ens(0,480,512,96,'HÔTEL BELVAL',(168,60,46),(255,238,208),f=1);ens(512,480,512,96,'HALLE DE VERTIGE',(44,98,88),(255,240,206),f=1);ens(0,576,512,80,'PARKING CENTRAL',(36,84,150),(255,255,255));ens(512,576,512,80,'MARCHÉ DES TOITS',(232,150,40),(60,40,24))
d.rectangle([1,657,126,782],fill=(36,84,150,255));d.text((64,720),'P',font=F(104),fill=(255,255,255,255),anchor='mm');[ens(128*i+128,656,128,64,s,(236,232,220),(50,60,70)) for i,s in enumerate(('N1','N2','N3','SORTIE','BUS','LIGNE 4','TAXI'))]
for i in range(7): x=128+128*i;ens(x,720,128,64,('OUVERT','FERMÉ','SOLDES','À LOUER','MENU','CAISSE','ACCUEIL')[i],[(60,140,90),(180,60,50),(220,60,60),(240,200,60),(40,50,54),(60,100,150),(200,150,70)][i],(255,250,235) if i!=3 else (40,40,40))
rg=np.random.default_rng(9)
for i in range(6):   # posters: plain shapes in bright colours
    x=i*170;c1,c2,c3=[tuple(int(v) for v in q) for q in(((240,190,70),(210,80,50),(40,90,110)),((120,190,200),(250,240,220),(230,110,60)),((240,236,220),(60,130,100),(230,160,50)),((226,104,84),(250,226,180),(60,70,90)),((70,130,170),(250,210,90),(250,245,235)),((180,210,150),(60,90,70),(240,120,70)))[i]];d.rectangle([x+2,786,x+166,1020],fill=c1+(255,))
    if i%3==0: d.ellipse([x+30,810,x+140,920],fill=c2+(255,));d.polygon([(x+10,1000),(x+84,860),(x+158,1000)],fill=c3+(255,))
    elif i%3==1: [d.rectangle([x+20+k*28,960-int(rg.integers(40,140)),x+42+k*28,960],fill=(c2 if k%2 else c3)+(255,)) for k in range(5)]
    else: [d.arc([x+20+k*12,820+k*12,x+148-k*12,948-k*12],0,360,fill=(c2 if k%2 else c3)+(255,),width=9) for k in range(5)]
    d.text((x+84,990),('FÊTE DES TOITS','BAINS DE MER','CIRQUE LUMA','BAL DU PORT','AIR ALPIN','VERGER BIO')[i],font=F(15),fill=(c3 if i%3==1 else (255,250,235))+(255,),anchor='mm')
A=np.asarray(I,'f4')/255;u=bruit(1024,6,420);A=A.copy();A[...,:3]*=(.84+.26*bruit(1024,4,421))[...,None];A[...,:3]=A[...,:3]*(1-np.clip((u-.66)*5,0,.5)[...,None])+np.array([.72,.70,.66])*np.clip((u-.66)*5,0,.5)[...,None];Image.fromarray((np.clip(A,0,1)*255).astype('u1')).save(O+'vt_signes_col.webp',quality=84,method=4,exact=True)
# ---- leaves of a clipped hedge (drawn)
def feuilles():
    t=768;rg=np.random.default_rng(77);I=Image.new('RGB',(t,t),(44,58,30));h=Image.new('L',(t,t),0);d=ImageDraw.Draw(I);e=ImageDraw.Draw(h);n=9000
    for i in range(n):
        x,y=rg.random(2)*t;a=rg.random()*6.28;l=rg.uniform(7,15);w=l*.42;k=i/n;c=np.array([86,118,52])*(.55+.75*k)*rg.uniform(.85,1.15)+np.array([26,14,0])*(rg.random()<.18);Q=[(math_c*l*u-math_s*w*v,math_s*l*u+math_c*w*v) for math_c,math_s in((np.cos(a),np.sin(a)),) for u,v in((-1,0),(-.3,.9),(.4,.8),(1,0),(.4,-.8),(-.3,-.9))]
        for p in(-t,0,t):
            for q in(-t,0,t):
                if -20<x+p<t+20 and -20<y+q<t+20: P=[(x+p+u,y+q+v) for u,v in Q];d.polygon(P,fill=tuple(int(min(255,max(0,z))) for z in c));e.polygon(P,fill=int(40+200*k))
    a=np.asarray(I,'f4')/255*(.85+.3*bruit(t,3,78))[...,None];sav('vt_feuille_col',petit(a,512),70);H=np.asarray(h.filter(ImageFilter.GaussianBlur(1.2)),'f4')/255;gx=np.roll(H,1,1)-np.roll(H,-1,1);gy=np.roll(H,1,0)-np.roll(H,-1,0);n_=np.dstack([gx*2.2,-gy*2.2,np.ones_like(H)]);n_/=np.linalg.norm(n_,axis=2,keepdims=True);sav('vt_feuille_nor',petit(n_*.5+.5,384),70);sav('vt_feuille_arm',petit(np.dstack([.5+.5*H,np.full_like(H,.82),H*0,.25+.75*H]),256),66)
feuilles()
