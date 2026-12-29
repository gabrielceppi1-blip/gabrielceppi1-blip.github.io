"""voit_bf.py <pret neuf> [plan.jpg] : mesure rapide (1 min) des longues vues avec le reseau de palissades, et dessine le plan vu du ciel"""
import sys,json,math,time,numpy as np
A=sys.argv[:];import verifie_bf as V_,reseau_bf as RB
from verifie_bf import *
from PIL import Image,ImageDraw
t0=time.time();H,S=ouvre_sol();ZL=LB.refait(H,S,G);V_.ZL=ZL;co=LB.contour(G)
soL=lambda u,v:nd.map_coordinates(H,[[LB.R_-PB.W(u,v)[1]],[PB.W(u,v)[0]+LB.R_]],order=1)[0]-ZL
dr1=lambda u,v:float(LB.droutes(G,*PB.W(np.array(float(u)),np.array(float(v)))));dans=lambda u,v:bool(LB.dedans(co,np.array(float(u)),np.array(float(v))))
main=[q for q in LB.I if q[3] is not None or dans(q[1],q[2]) and dr1(q[1],q[2])>5.];print('ecartes',[(q[0],q[1],q[2]) for q in LB.I if q not in main])
cl=LB.clotures(G,co,main,KITS);print('panneaux',len([q for q in cl if q[0]]),'heurtent un objet',[(round(q[1]),round(q[2])) for q in cl if not q[0]]);cl=[q for q in cl if q[0]]
fix=[q[:3]+[LB.base(q[0],q[1],q[2],q[4],soL) if q[3] is None else q[3]]+q[4:] for q in main]
u,v,x,y,h,gz,V=etat(fix,H,G);D_=LB.dedans(co,u,v);dr=LB.droutes(G,x,y);zz=np.arange(NZ)[None,None];SO=np.arange(NU)[:,None],np.arange(NV)[None];BATm=~np.array(nd.map_coordinates(LB.empreinte().astype(float),[LB.R_-y-LB.I0,x+LB.R_-LB.J0],order=1)>1.2);jou=D_&~BATm
OB=V[SO[0],SO[1],gz+3]|V[SO[0],SO[1],gz+5]
for q in cl:
    l=2.45 if '_l' in q[0] else 2.03;c,s=math.cos(math.radians(q[4])),math.sin(math.radians(q[4]));z=LB.base(q[0],q[1],q[2],q[4],soL)
    for k in np.arange(-l,l+.01,.12):
        for e in(-.1,.1): i,j=int((q[1]+k*c-e*s-U0)/E),int((q[2]+k*s+e*c-V0)/E);V[i,j,:int((z+(3.2 if '_l' in q[0] else 2.9)-Z0)/E)]=True;OB[i,j]=True
VT=V|(zz<gz[...,None]);_g=np.hypot(*np.gradient(nd.gaussian_filter(h,1.5),E));DEB=_g<1.05;jou&=DEB;D_=D_&DEB;PTS=np.argwhere(jou[::8,::8])*8;PTS=PTS[(dr[PTS[:,0],PTS[:,1]]>5.)&~OB[PTS[:,0],PTS[:,1]]];LI=lignes(VT,gz,D_,PTS,72,E,45.,9);bad=np.zeros(jou.shape,bool);w=np.unique(LI[:,:2].astype(int),axis=0);bad[w[:,0],w[:,1]]=True
u_,v_=u[PTS[:,0],PTS[:,1]],v[PTS[:,0],PTS[:,1]];b_=bad[PTS[:,0],PTS[:,1]];hors=((u_<-82)&(v_<-57)&(np.hypot(u_+82,v_+57)>21))|((u_>17)&(v_<-52)&(np.hypot(u_-17,v_+52)>26))|(u_<-103)|(v_<-79)|((u_>44)&(v_<np.interp(u_,[44,56,85,118],[-20,-12,-15,-20])));print('PLACES a plus de 45 m : tout %.3f | dans le chantier %.3f (%d places) | bandes de l autre cote de la route %.3f (%d) | directions %.2f %%'%(b_.mean(),b_[~hors].mean(),(~hors).sum(),b_[hors].mean(),hors.sum(),100*len(LI)/72/len(PTS)))
# d'ou viennent les longues vues : par-dessus une palissade ou un objet, ou par une ouverture ; et par ou
own=np.zeros(jou.shape,np.int16);W_=[];T_=[];O_=[]
for q in LI:
    a1,b1=u[int(q[0]),int(q[1])],v[int(q[0]),int(q[1])]
    if a1<-103 or b1<-79 or a1>44 and b1<-14: continue
    s=np.arange(3,q[4]-2);X=(q[0]+s*q[2]).astype(int);Y=(q[1]+s*q[3]).astype(int);o=OB[X,Y];e=int(q[0]+q[4]*q[2]),int(q[1]+q[4]*q[3]);T_.append((round(float(u[e])/12)*12,round(float(v[e])/12)*12));O_.append((round(float(u[int(q[0]),int(q[1])])/12)*12,round(float(v[int(q[0]),int(q[1])])/12)*12));W_.append((bool(o.any()),bool(dr[e]<5.),round(float(h[int(q[0]),int(q[1])])),round(float(h[e])),bool(BATm[X,Y].any()),bool(BATm[e])));own[X[o],Y[o]]+=1
import collections as _c
Q_=~hors;a_,_,_=np.histogram2d(u_[b_&Q_],v_[b_&Q_],[np.arange(-120,121,20),np.arange(-100,101,20)]);n_,_,_=np.histogram2d(u_[Q_],v_[Q_],[np.arange(-120,121,20),np.arange(-100,101,20)]);print('places a decouvert par carre de 20 m (u -120..120 ; v haut en bas)');[print('  v%4d'%(80-20*i),' '.join('%3d'%k if m>4 else '  .' for k,m in zip(r,s))) for i,(r,s) in enumerate(zip((100*a_/np.maximum(n_,1)).T[::-1].astype(int),n_.T[::-1]))]
print('lignes du chantier',len(W_),'| passent par-dessus un obstacle %d, finissent sur la route %d, traversent un batiment %d, finissent dans un batiment %d'%tuple(sum(w[k] for w in W_) for k in(0,1,4,5)),'| hauteurs (oeil, cible) :',_c.Counter((w[2],w[3]) for w in W_ if w[0]).most_common(8));print('cibles',_c.Counter(T_).most_common(9));print('cibles hautes',_c.Counter((round(float(u[int(q[0]+q[4]*q[2]),int(q[1]+q[4]*q[3])])/3)*3,round(float(v[int(q[0]+q[4]*q[2]),int(q[1]+q[4]*q[3])])/3)*3,round(float(h[int(q[0]+q[4]*q[2]),int(q[1]+q[4]*q[3])]))) for q in LI if h[int(q[0]+q[4]*q[2]),int(q[1]+q[4]*q[3])]>3 and u[int(q[0]),int(q[1])]>-90).most_common(12));print('tireurs',_c.Counter(O_).most_common(9));tt=np.add.reduceat(np.add.reduceat(own.astype(int),np.arange(0,NU,24),0),np.arange(0,NV,24),1);b=np.argsort(-tt.ravel())[:9];_k=_c.Counter();_e={}
for q in LI:
    a1,b1,a2,b2=u[int(q[0]),int(q[1])],v[int(q[0]),int(q[1])],u[int(q[0]+q[4]*q[2]),int(q[1])] ,v[int(q[0]),int(q[1]+q[4]*q[3])];c_=(round(float(a1)/15)*15,round(float(b1)/15)*15,round(float(a2)/15)*15,round(float(b2)/15)*15);
    if a1<-97 or b1<-74 or a1>42 and b1<-10: continue
    _k[c_]+=1
print('paires (oeil > cible)',_k.most_common(22))
print('obstacles le plus survoles (u, v, combien)',[(round(U0+(k//tt.shape[1]+.5)*6),round(V0+(k%tt.shape[1]+.5)*6),int(tt.ravel()[k])) for k in b])
cor=VT.copy()
for a,b in((1,0),(-1,0),(0,1),(0,-1)): cor|=np.roll(VT,(a,b),(0,1))
s=(int((-28-U0)/E),int((0-V0)/E));vu=inonde(VT,cor,s[0],s[1],int(gz[s]),3).any(2);lb=jou&~cor[SO[0],SO[1],gz+4];print('atteint a pied : %.1f %% du sol libre'%(100*(vu&lb).sum()/lb.sum()));O2=nd.distance_transform_edt(~OB[::2,::2])*E*2;print('abri : moyenne %.1f pire %.1f'%(O2[jou[::2,::2]].mean(),O2[jou[::2,::2]].max()),'%.0f s'%(time.time()-t0))
k=6;im=np.zeros((NU,NV,3),'u1');im[:]=(196,170,128);gx,gy=np.gradient(h,E);sh=np.clip(1+.8*(gx*.6-gy*.6),.6,1.35)[...,None];im=np.clip(im*sh,0,255);im[~D_]=im[~D_]*.45+np.array([60,90,50]);im[dr<3.4]=(120,120,124);im[lb&~vu&D_]=(255,60,200);im[BATm]=(228,224,214);im[OB]=(40,90,170)
im=im.astype('u1');I_=Image.fromarray(np.transpose(im,(1,0,2))[::-1]).resize((NU*2,NV*2));d=ImageDraw.Draw(I_);p=lambda a,b:((a-U0)/E*2,(NV-(b-V0)/E)*2)
for q in PTS[b_]: a=p(u[tuple(q)],v[tuple(q)]);d.rectangle([a[0]-2,a[1]-2,a[0]+2,a[1]+2],fill=(230,30,30))
for a in range(-100,120,20): d.text(p(a,-91),str(a),fill=(255,255,0))
for a in range(-80,100,20): d.text(p(-117,a),str(a),fill=(255,255,0))
I_.save(A[2] if len(A)>2 else D+'plan.jpg',quality=86)
