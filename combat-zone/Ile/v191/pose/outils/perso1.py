import sys; sys.path.insert(0,'/tmp/claude-0/s/676820219990/scratchpad/v19/persos/outils')
from base import *
FT_='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
YY,XX=np.mgrid[0:2048,0:2048]/2.
def R(x0,y0,x1,y1): return (XX>=x0)&(XX<x1)&(YY>=y0)&(YY<y1)
def lettres(t,c,w=512,h=128,f=None):
    im=Image.new('RGBA',(w,h),(0,0,0,0)); q=.8
    while True:
        ft=ImageFont.truetype(f or FT_,int(h*q)); d=ImageDraw.Draw(im); b=d.textbbox((0,0),t,font=ft)
        if b[2]-b[0]<w*.94: break
        q*=.92
    d.text(((w-b[2]+b[0])/2-b[0],(h-b[3]+b[1])/2-b[1]),t,font=ft,fill=c); return im
def dans(col,im,x,y,w,h,tour=0,force=.95):
    """A drawing at a place of the picture (in 1024ths), the folds stay."""
    q=im.convert('RGBA'); q=q.rotate(tour,expand=True) if tour else q; q=np.asarray(q.resize((int(w*2),int(h*2)),Image.LANCZOS)).astype(float); a,b=int(x*2),int(y*2); z=col[b:b+q.shape[0],a:a+q.shape[1]]; k=q[...,3:]/255*force; z[:]=z*(1-k)+q[...,:3]*k
def efface(col,x0,y0,x1,y1,c,g=3,plis=None):
    a,b,p,q=[int(v*2) for v in(x0,y0,x1,y1)]; h,w=q-b,p-a; m=nd.gaussian_filter(np.pad(np.ones((h-16,w-16)),8),4)[...,None]; n=c*(.9+.2*bruit(h,w,8,g)[...,None]); col[b:q,a:p]=col[b:q,a:p]*(1-m)+n*m
def decal(col,pos,nr,im,x0,y0,w,h,face,sel=None,force=.95):
    """A drawing put on the cloth, in space. face: -1 chest, 1 back."""
    a=np.asarray(im.convert('RGBA')).astype(float); u=(pos[...,0]-x0)/w*face+.5; v=(y0-pos[...,1])/h+.5; m=(u>=0)&(u<1)&(v>=0)&(v<1)&(nr[...,2]*face>.12)
    if sel is not None: m&=sel
    q=a[(v[m]*a.shape[0]).astype(int),(u[m]*a.shape[1]).astype(int)]; k=q[:,3:]/255*force; g=(col[m]@LI)[:,None]; g=np.clip(g/max(1,np.median(g)),.6,1.35); col[m]=col[m]*(1-k)+q[:,:3]*g*k
def saute(m,k=1.2): return nd.gaussian_filter(m.astype(float),k)
def sale(c,m,force=.35,teinte_='#4a3b2c',g=5):
    d=np.clip((bruit(2048,2048,9,g)*.6+bruit(2048,2048,70,g+1)*.4-.47)*5,0,1)*m*force; return c*(1-d[...,None])+hexa(teinte_)*d[...,None]
def lire(n,d):
    s=Corps(n,d); pos,os_,nr=s.carte('body'); s.W_=lambda *q:np.isin(os_,[K[k] for k in q]); s.pos,s.os_,s.nr=pos,os_,nr; s.main=np.isin(os_,[i for i,x in enumerate(NM) if 'Hand' in x]); s.pk=s.peau(s.col); return s
METAL=lambda:(uni('#b9bcc0',v=.08),.34,.9); NOIR=lambda:(uni('#17181a'),.62,0)
ACIER=lambda:(uni('#4a4d52',v=.1),.42,.8)
def tete(s,b=.115):
    hv=s.P[s.W[:,K['Head']]>.6]; t=hv[:,1].max(); q=hv[hv[:,1]>t-b]; lo,hi=q.min(0),q.max(0); return t,(lo+hi)/2,(hi-lo)/2
def casque(s,case,plus=.012,bas=.118,haut=.016,visiere=0,nu=36):
    t,c,e=tete(s); b=t-bas; H=bas+haut; prof=[]
    for i in range(11): a=math.pi/2*i/10; prof.append((math.cos(a)**.82 if i<10 else .001,math.sin(a)*H))
    prof=[(.955,-.002),(1.035,-.004),(1.04,.006)]+prof; ex,ez=e[0]+plus,e[2]+plus; s.tour([(r,h) for r,h in prof],(c[0],b,c[2]),[0,1,0],case,bone='Head',nu=nu,ech=(ez,ex)); return t,c,(ex,ez),b,H
def etui(s,cote=1,case='noir',y=None):
    """A holster on the thigh, held by two straps."""
    x=s.X[K['RightUpLeg' if cote>0 else 'LeftUpLeg']]; j=s.X[K['RightLeg' if cote>0 else 'LeftLeg']]; sel=s.W[:,[K[('Right' if cote>0 else 'Left')+n] for n in('UpLeg','Leg')]].sum(1)>.55
    for f in(.42,.62): c=x*(1-f)+j*f; s.sangle(c,[0,1,0],.030,.005,case,sel=sel,seg=26,rmax=.3)
    c=x*.48+j*.52; tr,_=s.arbre(sel); q=tr.ray_cast(Vector(c+np.array([cote*.3,0,0])),Vector((-cote,0,0)),.3); d=.3-q[3] if q[3] is not None else .1; bn=('Right' if cote>0 else 'Left')+'UpLeg'; s.bloc(c+[cote*(d+.022),.01,0],(.036,.19,.085),case,bone=bn,rx=.06,e=.3); s.bloc(c+[cote*(d+.024),.125,.022],(.026,.075,.038),case,bone=bn,rx=-.35,e=.4,nu=7,nv=5)
def ceinture(s,y,case,larg=.045,ep=.008,boucle='metal',seg=56):
    P=s.sangle([0,y,s.X[0,2]],[0,1,0],larg,ep,case,seg=seg); m=abs(P[:,0])<.02; z=P[m,2].min(); 
    if boucle: s.bloc([0,y,z-.004],(.055,larg*1.05,.014),boucle,e=.3,nu=6,nv=4)
    return P
def au_bord(P,ang):
    """The point of a belt seen from the middle at this angle (0 front, 90 right, 180 back)."""
    c=P.mean(0); a=np.degrees(np.arctan2(P[:,0]-c[0],-(P[:,2]-c[2]))); d=np.abs((a-ang+180)%360-180); i=np.argsort(d)[:12]; r=np.linalg.norm(P[i][:,[0,2]]-c[[0,2]],axis=1).max(); t=math.radians(ang); return np.array([c[0]+math.sin(t)*r,c[1],c[2]-math.cos(t)*r]),np.array([math.sin(t),0,-math.cos(t)])
# ---------------------------------------------------------------- the eight
def cima():
    s=lire('cima','Professions/Medical_Female_03'); c=s.col; r,g,b=c[...,0],c[...,1],c[...,2]; jam=(R(0,0,312,470)|R(712,0,1024,470)); bleu=saute((b>r*1.35)&(b>40))*1.; rouge=hexa('#c4161c')
    out=teinte(c,bleu*~jam,rouge,.75); out=teinte(out,bleu*jam,hexa('#2b323d'),.8)
    out=teinte(out,saute(R(0,120,312,240)|R(712,120,1024,240))*0,rouge)
    efface(out,400,284,616,346,np.array([222,24,28.])); efface(out,556,492,616,560,np.array([224,24,28.])); efface(out,842,520,906,588,np.array([218,22,26.]))
    lab=Image.new('RGBA',(640,150),(0,0,0,0)); d=ImageDraw.Draw(lab); d.rounded_rectangle((2,2,638,148),18,fill=(236,238,238,255)); lab.alpha_composite(lettres('SECOURS',(24,30,40,255),600,120),(20,15)); dans(out,lab,410,288,200,48,180)
    e=Image.new('RGBA',(256,256),(0,0,0,0)); d=ImageDraw.Draw(e); d.ellipse((4,4,252,252),fill=(240,196,60,255)); d.ellipse((16,16,240,240),fill=(26,44,84,255)); d.polygon([(34,186),(104,66),(134,116),(158,84),(222,186)],fill=(244,246,248,255)); d.polygon([(104,66),(84,100),(102,112),(112,98),(126,104)],fill=(150,176,205,255)); d.rectangle((60,196,196,206),fill=(240,196,60,255)); dans(out,e,560,498,52,52); dans(out,e,848,528,56,56)
    gm=s.main|R(0,815,262,1024)&(s.pk>.3)|R(762,815,1024,1024)&(s.pk>.3); out=teinte(out,saute(gm),hexa('#23262b'),.8); s.mpeau=np.zeros((2048,2048))
    s.col=np.clip(sale(out,(s.pos[...,1]<.75).astype(float),.35),0,255); s.tcol[...,:]=s.tcol; h=s.hcol[...,:3]; s.hcol[...,:3]=np.clip(h*[1.12,.92,.80],0,255)
    q=np.asarray(uni('#eceae4',384,.05)).copy(); y,x=np.mgrid[0:384,0:384]/384.; q[(abs(y-.30)<.035)]=hexa('#c4161c'); q[(abs(y-.135)<.045)]=hexa('#1e2126'); q[y<.05]=hexa('#1e2126')
    t,cc,ex,ba,H=casque(s,'casque'); f=cc[2]-ex[1]; s.bloc([cc[0],ba+.030,f-.013],(.052,.034,.030),'noir',bone='Head',e=.4,nu=7,nv=5); s.tour([(.0125,0),(.0125,.006),(.001,.007)],[cc[0],ba+.030,f-.027],[0,0,-1],'lampe',bone='Head',nu=12)
    sel=s.W[:,K['Head']]>.35; s.sangle([cc[0],ba-.055,cc[2]-.022],[0,.16,1],.014,.003,'noir',sel=sel,seg=36,rmax=.3,ecart=.003)
    P=ceinture(s,1.015,'harnais',.05,.010)
    for S,k in(('Left',-1),('Right',1)): x=s.X[K[S+'UpLeg']]*.62+s.X[K[S+'Leg']]*.38; s.sangle(x,[k*.18,1,0],.042,.009,'harnais',sel=s.W[:,[K[S+'UpLeg'],K[S+'Leg']]].sum(1)>.5,seg=30,rmax=.3)
    for dx in(-.040,0,.040): s.sangle([dx*.86,1.225+dx*.5,.02],[-.46,-.28,0],.034,.026,'corde',seg=60,rep=9)
    for a_ in(38,58,-46):
        p,d=au_bord(P,a_); T=np.linspace(0,2*np.pi,19); u=np.cross(d,[0,1,0]); s.tuyau([p+d*.012+[0,-.045,0]+u*math.cos(q_)*.019+np.array([0,1,0])*math.sin(q_)*.040 for q_ in T],.0042,'metal',bone='Hips',nu=6)
    p,d=au_bord(P,-70); s.bloc(p+d*.03+[0,-.07,0],(.075,.13,.05),'poche',bone='Hips',ry=math.radians(70),e=.3)
    s.finit({'casque':(q,.34,0),'corde':(tresse('#e8b820','#1d50a8',k=10),.8,0),'harnais':(toile('#23272d',bord='#e0a51c'),.75,0),'noir':NOIR(),'metal':METAL(),'lampe':(uni('#f4f2df'),.15,.1),'poche':(toile('#c4161c'),.8,0)})
def salamandre():
    s=lire('salamandre','Adults/Female_Adult_04'); c=s.col; x,y,z=[s.pos[...,i] for i in range(3)]; nr=s.nr; pk=s.pk*(s.main|R(400,300,620,560)); s.mpeau=pk*~s.main
    cuir=saute((~R(0,0,215,270)&~R(808,0,1024,270)&~(R(0,570,330,1024)|R(700,570,1024,1024)))&(s.pk<.99)); r,g,b=c[...,0],c[...,1],c[...,2]; brun=saute((r>g*1.25)&(r>18)&~(pk>.4)&~(R(0,570,330,1024)|R(700,570,1024,1024)),2); out=teinte(c,brun,hexa('#1d1e22'),.95,plage=(.4,3))
    pant=saute(R(0,570,330,905)|R(700,570,1024,905)); out=teinte(out,pant,hexa('#1b1c20'),1.1,plage=(.4,2.6)); gant=saute(s.main); out=teinte(out,gant,hexa('#191a1d'),.8)
    # Orange: a flame that runs from the shoulders to the chest, rings on the sleeves, sides of the legs, scales.
    orange=hexa('#f05a0a'); ec=np.abs(np.sin((x*1.0+y)*85)*np.sin((x*1.0-y)*85))
    bras=s.W_('LeftArm','RightArm','LeftForeArm','RightForeArm','LeftShoulder','RightShoulder'); tr=s.W_('Spine','Spine1','Spine2','Hips','LeftShoulder','RightShoulder'); f=y-(1.245+.33*np.abs(x)+.022*np.sin(x*58)+.012*np.sin(x*131)); ch=(f>0)&(f<.085)&tr; k=np.linalg.norm(s.pos-np.where((x<0)[...,None],s.X[K['LeftArm']],s.X[K['RightArm']]),axis=-1); an=bras&(((k>.10)&(k<.175))|((k>.20)&(k<.215))|((k>.40)&(k<.43))); jb=s.W_('LeftUpLeg','LeftLeg','RightUpLeg','RightLeg'); cot=jb&(np.abs(nr[...,0])>.90)&(y>.42); gen=jb&(np.abs(y-.47)<.075)&(nr[...,2]<-.45)
    m=saute((ch|an|cot)&(brun+pant>.4),1); out=teinte(out,m,orange,.45,plage=(.55,1.5)); out=teinte(out,saute(gen&(pant>.4)),hexa('#3a3c42'),.5); out*=(1-.30*saute((ch|an|cot)&(ec>.55),1)*(m>.5))[...,None]
    lis=saute(((f>.085)&(f<.093)|(f>-.008)&(f<0))&tr&(brun>.4),.8); out=out*(1-lis[...,None])+235*lis[...,None]
    s.rug=np.where(brun+pant+gant>.4,120.,175.); s.col=np.clip(out,0,255); h=s.hcol[...,:3]; g_=(h@LI)[...,None]; s.hcol[...,:3]=np.clip(g_*[1.12,1.10,1.06]*1.05,0,255);
    P=ceinture(s,.985,'cuir',.04,.007)
    # The helmet, painted by hand, hangs on the back of the belt.
    C=np.array([-.085,.90,.0]); p,d=au_bord(P,205); C=p+d*.105+[0,-.055,0]; ax=unit(np.array([.10,1,.0])+d*.18); prof=[(.066,-.112),(.088,-.118),(.106,-.095)]+[(.128*math.cos(a)**.9,.004+.128*math.sin(a)) for a in np.linspace(-.55,1.5,14)]+[(.001,.133)]; s.tour(prof,C,ax,'casque',bone='Hips',nu=32); s.tour([(.001,-.112),(.066,-.112)],C,ax,'noir',bone='Hips',nu=16)
    q=np.asarray(uni('#0f1012',384,.05)).copy(); v_,u_=np.mgrid[0:384,0:384]/384.; fl=.42+.16*np.abs(np.sin(u_*np.pi*5))+.05*np.sin(u_*np.pi*17); q[v_>fl]=orange; q[(v_>fl-.02)&(v_<=fl)]=hexa('#ffd23a'); q[(np.abs(u_-.5)<.17)&(v_>.33)&(v_<.60)]=hexa('#20262c'); q[(np.abs(u_-.5)<.185)&(v_>.31)&(v_<.62)&~((np.abs(u_-.5)<.17)&(v_>.33)&(v_<.60))]=hexa('#050506'); s.tuyau([p+[0,.0,0]+d*.004,p+d*.03+[0,.02,0],C+[0,.10,0]+d*.0],.006,'noir',bone='Hips',nu=6); etui(s,1,'cuir')
    s.finit({'casque':(q,.16,.1),'cuir':(uni('#2a2320'),.5,0),'noir':NOIR(),'metal':METAL()})
def velours():
    s=lire('velours','Professions/Business_Female_01'); c=s.col; x,y,z=[s.pos[...,i] for i in range(3)]; r,g,b=c[...,0],c[...,1],c[...,2]; lum=c@LI; jam=R(0,560,330,1024)|R(720,560,1024,1024); chem=saute((lum>95)&(b>r)&(s.pk<.4)); noir=saute((lum<80)&(s.pk<.5)&~jam&~R(0,0,330,275)&~R(700,0,1024,275)); prune=hexa('#7c0f4b')
    out=teinte(c,noir,prune,.75,plage=(.45,2.2)); out=teinte(out,chem,hexa('#d8a23a'),.8); gant=saute(s.main); out=teinte(out,gant,hexa('#17131a'),.8); s.mpeau=s.pk*~s.main
    # Black satin lapels: beside the shirt.
    tr=s.W_('Spine','Spine1','Spine2','LeftShoulder','RightShoulder'); L=tr&(s.nr[...,2]<-.2)&(y>1.13)&(np.abs(x)>.02+(y-1.13)*.26)&(np.abs(x)<.055+(y-1.13)*.36)&(y<1.46); m=saute(L&(noir>.4),1.); out=teinte(out,m,hexa('#121016'),.6)
    s.rug=np.where(m>.5,85.,np.where(noir>.4,225.,170.)); s.col=np.clip(out,0,255)
    # The coat goes down to the knees: a skirt of cloth, open in front.
    tr_,_=s.arbre(s.W[:,[K[n] for n in('Hips','Spine','Spine1','LeftUpLeg','RightUpLeg','LeftLeg','RightLeg')]].sum(1)>.6); cz=s.X[0,2]; seg=44; hs=np.linspace(1.045,.50,13); RR=[]
    A=np.linspace(math.radians(17),math.radians(343),seg+1)
    for h in hs:
        row=[]
        for a in A:
            d=np.array([math.sin(a),0,-math.cos(a)]); q=tr_.ray_cast(Vector(np.array([0,h,cz])+d*.6),Vector(-d),.6); row.append(.6-q[3] if q[3] is not None else .05)
        RR.append(nd.maximum_filter1d(np.array(row),5,mode='nearest'))
    RR=np.array(RR); RR=np.maximum.accumulate(RR,0); RR=nd.gaussian_filter(RR,(.8,1.6),mode='nearest'); pl=np.cumsum(np.ones(13))/13; P=[];U=[];D=[]
    for off_,lay in((.012,0),(.004,1)):
        for i,h in enumerate(hs):
            for j,a in enumerate(A): d=np.array([math.sin(a),0,-math.cos(a)]); k=i/12; rr=RR[i,j]+off_+k*.050+k*.012*math.sin(a*9)+(.004 if i==0 else 0); P.append(np.array([0,h,cz])+d*rr); U.append((j/seg,i/12)); D.append(d*(1 if not lay else -1))
    m=seg+1; F=[]
    for lay in(0,1):
        o=lay*13*m
        for i in range(12):
            for j in range(seg): q=o+i*m+j; t=[[q,q+1,q+m+1],[q,q+m+1,q+m]]; F+=t if not lay else [w[::-1] for w in t]
    P=np.array(P); D=np.array(D); fn=np.cross(P[F[0][1]]-P[F[0][0]],P[F[0][2]]-P[F[0][0]]); F=np.array(F); F=F if fn@D[F[0][0]]>0 else F[:,::-1]; bas=np.clip((1.0-P[:,1])/.42,0,1); bas=bas*bas*(3-2*bas)*.80; g_=1/(1+np.exp(P[:,0]/.035)); W=np.zeros((len(P),NJ)); W[:,K['Hips']]=1-bas; W[:,K['LeftUpLeg']]=bas*g_; W[:,K['RightUpLeg']]=bas*(1-g_)
    e1=np.zeros_like(P); 
    fn=np.cross(P[F[:,1]]-P[F[:,0]],P[F[:,2]]-P[F[:,0]]); [np.add.at(e1,F[:,j],fn) for j in range(3)]; s.met(P,unit(e1),U,F,'pan',W=W)
    B=ceinture(s,1.045,'satin',.05,.009,'or')
    p,d=au_bord(B,75); s.bloc(p+d*.02+[0,-.045,0],(.03,.12,.055),'noir',bone='Hips',ry=math.radians(75-90),e=.35); s.tuyau([p+d*.02+[0,.01,.0],p+d*.02+[0,.07,.0]],.005,'noir',bone='Hips',nu=6)
    # Earpiece.
    hv=s.P[s.W[:,K['Head']]>.6]; hy=s.X[K['Head'],1]+.055; ear=hv[(abs(hv[:,1]-hy)<.02)]; ex=ear[:,0].max(); hz=s.X[K['Head'],2]; T=np.linspace(0,1,34); s.tuyau([[ex*(1-.30*t)+.004+.004*math.cos(t*50),hy-.004-.105*t,hz+.010+.035*t+.004*math.sin(t*50)] for t in T],.0022,'clair',bone='Head',nu=5)
    v_,u_=np.mgrid[0:384,0:384]/384.; pan=uni('#7c0f4b',384,.10,grain=.12)*(.80+.28*np.sin(u_*np.pi*2*9+.6*np.sin(v_*4))[...,None]*(.25+.75*v_[...,None])); pan[v_>.965]=hexa('#d8a23a'); pan[(u_<.022)|(u_>.978)]=hexa('#121016')
    s.finit({'pan':(np.clip(pan,0,255),.88,0),'satin':(uni('#121016'),.30,0),'or':(uni('#e0aa3e',v=.06),.28,.95),'noir':NOIR(),'metal':METAL(),'clair':(uni('#d9d2c4'),.5,0)})
def braise():
    s=lire('braise','Professions/Chef_Female_01'); c=s.col; x,y,z=[s.pos[...,i] for i in range(3)]; tab=R(290,610,725,1024); blanc=saute(((c@LI)>70)&(s.pk<.3)); n1=bruit(2048,2048,7,2);n2=bruit(2048,2048,40,3);n3=bruit(2048,2048,160,4)
    out=c.copy(); out=teinte(out,blanc*tab,hexa('#b3151b'),1.0,plage=(.5,1.35))
    br=np.clip((.80-y+ (n1-.5)*.55+(n2-.5)*.20)*5.5,0,1)*tab; cu=np.clip(br*2.2,0,1); no=np.clip(br*2.4-1.0,0,1); out=out*(1-cu[...,None]*.75)+hexa('#4a200e')*cu[...,None]*.75; out=out*(1-no[...,None]*.93)+hexa('#0d0b0a')*(.6+.9*n3[...,None])*no[...,None]*.93; li=np.clip(1-np.abs(no-.32)*7,0,1)*(n2>.42)*tab; out=out*(1-li[...,None]*.95)+hexa('#ff7a18')*li[...,None]*.95
    # Trousers: small checks. Soot on the sleeves, red edges.
    pan=(R(0,610,290,1024)|R(735,610,1024,1024)); ck=((np.floor(XX/9)+np.floor(YY/9))%2); g=(c@LI)[...,None]; g=np.clip(g/max(1,np.median(g[pan])),.5,1.9); out=np.where(pan[...,None],(hexa('#e9e6df')*ck[...,None]+hexa('#24262b')*(1-ck[...,None]))*(.55+.45*g),out)
    ma=s.W_('LeftForeArm','RightForeArm')&(blanc>.4); ka=np.linalg.norm(s.pos-np.where((x<0)[...,None],s.X[K['LeftHand']],s.X[K['RightHand']]),axis=-1); out=teinte(out,saute(ma&(ka<.075)&(ka>.0)),hexa('#b3151b'),.8); su=np.clip((n1*.5+n2*.5-.50)*6,0,1)*np.clip(1.25-ka*3,0,1)*ma*.8+np.clip((n1*.4+n2*.6-.60)*8,0,1)*.55*(blanc>.4)*~tab*(y>.95); su=np.clip(su,0,1); out=out*(1-su[...,None])+hexa('#2b2622')*su[...,None]; s.col=np.clip(out,0,255); s.mpeau=s.pk
    t=s.tcol; hh=np.mgrid[0:2048,0:2048]; ch=((hh[0]<370)|((hh[0]>1410)&(hh[1]>1180)))&((t@LI)>70); s.tcol=np.clip(teinte(t,saute(ch),hexa('#b3151b'),1.2),0,255); s.tcol=np.where((hh[0]>300)[...,None]&(hh[0]<370)[...,None],s.tcol*.35,s.tcol)
    # Red scarf, knife roll, tongs.
    nk=s.X[K['Neck']]; s.sangle([0,nk[1]+.012,nk[2]-.012],[0,1,-.30],.050,.016,'foulard',sel=s.W[:,[K[k] for k in('Neck','Spine2','Head','LeftShoulder','RightShoulder')]].sum(1)>.6,seg=36,rmax=.22); s.bloc([0,nk[1]-.040,nk[2]-.098],(.040,.036,.026),'foulard',e=.7,nu=7,nv=5); s.bloc([.016,nk[1]-.085,nk[2]-.108],(.034,.075,.010),'foulard',rz=.25,e=.5,nu=5,nv=4); s.bloc([-.018,nk[1]-.080,nk[2]-.108],(.030,.065,.010),'foulard',rz=-.35,e=.5,nu=5,nv=4)
    P=ceinture(s,1.035,'cuir',.042,.008); p,d=au_bord(P,78); q=p+d*.022+[0,-.075,0]; s.bloc(q,(.026,.17,.125),'cuir',bone='Hips',ry=math.radians(-12),e=.3)
    for i,(dz,h) in enumerate(((-.036,.105),(0,.125),(.036,.10))): s.bloc(q+[0,.085+h*.35,dz],(.017,h*.8,.022),'manche',bone='Hips',e=.55,nu=7,nv=6); s.bloc(q+[0,.085,dz],(.010,.03,.026),'metal',bone='Hips',e=.4,nu=5,nv=4)
    p,d=au_bord(P,-75); s.tuyau([p+d*.014+[0,.03,0],p+d*.018+[0,-.10,.0],p+d*.03+[0,-.25,0]],.0055,'metal',bone='Hips',nu=7); s.bloc(p+d*.034+[0,-.29,0],(.03,.09,.075),'metal',bone='Hips',e=.8)
    y_,x_=np.mgrid[0:256,0:256]; fo=uni('#d8202a').copy(); fo[((x_//32+y_//32)%2==0)&(((x_%32-16)**2+(y_%32-16)**2)<34)]=hexa('#f4efe6'); s.finit({'foulard':(fo,.8,0),'cuir':(uni('#5a3417',v=.2),.55,0),'manche':(uni('#1a1512'),.45,0),'metal':METAL()})
def comete():
    s=lire('comete','Adults/Male_Adult_18'); c=s.col; x,y,z=[s.pos[...,i] for i in range(3)]; r,g,b=c[...,0],c[...,1],c[...,2]; jam=R(0,30,312,440)|R(712,30,1024,440); bas=R(270,860,750,1024)&(YY>860); pied=(R(240,740,330,1024)|R(690,740,790,1024)); tis=saute(((c@LI)>45)&(s.pk<.5)&~jam&~pied&~s.main&(YY<935),2); bleu=hexa('#1742b8'); orr=hexa('#e6b02e')
    out=teinte(c,tis,bleu,1.25,plage=(.45,2.0)); out=teinte(out,saute(jam),hexa('#15171f'),.9,plage=(.5,2.4)); bras=s.W_('LeftArm','RightArm','LeftForeArm','RightForeArm'); k=np.linalg.norm(s.pos-np.where((x<0)[...,None],s.X[K['LeftArm']],s.X[K['RightArm']]),axis=-1); jb=s.W_('LeftUpLeg','LeftLeg','RightUpLeg','RightLeg')
    m=saute(((bras&(((k>.12)&(k<.16))|((k>.18)&(k<.19))))|(s.W_('Hips','Spine')&(y<.985)&(y>.955)&~jam))&(tis>.4),1); cot=saute(jb&(np.abs(s.nr[...,0])>.88)&jam,1); out=teinte(out,np.maximum(m,cot),orr,.7,plage=(.5,1.6))
    # The comet of the back, the star of the chest.
    e=Image.new('RGBA',(700,700),(0,0,0,0)); d=ImageDraw.Draw(e)
    for i in range(9): a=i*22; d.polygon([(470,230),(500,262),(30+a*.55,690-i*34),(20+a*.45,650-i*40)],fill=(230,176,46,255) if i%2 else (250,232,170,255))
    et=lambda cx,cy,r_,q=.42,n_=5,rot_=-90:[(cx+math.cos(math.radians(rot_+i*180/n_))*(r_ if i%2==0 else r_*q),cy+math.sin(math.radians(rot_+i*180/n_))*(r_ if i%2==0 else r_*q)) for i in range(n_*2)]
    d.polygon(et(500,215,205),fill=(23,30,60,255)); d.polygon(et(500,215,180),fill=(250,232,170,255)); d.polygon(et(500,215,130),fill=(230,176,46,255)); tr=s.W_('Spine','Spine1','Spine2','LeftShoulder','RightShoulder','Hips'); decal(out,s.pos,s.nr,e,0,1.20,.34,.34,1,tr); e2=Image.new('RGBA',(256,256),(0,0,0,0)); ImageDraw.Draw(e2).polygon(et(128,136,118),fill=(230,176,46,255)); decal(out,s.pos,s.nr,e2,-.095,1.30,.085,.085,-1,tr)
    # Hands in white bands, the ends of the fingers are free.
    h=np.linalg.norm(s.pos-np.where((x<0)[...,None],s.X[K['LeftHand']],s.X[K['RightHand']]),axis=-1); dt=np.isin(s.os_,[i for i,n in enumerate(NM) if 'Hand' in n and n[-1] in '23']); bd=saute(s.main&~dt,1.5); st=.80+.20*np.abs(np.sin(h*np.pi/.017)); g_=(c@LI)[...,None]; g_=np.clip(g_/max(1,np.median(g_[s.main])),.6,1.4); out=out*(1-bd[...,None])+hexa('#ece7dc')*st[...,None]*g_**.5*bd[...,None]; s.mpeau=np.clip(s.main-bd,0,1); s.rug=np.where(tis>.4,82.,np.where(cot>.4,90.,185.)); s.col=np.clip(out,0,255); P=ceinture(s,.99,'large',.075,.010,None); s.bloc(au_bord(P,0)[0]+[0,0,-.002],(.12,.085,.014),'or',e=.55)
    # The gloves hang at the belt.
    for i,(an,dy) in enumerate(((158,-.115),(192,-.150))):
        p,d_=au_bord(P,an); q=p+d_*.062+[0,dy,0]; s.bloc(q,(.115,.135,.105),'gant',bone='Hips',ry=math.radians(-an),e=.85,nu=12,nv=10); s.bloc(q+[.0,.088,0],(.085,.075,.075),'poignet',bone='Hips',e=.6); s.bloc(q+np.array([.058*(1 if i==0 else -1),.005,.0]),(.045,.09,.05),'gant',bone='Hips',e=.9,nu=8,nv=7); s.tuyau([p+[0,.02,0],q+[0,.13,0]],.004,'poignet',bone='Hips',nu=5)
    y_,x_=np.mgrid[0:256,0:256]/256.; la=uni('#e6b02e',v=.05).copy(); la[(y_<.2)|(y_>.8)]=hexa('#f1ead8'); s.finit({'large':(la,.35,.2),'or':(uni('#f0c65a',v=.05),.25,.95),'gant':(uni('#c01a1e',v=.08),.30,0),'poignet':(uni('#efe9dc'),.6,0),'noir':NOIR(),'metal':METAL()})
def giclures(c,m,n,gr,coul,p=(6,46)):
    im=Image.new('RGBA',(2048,2048),(0,0,0,0)); d=ImageDraw.Draw(im); r=np.random.default_rng(gr); yy,xx=np.where(m)
    for i in range(n):
        j=r.integers(len(yy)); x,y=xx[j],yy[j]; a=r.uniform(0,6.28); R_=p[0]+(p[1]-p[0])*r.random()**2.6; cc=tuple(int(v) for v in hexa(coul[r.integers(len(coul))]))+(255,)
        pts=[(x+math.cos(t)*R_*(.75+.45*r.random()),y+math.sin(t)*R_*(.75+.45*r.random())) for t in np.linspace(0,6.28,15)[:-1]]; d.polygon(pts,fill=cc)
        for _ in range(int(3+R_*.35)): q=R_*r.uniform(1.1,2.7); t=a+r.normal()*.8; b=max(1.2,R_*r.uniform(.05,.20)); d.ellipse((x+math.cos(t)*q-b,y+math.sin(t)*q-b,x+math.cos(t)*q+b,y+math.sin(t)*q+b),fill=cc)
        if R_>24 and r.random()<.6: l=R_*r.uniform(1.5,3.6); w=R_*.10+1.5; d.rectangle((x-w,y,x+w,y+l),fill=cc); d.ellipse((x-w*1.5,y+l-w,x+w*1.5,y+l+w*2),fill=cc)
    a=np.asarray(im.filter(ImageFilter.GaussianBlur(.9))).astype(float); k=a[...,3:]/255*nd.gaussian_filter(m.astype(float),1)[...,None]; g=(c@LI)[...,None]; g=np.clip(g/max(1,np.median(g[m])),.6,1.25); return c*(1-k)+a[...,:3]/np.maximum(.01,a[...,3:]/255)*g*k,k[...,0]
COUL=['#ff2f7d','#19c3d6','#ffd21f','#7bdc2b','#7a3cf0','#ff6a1a','#f4f4f0']
def palette():
    s=lire('palette','Adults/Male_Adult_04'); c=s.col; x,y,z=[s.pos[...,i] for i in range(3)]; jam=R(0,0,295,440)|R(735,0,1024,440); r,g,b=c[...,0],c[...,1],c[...,2]; lum=c@LI; ves=saute((lum<75)&(YY<820)&~jam&(np.abs(b-r)<45),2); out=teinte(c,ves,hexa('#e8e1d2'),.55,plage=(.55,1.35)); out=teinte(out,saute(jam),hexa('#4a6f9c'),.9,plage=(.5,1.7)); tee=saute((b>r*1.5)&(b>60),1.5); out=teinte(out,tee*.98,hexa('#ff2f7d'),.8)
    a=(ves>.4); out,k1=giclures(out,a,230,3,COUL,(7,62)); out,k2=giclures(out,jam&(y<.8),110,4,COUL,(5,40)); ch=(R(200,700,330,1024)|R(700,700,830,1024))&~s.main; out,k3=giclures(out,ch,40,5,COUL,(4,20)); out,k4=giclures(out,s.main,26,6,COUL,(3,15)); 
    s.rug=np.clip(200-90*(k1+k2+k3),70,255); s.mpeau=s.pk*(s.main)*(1-k4); s.col=np.clip(out,0,255)
    # A breathing mask round the neck, cans at the belt.
    nk=s.X[K['Neck']]; q=np.array([0,nk[1]-.030,nk[2]-.150]); W=np.zeros(NJ); s.sangle([0,nk[1]+.028,nk[2]-.02],[0,1,-.55],.016,.004,'noir',sel=s.W[:,[K[k] for k in('Neck','Spine2','LeftShoulder','RightShoulder')]].sum(1)>.6,seg=36,rmax=.24); s.bloc(q,(.085,.085,.075),'masque',bone='Spine2',e=.75,nu=10,nv=8); 
    for k in(-1,1): s.tour([(.001,.0),(.031,.0),(.033,.006),(.033,.028),(.026,.034),(.001,.034)],q+[k*.036,-.016,-.018],[k*.85,-.25,-.55],'filtre',bone='Spine2',nu=18)
    P=ceinture(s,1.0,'toile',.045,.008)
    for i,an in enumerate((62,84,106,-68,-92)):
        p,d=au_bord(P,an); q=p+d*.040+[0,-.055,0]; s.tour([(.001,-.085),(.030,-.085),(.032,-.080),(.032,.055),(.029,.066),(.017,.076)],q,[0,1,0],f'bombe{i%4}',bone='Hips',nu=18); s.tour([(.015,.070),(.016,.074),(.016,.094),(.001,.096)],q,[0,1,0],'blanc',bone='Hips',nu=10); s.sangle(q+[0,.0,0],[0,1,0],.05,.004,'toile',seg=2) if 0 else s.tour([(.034,-.045),(.0345,-.04),(.0345,.005),(.034,.01)],q,[0,1,0],'toile',bone='Hips',nu=16)
    def bom(h):
        a=uni(h,v=.04).copy(); y_,x_=np.mgrid[0:256,0:256]/256.; a[y_<.14]=hexa('#c9ccd0'); a[(y_>.76)]=hexa('#c9ccd0'); w=(np.abs(y_-.45-.08*np.sin(x_*12.6))<.06); a[w]=hexa('#f6f4ee'); return (a,.3,.15)
    y_,x_=np.mgrid[0:256,0:256]/256.; fi=uni('#ff2f7d').copy(); fi[y_<.42]=hexa('#e9e6df')*.9; s.finit({'masque':(uni('#2c3036'),.6,0),'filtre':(fi,.5,0),'toile':(toile('#23262c',bord='#ffd21f'),.8,0),'noir':NOIR(),'metal':METAL(),'blanc':(uni('#f1f0ec'),.4,0),'bombe0':bom('#ff2f7d'),'bombe1':bom('#19c3d6'),'bombe2':bom('#7bdc2b'),'bombe3':bom('#ffb01f')})
def cognee():
    s=lire('cognee','Professions/Delivery_Male_01'); c=s.col; x,y,z=[s.pos[...,i] for i in range(3)]; r,g,b=c[...,0],c[...,1],c[...,2]; hem=saute((r>g*1.25)&~s.main&(YY<860)&~(s.main),1.5)*(1-saute(s.main)); 
    # Green and cream: the drawing of the shirt is redone on the folds.
    lum=(c@LI); f=np.clip(nd.gaussian_filter(lum,9)/max(1,np.median(lum[hem>.5])),.55,1.6)[...,None]; ca=lambda u,l,p:(((u/p)%1)<l); P1=44; k1=ca(XX,.34,P1)*.5+ca(YY,.34,P1)*.5; fin=(ca(XX+13,.045,P1)|ca(YY+13,.045,P1)); n=hexa('#2f8a45')*(1-k1[...,None])+hexa('#0f2f1c')*k1[...,None]; n=np.where(fin[...,None],hexa('#f0d9a0'),n)*(.93+.14*((XX.astype(int)+YY.astype(int))%2)[...,None]); out=c*(1-hem[...,None])+n*f*hem[...,None]
    jam=R(0,0,300,420)|R(715,0,1024,420); out=teinte(out,saute(jam),hexa('#6b4a2c'),.9,plage=(.45,1.7)); out=sale(out,jam*np.clip(1.1-y,0,1),.5,'#2b2118'); s.col=np.clip(out,0,255); s.mpeau=s.pk*s.main
    t=s.tcol; hh=np.mgrid[0:2048,0:2048]; l=(t@LI); bo=saute((np.abs(t[...,0]-t[...,2])<26)&(l<72)&(hh[0]<1000)&((hh[0]<430)|(np.abs(hh[1]-1024)>520)&(hh[0]<640)),4); s.tcol=np.clip(teinte(t,bo,hexa('#d8691a'),1.1,plage=(.4,1.8)),0,255)
    # Braces, belt, axe on the back.
    zc=s.X[K['Spine1'],2]; P=ceinture(s,.985,'cuir',.05,.009)
    for k in(-1,1): s.sangle([k*.095,1.17,zc],[1,0,0],.034,.005,'bretelle',seg=44,arc=(-.33,.33) if 0 else (.0,1.)) if 0 else None
    for k in(-1,1):
        tr_,_=s.arbre(s.tronc()); pts=[]
        for t_ in np.linspace(-118,118,34):
            a=math.radians(t_); d=np.array([0,math.cos(a),math.sin(a)]); o=np.array([k*(.088+.022*math.cos(a)*(1 if t_<0 else .2)),1.19,zc+.0]); q=tr_.ray_cast(Vector(o+d*.6),Vector(-d),.6); pts.append((o,d,.6-q[3] if q[3] is not None else .12))
        rr=nd.gaussian_filter1d(nd.maximum_filter1d(np.array([p[2] for p in pts]),3),1.); PP_=[];U=[];DD=[]
        for i,(o,d,_) in enumerate(pts):
            for w,e in((-.018,.001),(-.018,.006),(.018,.006),(.018,.001)): PP_.append(o+d*(rr[i]+e)+np.array([w,0,0])); U.append((abs((i/5)%2-1),(w+.018)/.036)); DD.append(d)
        s.piece(PP_,[f for i in range(33) for j in range(3) for f in([i*4+j,i*4+j+1,i*4+j+5],[i*4+j,i*4+j+5,i*4+j+4])],U,'bretelle',dirs=np.array(DD))
    dz=s.P[s.tronc()&(abs(s.P[:,1]-1.25)<.05),2].max()+.028; A=np.array([.20,.84,dz-.01]); B=np.array([-.205,1.50,dz+.012]); T=np.linspace(0,1,12); s.tuyau([A*(1-t_)+B*t_+np.array([.012*math.sin(t_*5),0,0]) for t_ in T],.0145,'bois',bone='Spine2',nu=9); u=unit(B-A); v=np.cross(u,[0,0,1.]); v=v if v[1]>0 else -v; Q=[];F=[];C=B-u*.035
    for du,dv,e in((-.030,-.045,.016),(.030,-.045,.016),(.030,.02,.019),(-.030,.02,.019),(-.075,.125,.0015),(.060,.125,.0015)): Q+=[C+u*du+v*dv+np.array([0,0,e]),C+u*du+v*dv-np.array([0,0,e])]
    q=lambda a,b_,c_,d_:[[a,b_,c_],[a,c_,d_]]; F=q(0,2,4,6)+q(6,4,10,8)+q(1,7,5,3)+q(7,9,11,5)+q(0,6,7,1)+q(6,8,9,7)+q(2,3,5,4)+q(4,5,11,10)+q(8,10,11,9)+q(0,1,3,2); P3=np.array(Q)[np.array(F).reshape(-1)]; fn=np.cross(P3[1::3]-P3[0::3],P3[2::3]-P3[0::3]); ce=np.array(Q).mean(0); fl=(fn*(P3.reshape(-1,3,3).mean(1)-ce)).sum(1)<0; P3=P3.reshape(-1,3,3); P3[fl]=P3[fl][:,::-1]; fn[fl]*=-1; uv=np.stack([((P3.reshape(-1,3)-C)@v+.05)/.18,((P3.reshape(-1,3)-C)@u+.08)/.15],1); s.met(P3.reshape(-1,3),np.repeat(unit(fn),3,0),uv,np.arange(len(P3)*3).reshape(-1,3),'fer',bone='Spine2')
    y_,x_=np.mgrid[0:256,0:256]/256.; fe=uni('#8a1a14',v=.15).copy(); fe[x_>.72]=hexa('#c9ccd0'); s.sangle([-.02,1.20,.01],[-.52,-.34,0],.03,.005,'cuir',seg=50); etui(s,-1,'cuir'); s.finit({'cuir':(uni('#4a2a14',v=.2),.5,0),'bretelle':(toile('#7a4420',bord='#4a2a14'),.6,0),'bois':(uni('#b98a4e',v=.25),.6,0),'fer':(fe,.35,.55),'metal':METAL()})
def ressac():
    s=lire('ressac','Professions/Gardener_Male_01'); c=s.col; x,y,z=[s.pos[...,i] for i in range(3)]; r,g,b=c[...,0],c[...,1],c[...,2]; lum=c@LI; bot=(R(0,355,320,468)|R(704,355,1024,468)|R(190,880,420,1024)|R(620,880,830,1024)); gan=R(0,815,300,1024)&~bot|R(735,815,1024,1024)&~bot; gan=gan&s.main; brun=saute(~bot&~s.main&(lum<85)&~R(300,720,700,870)&(YY<880),2)
    jaune=hexa('#f0ad00'); out=teinte(c,brun,jaune,.95,plage=(.42,1.55)); out=teinte(out,saute(bot&(lum>25)),hexa('#17335f'),.8); out=teinte(out,saute(s.main),hexa('#e8591a'),.75)
    ma=R(420,390,620,520)&(lum>90)|R(300,720,700,870)&(lum>60); st=((y*42)%1<.42); out=np.where(ma[...,None],np.where(st[...,None],hexa('#1c3560'),hexa('#f2efe6'))*np.clip(lum/170,.5,1.2)[...,None],out)
    bras=s.W_('LeftArm','RightArm','LeftForeArm','RightForeArm'); k=np.linalg.norm(s.pos-np.where((x<0)[...,None],s.X[K['LeftArm']],s.X[K['RightArm']]),axis=-1); jb=s.W_('LeftLeg','RightLeg'); bn=((bras&(np.abs(k-.17)<.024))|(s.W_('Spine','Spine1','Spine2')&(np.abs(y-1.14)<.026))|(jb&(np.abs(y-.44)<.024)))&(brun>.4); out=teinte(out,saute(bn,1),hexa('#dfe5e6'),.5); bl=((bras&(np.abs(np.abs(k-.17)-.029)<.005))|(s.W_('Spine','Spine1','Spine2')&(np.abs(np.abs(y-1.14)-.031)<.005)))&(brun>.4); out=teinte(out,saute(bl,.8),hexa('#17335f'),.5)
    out=sale(out,np.clip(.9-y,0,1)*1.,.4,'#5a5136'); s.col=np.clip(out,0,255); s.mpeau=np.zeros((2048,2048)); s.rug=np.where(brun>.4,82.,np.where(bot,90.,170.))
    # Sou'wester: a dome, a brim longer behind.
    t,cc,e=tete(s,.10); ba=t-.092; ex,ez=e[0]+.010,e[2]+.012; prof=[(1.62,-.050),(1.60,-.043),(1.30,-.010),(1.07,.008)]+[(math.cos(a)**.75,.012+math.sin(a)*.105) for a in np.linspace(.08,1.50,8)]+[(.001,.118)]
    n0=len(s.G); s.tour(prof,(cc[0],ba,cc[2]),[0,1,0],'cire',bone='Head',nu=40,ech=(ez,ex)); s.tour([(1.05,.002),(1.30,-.016),(1.60,-.049)],(cc[0],ba,cc[2]),[0,1,0],'marine',bone='Head',nu=40,ech=(ez,ex))
    for i in range(n0,len(s.G)):
        P,N,U,F,ca,W=s.G[i]; rz=(P[:,2]-cc[2])/ez; rx=(P[:,0]-cc[0])/ex; rr=np.hypot(rz,rx); q=np.clip(rr-1.08,0,1); back=np.clip(rz/np.maximum(.01,rr),-1,1); P[:,2]+=q*np.clip(back,0,1)*.075; P[:,1]-=q*np.clip(back,0,1)*.085; P[:,1]+=q*np.clip(-back,0,1)*.045; P[:,0]-=(P[:,0]-cc[0])*q*.18; s.G[i]=(P,N,U,F,ca,W)
    s.sangle([cc[0],ba-.07,cc[2]-.03],[0,.16,1],.010,.003,'marine',sel=s.W[:,K['Head']]>.35,seg=36,rmax=.3)
    # Belt, coil of rope, float.
    P=ceinture(s,1.0,'toile',.05,.009); p,d=au_bord(P,88); u=np.cross(d,[0,1,0])
    for j in range(4): T=np.linspace(0,2*np.pi,30); s.tuyau([p+d*(.020+.012*(j%2)+.010*math.sin(q_*3+j))+[0,-.115,0]+u*math.cos(q_)*(.070+.006*j)+np.array([0,1,0])*math.sin(q_)*(.115+.005*j) for q_ in T],.0085,'corde',bone='Hips',nu=7,rep=6)
    p,d=au_bord(P,-85); s.tour([(.001,-.075),(.030,-.070),(.052,-.045),(.060,0),(.052,.045),(.030,.070),(.012,.078),(.012,.095),(.001,.095)],p+d*.066+[0,-.105,0],[0,1,0],'flotteur',bone='Hips',nu=20)
    y_,x_=np.mgrid[0:256,0:256]/256.; fl=uni('#e8591a',v=.08).copy(); fl[np.abs(y_-.42)<.13]=hexa('#f2efe6'); s.finit({'cire':(uni('#f0ad00',384,.08),.32,0),'marine':(uni('#17335f'),.6,0),'corde':(tresse('#e9e2cf','#2a64b0',k=8),.85,0),'flotteur':(fl,.35,0),'toile':(toile('#17335f'),.8,0),'metal':METAL()})
if __name__=='__main__': globals()[sys.argv[sys.argv.index('--')+1]]()
