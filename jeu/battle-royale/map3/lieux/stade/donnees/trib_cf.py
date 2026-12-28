"""trib_cf.py : les quatre tribunes. Repere : x en long, la pelouse du cote -y, l'arriere en +y. Rangs de sieges en mosaique, tunnels traversants, coursives, salles, escaliers, toits tous differents."""
from lib_cf import *
def mur_m(B,p,q,z0,z1,m,T=(),ep=.2,g=0,mi=None,lint=True): return mur6(B,p,q,z0,z1,ep,m,mi or m,trous=list(T))      # inner walls: clean, no dirt
def texte(n,m,s,f,e,b2=None,h=None):
    """seat colours: words written across the rows"""
    I=Image.new('L',(n*4,m*4),0);d=ImageDraw.Draw(I);k=int(m*4*1.12)
    while True:
        F_=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',k);q=d.textbbox((0,0),s,font=F_)
        if q[2]-q[0]<n*4*.94 and q[3]-q[1]<m*4*.80: break
        k-=1
    d.text((n*2,m*2),s,font=F_,fill=255,anchor='mm');A=np.asarray(I.resize((n,m),Image.BOX))>118;A=A[::-1];C=np.where(A,e,f);
    if b2 is not None: C[:1]=b2;C[-1:]=b2
    return C
def gradin(B,L,y0,h0,nr,dh,dd,cuts,AL,C,vide=lambda x,i:False,banc=False,hc=2.9,mat=BB):
    """rows of seats from (y0,h0) upwards; cuts (xa,xb): passages through the low rows; AL: middles of the aisles"""
    X0,X1=-L/2,L/2;top=lambda i:h0+(i+1)*dh;yr=lambda i:y0+i*dd;ic=next((i for i in range(nr) if top(i)-.3>=hc),nr);yb=yr(nr)
    seg=lambda i:[(a,b_) for a,b_ in zip([X0]+[c[1] for c in cuts],[c[0] for c in cuts]+[X1])] if i<ic else [(X0,X1)]
    pas=1 if not B.loin else 3
    for i in range(nr):
        for a,b_ in seg(i): B.bloc(SOL,a,b_,yr(i),yr(i)+dd+.02,top(i)-dh-.05,top(i),"yZ")
    for i in range(0,nr,pas):
        j=min(i+pas,nr)-1
        for a,b_ in seg(i):
            n=max(1,round((b_-a)/5.)) if B.pres else 1
            for k in range(n): u,v=a+(b_-a)*k/n,a+(b_-a)*(k+1)/n;B.boite(SOL,u,v,yr(i),yr(j)+dd,top(i)-dh,top(j) if pas==1 else top(i),mat,"yZ",0,dec=(0,0))
    if not B.loin:
        for x in AL:
            for i in range(nr):
                if any(a<x+.7 and x-.7<b_ for a,b_ in cuts) and i<ic: continue
                bx(B,SOL,x-.6,x+.6,yr(i)-dd*.42,yr(i),top(i)-dh,top(i)-dh/2,mat,"xXyZ",0,True);B.pres and bx(B,SOL,x-.6,x+.6,yr(i)-.005,yr(i)+.06,top(i),top(i)+.006,PE,"Z",JPALE)
    # seats
    n=C.shape[1];w=L/n;Q=[]
    for i in range(nr):
        for j in range(n):
            x=X0+(j+.5)*w
            if any(abs(x-a)<.62+w/2 for a in AL) or i<=ic and any(a-w/2-(.25)<x<b_+w/2+.25 for a,b_ in cuts) or vide(x,i) or abs(x)>L/2-.45: continue
            Q.append((i,j,int(C[i,j])))
    if banc:
        for i in range(nr):
            J=[q[1] for q in Q if q[0]==i];k=0
            while k<len(J):
                e=k
                while e+1<len(J) and J[e+1]==J[e]+1: e+=1
                a,b_=X0+J[k]*w,X0+(J[e]+1)*w;y=yr(i)+dd*.62;z=top(i);t=int(C[i,J[k]]);bx(B,SOL,a,b_,y-.2,y+.14,z+.38,z+.44,PE if not B.pres else W_,"yYzZxX" if not B.loin else "yZ",0 if B.pres else t);B.pres and [bx(B,SOL,u-.03,u+.03,y-.1,y+.1,z,z+.38,PE,"xXy",t) for u in np.linspace(a+.3,b_-.3,max(2,round((b_-a)/2.2)))];B.pres and bx(B,SOL,a,b_,y+.14,y+.17,z+.36,z+.45,PE,"yYZ",t);k=e+1
    elif B.pres:
        a=w*.42;T_=[([(-a,-.20,.36),(a,-.20,.36),(a,.12,.40),(-a,.12,.40)],(0,-.1,1)),([(-a,-.20,.30),(a,-.20,.30),(a,-.20,.36),(-a,-.20,.36)],(0,-1,0)),([(-a,.10,.40),(a,.10,.40),(a,.20,.80),(-a,.20,.80)],(0,-1,.25)),([(a,.13,.02),(-a,.13,.02),(-a,.22,.80),(a,.22,.80)],(0,1,-.1)),([(-a,.20,.80),(a,.20,.80),(a,.22,.80),(-a,.22,.80)],(0,0,1))];V=np.array([p for q,_ in T_ for p in q],float);N=np.array([N3(V3(*n_)) for _,n_ in T_ for _ in range(4)]);X=np.array([t for k in range(len(T_)) for t in((4*k,4*k+1,4*k+2),(4*k,4*k+2,4*k+3))])
        for t in sorted({q[2] for q in Q}):
            O=np.array([(X0+(j+.5)*w,yr(i)+dd*.60,top(i)) for i,j,c in Q if c==t]);k=len(O);P=(V[None]+O[:,None]).reshape(-1,3);B.tri(PE,P,np.tile(N,(k,1)),np.zeros((len(P),2)),t,(X[None]+(np.arange(k)*len(V))[:,None,None]).reshape(-1,3).tolist())
    else:
        G={}
        for i,j,c in Q: G.setdefault((i,c),[]).append(j)
        for (i,c),J in G.items():
            k=0
            while k<len(J):
                e=k
                while e+1<len(J) and J[e+1]==J[e]+1: e+=1
                a,b_=X0+J[k]*w+.02,X0+(J[e]+1)*w-.02;y=yr(i)+dd*.6;z=top(i);quad(B,[(a,y-.2,z+.36),(b_,y-.2,z+.36),(b_,y+.12,z+.40),(a,y+.12,z+.40)],(0,-.1,1),PE,c);quad(B,[(a,y+.1,z+.38),(b_,y+.1,z+.38),(b_,y+.2,z+.80),(a,y+.2,z+.80)],(0,-1,.25),PE,c);quad(B,[(a,y+.22,z+.05),(b_,y+.22,z+.05),(b_,y+.22,z+.80),(a,y+.22,z+.80)],(0,1,0),PE,c);k=e+1
    # under the rows, the passages, their walls and their parapets
    zi=lambda y:h0+(y-y0)/dd*dh-.30;yk=yr(ic) if cuts else y0
    if cuts and ic<nr or not cuts: quad(B,[(X0,yk,zi(yk)),(X1,yk,zi(yk)),(X1,yb,zi(yb)),(X0,yb,zi(yb))],(0,0,-1),EN['blanc'],bute=True)
    for a,b_ in cuts:
        for x,s in((a,-1),(b_,1)):
            xa,xb=sorted((x,x+s*.18));B.boite(SOL,xa,xb,y0-1.3,yk+.0,0,h0+.95,mat,"xXyZ");B.bloc(SOL,xa,xb,y0-1.3,yk,0,h0+.95);P=[(y0,h0+.9),(yk,h0+.9),(yk,top(ic-1)+.95)]
            for f in(xa,xb): quad(B,[(f,*p) for p in P],((1 if f==xb else -1),0,0),mat,bute=True)
            B.barre(((xa+xb)/2,y0,h0+.97),((xa+xb)/2,yk,top(ic-1)+1.0),(0,0,1),.24,.10,PE,JAUNE)
        bx(B,SOL,a-.18,b_+.18,yk-.02,yk+.2,zi(yk)-.1,top(ic-1)+1.0,mat,"yYzZ",0,True);f=R(((a+b_)/2,yk-.03,0),(1,0,0),(0,0,1));B.boite(f,-(b_-a)/2-.18,(b_-a)/2+.18,top(ic-1)+.42,top(ic-1)+1.02,0,.05,PE,"xXyYZ",BLEU)
    return yb,h0+nr*dh,ic,yk
def flancs(B,L,y0,h0,yb,zb,m,t):
    """end walls of the rows, their coloured rake and rail"""
    for s in(-1,1):
        x=s*L/2;n=4 if B.pres else 1
        for k in range(n): a,c=y0-1.3+(yb-y0+1.3)*k/n,y0-1.3+(yb-y0+1.3)*(k+1)/n;h=lambda y:h0 if y<y0 else h0+(zb-h0)*(y-y0)/(yb-y0);quad(B,[(x,a,-.6),(x,c,-.6),(x,c,h(c)),(x,a,h(a))],(s,0,0),m,bute=True);quad(B,[(x-s*.15,a,0),(x-s*.15,c,0),(x-s*.15,c,h(c)-.3),(x-s*.15,a,h(a)-.3)],(-s,0,0),BB,bute=True)
        B.barre((x+s*.03,y0,h0+.2),(x+s*.03,yb,zb+.2),(0,0,1),.12,.62,PE,t);garde(B,[(x-s*.05,y0-1.2,h0),(x-s*.05,y0,h0),(x-s*.05,yb,zb)],1.05,t,plinthe=False)
def front(B,L,yf,h0,cuts,ST_,pubs):
    """the wall along the pitch: ad boards, steps up to the first row"""
    G=sorted([(a-.18,b_+.18) for a,b_ in cuts]+[(x-.75,x+.75) for x in ST_]);e=-L/2;W=[]
    for a,b_ in G+[(L/2,0)]: a-e>.2 and W.append((e,a));e=b_
    for i,(a,b_) in enumerate(W):
        bx(B,SOL,a,b_,yf,yf+.2,-.5,h0+.35,BB,"xXyYZ",0,True);B.bute_barre((a,yf+.1,h0+1.),(b_,yf+.1,h0+1.));B.loin or B.tube([(a,yf+.1,h0+1.),(b_,yf+.1,h0+1.)],.03,PE,6,BL_);B.pres and [B.tube([(u,yf+.1,h0+.3),(u,yf+.1,h0+1.)],.025,PE,5,BL_) for u in np.linspace(a+.05,b_-.05,max(2,round((b_-a)/2.4)))];r=R((a,yf,0),(1,0,0),(0,0,1));n=max(1,round((b_-a)/6.4));l=(b_-a)/n
        for k in range(n): w=min(l-.2,7.);h=min(.86,w/8);ec(B,r,'pub%d'%((pubs+i*2+k)%6),l*(k+.5),.62,w,h,.02)
        dalle_poly(B,rect(a,b_,yf+.2,yf+1.32),h0,.2,(),BB,BB,3.)
    for x in ST_:
        n=round(h0/.19);[bx(B,SOL,x-.75,x+.75,yf+.3*(k-n+1)+1.0,yf+1.32,h0*k/n,h0*(k+1)/n,BB,"xXyZ",0,True) for k in range(n)];[bx(B,SOL,x+s*.8-.05,x+s*.8+.05,yf-.6,yf+.22,0,h0+.6,PE,"xXyYZ",JAUNE,True) for s in(-1,1)]
def arriere(B,L,y0,y1,z0,z1,mot,m,tv,g=0,cotes=True,portes=(),mi=None):
    """back and end walls of the rooms; mot: one letter per bay, f window, G wide window, d door, D wide opening, m blank"""
    P=[((L/2,y1),(-L/2,y1),mot)]+([((L/2,y0),(L/2,y1),'d' if z0<.1 else 'f'),((-L/2,y1),(-L/2,y0),'d' if z0<.1 else 'f')] if cotes else [])
    for i,(p,q,mo) in enumerate(P):
        l=math.dist(p,q);n=len(mo);w=l/n;O=[]
        for j,c in enumerate(mo):
            x=(j+.5)*w;o=dict(f=(x-.7,x+.7,z0+1.,z0+2.4),G=(x-w*.4,x+w*.4,z0+.95,z0+2.8),d=(x-.75,x+.75,z0,z0+2.4),D=(x-1.7,x+1.7,z0,z0+2.8)).get(c);o and O.append((*o,c,j))
        for x,wd in(portes if i==0 else ()): O=[o for o in O if o[1]<x-wd/2-.2 or o[0]>x+wd/2+.2]+[(x-wd/2,x+wd/2,z0,z0+2.5,'p',0)]
        r=mur6(B,p,q,z0,z1,.24,m,mi or EN['blanc'],trous=sorted(o[:4] for o in O));B.boite(r,0,l,z1-.02,z1+.32,-.02,.10,PE,"xXyYZ",tv);z0<.1 and B.boite(r,0,l,-.7,.0,-.05,.05,BB,"YZ");z0<.1 and (B.loin or [B.boite(r,a,b_,0,.5,0,.03,BB,"YZ") for a,b_ in zip([0]+[o[1] for o in sorted(O) if o[2]<.3],[o[0] for o in sorted(O) if o[2]<.3]+[l]) if b_-a>.1]);sale2(B,r,l,z0,z1,g+i,sorted(o[:4] for o in O),z0<.1)
        for a,b_,c,d,k,j in O:
            if k in 'fG': fen(B,r,(a,b_,c,d),BL_,(j+g)%4==0 and k=='f',.24,j+g,croise=1 if k=='f' else 3)
            else: B.loin or [B.boite(r,*q_,-.03,.09,PE,"xXyYZ",tv) for q_ in((a-.14,a,z0,d+.14),(b_,b_+.14,z0,d+.14),(a,b_,d,d+.14))]
        for x in np.arange(w,l-.1,w)[::2]: B.loin or B.boite(r,x-.16,x+.16,z0-.0,z1,0,.12,BB,"xXYZ")
def rampe_toit(B,L,ya,za,yb,zb,ep,m,t,ms='ind_cf_blanc',n=None):
    """a roof plate from the back (yb,zb) to its front lip (ya,za)"""
    n=n or(6 if B.pres else 1);N_=N3(V3(0,-(za-zb)*-1/(yb-ya) if 0 else (za-zb)/(yb-ya),1));P=[(-L/2,ya,za),(L/2,ya,za),(L/2,yb,zb),(-L/2,yb,zb)]
    for k in range(n): a,c=-L/2+L*k/n,-L/2+L*(k+1)/n;quad(B,[(a,ya,za),(c,ya,za),(c,yb,zb),(a,yb,zb)],N_,m,fil='v' if 0 else None);quad(B,[(a,ya,za-ep),(c,ya,za-ep),(c,yb,zb-ep),(a,yb,zb-ep)],-N_,ms)
    B.bute([V3(*p) for p in P]);B.bute([V3(p[0],p[1],p[2]-ep) for p in P[::-1]])
    for p,q in zip(P,P[1:]+P[:1]): B.barre(V3(*p)-V3(0,0,ep/2),V3(*q)-V3(0,0,ep/2),(0,0,1),.12,ep+.16,PE,t)
def salle_murs(B,X,y0,y1,z,zt,dy=.5):
    for i,x in enumerate(X): d=y0+1.+(i*1.7)%(max(.1,y1-y0-3.2));mur_m(B,(x,y0),(x,y1),z,zt,(EN['ciel'],EN['blanc'],EN['soleil'])[i%3],[(d-y0,d-y0+1.4,z,z+2.25)],.14,i,EN['blanc'],lint=False)
def honneur(B):
    L,D_=58.,22.;yf=-D_/2;h0=1.2;cuts=[(-23.2,-20.8),(-1.7,1.7),(18.8,21.2)];AL=[-26.8,-16,-8.5,8.5,14.5,26.8];n=112;C=texte(n,9,'COUP-FRANC',BLEU,BL_,JPALE)
    dalle_poly(B,rect(-L/2,L/2,yf,-yf),0.,1.2,(),DL,BB,3.);yb,zb,ic,yk=gradin(B,L,yf+1.3,h0,9,.40,.84,cuts,AL,C);front(B,L,yf,h0,cuts,[-12.2,11.5],0);y1=11.;ep=.3
    dalle_poly(B,rect(-L/2,L/2,yb,y1),zb,ep,(),PQ_,EN['blanc'],3.);flancs(B,L,yf+1.3,h0,yb,zb,EN['blanc'],BLEU);yw=yf+4.6
    # ground floor: tunnel, changing rooms, physio, press
    X=[c for q in cuts for c in q];[mur_m(B,(x,yk+.2),(x,y1-.24),0,zb-ep,EN[('ciel','soleil','blanc')[i//2]],[(4.6,6.1,0,2.3)] if i in(1,2,3,4) else [(9.,10.5,0,2.3)],.16,i,EN['blanc'],lint=False) for i,x in enumerate(X)]
    [mur_m(B,(a,yw),(b_,yw),0,2.6,BB,[],.16,3,lint=False) for a,b_ in((-L/2+.2,-23.2),(-20.8,-1.7),(1.7,18.8),(21.2,L/2-.2))];salle_murs(B,[-11.5,10.2],yw+.2,y1-.24,0,zb-ep)
    arriere(B,L,yw,y1,0,zb-ep,'mfDfmfmDmfmfDfm',BD,BLEU,3,True,[(29-20,2.4),(29,3.4),(29+22,2.4)])
    [casier(B,x,y,0,a,t,k) for x,y,a,t,k in((-7.,yw+.5,180,BLEU,7),(-7.,y1-.75,0,BLEU,5),(-11.,1.2,90,JPALE,5),(6.,yw+.5,180,VERT,7),(6.,y1-.75,0,VERT,5),(9.7,1.5,-90,CIELP,5))];[massage(B,x,y,0,a,t) for x,y,a,t in((-14.2,-2.,90,CIELP),(-16.6,-2.,90,ORANGE),(-19.,5.5,0,VERT),(13.,-2.,90,ROUGE),(15.4,-2.,90,CIELP))];[tab(B,x,y,0,a,t) for x,y,a,t in((-15.,6.5,10,JPALE),(14.,6.8,-8,ORANGE),(-26.,3.,90,BLEU),(25.,3.,80,VERT))];canape(B,-26.2,9.8,0,0,BLEU);canape(B,16.6,9.8,0,0,ROUGE);bureau(B,24.5,8.4,0,180,ORANGE)
    f=R((-1.86 if 0 else -2.,3.6,0),(0,1,0),(0,0,1));ec(B,R((-1.52,2.,0),(0,1,0),(0,0,1)),'blason',0,1.7,1.5,dz=.02);ec(B,R((1.52,5.,0),(0,-1,0),(0,0,1)),'blason',0,1.7,1.5,dz=.02);B.pres and [(bx(B,SOL,s*1.45-.02,s*1.45+.02,yk+.3,y1-.3,1.0,1.12,PE,"xXzZ",JAUNE)) for s in(-1,1)]
    # level 4.8: boxes behind glass, bars; doors to the rows between them
    z=zb;z2=8.4;mur_m(B,(-L/2,yb+.24),(L/2,yb+.24),z,z2-ep,EN['blanc'],[(x+29-.8,x+29+.8,z,z+2.4) for x in(-26.8,-16,-8.5,0,8.5,16.4,26.8)]+[(a+29,b_+29,z+.7,z+2.9) for a,b_ in((-24.8,-17.6),(-14.6,-9.8),(-7.2,-1.6),(1.6,7.2),(9.8,15.),(18.,25.))],.2,2,EN['blanc'],lint=False);r=R((-29,yb+.0,0),(1,0,0),(0,0,1))
    for a,b_ in((-24.8,-17.6),(-14.6,-9.8),(-7.2,-1.6),(1.6,7.2),(9.8,15.),(18.,25.)): fen(B,r,(a+29,b_+29,z+.7,z+2.9),BLEU,False,.2,1,croise=3)
    salle_murs(B,[-17,-5.5,6.,17.5],yb+.4,5.2,z,z2-ep);arriere(B,L,yb+.2,y1,z,z2-ep,'fGGfGGfGGfGGf',EN['ciel'],BLEU,5,True,[(29-21.775,1.4),(29+14.225,1.4)]);bar(B,-10.,8.2,z,0,BLEU,6.);bar(B,9.,8.2,z,0,ORANGE,6.);[(canape(B,x,yb+4.6,z,0,t),tab(B,x+.6,yb+2.1,z,8*i,t,1.3,4)) for i,(x,t) in enumerate(((-23.,ROUGE),(-11.4,BLEU),(.4,JPALE),(11.8,VERT),(23.,ORANGE)))];[tapis(B,x,yb+2.6,z+.01,5,t) for x,t in((-23.,CIELP),(-11.4,JPALE),(.4,BLEU))]
    # upper tier
    C2=np.where((np.arange(n)[None]//7+np.arange(9)[:,None]//3)%4==0,JPALE,np.where((np.arange(n)[None]//7+np.arange(9)[:,None]//3)%2==0,CIELP,BLEU));yb2,zb2,_,_=gradin(B,L,yb-.9+1.2,z2,9,.44,.80,[],[-22,-11,0,11,22],C2);dalle_poly(B,rect(-L/2,L/2,yb-.9,yb+.35),z2,ep,(),BB,EN['blanc'],3.);garde(B,[(-L/2,yb-.8,z2),(L/2,yb-.8,z2)],1.05,JAUNE);rr=R((-L/2,yb-.92,0),(1,0,0),(0,0,1));B.boite(rr,0,L,z2-.42,z2+.12,0,.06,PE,"xXyYZ",BLEU);ec(B,rr,'honneur',L/2,z2+.62,7.2,1.12,.1);[ec(B,rr,'pub%d'%i,L/2+s*(8.+6.8*k),z2+.5,6.2,.78,.1) for i,(s,k) in enumerate(((-1,0),(1,0),(-1,1),(1,1),(-1,2),(1,2)))]
    dalle_poly(B,rect(-L/2,L/2,yb+.24,y1),z2-.02,ep,(),BB,EN['blanc'],4.);dalle_poly(B,rect(-L/2,L/2,yb2,y1),zb2,ep,(),MS,BB,3.);flancs(B,L,yb+.3,z2,yb2,zb2,BD,BLEU)
    [mur6(B,p,q,z2-.1,zb2-.3,.2,BD,BB,trous=[]) for p,q in(((L/2,y1),(-L/2,y1)),((L/2,yb2),(L/2,y1)),((-L/2,y1),(-L/2,yb2)))];q=[(L/2,y1),(-L/2,y1)];r,_=repere(*q);ec(B,r,'stade',L/2,10.2,24.,2.6,.06);[ec(B,r,'blason',x,10.2,2.6,dz=.06) for x in(12.,46.)]
    garde(B,[(L/2-.1,yb2,zb2),(L/2-.1,y1-.1,zb2),(22.4,y1-.1,zb2)],1.05,JAUNE);garde(B,[(21.15,y1-.1,zb2),(-13.6,y1-.1,zb2)],1.05,JAUNE);garde(B,[(-14.85,y1-.1,zb2),(-L/2+.1,y1-.1,zb2),(-L/2+.1,yb2,zb2)],1.05,JAUNE);bar(B,-4.,y1-2.3,zb2,0,JPALE,5.);[pots(B,x,y1-.8,zb2,i,1.2,0,1.6) for i,x in enumerate((-27,-12,8,13,27))]
    for x in(-18,18): pose(B,lambda q_:tour_esc(q_,[0,zb,8.64,zb2],.05,6.4,1.4,JAUNE),x,y1,0.,0)
    # the hung roof: six masts behind, cables, a white blade with a clear front strip
    rampe_toit(B,L+2,-8.4,17.2,8.6,15.6,.32,BD,BLEU);rampe_toit(B,L+1.6,-10.8,17.45,-8.4,17.2,.06,VE,BL_)
    for i,x in enumerate(np.linspace(-26.5,26.5,6)):
        B.tube([(x,9.6,-.4),(x,10.4,21.4)],.26,PE,10 if B.pres else 5,BL_);bx(B,SOL,x-.5,x+.5,9.2,10.4,-.5,.9,BB,"xXyYZ",0,False);B.bloc(SOL,x-.25,x+.25,9.5,10.2,0,20.,"xXyY");B.barre((x,-8.2,17.0),(x,10.,15.3),(0,0,1),.2,.5,PE,BL_);[B.tube([(x,10.4,21.2),(x,y,z_)],.045,PE,5,GRIS) for y,z_ in((-7.6,17.3),(-1.5,16.7))];B.tube([(x,10.4,21.2),(x,14.4 if abs(x)>24 or abs(x)<12 else 10.8,.1)],.045,PE,5,GRIS);B.loin or [B.tube([(x,y,17.),(x+2.6,y,16.9)],.03,PE,4,BL_) for y in(-7.,)]
    for i in range(9): x=-24+6*i;B.loin or bx(B,SOL,x-.5,x+.5,-8.1,-7.6,16.55,16.85,PE,"xXyYz",BL_)
    B.dedans+=[(-L/2,yw,L/2,y1,-.1,zb-.3),(-L/2,yb+.3,L/2,y1,zb,z2-.3)]
    if B.pres: [B.lampes.append((x,y,z_,(3.,2.8,2.4),10.,False)) for x in(-26,-16.5,-6.5,0,6,14.5,25) for y,z_ in((-2.5,2.4),(5.5,4.1),(4.,7.7))]
def kop(B):
    L,D_=54.,19.;yf=-D_/2;h0=1.4;cuts=[(-14.3,-11.7),(7.4,10.6)];AL=[-24.6,-18,-5,1.5,14.2];nr=16;n=104;C=texte(n,nr,'LES BLEUS',JAUNE,BLEU,BL_);vd=lambda x,i:x>16.5+(i%5)*.5
    dalle_poly(B,rect(-L/2,L/2,yf,-yf),0.,1.2,(),MS,BB,3.);yb,zb,ic,yk=gradin(B,L,yf+1.3,h0,nr,.48,.80,cuts,AL,C,vd);front(B,L,yf,h0,cuts,[-20,4.5],2);y1=-yf;zm=4.0;ym=-.2;yw=yf+3.6;dalle_poly(B,rect(-L/2,L/2,ym,y1),zm,.28,(),PQ_,EN['blanc'],3.);dalle_poly(B,rect(-L/2,L/2,yb,y1),zb,.3,(),BB,EN['blanc'],3.);flancs(B,L,yf+1.3,h0,yb,zb,EN['soleil'],BLEU)
    for i,x in enumerate([c for q in cuts for c in q]): mur_m(B,(x,yk+.2),(x,y1-.24),0,3.7 if 0 else 3.4,EN['soleil'],[(5.,8.4,0,2.6)],.16,i,EN['blanc'],lint=False)
    [mur_m(B,(a,yw),(b_,yw),0,2.2,BB,[],.16,3,lint=False) for a,b_ in((-L/2+.2,-14.3),(-11.7,7.4),(10.6,L/2-.2))]
    arriere(B,L,yw,y1,0,zm-.28,'mfDfmGmfDfmGmf',BB,BLEU,2,True,[(27-9,3.2),(27+13,2.6)]);arriere(B,L,ym,y1,zm,zb-.3 if 0 else 6.9,'GfGfGfGfGfG',EN['ciel'],BLEU,7,True,[(27-23.375,1.4),(27+16.625,1.4)]);r,_=repere((L/2,y1),(-L/2,y1));[mur6(B,p,q,6.9,zb-.28,.2,BD,BB,trous=[]) for p,q in(((L/2,y1),(-L/2,y1)),((L/2,yb),(L/2,y1)),((-L/2,y1),(-L/2,yb)))];ec(B,r,'kop',L/2,8.0,11.,1.7,.05)
    for i in range(18): x=-L/2+1.5+3.*i;B.loin or B.boite(r,x-.35,x+.35,6.95,zb-.3,.0,.16,PE,"xXyYZ",(JAUNE,BLEU,BL_)[i%3])
    bar(B,-4.,6.6,0,0,BLEU,6.);bar(B,-20.,6.6,0,0,ORANGE,5.);bar(B,1.,7.,zm,0,JAUNE,6.);[tab(B,x,y,z,a,t) for x,y,z,a,t in((-2.,2.4,0,10,JPALE),(-21.,2.,0,-10,CIELP),(18.,3.,0,0,ORANGE),(-20,3.,zm,5,BLEU),(-12,3.4,zm,20,ORANGE),(12.,3.2,zm,-10,VERT),(21.,3.6,zm,8,CIELP))];[canape(B,x,8.6,zm,0,t) for x,t in((-10.,ROUGE),(12.,BLEU))];salle_murs(B,[-16.,6.5],ym+.3,y1-.24,zm,6.9)
    # the east end is being laid: boards, irons, scaffold
    if not B.loin:
        for i in range(0,nr,2): fers(B,25.4-(i%3)*1.2,yf+1.3+i*.8+.4,h0+(i+1)*.48,.6,.12)
        [bx(B,SOL,20.+k*.5,20.45+k*.5,yf+1.4+j*.8,yf+2.,h0+(j+1)*.48+.0,h0+(j+1)*.48+.05,PY,"xXyYZ") for k in range(7) for j in(1,)]
    garde(B,[(17.,yf+1.4,h0),(17.,yf+1.3,h0),(17.,yb,zb)],1.05,ORANGE,plinthe=False)
    garde(B,[(L/2-.1,yb,zb),(L/2-.1,y1-.1,zb),(24.,y1-.1,zb)],1.05,BLEU);garde(B,[(22.75,y1-.1,zb),(-16.,y1-.1,zb)],1.05,BLEU);garde(B,[(-17.25,y1-.1,zb),(-L/2+.1,y1-.1,zb),(-L/2+.1,yb,zb)],1.05,BLEU);[pots(B,x,y1-.8,zb,i,1.2,0,1.6) for i,x in enumerate((-15,-3,9,15))]
    for x in(-20,20): pose(B,lambda q_:tour_esc(q_,[0,zm,6.54,zb],.05,5.6,1.4,BLEU),x,y1,0.,0)
    # curved roof over two thirds, yellow ribs
    A=[(8.2,12.6),(5.,13.9),(1.,14.8),(-3.,15.2),(-6.6,15.)]
    for (ya,za),(yc,zc) in zip(A,A[1:]): X0,X1=-27.6,14.8;P=[(X0,yc,zc),(X1,yc,zc),(X1,ya,za),(X0,ya,za)];n_=V3(0,(zc-za)*1.,ya-yc);quad(B,P,n_,BD,bute=True);quad(B,[(p[0],p[1],p[2]-.2) for p in P],-n_,EN['blanc'],bute=True);[B.barre((x,ya,za-.1),(x,yc,zc-.1),(0,0,1),.1,.34,PE,BLEU) for x in(X0,X1)]
    B.barre((-27.6,-6.6,14.9),(14.8,-6.6,14.9),(0,0,1),.14,.5,PE,BLEU)
    for x in(-26,-18,-10,-2,6,13.6): B.bloc(SOL,x-.2,x+.2,8.2,8.7,0,12.4,"xXyY");B.tube([(x,8.5,-.3),(x,8.4,12.4)],.2,PE,8,JAUNE);[B.barre((x,a[0],a[1]-.42),(x,c[0],c[1]-.42),(0,0,1),.18,.42,PE,JAUNE) for a,c in zip(A,A[1:])];B.tube([(x,8.4,9.6),(x,2.6,14.)],.1,PE,6,JAUNE)
    B.dedans+=[(-L/2,yw,L/2,y1,-.1,zm-.3),(-L/2,ym,L/2,y1,zm,6.9)]
    if B.pres: [B.lampes.append((x,4.,z_,(3.,2.8,2.4),10.,False)) for x in(-21,-13,-3,3.5,9,18) for z_ in(3.3,6.4)]
def visiteurs(B):
    L,D_=36.,17.;yf=-D_/2;h0=1.;cuts=[(-10.3,-7.7),(6.7,9.3)];AL=[-15.6,-3.5,2.5,13.4];nr=11;n=68;C=np.where((np.arange(n)[None]//5+np.arange(nr)[:,None]//2)%3==0,BL_,np.where((np.arange(n)[None]//5+np.arange(nr)[:,None]//2)%3==1,ORANGE,ROUGE));dalle_poly(B,rect(-L/2,L/2,yf,-yf),0.,1.2,(),DL,BB,3.);yb,zb,ic,yk=gradin(B,L,yf+1.3,h0,nr,.42,.82,cuts,AL,C);front(B,L,yf,h0,cuts,[-12.6,0.],4);y1=-yf;yw=yf+4.6
    dalle_poly(B,rect(-L/2,L/2,yb,y1),zb,.3,(),DL,EN['blanc'],3.);flancs(B,L,yf+1.3,h0,yb,zb,EN['abricot'],ROUGE);[mur_m(B,(x,yk+.2),(x,y1-.24),0,zb-.3,EN['blanc'],[(3.4,4.9,0,2.3)],.16,i,EN['abricot'],lint=False) for i,x in enumerate([c for q in cuts for c in q])];[mur_m(B,(a,yw),(b_,yw),0,2.4,BB,[],.16,3,lint=False) for a,b_ in((-L/2+.2,-10.3),(-7.7,6.7),(9.3,L/2-.2))]
    arriere(B,L,yw,y1,0,zb-.3,'fmGfmmGfDf',EN['abricot'],ROUGE,4,True,[(18-8,2.6),(18+9,2.6)]);r,_=repere((L/2,y1),(-L/2,y1));ec(B,r,'visiteurs',L/2+1,4.6,8.,1.2,.05);ec(B,r,'secours',31.,3.7,2.8,dz=.05)
    [massage(B,x,y,0,a,t) for x,y,a,t in((-15.6,1.,90,CIELP),(-12.8,1.,90,BL_))];cuisine(B,-14.,7.6,0,0,VERT);bar(B,1.,5.6,0,0,ROUGE,5.);tab(B,3.6,1.4,0,20,ORANGE);tab(B,-3.6,1.6,0,-10,JPALE);casier(B,13.4,7.7,0,0,ROUGE,8);casier(B,17.2,3.,0,-90,ROUGE,6)
    garde(B,[(L/2-.1,yb,zb),(L/2-.1,y1-.1,zb),(8.45,y1-.1,zb)],1.05,ROUGE);garde(B,[(7.2,y1-.1,zb),(-L/2+.1,y1-.1,zb),(-L/2+.1,yb,zb)],1.05,ROUGE);pose(B,lambda q_:tour_esc(q_,[0,zb/2,zb],.05,4.4,1.4,ROUGE),10.6,y1,0.,0)
    # sails: five masts with cloth between them, no hard roof
    X=np.linspace(-16,16,5)
    for i,x in enumerate(X): B.tube([(x,yb+1.,zb),(x,yb+.6,zb+5.4)],.12,PE,8,BL_);B.bloc(SOL,x-.12,x+.12,yb+.8,yb+1.1,zb,zb+4.,"xXyY");B.tube([(x,yb+.6,zb+5.3),(x,y1-.2,zb+1.)],.03,PE,4,GRIS)
    for i,(a,c) in enumerate(zip(X,X[1:])):
        m=((a+c)/2,yb-5.2,zb+3.1);t=(BL_,ORANGE,BL_,ORANGE)[i];U=[(a+.1,yb+.6,zb+5.2),(c-.1,yb+.6,zb+5.2)];k=8 if B.pres else 3;V=[];X_=[]
        for u in range(k+1):
            for v in range(k+1): f,g=u/k,v/k;p=V3(*U[0])*(1-f)+V3(*U[1])*f;q=V3(a+.6+(c-a-1.2)*f,yb-5.4,zb+3.);w=p*(1-g)+q*g;w[2]-=.9*math.sin(math.pi*f)*math.sin(math.pi*g)*.6+.5*math.sin(math.pi*g);V.append(w)
        X_=[q for u in range(k) for v in range(k) for q in((u*(k+1)+v,u*(k+1)+v+1,(u+1)*(k+1)+v+1),(u*(k+1)+v,(u+1)*(k+1)+v+1,(u+1)*(k+1)+v))];V=np.array(V);N_=lisse(V,X_);s=np.sign(N_[:,2].mean());N_=N_*s;X_=X_ if s>0 else [q[::-1] for q in X_];Z=np.stack([V[:,0],V[:,1]],1)/2;B.tri('ind_toile',V,N_,Z,t,X_);B.tri('ind_toile',V-N_*.02,-N_,Z,t,[q[::-1] for q in X_]);[B.tube([(x,yb-5.4,zb+3.),(x,yb-5.4,zb-6.6*.5+.1)],.05,PE,6,BL_) for x in(a+.6,c-.6)]
    for x in(-17.2,0,17.2): B.tube([(x,y1-.3,zb),(x,y1-.3,zb+7.5)],.05,PE,6,BL_);t=(ROUGE,ORANGE,BLEU)[int(x>0)+int(x>=0)];[quad(B,[(x,y1-.3+s*.01,zb+5.8),(x+1.9,y1-.2+s*.01,zb+5.7),(x+1.9,y1-.2+s*.01,zb+7.),(x,y1-.3+s*.01,zb+7.2)],(0,s,0),'ind_toile',t) for s in(-1,1)]
    B.dedans.append((-L/2,yw,L/2,y1,-.1,zb-.3));B.pres and [B.lampes.append((x,3.,4.2,(3.,2.8,2.4),10.,False)) for x in(-14,-9,0,8,13.5)]
def populaire(B):
    L,D_=38.,18.;yf=-D_/2;h0=.9;cuts=[(-10.4,-7.6),(7.4,10.6)];AL=[-16.4,-4.,3.,14.6];nr=11;n=72;C=np.full((nr,n),VERT);C[:, :]=np.where((np.arange(n)//9%2)[None]==0,VERT,VTENDRE);dalle_poly(B,rect(-L/2,L/2,yf,-yf),0.,1.2,(),MS,BB,3.);yb,zb,ic,yk=gradin(B,L,yf+1.3,h0,nr,.40,.84,cuts,AL,C,banc=True,mat=W_);front(B,L,yf,h0,cuts,[-13.,0.],1);y1=-yf;yw=yf+4.8
    dalle_poly(B,rect(-L/2,L/2,yb,y1),zb,.24,(),W_,W_,3.);flancs(B,L,yf+1.3,h0,yb,zb,W_,VERT);[mur_m(B,(x,yk+.2),(x,y1-.24),0,zb-.3,W_,[(3.4,4.9,0,2.3)],.14,i,W_,lint=False) for i,x in enumerate([c for q in cuts for c in q])];[mur_m(B,(a,yw),(b_,yw),0,2.3,BB,[],.16,3,lint=False) for a,b_ in((-L/2+.2,-10.4),(-7.6,7.4),(10.6,L/2-.2))]
    arriere(B,L,yw,y1,0,zb-.24,'fmGfDfmGfmf',MQ,VERT,6,True,[(19-9,3.2),(19+9,2.8)]);r,_=repere((L/2,y1),(-L/2,y1));bar(B,0.,5.8,0,0,VERT,6.);tab(B,-3.,1.6,0,10,ORANGE);tab(B,3.8,1.4,0,-14,JPALE);[banc(B,x,y,0,a) for x,y,a in((13.,2.,0),(16.,2.,0),(13.,4.,0))];casier(B,14.6,8.2,0,0,VERT,7);B.pres and [ballon(B,-13.+.28*(i%5),7.6+.27*(i//5),.0,.12) for i in range(14)];but(B,-14.5,2.6,0,0,3.,2.,1.)
    garde(B,[(L/2-.1,yb,zb),(L/2-.1,y1-.1,zb),(11.55,y1-.1,zb)],1.05,VERT);garde(B,[(10.3,y1-.1,zb),(-L/2+.1,y1-.1,zb),(-L/2+.1,yb,zb)],1.05,VERT);pose(B,lambda q_:tour_esc(q_,[0,zb/2,zb],.05,4.4,1.4,VERT),13.7,y1,0.,0)
    # the old roof: two slopes on posts, painted boards, a gable with the clock
    ze=zb+3.4;zf=zb+5.6;ym=-1.2;ya=-6.6;yc=y1+.7;X0,X1=-19.6,19.6
    for (y0_,z0_),(y1_,z1_) in(((ya,ze),(ym,zf)),((ym,zf),(yc,ze-.5))): P=[(X0,y0_,z0_),(X1,y0_,z0_),(X1,y1_,z1_),(X0,y1_,z1_)];n_=V3(0,-(z1_-z0_),y1_-y0_);[quad(B,[(X0+(X1-X0)*k/6,y0_,z0_),(X0+(X1-X0)*(k+1)/6,y0_,z0_),(X0+(X1-X0)*(k+1)/6,y1_,z1_),(X0+(X1-X0)*k/6,y1_,z1_)],n_,'ind_tole',VERT) for k in range(6 if B.pres else 1) for k in([k] if B.pres else range(6))];quad(B,[(p[0],p[1],p[2]-.14) for p in P],-n_,W_);B.bute([V3(*p) for p in P]);B.bute([V3(p[0],p[1],p[2]-.14) for p in P[::-1]]);[B.barre((x,y0_,z0_-.05),(x,y1_,z1_-.05),(0,0,1),.08,.36,PE,BL_) for x in(X0,X1)]
    [B.barre((X0,y,z_-.05),(X1,y,z_-.05),(0,0,1),.08,.4,PE,BL_) for y,z_ in((ya,ze),(yc,ze-.5))];n=round((X1-X0)/.5);B.pres and [quad(B,[(X0+.5*i,ya-.05,ze-.22),(X0+.5*i+.5,ya-.05,ze-.22),(X0+.5*i+.25,ya-.05,ze-.58)],(0,-1,0),PE,BL_) for i in range(n)]
    for x in(-18.4,-11,-3.7,3.7,11,18.4):
        i=(ya+1.4-(yf+1.3))/.84;[(bx(B,SOL,x-.11,x+.11,y-.11,y+.11,z_,z2_,PE,"xXyY",BL_,True),B.loin or [B.tube([(x,y,z2_-1.),(x+s*.9,y,z2_-.05)],.05,PE,5,BL_) for s in(-1,1)]) for y,z_,z2_ in((ya+1.4,h0+int(i)*.40,ze+.35),(y1-.5,zb,ze-.35))];B.loin or [B.tube([(x,ya+1.4,ze+.2),(x,ym,zf-.2),(x,y1-.5,ze-.3)],.06,PE,5,BL_)]
    g=[(-4.2,ya-.1,ze-.1),(4.2,ya-.1,ze-.1),(0,ya-.1,ze+3.4)];quad(B,g,(0,-1,0),PE,VTENDRE);quad(B,[(p[0],p[1]+.12,p[2]) for p in g],(0,1,0),PE,BL_);[B.barre(p,q,(0,0,1),.3,.16,PE,BL_) for p,q in((g[0],g[2]),(g[1],g[2]))];f=R((0,ya-.12,0),(1,0,0),(0,0,1));ec(B,f,'populaire',0,ze+.35,5.,.7,.04);B.tube([(0,ya-.1,ze+1.8),(0,ya-.26,ze+1.8)],.72,PE,18,BL_,True);[B.boite(f,-.03,.03,ze+1.8,ze+1.8+h,.17,.19,PE,"xXyYZ",NOIR) for h in(.5,)];B.boite(f,0,.34,ze+1.77,ze+1.83,.17,.19,PE,"xXyYZ",NOIR)
    B.dedans.append((-L/2,yw,L/2,y1,-.1,zb-.3));B.pres and [B.lampes.append((x,3.,4.1,(3.,2.7,2.2),10.,False)) for x in(-14,-9,0,9,14.5)]
FT=dict(honneur=honneur,kop=kop,visiteurs=visiteurs,populaire=populaire)
if __name__=='__main__':
    v='vite' in sys.argv
    for n in [a for a in sys.argv[1:] if a!='vite'] or FT:
        try: P=Paquet();fab(P,'entrepot_cf_'+n,FT[n],4 if v else 14);ecrit(P,'entrepot_cf_'+n)
        except Exception: import traceback;print('RATE',n,traceback.format_exc()[-900:],flush=True)
