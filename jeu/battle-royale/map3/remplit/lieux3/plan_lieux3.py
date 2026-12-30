"""plan_lieux3.py <pret> <data> sortie.png px rang : plan des six lieux, chacun dans son repere (u a droite, v en haut), grille 10 m, murs a hauteur d'homme en noir, chemins de bots en bleu."""
import sys;sys.path.insert(0,'..');A=sys.argv[:]
from outil import *
from PIL import Image,ImageDraw,ImageFont
import zlib,colorsys
LX={'TÔLE-FROIDE':(784.,40.,32,66),"BOTTE-D'OR":(535.,287.,17,62),'LA CASSE':(505.,-412.,-12,48),'LE TERRAIN VAGUE':(601.,-77.,-26,48),'LES TUYAUX':(864.,221.,19,46),'LE POTAGER':(-325.,-572.,-18,46),
"L'OBSERVATOIRE":(381.,368.,-20,46),"L'ANTENNE":(872.,410.,18,48),'LE VIEIL AQUEDUC':(-71.,-431.,30,50),'LA CITERNE':(-181.,586.,29,46),'LE TRANSFO':(8.,-476.,28,46),'LE VIEUX MOULIN':(554.,712.,-21,48),'LA BERGERIE':(-450.,291.,0,46),'LE PONT CASSÉ':(144.,351.,-15,46),'LE LAC':(249.,287.,0,50)}
if __name__=='__main__':
    SRC=open(S+'final/flotte.py').read().split('\nout=[]')[0].split('\nIN=[')[0];sys.argv=['f',A[1],'126,766','20'];g={'__name__':'x'};exec(compile(SRC,'f','exec'),g)
    X=Map(A[1],A[2]);px=int(A[4]) if len(A)>4 else 760;F=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',11);I=Image.new('RGB',(px*3+20,px*2+10),'white')
    B=np.array([p[:3] for p in X.PL['bots']['points']]);LI=np.array(X.PL['bots']['liens']);OC={}
    import time;t0=time.time();print('charge')
    for m,(nom,(cx,cy,cap,R)) in enumerate(list(LX.items())[int(A[5]):int(A[5])+6]):
        k=px/(2*R);c,s=math.cos(math.radians(cap)),math.sin(math.radians(cap));P=Image.new('RGB',(px,px),(214,222,190));d=ImageDraw.Draw(P);occ=Image.new('L',(px,px),0);do=ImageDraw.Draw(occ)
        loc=lambda x,y:((((x-cx)*c+(y-cy)*s)+R)*k,(R-(-(x-cx)*s+(y-cy)*c))*k)
        for w in X.W:
            q=np.array(w['P'])*[1,-1]
            if np.hypot(q[:,0]-cx,q[:,1]-cy).min()<R*1.5: d.line([loc(*e) for e in q],fill=(170,170,165),width=int(w['l']*k))
        L=[];T=[]
        for n,l in X.C['inst'].items():
            for q in l:
                if q[2]<-100 or math.hypot(q[0]-cx,q[1]-cy)>R*1.45+X.rayon(n): continue
                if n.startswith(('arbre','sapin')): x,y=loc(q[0],q[1]);d.ellipse((x-k,y-k,x+k,y+k),fill=(80,140,70));continue
                if n in g['KIT'] and not n.startswith('rocher'):
                    t=g['tourne'](g['col'](n),q)
                    ce=t.mean(1);z=X.H[np.clip(np.rint(R_-ce[:,1]),0,2560).astype(int),np.clip(np.rint(ce[:,0]+R_),0,2560).astype(int)] if len(t) else []
                    L+=[(h,l_,v,n) for v,h,l_ in zip(t,t[:,:,2].max(1)-z,t[:,:,2].min(1)-z)] if len(t) else []
                if n in X.DI and X.rayon(n)>.4 and not n.startswith('entrepot'):
                    a,b=X.DI[n][:2];g_=math.radians(q[3]);T.append((loc(q[0],q[1]),[loc(q[0]+i*math.cos(g_)-j*math.sin(g_),q[1]+i*math.sin(g_)+j*math.cos(g_)) for i,j in((a[0],a[1]),(b[0],a[1]),(b[0],b[1]),(a[0],b[1]))],n))
        L.sort(key=lambda e:e[0])
        for hi,lo,v,n in L:
            p=[loc(*e[:2]) for e in v]
            if hi<.35: d.polygon(p,fill=(222,212,190))
            elif lo>2.2: d.polygon(p,fill=(205,200,215))
        for hi,lo,v,n in L:
            if hi>=.35 and lo<=2.2:
                p=[loc(*e[:2]) for e in v];co=(40,40,40) if n.startswith('entrepot') else tuple(int(255*w) for w in colorsys.hsv_to_rgb(zlib.crc32(n.encode())%100/100,.6,.85));d.polygon(p,fill=co);d.line(p+p[:1],fill=co,width=1);do.polygon(p,fill=255);do.line(p+p[:1],fill=255)
        N=np.hypot(B[:,0]-cx,B[:,1]-cy)<R*1.5
        for a,b in LI[N[LI[:,0]]&N[LI[:,1]]]: d.line([loc(*B[a,:2]),loc(*B[b,:2])],fill=(130,160,230))
        for q in B[N]: x,y=loc(*q[:2]);d.ellipse((x-2,y-2,x+2,y+2),fill=(20,60,220))
        for o,p,n in T: d.polygon(p,outline=(200,30,30));(X.rayon(n)>1.2 or n.startswith('rp_')) and d.text((o[0]-12,o[1]-6),n.replace('rp_','').replace('entrepot_','')[:11],fill=(120,0,0),font=F)
        for w in range(-(R//10)*10,R,10):
            x=(w+R)*k;d.line((x,0,x,px),fill=(190,190,170) if w else (240,120,0));d.line((0,px-x,px,px-x),fill=(190,190,170) if w else (240,120,0));d.text((x+1,1),str(w),fill=(0,0,0),font=F);d.text((1,px-x),str(w),fill=(0,0,0),font=F)
        d.rectangle((40,px-20,240,px),fill='white');d.text((44,px-17),nom+' cap %d'%cap,fill='black',font=F);I.paste(P,((px+10)*(m%3),(px+10)*(m//3)));print(nom,len(L),round(time.time()-t0,1),flush=True);OC[str(m)]=np.array(occ)>0
    I.save(A[3]);print('ok',I.size)
