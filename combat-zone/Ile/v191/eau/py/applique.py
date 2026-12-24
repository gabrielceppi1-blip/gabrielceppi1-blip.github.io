"""Puts the new ground in the data files of Montambre: hauteur_2.bin, placements_2.json (what stands there follows), sol_2.webp, ombre_2.webp, carte_2.webp. Same weights. Originals are read from Base files kept in avant/."""
import os,sys,shutil,json,math
from lire import *
from scipy import ndimage as nd
from PIL import ImageDraw
AV='/tmp/claude-0/s/676820219990/scratchpad/v191/eau/avant/'; os.makedirs(AV,exist_ok=True); FAB='/tmp/claude-0/s/676820219990/scratchpad/v17/carte2/fab/'
for n in('hauteur_2.bin','placements_2.json','sol_2.webp','ombre_2.webp','carte_2.webp','horizon_2.bin'):
    if not os.path.exists(AV+n): shutil.copy(F+n,AV+n)
OU=os.environ.get('OU',F); os.makedirs(OU,exist_ok=True)
def pose(n,ecrit): t=OU+'.'+n+'.tmp'; ecrit(t); os.replace(t,OU+n); print(n,os.path.getsize(AV+n),'->',os.path.getsize(OU+n))
S=lambda x,a,b:(lambda t:t*t*(3-2*t))(np.clip((x-a)/(b-a),0,1))
H=np.fromfile(AV+'hauteur_2.bin','<u2').reshape(N,N).astype(np.float64)/65535*160-16; G=np.load('sol_neuf.npy'); M=np.load('masques.npz'); d=M['d']; gorge=M['gorge']; plage=M['plage']; trou=M['trou']; D=G-H; quai=M['quai']
Zg,Xg=np.mgrid[-448:449,-448:449].astype(float)
def nuage(k,o=4,seed=1):
    g=np.random.default_rng(seed); a=0; w=0
    for i in range(o): n=min(k<<i,N); a=a+np.asarray(Image.fromarray(g.random((n,n),np.float32)).resize((N,N),Image.BICUBIC))/(1<<i); w+=1/(1<<i)
    return a/w
n1,n2,n3=nuage(50,4,51)-.5,nuage(120,3,52)-.5,nuage(18,3,53)-.5
Q=np.round((np.clip(G,-16,144)+16)/160*65535).astype('<u2'); G=Q.astype(float)/65535*160-16; pose('hauteur_2.bin',lambda t:Q.tofile(t))
at=lambda A,x,y:float(nd.map_coordinates(A,[[448-y],[x+448]],order=1,mode='nearest')[0])
# ---------- What stands on it ----------
P=json.load(open(AV+'placements_2.json')); I=P['inst']; FIXE=('quai','jetee','cargo','navire','chalutier','bateau_peche','balise','voie','digue','viaduc','tunnel','pile','parapet','grue','cabine_cable','shop','heliport'); bouge=ote=0; vus={}
VERT=('sapin','arbre_a','arbre_b','buisson')
for k in list(I):
    if k.startswith(FIXE) and not(k.startswith('bateau')): continue
    L=[]
    for q in I[k]:
        if max(abs(q[0]),abs(q[1]))>447.5: L.append(q); continue
        e=at(D,q[0],q[1]); g=at(G,q[0],q[1])
        if abs(e)>.03 and (abs(q[2]-at(H,q[0],q[1]))<1.6 or k.startswith(VERT+('rocher',))):
            if k.startswith('bateau') and g<0: L.append(q); continue
            if k.startswith(VERT) and g<.55: ote+=1; continue                                  # nothing grows in the wet sand
            q[2]=round(q[2]+e,3); bouge+=1; vus[k]=vus.get(k,0)+1
        L.append(q)
    I[k]=L
for k in('voie2_0','voie2_17'): I.pop(k,None)                                              # rails that lay under the open sky in the two shafts, behind the black wall of the tunnels
# ---------- The docks: three of them were buried in the cliff, their ends come out of the rock. Each goes to the nearest gentle bank: its foot on the beach, its head in deep water ----------
sm=nd.gaussian_filter(d,3.); ny_,nx_=np.gradient(sm); nl=np.hypot(nx_,ny_)+1e-9; nx_/=nl; ny_/=nl; quais_=[]
for q in I['jetee']:
    a=math.radians(q[3]); bouts=[at(G,q[0]-math.sin(a)*e,q[1]+math.cos(a)*e) for e in(-9,9)]; bien=min(bouts)<-1.4 and .1<max(bouts)<.9
    if bien: quais_.append((q[0],q[1])); continue
    best=None; r0,c0=int(448-q[1]),int(448+q[0])
    for i in range(max(12,r0-70),min(N-12,r0+71)):
        for j in range(max(12,c0-70),min(N-12,c0+71)):
            if not(abs(d[i,j])<.6) or M['fixe'][max(0,i-6):i+7,max(0,j-6):j+7].any(): continue
            ux,uy=nx_[i,j],-ny_[i,j]; X,Y=j-448-ux*6.6,448-i-uy*6.6; h=[at(G,X+ux*e,Y+uy*e) for e in(9,7.6,3,0,-5,-9,-12)]
            if not(.12<h[0]<.72 and h[2]<-.35 and h[3]<-.9 and h[5]<-1.7 and h[6]<-1.5): continue
            s_=math.hypot(X-q[0],Y-q[1])+(60 if any(math.hypot(X-x,Y-y)<45 for x,y in quais_) else 0)
            if best is None or s_<best[0]: best=(s_,X,Y,math.degrees(math.atan2(-ux,uy)),h)
    if best: print('jetee',[round(v) for v in q[:2]],'->',[round(v,1) for v in best[1:4]],'sol',[round(v,1) for v in best[4]]); q[0],q[1],q[3]=round(best[1],2),round(best[2],2),round(best[3],1)
    else: print('jetee sans place',q[:2])
    quais_.append((q[0],q[1]))
def sur_quai(x,y,m=1.2):
    for q in I['jetee']:
        a=math.radians(q[3]); u=(x-q[0])*math.cos(a)+(y-q[1])*math.sin(a); v=-(x-q[0])*math.sin(a)+(y-q[1])*math.cos(a)
        if abs(u)<1.5+m and abs(v)<9+m+1: return True
    return False
for k in list(I):
    if k.startswith(('sapin','arbre','buisson','rocher','barque','bois_mort','caisse','fut')):
        n=len(I[k]); I[k]=[q for q in I[k] if not sur_quai(q[0],q[1],.9 if k.startswith(('sapin','arbre')) else 1.5)]
        if len(I[k])<n: print('otes des pontons',k,n-len(I[k]))
# ---------- Beyond the edge: the first rings of the mountains outside join the new banks and the filled shafts, and the trees that stand on them ----------
import struct
hb=open(AV+'horizon_2.bin','rb').read(); RR,NN=struct.unpack('<HH',hb[:4]); lo,hi=struct.unpack('<ff',hb[4:12]); A_=np.frombuffer(hb[12:],dtype=[('x','<i2'),('y','<i2'),('h','<u2'),('s','u1'),('c','u1')]).reshape(RR,NN).copy()
hx,hy=A_['x']/16.,A_['y']/16.; hh=lo+A_['h']/65535*(hi-lo); mx=np.maximum(abs(hx),abs(hy)); kk=448/np.maximum(mx,448); bil=lambda Q,x,y:nd.map_coordinates(Q,[448-np.clip(y,-448,448),448+np.clip(x,-448,448)],order=1,mode='nearest')
fondu=lambda s:1-S(s,1,46); dh=bil(D,hx*kk,hy*kk)*fondu(mx-448); h2=hh+dh; h2[0]=bil(G,np.clip(hx[0],-447,447),np.clip(hy[0],-447,447))-2.2; e1=[bil(G,np.clip(hx[1]*f,-448,448),np.clip(hy[1]*f,-448,448)) for f in(1,.9985)]; h2[1]=np.minimum(*e1)-.25
# the south coast was cut with a knife along the edge (land at 20 to 45 m, the sea 4 m further): the mountain now goes down to the water by itself
s_=mx-448; Bb=bil(G,hx*kk,hy*kk); nz=nuage(30,3,61); ns=.72+.62*bil(nz,(hx*.37+hy*.11)%400,(hy*.37-hx*.13)%400)*1.0; pied=Bb-np.maximum(s_,0)*ns; pied=np.where(pied<4,4*np.exp(np.clip((pied-4)/4,-9,0))-1.6*(pied<-6),pied); avant_=h2.copy(); r_=np.arange(RR)[:,None]>=2; h2=np.where(r_&(Bb>1)&(s_<75),np.maximum(h2,np.where(pied>.4,pied,-99)),h2); h2=np.where(r_&(s_<60)&(Bb>0),np.minimum(h2,np.maximum(Bb,0)+1+s_*1.75),h2); print('cote coupee au couteau: points releves',int((h2-avant_>.5).sum()),'jusqu a',round(float((h2-avant_).max()),1),'m')
A_['h']=np.round((np.clip(h2,lo,hi)-lo)/(hi-lo)*65535).astype('<u2'); pose('horizon_2.bin',lambda t:open(t,'wb').write(hb[:12]+A_.tobytes())); print('horizon: points qui bougent',int((abs(h2-hh)>.1).sum()),'ecart max',round(float(abs(h2-hh)[2:].max()),1)); dehors=0
for k in('sapin','arbre_a','arbre_b'):
    for q in I[k]:
        m_=max(abs(q[0]),abs(q[1]))
        if m_>447.5:
            e=at(D,q[0]*448/m_,q[1]*448/m_)*float(fondu(m_-448))
            if abs(e)>.05: q[2]=round(q[2]+e,2); dehors+=1
print('arbres dehors',dehors)
Rr=random.Random(19) if 'random' in globals() else __import__('random').Random(19); ou=np.argwhere((h2[2:14]-avant_[2:14])>3); poses=[]
for _ in range(1600):
    if len(poses)>=120: break
    r,i=ou[Rr.randrange(len(ou))]; r+=2; j=(i+1)%NN; u,v=Rr.random(),Rr.random(); u,v=(u,v) if u+v<1 else (1-u,1-v); pt=[(Q[r,i]*(1-u-v)+Q[r+1,i]*u+Q[r,j]*v) for Q in(hx,hy,h2)]
    if pt[2]<4 or max(abs(pt[0]),abs(pt[1]))<449 or any((a-pt[0])**2+(b-pt[1])**2<22 for a,b in poses): continue
    poses.append((pt[0],pt[1])); k='sapin' if Rr.random()<.62 else Rr.choice(('arbre_a','arbre_b')); I[k].append([round(float(pt[0]),2),round(float(pt[1]),2),round(float(pt[2])-.3,2),round(Rr.random()*360,1),round(Rr.uniform(.9,1.4),2),Rr.randrange(4)])
print('arbres sur la nouvelle cote du sud',len(poses))
# the forest closes over the two shafts, bushes and stones on the new banks
import random; R=random.Random(7); pris=[(q[0],q[1]) for k in('sapin','arbre_a','arbre_b') for q in I[k]]; ar=np.array(pris); gy,gx=np.gradient(G); pente=np.hypot(gx,gy); plus=0
c=np.argwhere(trou&(pente<1.05)); R.shuffle(c_:=c.tolist()); new=[]
for a,b in c_:
    x,y=b-448+R.random()-.5,448-a+R.random()-.5
    if max(abs(x),abs(y))>444 or np.hypot(ar[:,0]-x,ar[:,1]-y).min()<4.4 or any(math.hypot(x-p,y-q)<4.4 for p,q in new): continue
    new.append((x,y)); h=at(G,x,y); I['sapin'].append([round(x,2),round(y,2),round(h-.25,2),round(R.random()*360,1),round(R.uniform(.9,1.45),2),8 if h>74 else R.randrange(4)]); plus+=1
    if plus>=130: break
print('objets qui suivent le sol',bouge,vus,'| plantes dans l eau otees',ote,'| sapins sur les puits',plus)
# water-worn stones along the banks, here and there
np_=0; e=np.argwhere((d>.2)&(d<2.6)&~M['fixe']&(abs(Xg)<432)&(abs(Zg)<432)&(np.abs(D)>.12)); R.shuffle(e_:=e.tolist()); mis=[]
for a,b in e_:
    x,y=b-448+R.random()-.5,448-a+R.random()-.5; g=float(gorge[a,b]); 
    if n3[a,b]<.02-.10*g or sur_quai(x,y,1.5) or any(math.hypot(x-p,y-q)<(5 if g>.3 else 8) for p,q in mis): continue
    k='rocher_%d'%R.randrange(4); s=round(R.uniform(.28,.62)*(1+.35*g),2); mis.append((x,y)); I[k].append([round(x,2),round(y,2),round(at(G,x,y)-.12*s,3),round(R.random()*360,1),s,R.randrange(4)]); np_+=1
    if np_>=150: break
print('pierres sur les rives',np_)
pose('placements_2.json',lambda t:json.dump(P,open(t,'w'),separators=(',',':'),ensure_ascii=False))
# ---------- What the ground is made of: sand and stones by the water, rock only where it is steep, snow on the heights ----------
K=np.load(FAB+'kinds.npz'); K={k:K[k].astype(float) for k in K.files}; w=nd.gaussian_filter(S(np.abs(D),.10,.45),1.0); w=np.where(d<-1,0,w); s=pente
rive=S(d+n1*3+n2*1.5,plage*1.05+.6,plage*.45); rock=S(s+n1*.45+n2*.25,.70,.98)*S(d,.6,3); scree=S(s+n1*.4,.42,.70)*(1-rock); bas=S(G+n2*.5,1.25,.55)*S(s,.62,.36)
sand=rive*(1-.75*gorge)*(1-rock)*bas; dirt=np.maximum(np.maximum(rive*gorge*.95,scree*.62),S(n1+n3*.6,.20,.36)*.45*(1-trou*.7)); y_=-Zg; line=63-20*S(y_,140,330)+4*S(Xg,60,330); snow=S((G-line)/9+n3*2.6+n1*.8,-.2,.75)*S(s,1.55,.95)*S(G,30,40)
new=dict(rock=rock,sand=sand,dirt=dirt,snow=snow,or_=K['or_']); K0={k:v.copy() for k,v in K.items()}
for k in new: K[k]=K[k]*(1-w)+new[k]*w
sp=np.clip(np.dstack([K['dirt']*(1-K['snow']),np.maximum(K['sand']*(1-K['snow']),S(K['snow'],.3,.65)),K['rock']*(1-K['snow']*.85)]),0,1); big=lambda A,m=Image.BICUBIC:Image.fromarray((np.clip(A,0,1)*255).astype(np.uint8)).resize((2*N,2*N),m)
a0=np.asarray(Image.open(AV+'sol_2.webp').convert('RGB')).astype(float); a1=np.asarray(big(sp)).astype(float); wb=np.asarray(big(S(w,.02,.35)))[...,None]/255.
pose('sol_2.webp',lambda t:Image.fromarray((a0*(1-wb)+a1*wb).round().clip(0,255).astype(np.uint8)).save(t,'WEBP',quality=91,method=4))
o=np.asarray(Image.open(AV+'ombre_2.webp').convert('RGB')).astype(float); sb=np.asarray(big(K['snow'])).astype(float); wt=np.asarray(big(np.where(trou|(G>30),S(w,.02,.35),0))).astype(float)/255.; o[...,2]=o[...,2]*(1-wt)+sb*wt
t_=Image.new('L',(2*N,2*N),255); dr=ImageDraw.Draw(t_)
for x,y in new_ if (new_:=[q[:2] for q in I['sapin'][-plus:]]) else []: X,Y=(x+448.5)*2,(448.5-y)*2; dr.ellipse([X-9,Y-9,X+9,Y+9],fill=130)
from PIL import ImageFilter; o[...,0]*=np.asarray(t_.filter(ImageFilter.GaussianBlur(3.5)))/255.
pose('ombre_2.webp',lambda t:Image.fromarray(o.round().clip(0,255).astype(np.uint8)).save(t,'WEBP',quality=87,method=4))
# ---------- The map seen from above: only where the ground has changed ----------
sys.path.insert(0,'/tmp/claude-0/s/676820219990/scratchpad/v17/carte2/neuf'); from apercu_2 import paint,shade,cast
def dessin(H,K): c,wa=paint(H,K); L=np.where(wa,1,.56+.66*shade(H,z=1.15)-.26*cast(H))[...,None]; return (c*L*1.08).clip(0,255)
c1=Image.fromarray(dessin(G,K).astype(np.uint8)).resize((2048,2048),Image.LANCZOS); dr=ImageDraw.Draw(c1); q_=2048/897; T=lambda x,y:((x+448.5)*q_,(448.5-y)*q_)
wm=nd.gaussian_filter(nd.binary_dilation(np.abs(D)>.25,iterations=2).astype(float),1.); br=np.zeros((N,N),bool)
for r,f in zip(P['routes'],P['ponts']):
    for i in range(len(r)-1):
        if f and (f[i] or f[i+1]):
            for u in np.linspace(0,1,8): br[int(round(448-(r[i][1]+(r[i+1][1]-r[i][1])*u))),int(round(448+r[i][0]+(r[i+1][0]-r[i][0])*u))]=1
br=nd.distance_transform_edt(~br)<4.6; vx,vy,_,va=P['inst']['viaduc'][0][:4]; ca,sa=math.cos(math.radians(va)),math.sin(math.radians(va)); u_=(Xg-vx)*ca+(-Zg-vy)*sa; v_=-(Xg-vx)*sa+(-Zg-vy)*ca; br|=(abs(u_)<69)&(abs(v_)<5); br|=quai|((Xg>88)&(Xg<208)&(Zg>256)&(Zg<322)); wm=np.where(M['fixe']|br,0,wm); zone=nd.binary_dilation(wm>.1,iterations=4)
for k in('sapin','arbre_a','arbre_b'):
    for x,y,z,a,sc,t in I[k]:
        i,j=int(round(448-y)),int(round(x+448))
        if not(0<=i<N and 0<=j<N) or not zone[i,j]: continue
        X,Y=T(x,y); r=(4.6 if k=='sapin' else 5.2)*sc; g=(44,66,38) if k=='sapin' else((186,128,36),(184,98,32),(150,62,30),(190,150,48),(122,116,46),0,0,0,(150,160,158))[t]; dr.ellipse([X-r+2.4,Y-r-1.2+2.4,X+r+2.4,Y+r+2.4],fill=tuple(int(v*.42) for v in g)); dr.ellipse([X-r,Y-r,X+r,Y+r],fill=g)
for q in json.load(open(FAB+'terrain.json'))['paths']: dr.line([T(*v[:2]) for v in q],fill=(168,134,92),width=5,joint='curve')
g_=P['grues']; dr.line([T(*g_[0][:2]),T(*g_[1][:2])],fill=(250,210,60),width=4)
for i in range(2,len(g_),2): dr.line([T(*g_[i]['croc'][:2]),T(*g_[i+1]['croc'][:2])],fill=(250,210,60),width=4)
c1=np.asarray(c1.resize((1024,1024),Image.LANCZOS)).astype(float); c0=np.asarray(Image.open(AV+'carte_2.webp').convert('RGB')).astype(float); wc=np.asarray(Image.fromarray((wm*255).clip(0,255).astype(np.uint8)).resize((1024,1024),Image.BICUBIC))[...,None]/255.
# the wires, roads and marks drawn over it stay: where the old picture has a strong yellow or a grey road line
v=c0; jaune=(v[...,0]>205)&(v[...,1]>165)&(v[...,2]<120); wc=wc*(1-nd.gaussian_filter(nd.binary_dilation(jaune).astype(float),.6))[...,None]
c2=(c0*(1-wc)+c1*wc).round().clip(0,255).astype(np.uint8); pose('carte_2.webp',lambda t:Image.fromarray(c2).save(t,'WEBP',quality=87,method=5)); Image.fromarray(c2).save('../vues/carte_neuve.jpg',quality=90)
np.savez('kinds_neuf.npz',**{k:v.astype(np.float32) for k,v in K.items()})
