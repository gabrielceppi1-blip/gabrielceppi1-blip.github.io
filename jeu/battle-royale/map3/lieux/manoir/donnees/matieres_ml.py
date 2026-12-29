"""matieres_ml.py : matieres de MORTE-LUNE, tirees des photos CC0 (Poly Haven) du temoin et du chantier ; papiers peints, livres et tableaux dessines par nous. Ecrit pret/ml_*.webp"""
import re,math,random
_t=open('/tmp/claude-0/s/676820219990/scratchpad/equipes/temoin/donnees/matieres31.py',encoding='utf8').read().split('# --- the yard')[0]
exec(_t.replace("O=D+'pret_neuf/'","O='/tmp/claude-0/s/676820219990/scratchpad/equipes/manoir/pret/'").replace("O=D+'pret/'","O='/tmp/claude-0/s/676820219990/scratchpad/equipes/manoir/pret/'"))
_v=open('/tmp/claude-0/s/676820219990/scratchpad/equipes/vertige/donnees/matieres_vt.py',encoding='utf8').read()
def petit(a,t): return np.asarray(Image.fromarray((np.clip(a,0,1)*255).astype('u1')).resize((t,t),Image.LANCZOS),'f4')/255
exec('def trame'+_v.split('def trame')[1].split('\npose_sol(')[0]);t=1024
def leger(nom,c=640,q=80): 
    p=O+nom+'_col.webp';Image.open(p).resize((c,c),Image.LANCZOS).save(p,quality=q,method=5)
# pierre de taille claire, joints fins ; ardoise bleue ; sols ; plafond a caissons
pose_sol('ml_pierre',[(236,226,204),(228,217,194),(240,232,214),(224,212,188),(232,222,204)],3,6,.5,'tfcour',501,j=.022,sat=.35);leger('ml_pierre',768,82)
pose_sol('ml_ardoise',[(104,128,154),(92,114,142),(120,142,164),(98,122,150),(112,132,152),(86,108,134)],9,14,.5,'tfcour',502,j=.05,sat=.3);leger('ml_ardoise',640,80)
pose_sol('ml_marbre',[(226,216,198),(214,203,184),(230,221,205)],4,4,0,'tfcour',503,j=.012,sat=.3);leger('ml_marbre',512,80)
def releve(nom,h,s=512,f=6.):
    """a relief picture from a height map, and its roughness"""
    gy,gx=np.gradient(np.pad(h,8,mode='wrap'));gx,gy=gx[8:-8,8:-8]*f,gy[8:-8,8:-8]*f;n=np.stack([-gx,gy,np.ones_like(gx)],2);n/=np.linalg.norm(n,axis=2,keepdims=True);Image.fromarray(((n*.5+.5)*255).astype('u1')).resize((s,s),Image.LANCZOS).save(O+nom+'_nor.webp',quality=80,method=5)
    a=np.stack([np.ones_like(h),np.full_like(h,.72),np.zeros_like(h)],2);Image.fromarray((a*255).astype('u1')).resize((128,128)).save(O+nom+'_arm.webp',quality=70)
y,x=np.mgrid[0:t,0:t]/t
# parquet en point de Hongrie, chene miel
bois=np.asarray(Image.open(D+'pret/tf_bois_col.webp').convert('RGB').resize((t,t)),'f4')/255;bois=ton(bois,(196,150,104),.85,.8)
nx,ny=4,14;fx=(x*nx)%1;k=(np.abs(fx*2-1)) if 0 else np.where(np.floor(x*nx)%2==0,fx,1-fx);r=y*ny+k*3.;f=r%1;pl=(np.floor(r)%ny*7+np.floor(x*nx)*13).astype(int);rg=np.random.default_rng(5);T=rg.uniform(.80,1.12,997).astype('f4');j=np.clip(1.4-np.minimum(f,1-f)/.045,0,1)+np.clip(1.3-np.minimum(fx,1-fx)/.02,0,1);c=bois*T[pl%997][...,None]*(1-.42*np.clip(j,0,1))[...,None];Image.fromarray((np.clip(c,0,1)*255).astype('u1')).resize((640,640),Image.LANCZOS).save(O+'ml_parquet_col.webp',quality=80,method=5)
# bois sombre et chaud des meubles et des boiseries (acajou clair)
c=ton(bois,(150,92,58),1.05,.9);Image.fromarray((np.clip(c,0,1)*255).astype('u1')).resize((512,512),Image.LANCZOS).save(O+'ml_acajou_col.webp',quality=80,method=5)
# plafond : caissons moules, blanc casse, rosace
u,v=(x*3)%1,(y*3)%1;e=np.minimum(np.minimum(u,1-u),np.minimum(v,1-v));h=np.clip(e/.05,0,1)-np.clip((e-.12)/.03,0,1)*.8+np.clip((e-.17)/.03,0,1)*.4;d=np.hypot(u-.5,v-.5);h+=np.exp(-((d-.17)/.018)**2)*.5+np.clip((.10-d)/.03,0,1)*.6*(.75+.25*np.cos(np.arctan2(v-.5,u-.5)*8));c=np.array([240,234,220],'f4')/255*(.80+.16*np.clip(h,0,1.2)/1.2+.06*bruit(t,3,9))[...,None];g=np.abs(e-.145)<.012;c=np.where(g[...,None],np.array([214,186,120],'f4')/255,c);Image.fromarray((np.clip(c,0,1)*255).astype('u1')).resize((512,512),Image.LANCZOS).save(O+'ml_plafond_col.webp',quality=82,method=5);releve('ml_plafond',h.astype('f4'),512,16.)
# papiers peints : trois dessins a nous, rayures et petits motifs nets
def papier(nom,fond,ray,mot,genre):
    I=Image.new('RGB',(1024,1024),fond);d=ImageDraw.Draw(I);n=8;w=1024//n
    for i in range(n):
        if i%2==0: d.rectangle([i*w,0,(i+1)*w-1,1023],fill=ray)
        d.line([(i*w+6,0),(i*w+6,1023)],fill=mot,width=3)
    for i in range(n):
        for q in range(6):
            cx=i*w+w//2;cy=int((q+.5*(i%2))*1024/6+40)%1024
            for oy in(-1024,0,1024):
                Y=cy+oy
                if genre==0:
                    for a in range(6): X_,Y_=cx+22*math.cos(a*1.047),Y+22*math.sin(a*1.047);d.ellipse([X_-11,Y_-11,X_+11,Y_+11],fill=mot)
                    d.ellipse([cx-9,Y-9,cx+9,Y+9],fill=fond);d.line([(cx,Y+34),(cx,Y+74)],fill=mot,width=4);d.ellipse([cx+2,Y+44,cx+26,Y+58],fill=mot);d.ellipse([cx-26,Y+54,cx-2,Y+68],fill=mot)
                elif genre==1: d.polygon([(cx,Y-46),(cx+26,Y),(cx,Y+46),(cx-26,Y)],outline=mot,width=5);d.ellipse([cx-10,Y-10,cx+10,Y+10],fill=mot);[d.arc([cx+s*30-18,Y-60,cx+s*30+18,Y-24],0,360,fill=mot,width=4) for s in(-1,1)]
                else: d.ellipse([cx-26,Y-26,cx+26,Y+26],fill=mot);d.ellipse([cx-12,Y-32,cx+34,Y+22],fill=ray if i%2==0 else fond);[d.ellipse([cx+a-4,Y+b-4,cx+a+4,Y+b+4],fill=mot) for a,b in((30,-44),(-34,48),(26,46))]
    a=np.asarray(I,'f4')/255*(.90+.14*bruit(1024,3,60+genre))[...,None];Image.fromarray((np.clip(a,0,1)*255).astype('u1')).resize((512,512),Image.LANCZOS).save(O+nom+'_col.webp',quality=80,method=5)
papier('ml_papier_vert',(206,218,188),(190,206,170),(128,156,112),0);papier('ml_papier_bleu',(206,220,228),(186,206,220),(112,146,178),2);papier('ml_papier_corail',(238,208,186),(230,192,168),(196,122,96),1)
# les livres : quatre rangees de dos
rn=random.Random(8);I=Image.new('RGB',(1024,1024),(58,38,26));d=ImageDraw.Draw(I);CO=[(150,62,48),(58,96,120),(76,112,78),(196,156,86),(122,78,52),(214,198,164),(92,58,62),(66,84,108),(170,104,60),(120,134,96)]
for q in range(4):
    X_=0
    while X_<1024:
        w=rn.randint(18,42);h=rn.randint(168,226);co=CO[rn.randrange(10)];y1=(q+1)*256-6
        if rn.random()<.05: X_+=rn.randint(10,34);continue
        le=rn.random()<.06;d.rectangle([X_,y1-h,min(1023,X_+w-2),y1],fill=co);d.rectangle([X_,y1-h,X_+3,y1],fill=tuple(int(k*.7) for k in co));d.rectangle([X_+w-6,y1-h,X_+w-3,y1],fill=tuple(min(255,int(k*1.18)) for k in co))
        for yy in(y1-h+18,y1-h+26,y1-34): d.rectangle([X_+4,yy,X_+w-6,yy+4],fill=(226,196,120))
        if w>26: d.rectangle([X_+7,y1-h+46,X_+w-9,y1-h+78],fill=(232,220,190))
        X_+=w
I.save(O+'ml_livres_col.webp',quality=80,method=5)
# tableaux, pendule, pancartes : une planche 1024 x 1024 a nous
I=Image.new('RGBA',(1024,1024),(0,0,0,0));d=ImageDraw.Draw(I)
def cadre_(x0,y0,w,h): d.rectangle([x0,y0,x0+w,y0+h],fill=(188,146,66));d.rectangle([x0+5,y0+5,x0+w-5,y0+h-5],fill=(228,190,104));d.rectangle([x0+13,y0+13,x0+w-13,y0+h-13],fill=(140,100,44));return x0+17,y0+17,x0+w-17,y0+h-17
def paysage(x0,y0,w,h,g):
    a,b,c,e=cadre_(x0,y0,w,h);R_=random.Random(g);ci=[(178,206,224),(236,214,176),(190,216,206),(224,196,184)][g%4]
    for yy in range(int(b),int(e)): f=(yy-b)/(e-b);d.line([(a,yy),(c,yy)],fill=tuple(int(k+(250-k)*f*.7) for k in ci))
    d.ellipse([a+(c-a)*.62,b+14,a+(c-a)*.62+34,b+48],fill=(250,244,220))
    for k in range(4):
        yb=b+(e-b)*(.42+.14*k);co=[(134,160,170),(120,152,120),(150,168,100),(110,140,84)][k];P=[(a,e)]
        for i in range(13): P.append((a+(c-a)*i/12,yb+math.sin(i*.9+g+k*2)*(16-2*k)+R_.uniform(-5,5)))
        d.polygon(P+[(c,e)],fill=co)
    for k in range(5): X_=R_.uniform(a+20,c-20);Y=b+(e-b)*R_.uniform(.7,.86);d.rectangle([X_-2,Y,X_+2,Y+20],fill=(96,70,46));d.ellipse([X_-13,Y-24,X_+13,Y+6],fill=(84,118,66))
    if g%2: X_=a+(c-a)*.3;Y=b+(e-b)*.62;d.rectangle([X_,Y,X_+46,Y+24],fill=(240,228,200));d.polygon([(X_-5,Y),(X_+23,Y-20),(X_+51,Y)],fill=(104,128,154))
def portrait(x0,y0,w,h,g):
    a,b,c,e=cadre_(x0,y0,w,h);m=(a+c)/2;fo=[(150,164,140),(190,168,130),(136,158,176)][g%3];d.rectangle([a,b,c,e],fill=fo);ve=[(150,62,52),(60,92,124),(92,120,76)][g%3];d.pieslice([a-6,e-(e-b)*.42,c+6,e+(e-b)*.5],180,360,fill=ve);d.polygon([(m-16,e-(e-b)*.40),(m+16,e-(e-b)*.40),(m,e-10)],fill=(244,238,222));d.rectangle([m-11,b+(e-b)*.46,m+11,b+(e-b)*.62],fill=(226,186,156));d.ellipse([m-30,b+(e-b)*.18,m+30,b+(e-b)*.55],fill=(236,198,168))
    co=[(110,74,46),(226,220,206),(70,50,38)][g%3];d.pieslice([m-36,b+(e-b)*.12,m+36,b+(e-b)*.52],180,360,fill=co);[d.ellipse([m+s*32-9,b+(e-b)*.28,m+s*32+9,b+(e-b)*.5],fill=co) for s in(-1,1)];[d.ellipse([m+s*11-3,b+(e-b)*.35,m+s*11+3,b+(e-b)*.375],fill=(50,40,36)) for s in(-1,1)];d.line([(m-8,b+(e-b)*.47),(m+8,b+(e-b)*.47)],fill=(176,96,84),width=3)
for i in range(4): paysage(i*256,0,254,190,i+1)
for i in range(5): portrait(i*204,196,200,260,i)
paysage(0,462,508,240,6);F=lambda s,f='DejaVuSerif-Bold':ImageFont.truetype('/usr/share/fonts/truetype/dejavu/%s.ttf'%f,s)
cx,cy=630,584;d.ellipse([cx-118,cy-118,cx+118,cy+118],fill=(196,154,74));d.ellipse([cx-104,cy-104,cx+104,cy+104],fill=(246,240,222));[d.line([(cx+math.sin(a*math.pi/6)*82,cy-math.cos(a*math.pi/6)*82),(cx+math.sin(a*math.pi/6)*(98),cy-math.cos(a*math.pi/6)*98)],fill=(50,58,76),width=8 if a%3==0 else 4) for a in range(12)];d.line([(cx,cy),(cx-36,cy-44)],fill=(50,58,76),width=9);d.line([(cx,cy),(cx+22,cy-80)],fill=(50,58,76),width=6);d.ellipse([cx-9,cy-9,cx+9,cy+9],fill=(196,154,74))
def pan(x0,y0,w,h,txt,s,fo=(238,228,204),en=(60,84,110)): d.rounded_rectangle([x0,y0,x0+w,y0+h],10,fill=en);d.rounded_rectangle([x0+6,y0+6,x0+w-6,y0+h-6],7,fill=fo);f=F(s);b=d.textbbox((0,0),txt,font=f);d.text((x0+(w-b[2]-b[0])/2,y0+(h-b[3]-b[1])/2),txt,font=f,fill=en)
pan(0,712,508,104,'MORTE-LUNE',60);pan(516,712,250,50,'ORANGERIE',30);pan(516,766,250,50,'ECURIES',30)
for i,n in enumerate(('BRUME','COMETE','FARINE','PIVOINE','ORAGE','NOISETTE')): pan(i*170,824,166,50,n,24,(214,196,150),(92,58,38))
# la lune de fer dore, embleme du lieu ; le soleil ; une tapisserie
d.ellipse([4,884,136,1016],fill=(222,184,92));d.ellipse([44,872,160,1000],fill=(0,0,0,0))
d.ellipse([190,914,262,986],fill=(222,184,92));[d.polygon([(226+36*math.cos(a-.16),950+36*math.sin(a-.16)),(226+36*math.cos(a+.16),950+36*math.sin(a+.16)),(226+66*math.cos(a),950+66*math.sin(a))],fill=(222,184,92)) for a in np.arange(0,6.28,.5236)]
d.rectangle([300,882,640,1020],fill=(92,120,140));d.rectangle([308,890,632,1012],outline=(226,196,120),width=5);[d.ellipse([330+k*48,930+14*(k%2),352+k*48,952+14*(k%2)],fill=((226,196,120),(196,122,96))[k%2]) for k in range(6)];[d.line([(341+k*48,952+14*(k%2)),(341+k*48,1004)],fill=(128,156,112),width=5) for k in range(6)]
pan(650,884,170,60,'CAVE',34);pan(650,950,170,60,'LABYRINTHE',22);pan(774,712,248,104,'POTAGER',40,(222,232,206),(66,102,66))
I.save(O+'ml_signes_col.webp',quality=86,method=5)
import os;print({n:os.path.getsize(O+n)//1024 for n in sorted(os.listdir(O)) if n.startswith('ml_')},sum(os.path.getsize(O+n) for n in os.listdir(O))//1024,'Ko')
W_=Image.new('RGB',(1536,1024));[W_.paste(Image.open(O+n+'.webp').convert('RGB').resize((384,384 if i<8 else 256)),(i%4*384,i//4*384)) for i,n in enumerate(('ml_pierre_col','ml_ardoise_col','ml_marbre_col','ml_parquet_col','ml_acajou_col','ml_plafond_col','ml_livres_col','ml_signes_col','ml_papier_vert_col','ml_papier_bleu_col','ml_papier_corail_col','ml_pierre_nor'))];W_.save(D.replace('temoin','manoir')+'essai/mat.jpg',quality=80)
