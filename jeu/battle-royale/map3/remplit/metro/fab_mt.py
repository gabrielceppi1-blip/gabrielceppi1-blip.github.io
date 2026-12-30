"""fab_mt.py : les modeles du metro -> kit/pret/mt_kit. Station : u le long des voies, z=0 dalle des rails. Hall et bouche : y vers le dehors."""
import sys,os,json,math,shutil
I='/tmp/claude-0/s/676820219990/scratchpad/equipes/remplit/metro/';QD='/tmp/claude-0/s/676820219990/scratchpad/equipes/quetes/donnees';ET='/tmp/claude-0/s/676820219990/scratchpad/equipes/final/etat/pret/'
sys.path[:0]=[QD,I];import bat_qt as QT
from bat_qt import *
import plan_mt as P;from PIL import Image,ImageDraw,ImageFont
_m=QT._m;SOM,ACI,ROU,CRE,VER=FA.T_NOIR,FA.T_ACIER,FA.T_ROUGE,FA.T_CREME,FA.T_VERT
FI=_m('mt_fai',ARM('gm_faience'),1.6);SC=_m('mt_sol',ARM('cl_dal','im_enduit'),2.);BT=_m('mt_bet',ARM('tf_beton'),3.);BQ=_m('mt_brq',ARM('tf_brique'),2.)
SI='ind_signes_mt';MATL[SI]=dict(couleur='mt_signes_col.webp',rugosite=.6,metal=0.,verre=False);COTE[SI]=1.;TX_=['SANG-FROID','PLEIN-PHARE','SORTIE','TICKETS','METRO','SECOURS']
def signes():
    m=Image.new('RGB',(512,384));d=ImageDraw.Draw(m);f=[q for q in __import__('glob').glob(P.S+'batir/polices/*.ttf')+__import__('glob').glob('/usr/share/fonts/truetype/*/*Bold.ttf')][0]
    for i,t in enumerate(TX_):
        y=i*64;d.rectangle((0,y,511,y+63),fill=((22,52,96),(22,52,96),(236,232,220),(150,40,32),(24,84,58),(20,110,62))[i]);d.rectangle((4,y+4,507,y+59),outline=(236,232,220) if i!=2 else (40,40,40),width=3);F_=ImageFont.truetype(f,42);w=d.textlength(t,F_);d.text((256-w/2,y+31),t,(240,236,224) if i!=2 else (30,30,30),F_,anchor='lm')
    m.save(I+'kit/pret/mt_signes_col.webp',quality=88)
def plan():
    """le plan de la ligne (2/3) et les consignes de l'abri (1/3)"""
    G=__import__('glob').glob;f=G(P.S+'batir/polices/Bebas*.ttf')[0];g=G('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf')[0];F=lambda n,q=f:ImageFont.truetype(q,n);m=Image.new('RGB',(1536,768),(232,227,212));d=ImageDraw.Draw(m)
    d.rectangle((0,0,1023,110),fill=(22,52,96));d.text((36,56),'LIGNE 2',(240,236,224),F(84),anchor='lm');d.text((988,56),'PLAN DE LA LIGNE',(240,236,224),F(50),anchor='rm')
    d.line([(90,250),(300,250),(420,400),(930,400)],fill=(24,120,78),width=22,joint='curve');d.line([(300,250),(420,130),(560,130)],fill=(190,186,172),width=12);d.line([(420,400),(420,560),(700,560)],fill=(190,120,40),width=12);d.line([(700,560),(930,560)],fill=(190,186,172),width=12)
    for x,y,t,o in((110,250,'SANG-FROID',1),(300,250,'MARCHE',0),(420,400,'HOPITAL',0),(600,400,'PLEIN-PHARE',1),(780,400,'GARE',0),(930,400,'PORT',0),(560,560,'ENTREPOTS',0)): d.ellipse((x-19,y-19,x+19,y+19),fill=(250,248,240),outline=(20,20,20),width=6);d.text((x,y+(46 if y!=130 else 40)),t,(20,20,20) if o else (90,88,80),F(38 if o else 30),anchor='mm')
    for x in(780,930): d.line((x-26,374,x+26,426),fill=(180,30,24),width=8);d.line((x-26,426,x+26,374),fill=(180,30,24),width=8)
    d.text((36,700),'SERVICE INTERROMPU',(180,30,24),F(64),anchor='lm');d.text((988,700),'STATIONS OUVERTES : ABRI',(40,40,40),F(40),anchor='rm')
    d.rectangle((1032,0,1535,767),fill=(214,170,40));d.rectangle((1050,18,1517,749),outline=(24,24,24),width=8);d.text((1283,110),'ABRI CIVIL',(20,20,20),F(120),anchor='mm');d.text((1283,215),'120 PLACES',(20,20,20),F(76),anchor='mm')
    for i,t in enumerate(('RESTEZ SUR LES QUAIS','GARDEZ L EAU','PAS DE FEU','SILENCE LA NUIT','SORTIE DE SECOURS : TUNNEL')): d.text((1086,320+i*78),t.replace('L EAU',"L'EAU"),(24,24,24),F(46),anchor='lm')
    a=np.asarray(m,float);n=np.asarray(Image.fromarray(np.random.default_rng(2).random((48,96)).astype('f4')).resize((1536,768),Image.BICUBIC));t=np.clip((n-.78)/.15,0,1)[...,None]*.5;Image.fromarray((a*(.86+.14*n[...,None])*(1-t)+np.array([96,70,44])*t).clip(0,255).astype('u1')).save(I+'kit/pret/mt_plan_col.webp',quality=86)
def ecrit(B,r,k,x0,x1,y0,y1,dz=.02): v0,v1=(k*64+1)/384,(k*64+63)/384;B.face(r,[(x0,y0,dz),(x1,y0,dz),(x1,y1,dz),(x0,y1,dz)],SI,0,uv=np.array([(0,v1),(1,v1),(1,v0),(0,v0)]))
gr=lambda a,b,p=2.5:np.linspace(a,b,max(1,round((b-a)/p))+1)
def dalle(B,x0,x1,y0,y1,z,m,p=2.5):
    p=99 if B.loin else p;X=gr(x0,x1,p);Y=gr(y0,y1,p);[plat(B,X[i],X[i+1],Y[j],Y[j+1],z,m,0,False) for i in range(len(X)-1) for j in range(len(Y)-1)];B.bloc(SOL,x0,x1,y0,y1,z-.15,z)
PL='ind_plan_mt';MATL[PL]=dict(couleur='mt_plan_col.webp',rugosite=.6,metal=0.,verre=False);COTE[PL]=1.
for _v in('','_b'): MATL['ind_mt_rame'+_v]=dict(couleur='mt_rame%s_col.webp'%_v,rugosite=.62,metal=.1,verre=False);COTE['ind_mt_rame'+_v]=1.
VI='ind_mo_vitre';MATL[VI]=dict(couleur='mo_u_mo_vitre.webp',rugosite=.08,metal=0.,verre=True);COTE[VI]=1.
def arc(l,z0,h,n): return [(l*math.cos(math.pi*i/n),z0+h*math.sin(math.pi*i/n)) for i in range(n+1)]
def voute(B,x0,x1,l,z0,h,n,m,pas=2.5):
    a=arc(l,z0,h,n);X=gr(x0,x1,99 if B.loin else pas)
    for (y,z),(y2,z2) in zip(a,a[1:]):
        L=math.hypot(y2-y,z2-z);ay=(0,(y2-y)/L,(z2-z)/L)
        for u,v in zip(X,X[1:]): B.face(R((u,y,z),X3,ay),[(0,0,0),(v-u,0,0),(v-u,L,0),(0,L,0)],m,0)
        B.bute([np.array(q,float) for q in((x0,y,z),(x1,y,z),(x1,y2,z2),(x0,y2,z2))])
    plat(B,x0,x1,-l-.2,l+.2,z0+h+.12,BT,0,False)                      # dessus : fait l'ombre, jamais vu
def pan(B,x0,x1,y,z0,z1,m,T=()):
    """mur le long des voies, face tournee vers les rails ; T en x"""
    if y<0: mur(B,(x1,y),(x0,y),z0,z1,m,[(x1-b_,x1-a,c,d) for a,b_,c,d in T])
    else: mur(B,(x0,y),(x1,y),z0,z1,m,[(a-x0,b_-x0,c,d) for a,b_,c,d in T])
def rails(B,x0,x1):
    if B.loin: return
    for c in(-1.75,1.75):
        for s in(-.72,.72): bx(B,SOL,x0,x1,c+s-.035,c+s+.035,0,.12,PE,'yYZ',ACI)
        if B.pres: [bx(B,SOL,x-.12,x+.12,c-1.2,c+1.2,0,.035,BO_,'xXZ') for x in np.arange(x0+.4,x1,1.25)]
def bouchon(B,x,s):
    """fond de station : le tunnel perce (s vers la station)"""
    zs=lambda y:min(5.31,3.35+2*math.sqrt(max(0,1-(y/DW)**2)))          # 15 cm au-dessus de la voute : cache
    a=arc(DW,3.2,2.,10);t=arc(3.7,2.4,2.2,8);r=R((x,0,0),(0,s,0),Z3_);f=lambda y,z:(s*y,z,0)
    for e in(1,-1):
        Y=np.linspace(3.7,DW,7);q=[f(e*3.7,0),f(e*DW,0),*[f(e*y,zs(y)) for y in Y[::-1]],f(e*3.7,2.4)];B.face(r,q if e*s>0 else q[::-1],FI,0);B.bloc(SOL,x-.1,x+.1,*sorted((e*3.7,e*DW)),0,5.2)
    for (y,z),(y2,z2) in zip(t,t[1:]): q=[f(y,z),f(y,zs(y)),f(y2,zs(y2)),f(y2,z2)];B.face(r,q if s>0 else q[::-1],FI,0);B.bute([np.array(r.p(*w),float) for w in q])
DW,QZ,LS=P.DW,P.QZ,P.LS
def station(portes,nom):
    def f(B):
        dalle(B,-LS,LS,-3.5,3.5,0,BT,3.3);rails(B,-LS,LS);voute(B,-LS,LS,DW,3.2,2.,10,FI)
        for s in(1,-1):
            T=[(u-1.6,u+1.6,QZ,3.15) for u,q in portes if q==s];X0,X1=-LS+1.4,LS-1.4
            pan(B,-LS,LS,s*DW,0,3.2,FI,T);dalle(B,X0,X1,*sorted((s*3.5,s*DW)),QZ,SC,2.4)
            r=FA.repere((X0,3.5),(X1,3.5))[0] if s<0 else FA.repere((X1,-3.5),(X0,-3.5))[0]
            bx(B,SOL,X0,X1,*sorted((s*3.5,s*3.42)),0,QZ,BT,'yYZ',0,False);bx(B,SOL,X0,X1,*sorted((s*3.42,s*4.7)),0,QZ-.002,BT,'xX',0,False);bx(B,SOL,X0,X1,*sorted((s*3.5,s*3.85)),QZ,QZ+.012,PE,'Z',CRE);B.bloc(SOL,X0,X1,*sorted((s*3.45,s*DW)),0,QZ)
            for e in(1,-1):
                x0,x1=sorted((e*(LS-1.4),e*LS));[bx(B,SOL,x0,x1,*sorted((s*(3.5+k*.28),s*(3.5+(k+1)*.28 if k<4 else DW))),0,(k+1)*.18,BT,'xXyYZ',0,True) for k in range(5)]
            w=FA.repere((-LS,DW),(LS,DW))[0] if s>0 else FA.repere((LS,-DW),(-LS,-DW))[0]
            for c in(-16,-3.5,3.5,16) :
                x=LS-c if s<0 else c+LS
                if all(abs(c-u)>3.4 for u,q in portes if q==s): ecrit(B,w,nom,x-1.6,x+1.6,2.55,2.95,.03);bx(B,w,x-1.66,x+1.66,2.5,3.,0,.025,PE,'xXyYZ',SOM)
            for c,q in((-9.6,0),(6.7,1),(12.7,0)):
                x=LS-c if s<0 else c+LS;a,b_,z0=((1.35,0,1.15) if q==0 else (.8,.5,1.1))
                if B.pres and all(abs(c-u)>a+2.2 for u,q_ in portes if q_==s): h=1.35 if q==0 else 1.6;B.face(w,[(x-a,QZ+z0,.045),(x+a,QZ+z0,.045),(x+a,QZ+z0+h,.045),(x-a,QZ+z0+h,.045)],PL,0,uv=np.array([(0,.99),(.66,.99),(.66,.01),(0,.01)] if q==0 else [(.67,.99),(1,.99),(1,.01),(.67,.01)]));bx(B,w,x-a-.06,x+a+.06,QZ+z0-.06,QZ+z0+h+.06,0,.035,PE,'xXyYZ',SOM)
            for u,q in portes:
                if q==s: x=LS-u if s<0 else u+LS;ecrit(B,w,2,x-.9,x+.9,3.18,3.4,.12);bx(B,w,x-1.75,x-1.6,QZ,3.17,0,.06,PE,'xXyYZ',VER);bx(B,w,x+1.6,x+1.75,QZ,3.17,0,.06,PE,'xXyYZ',VER)
        bouchon(B,-LS,1);bouchon(B,LS,-1);B.dedans.append((-LS-.4,-DW-.4,LS+.4,DW+.4,-.1,5.5))
        for x in np.arange(-17.5,18,5.): [lampe(B,x,y,4.55,2.1,12.,False) for y in(-4.6,4.6)]
    return f
def mure(B):
    """bout de ligne : tunnel ferme par un mur de parpaings"""
    pan_=FA.repere((0,-3.7),(0,3.7))[0];mur(B,(0,-3.85),(0,3.85),0,4.7,BT);bx(B,pan_,.6,6.8,1.2,1.32,0,.03,PE,'xXyYZ',ROU)
def tunnel(porte):
    def f(B):
        h=7.5;dalle(B,-h,h,-3.7,3.7,0,BT,3.7);rails(B,-h,h);voute(B,-h,h,3.7,2.4,2.2,8,BQ,3.75)
        for s in(1,-1):
            T=[(2.55,4.45,0,2.3)] if porte and s<0 else [(s*3-1,s*3+1,0,2.1)];pan(B,-h,h,s*3.7,0,2.4,BQ,T);y0,y1=sorted((s*3.7,s*4.5))
            if not(porte and s<0):
                a,b_=T[0][:2];plat(B,a,b_,y0,y1,0,BT);plafond(B,a,b_,y0,y1,2.1,BT);pan(B,a,b_,s*4.5,0,2.1,BT);mur(B,(a,y0),(a,y1),0,2.1,BT);mur(B,(b_,y1),(b_,y0),0,2.1,BT)
            else: ecrit(B,FA.repere((h,-3.7),(-h,-3.7))[0],5,h-4.4,h-2.6,2.35,2.7,.05)
            if B.pres: [B.tube([(-h,s*3.62,z),(h,s*3.62,z)],.035,PE,5,SOM) for z in(1.75,1.9)]
            for x in((-1.6,1.6) if s>0 and not porte else()): bx(B,SOL,x-.5,x+.5,s*3.0,s*3.65,0,1.05,BT,'xXyYZ',0,True)       # blocs de couvert
        B.dedans.append((-h-.1,-4.7,h+.1,4.7,-.1,4.9));[lampe(B,x,0,4.55,1.8,11.,False) for x in(-3.75,3.75)]
    return f
def fleche(b,ang):
    """repere pose le long de la montee (l,t)"""
    e=b['E'];return sols(e[0][0],e[0][1],0,e[1]+ang)
def caissons(b):
    zc=lambda l:b['ztop']-(b['L']-l)/P.TR*b['r'];return zc
def marches(b):
    """(l0,l1,z) de chaque marche, palier compris"""
    O=[];l=b['h'];z=b['z0']
    for k in range(b['n']):
        if k==b['mi']: O.append((l,l+1.2,z));l+=1.2
        z+=b['r'];O.append((l,l+P.TR,z));l+=P.TR
    return O
def cage(B,b,a,z,m):
    """les deux murs de l'escalier entre les distances a et z, en gradins, et ses marches"""
    r=fleche(b,0);g=b['lg']
    for l0,l1,h in marches(b):
        if l0>=a-.01 and l0<z-.01: bx(B,r,l0,l1+.02,-g,g,h-.4,h,SC,'xXZ',0,True)
    def niv(c): d=min(z,c+1.4);H_=[h for l0,l1,h in marches(b) if l1>c-.3 and l0<d+.3] or [b['z0']];return min(H_)-.45,(b['ztop']-.05 if a>=b['lo']-.01 else min(b['ztop']-.45-b['en'],max(H_)+P.HL_+.1))
    if abs(a-b['h'])<.01:                                    # dessus de porte vu de l'escalier ; seuil de la sortie de secours
        hp=b['z0']+(2.3 if b['lg']<1 else P.HL_);bx(B,r,a-.06,a,-g-.1,g+.1,hp,niv(a)[1]+.15,m,'X',0,True)
        if b['lg']<1: [bx(B,r,-.03,a+.03,*sorted((s*g,s*(g+.25))),-.1,niv(a)[1],m,'yY',0,True) for s in(1,-1)];bx(B,r,-.03,a,-g-.1,g+.1,hp,hp+.1,m,'z',0,True)
    for c in np.arange(a,z,1.4):
        d=min(z,c+1.4);lo,hi=niv(c);sup=max(.2,(niv(c+1.4)[1] if c+1.4<z-.01 else b['ztop']-.42-b['en'])-hi+.03)                      # contremarche du plafond : ferme jusqu'au plafond suivant
        for s in(1,-1): bx(B,r,c,d,*sorted((s*g,s*(g+.25))),lo,hi,m,'yY',0,True)
        if a<b['lo']-.01: bx(B,r,c,d,-g-.2,g+.2,hi,hi+sup,BT,'xXzZ',0,True)
    if B.pres: [B.tube([tuple(r.p(l0,s*(g-.07),h+.95)) for l0,l1,h in marches(b) if a<=l0<z][::3] or [(0,0,-9),(0,0,-9.1)],.025,PE,6,ACI) for s in(1,-1)]
def hall(n):
    b=P.bouche(n);sec=n=='sec'
    def f(B):
        if B.loin: return plat(B,-.4,.4,-.4,.4,-.3,BT,0,False)
        cage(B,b,b['h'],b['lo'],BT if sec else FI);r=fleche(b,0);h=b['h'];lo=b['lo']
        for l in np.arange(h+1.5,lo+.5,4.): q=r.p(l,0,0);zz=[c for a,d,c in marches(b) if a<=l<=d+.01][0];B.lampes.append((q[0],q[1],zz+2.2,(1.9,1.55,1.05),8.,False))
        x=[r.p(l,t,0) for l in(0,lo) for t in(-1.6,1.6)];B.dedans.append((min(q[0] for q in x),min(q[1] for q in x),max(q[0] for q in x),max(q[1] for q in x),-.2,b['ztop']-.4))
        if sec: plat(B,-.95,.95,-.1,.35,0,BT);return
        y0,y1,z0,z1=.0,7.25,QZ,3.9;dalle(B,-4,4,y0,y1,z0,SC,2.7);X=gr(-4,4,2.7);[plafond(B,X[i],X[i+1],y0,y1,z1,BT) for i in range(3)]
        if n in P.COUL:                                                                     # couloir du quai au hall
            c=P.COUL[n];dalle(B,-1.6,1.6,-c,.25,z0,SC,2.7);Y=gr(-c,.25,2.7);[plafond(B,-1.6,1.6,Y[i],Y[i+1],3.15,BT) for i in range(len(Y)-1)];mur(B,(1.6,.25),(1.6,-c),z0,3.15,FI);mur(B,(-1.6,-c),(-1.6,.25),z0,3.15,FI)
            B.dedans.append((-1.9,-c-.1,1.9,.3,z0-.1,3.3));[lampe(B,0,y,3.13,2.,8.,False) for y in(-c*.75,-c*.25)]
        tr=lambda L:(L/2-P.LG,L/2+P.LG,z0,z0+P.HL_);d=P.BOU[n][3];q=lambda k,L:[tr(L)] if d==k else []
        mur(B,(4,.25),(-4,.25),z0,z1,FI,[(2.4,5.6,z0,3.15)]);mur(B,(4,.1+7.4),(4,.0),z0,z1,FI,q('+x',7.5));mur(B,(-4,.0),(-4,7.5),z0,z1,FI,q('-x',7.5));mur(B,(-4,y1),(4,y1),z0,z1,FI,q('+y',8.))
        B.dedans.append((-4.3,-.3,4.3,7.6,z0-.1,z1+.1));[lampe(B,x,y,z1-.02,2.1,10.,False) for x in(-2.2,2.2) for y in(2.,5.5)]
        lp,hw=(2.45,3.5) if d!='+y' else (.6,4.);far=1 if d=='+x' else -1 if d=='-x' else 1       # portillons, guichet au fond
        g0,g1=sorted((far*hw,far*(hw-1.9)));bx(B,r,lp-2.3 if d!='+y' else lp-2.,lp,g0,g1,z0,z0+1.05,PE,'xXyYZ',VER,True);bx(B,r,lp-2.3 if d!='+y' else lp-2.,lp,g0,g1,z0+2.1,z1,PE,'xXyYz',VER,True)
        [bx(B,r,a-.05,a+.05,c-.05,c+.05,z0+1.05,z0+2.1,PE,'xXyY',ACI,True) for a in(lp-1.95,lp-.05) for c in(g0+.05,g1-.05)]
        gx=r.p(lp-2.,far*(hw-1.9),0),r.p(lp,far*(hw-1.9),0);gg=FA.repere(gx[0][:2],gx[1][:2])[0];gg=gg if (np.array(gg.p(0,0,1))-np.array(gg.p(0,0,0)))[:2]@(np.array(r.p(0,-far,0))-np.array(r.p(0,0,0)))[:2]>0 else FA.repere(gx[1][:2],gx[0][:2])[0];ecrit(B,gg,3,.25,1.75,z0+2.2,z0+2.6,.03)
        t=far*(hw-1.9)-far*.1
        while abs(t+far*hw)>.5 and t*far>-hw: bx(B,r,lp-1.1,lp,t-.09,t+.09,z0,z0+1.,PE,'xXyYZ',ACI,True);t-=far*1.18
    return f
def mouth(n):
    b=P.bouche(n);o=b['o'];zt=b['ztop'];cap=math.radians(b['cap'])
    def f(B):
        r=fleche(b,0);g=b['lg'];l0,l1=b['lo'],b['L'];st=BT
        for s in(1,-1): bx(B,r,l0-.3,l1-.02,*sorted((s*g,s*(g+.3))),zt-.75,zt+.5,st,'xXyYZ',0,True)
        bx(B,r,l0-.3,l0,-g,g,zt-.5-b['en'],zt+.5,st,'xXyYzZ',0,True)
        for s in(1,-1): bx(B,r,l0-.25,l1-.05,*sorted((s*(g+.12),s*(g+.18))),zt+1.,zt+1.06,PE,'xXyYzZ',VER,True)
        bx(B,r,l0-.18,l0-.12,-g-.15,g+.15,zt+1.,zt+1.06,PE,'xXyYzZ',VER,True)
        for s in(1,-1): B.bloc(r,l0-.25,l1-.05,*sorted((s*(g+.1),s*(g+.2))),zt+.5,zt+1.06)
        B.bloc(r,l0-.2,l0-.1,-g,g,zt+.5,zt+1.06)
        for s in(1,-1): bx(B,r,l1-.16,l1-.04,*sorted((s*(g+.09),s*(g+.21))),zt+.5,zt+2.75,PE,'xXyYZ',VER,True)
        bx(B,r,l1-.13,l1-.07,-g-.1,g+.1,zt+2.3,zt+2.75,PE,'xXyYzZ',SOM);k=5 if n=='sec' else 4
        for e in(1,-1): fr=R(r.p(l1-.1,e*-(g+.05),zt+2.3),tuple(np.array(r.p(0,e,0))-np.array(r.p(0,0,0))),Z3_);L=2*g+.1;w=min(L*.98,2.7);ecrit(B,fr,k,(L-w)/2,(L+w)/2,.03,.42,.035)
        if B.loin: return plat(B,-.4,.4,-.4,.4,-.3,BT,0,False)
        cage(B,b,l0,l1,BT if n=='sec' else FI)
        if B.pres: [bx(B,r,l-.02,l+.02,s*(g+.15)-.02,s*(g+.15)+.02,zt+.5,zt+1.,PE,'xXyY',VER) for l in np.arange(l0-.1,l1-.2,.42) for s in(1,-1)];[bx(B,r,l0-.17,l0-.13,t-.02,t+.02,zt+.5,zt+1.,PE,'xXyY',VER) for t in np.arange(-g,g,.42)]
        # dallage autour, pose sur le vrai terrain : couvre les cases retirees
        m,dz=b['m'];q=g+.3
        for a,c,u,v in((l0-.3-m,l0-.3,-q-m,q+m),(l0-.3,l1,-q-m,-q),(l0-.3,l1,q,q+m),(l1,l1+m,-q-m,q+m)):
            X=gr(a,c,.9);Y=gr(u,v,.9);Zs=lambda x,y:P.sol(*b['P'](x,y))-P.ZR+dz
            for i in range(len(X)-1):
                for j in range(len(Y)-1):
                    C=[(X[i],Y[j]),(X[i+1],Y[j]),(X[i+1],Y[j+1]),(X[i],Y[j+1])];V=[r.p(x,y,Zs(x,y)) for x,y in C];fr=R(V[0],tuple(np.array(r.p(1,0,0))-np.array(r.p(0,0,0))),tuple(np.array(r.p(0,1,0))-np.array(r.p(0,0,0))))
                    B.face(fr,[(x-X[i],y-Y[j],Zs(x,y)-Zs(X[i],Y[j])) for x,y in C],SC,0)
        a,c,u,v=P.tour(b)                                                                   # chant du dallage, dehors et au bord de la derniere marche
        for A_,B_ in(((a,u),(c,u)),((c,u),(c,v)),((c,v),(a,v)),((a,v),(a,u)),((l1,g+.3),(l1,-g-.3))):
            k=max(1,round(math.dist(A_,B_)/.9));Q=[(A_[0]+(B_[0]-A_[0])*i/k,A_[1]+(B_[1]-A_[1])*i/k) for i in range(k+1)]
            for p,w in zip(Q,Q[1:]): h0,h1=Zs(*p),Zs(*w);fr=FA.repere(r.p(*p,0)[:2],r.p(*w,0)[:2])[0];d=math.dist(p,w);B.face(fr,[(0,h0-.35,0),(d,h1-.35,0),(d,h1,0),(0,h0,0)],BT,0)
    return f
RA=dict(np.load(I+'rame.npz'));FE=json.load(open(I+'rame_fen.json'));PO={v:json.load(open(I+'rame_portes_%s.json'%v)) for v in 'ab'}
def rame(v):
    """une voiture de 16,3 m (« Old Metrowagon », Yni Viar, CC BY), plancher a 1,06 m ; quai vers +v"""
    def f(B):
        m='ind_mt_rame'+('' if v=='a' else '_b');A=RA['n0'+v if B.pres else 'n1'+v if B.moyen else 'n2'].astype(float);B.tri(m,A[...,:3].reshape(-1,3),A[...,3:6].reshape(-1,3),A[...,6:8].reshape(-1,2),0,np.arange(len(A)*3).reshape(-1,3))
        if not B.pres: return
        z0,z1,L=1.064,3.3,7.72;C=lambda *q:B.bloc(SOL,*q);C(-L,L,-1.27,1.27,.35,z0);C(-L,L,-1.2,1.2,z1+.05,3.45);C(-L,L,-.8,.8,3.45,3.6)
        rng=np.random.default_rng(3 if v=='a' else 8);W=[q for q in FE if q[3]<2.2]
        for s in(1,-1):
            y=sorted((s*1.19,s*1.28));P=[q for q in PO[v] if q[1]==s];T=[]                                      # T : ce qui est ouvert (une porte)
            for k in range(4):
                a=min(q[2] for q in P if q[0]==k);b_=max(q[3] for q in P if q[0]==k);o=P[[q[0] for q in P].index(k)][4];T.append((a,b_,o))
            c=-L
            for a,b_,o in T+[(L,L,0)]:
                C(c,a,*y,z0,2.14);C(c,a,*y,3.14,z1);w=sorted(q[1:3] for q in W if q[0]==s and c-.01<q[1]<a);e=c
                for q in w+[(a,a)]: C(e,q[0],*y,2.14,3.14);e=q[1]
                if o<.9 and b_>a:
                    if o==0: C(a,b_,*y,z0,z1)
                    else: g=(b_-a)/2-.55*o;C(a,a+g,*y,z0,z1);C(b_-g,b_,*y,z0,z1)
                elif b_>a: [C(*sorted((p,p+d)),*y,z0,z1) for p,d in((a,.05),(b_,-.05))]
                c=b_
            if s<0: [bx(B,SOL,a,b_,-1.55,-1.27,.7,.75,PE,'xXyzZ',SOM,True) for a,b_,_ in T]                     # marchepieds cote voie
            for a,b_ in((-5.46,-3.0),(-1.65,.72),(2.1,4.55)): C(a,b_,*sorted((s*.62,s*1.2)),z0,1.52);C(a,b_,*sorted((s*1.0,s*1.2)),1.52,1.85)
            # vitres : entieres, etoilees (eclats aux bords) ou parties
            for _,x0,x1,za,zb in [q for q in W if q[0]==s]:
                y_=s*1.235;d=rng.random();P4=[(x0,za),(x1,za),(x1,zb),(x0,zb)]
                Q=[P4] if d<.45 else [] if d>.86 else [[P4[i],P4[(i+1)%4],(P4[i][0]*.5+(x0+x1)/4+rng.uniform(-.1,.1),P4[i][1]*.62+(za+zb)*.19+rng.uniform(-.12,.12))] for i in range(4)]
                for q in Q:
                    V=[(x,y_,z) for x,z in q];ar=sum(V[i][0]*V[(i+1)%len(V)][2]-V[(i+1)%len(V)][0]*V[i][2] for i in range(len(V)));V=V if ar*s<0 else V[::-1]
                    for w_,e in((V,s),(V[::-1],-s)): r=R((0,y_+e*.004,0),(-e,0,0),Z3_);B.face(r,[(-e*x,z,0) for x,_,z in w_],VI,0,uv=np.array([(x*.7,z*.7) for x,_,z in w_]))
        for x in(-L,L): C(*sorted((x,x-math.copysign(.12,x))),-1.2,1.2,z0,z1)
        C(6.38,6.52,-1.2,1.2,z0,z1)
        for x in(-5.5,0,5.5): [B.lampes.append((x,y,4.45,(1.7,1.6,1.4),12.,False)) for y in(-6.45,2.75)]          # les lampes de la station eclairent la caisse
        for x in(-6.,-2.3,1.4,5.2): B.lampes.append((x,0,3.2,(1.9,1.6,1.1),5.5,False))
        B.dedans.append((-L,-1.25,L,1.25,z0-.05,3.4))
    return f
SG=dict(np.load(I+'sieges.npz')) if os.path.exists(I+'sieges.npz') else None;MATL['ind_mt_siege']=dict(couleur='mt_siege_col.webp',rugosite=.45,metal=0.,verre=False);COTE['ind_mt_siege']=1.
def sieges(B):
    """quatre coques de quai (« Plastic Bench », cguick, CC BY)"""
    A=SG['n0' if B.pres else 'n1' if B.moyen else 'n2'].astype(float);B.tri('ind_mt_siege',A[...,:3].reshape(-1,3),A[...,3:6].reshape(-1,3),A[...,6:8].reshape(-1,2),0,np.arange(len(A)*3).reshape(-1,3))
    if B.pres: a,b_=A[...,:3].reshape(-1,3).min(0),A[...,:3].reshape(-1,3).max(0);B.bloc(SOL,a[0],b_[0],a[1],b_[1],0,.45);B.bloc(SOL,a[0],b_[0],b_[1]-.15,b_[1],.45,b_[2])
MOD={'mt_station_a':station([(15.,1),(10.,-1)] if 0 else [(15.,1),(-10.,-1)],0),'mt_station_b':station([(-10.,1),(-15.,-1)],1),'mt_tunnel':tunnel(0),'mt_tunnel_porte':tunnel(1),'mt_mur_fin':mure,'mt_rame':rame('a'),'mt_rame_b':rame('b'),'mt_sieges':sieges,**{'mt_hall_'+n:hall(n) for n in P.BOU},**{'mt_bouche_'+n:mouth(n) for n in P.BOU}}
if __name__=='__main__':
    signes();plan();MT={**b.MATS,**kit31.MATS31,**kit_bf.MATB,**MATV,**FA.MATN,**MATL};K=I+'kit/';P_=Paquet()
    for n,f in MOD.items():
        if len(sys.argv)<2 or n in sys.argv[1:]: fab(P_,n,f,8)
    [q.pop('vieux',None) for q in P_.assets.values()];P_.ecrit(K+'pret/mt_kit',MT);j=json.load(open(K+'pret/mt_kit.json'));u={p['m'] for a in j['assets'].values() for L in a['parts'].values() for p in L};j['mats']={m:v for m,v in j['mats'].items() if m in u};print('sans matiere',u-set(j['mats']))
    json.dump(j,open(K+'pret/mt_kit.json','w'),ensure_ascii=False,separators=(',',':'));json.dump({n:[a['taille'][:3],a['taille'][3:],bool(a.get('col') and a['col'].get('n'))] for n,a in j['assets'].items()},open(K+'dims_mt.json','w'))
    im={v for m in j['mats'].values() for v in m.values() if isinstance(v,str) and v.endswith('.webp')};print('images absentes du jeu',[f for f in im if not os.path.exists(ET+f) and not os.path.exists(K+'pret/'+f)])
    for n,a in j['assets'].items(): print(n,{c:sum(p['i'] for p in a['parts'][c])//3 for c in a['parts']},'col',a['col']['n'],[round(v,1) for v in a['taille']])
    print(os.path.getsize(K+'pret/mt_kit.bin')/1e6,'Mo')
