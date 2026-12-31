"""vue.py : foret.jpg = vue du ciel (foret, bosquets) + deux vues a hauteur d'oeil (dessin simple, pas le jeu)"""
import sys,os;D=os.path.dirname(os.path.abspath(__file__));sys.path.insert(0,os.path.dirname(D))
from outil import *
from PIL import Image,ImageDraw
X=Map(D+'/essai/pret',D+'/essai/data');pl=json.load(open(D+'/plan.json'));I=X.C['inst'];CO=json.load(open(D+'/coffres.json'))
COL=dict(sapin_n1=(38,72,44),sapin_n2=(44,80,46),sapin_n3=(32,64,42),sapin_pin=(62,88,52),arbre_bouleau=(140,150,70),arbre_chene=(84,112,48),arbre_hetre=(96,126,54),arbre_erable=(122,118,52),arbre_peuplier=(120,140,64),buisson_0=(88,110,54),buisson_1=(96,118,58),buisson_3=(78,102,50),buisson_or=(130,132,60),buisson_roux=(126,96,58),souche_1=(120,92,62));RAY=lambda n:2.3 if n.startswith('sapin') else 3.3
def ciel(Z,e):
    x0,x1,y0,y1=Z;H=X.H[R_-y1:R_-y0+1,x0+R_:x1+R_+1];gy,gx=np.gradient(H);l=np.clip(.82+.55*(gx-gy)*-1,.45,1.25);im=Image.fromarray((np.array([112,132,78])*l[...,None]).clip(0,255).astype('u1')).resize(((x1-x0+1)*e,(y1-y0+1)*e),1);d=ImageDraw.Draw(im,'RGBA');q=lambda x,y:((x-x0)*e,(y1-y)*e)
    for w in X.W:
        p=[q(a,-b) for a,b in w['P']];d.line(p,fill=(70,64,60) if w['rail'] else (150,146,138),width=int(w['l']*e))
    for p in pl['sentiers']: d.line([q(*a) for a in p],fill=(150,118,80),width=int(2*e))
    d.line([q(*a) for a in pl['ruisseau']],fill=(150,150,150),width=int(1.5*e));L=[]
    for n,l in I.items():
        for a in l:
            if a[2]>-100 and x0<a[0]<x1 and y0<a[1]<y1: L.append((a[2]+(12 if n.startswith(('arbre','sapin')) else 2),n,a))
    for z,n,a in sorted(L,key=lambda t:t[0]):
        x,y=q(*a[:2]);s=(a[4] if len(a)>4 else 1) or 1
        if n in COL:
            r=(RAY(n) if n.startswith(('arbre','sapin')) else 1. if n[0]=='b' else .6)*s*e;c=COL[n];d.ellipse((x-r+e*.8,y-r+e*.8,x+r+e*.8,y+r+e*.8),fill=(20,28,14,90));d.ellipse((x-r,y-r,x+r,y+r),fill=c+(255,));d.ellipse((x-r*.75,y-r*.8,x+r*.2,y+r*.15),fill=tuple(min(255,int(v*1.22)) for v in c)+(255,))
        elif n in X.DI and max(X.DI[n][1][0]-X.DI[n][0][0],X.DI[n][1][1]-X.DI[n][0][1])<60:
            b=X.DI[n];t=math.radians(a[3]);k=[(b[0][0],b[0][1]),(b[1][0],b[0][1]),(b[1][0],b[1][1]),(b[0][0],b[1][1])];big=n.startswith('entrepot');d.polygon([q(a[0]+s*(u*math.cos(t)-v*math.sin(t)),a[1]+s*(u*math.sin(t)+v*math.cos(t))) for u,v in k],fill=(178,120,92,150 if big else 255) if not n.startswith('rocher') else (140,138,132,255))
    for c in CO: x,y=q(*c[:2]);d.ellipse((x-6,y-6,x+6,y+6),outline=(255,40,30),width=3)
    return im
def oeil(P,T,w=930,h=430,f=520):
    P=np.array([*P,X.sol(*P)+1.65]);a=math.atan2(T[1]-P[1],T[0]-P[0]);im=Image.new('RGB',(w,h),(196,212,226));d=ImageDraw.Draw(im);R=np.array([math.sin(a),-math.cos(a)]);F=np.array([math.cos(a),math.sin(a)]);pr=lambda x,y,z:(((np.array([x,y])-P[:2])@R),((np.array([x,y])-P[:2])@F),z-P[2]);S_=lambda r,u,z:(w/2+f*r/u,h*.52-f*z/u);B=[]
    for u in list(np.geomspace(260,1.2,90)):
        pts=[];rs=np.linspace(-1,1,41)*u*w/2/f
        for r in rs: c=P[:2]+F*u+R*r;pts.append(S_(r,u,X.sol(*c)-P[2]))
        k=min(1,u/190);B.append((u,'sol',pts,k))
    for n,l in I.items():
        for q in l:
            if q[2]<-100 or abs(q[0]-P[0])>200 or abs(q[1]-P[1])>200: continue
            r,u,z=pr(*q[:3])
            if u<1.5 or abs(r)>u*w/2/f+5 or u>200 or n not in COL and (n not in X.DI or n.startswith('entrepot')): continue
            B.append((u,n,(r,z,(q[4] if len(q)>4 else 1) or 1,q),min(1,u/190)))
    sent=np.concatenate([np.array(p) for p in pl['sentiers']])
    for u,n,o,k in sorted(B,key=lambda t:-t[0]):
        br=lambda c:tuple(int(v*(1-k*.75)+b*k*.75) for v,b in zip(c,(190,206,214)))
        if n=='sol': d.polygon(o+[(w,h),(0,h)],fill=br((104,122,70)));continue
        r,z,s,q=o;x,y=S_(r,u,z);m=f/u*s
        if n.startswith('sapin') and n!='sapin_pin':
            d.rectangle((x-.2*m,y-2*m,x+.2*m,y),fill=br((74,58,44)))
            for i in range(5): b=1.6+i*2.7;t=(1-i/5.6)*2.7;c=COL[n];d.polygon([(x-t*m,y-b*m),(x+t*m,y-b*m),(x,y-(b+4.2)*m)],fill=br(tuple(int(v*(.85+.07*i)) for v in c)))
        elif n.startswith(('arbre','sapin')):
            H=15 if n=='sapin_pin' else 12;d.rectangle((x-.22*m,y-H*.6*m,x+.22*m,y),fill=br((206,200,190) if 'boul' in n else (92,74,56)))
            for i,(a_,b_,t) in enumerate(((0,.62,2.9),(-1.5,.52,2.),(1.5,.55,2.1),(.2,.82,2.2))): c=COL[n];d.ellipse((x+(a_-t)*m,y-(b_*H+t)*m,x+(a_+t)*m,y-(b_*H-t)*m),fill=br(tuple(int(v*(.9+.08*i)) for v in c)))
        elif n in COL: t=.55 if n[0]=='s' else 1.;g=.6 if n[0]=='s' else 1.5;d.ellipse((x-t*m,y-g*m,x+t*m,y+.3*m),fill=br(COL[n]))
        else: b=X.DI[n];t=(b[1][0]-b[0][0]+b[1][1]-b[0][1])/4;d.rectangle((x-t*m,y-b[1][2]*m,x+t*m,y),fill=br((140,138,132) if n.startswith('rocher') else (150,104,70)),outline=br((80,56,40)))
    return im
A=ciel(pl['Z'],3);B=ciel(pl['ZB'],3);print(A.size,B.size);s=[np.array(p) for p in pl['sentiers']][0];i=len(s)//3;v1=oeil((636,600),(735,625));v2=oeil(tuple(s[i]),tuple(s[min(len(s)-1,i+12)]))
O=Image.new('RGB',(1143+930,1230),(30,30,30));O.paste(A,(0,0));O.paste(v1.resize((924,427)),(1149,0));O.paste(v2.resize((924,427)),(1149,433));b=B.resize((924,int(924*B.size[1]/B.size[0])));O.paste(b.crop((0,60,924,60+360)),(1149,866));O.resize((1659,984),Image.LANCZOS).save(D+'/foret.jpg',quality=86)
