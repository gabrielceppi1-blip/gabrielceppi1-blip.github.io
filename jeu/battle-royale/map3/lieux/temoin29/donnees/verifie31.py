"""Grille 3D des collisions du quartier : ou l'on marche, abris, lignes de tir, points des bots."""
import json,sys,numpy as np,collections,math
D='/tmp/claude-0/s/676820219990/scratchpad/equipes/temoin29/';sys.path.insert(0,D+'donnees')
import plan31 as PL,terrain31 as TE,os
C=json.load(open(D+'pret/m2_carte.json'));f=D+'pret/m2_sol.avant.bin.gz';H,S=TE.lis(f if os.path.exists(f) else D+'pret/m2_sol.bin.gz',C);TE.refait(H,S)
U0,V0,Z0,E=-60.,-52.,3.,.25;NU,NV,NZ=472,420,100;V=np.zeros((NU,NV,NZ),bool)
uu=U0+(np.arange(NU)+.5)*E;vv=V0+(np.arange(NV)+.5)*E;G=np.zeros((NU,NV))
for a in range(NU): x,y=PL.W(uu[a],vv);i,j=768-y,x+768;ia,ja=i.astype(int),j.astype(int);p,q=i-ia,j-ja;G[a]=(H[ia,ja]*(1-p)+H[ia+1,ja]*p)*(1-q)+(H[ia,ja+1]*(1-p)+H[ia+1,ja+1]*p)*q
VS=V.copy();mem={}
def col(n):
    if n not in mem:
        k='tf_kit' if os.path.exists(D+'pret/tf_kit.json') and n in KIT else n;b=open(D+'pret/'+k+'.bin','rb').read();c=(KIT[n] if k=='tf_kit' else json.load(open(D+'pret/'+k+'.json'))['assets'][n])['col'];T=np.frombuffer(b,'<f4',c['n']*9,c['p']).reshape(-1,3,3).astype(float);O=[]
        for t in T:
            a=max(np.linalg.norm(t[1]-t[0]),np.linalg.norm(t[2]-t[0]),np.linalg.norm(t[2]-t[1]));m=int(a/.16)+2;i,j=np.meshgrid(np.arange(m+1),np.arange(m+1));w=(i+j)<=m;i,j=i[w]/m,j[w]/m;O.append(t[0]+i[:,None]*(t[1]-t[0])+j[:,None]*(t[2]-t[0]))
        mem[n]=np.concatenate(O) if O else np.zeros((0,3))
    return mem[n]
KIT=json.load(open(D+'pret/tf_kit.json'))['assets']
for n,u,v,z,a in PL.BAT+PL.INST:
    g=math.radians(a);c,s=math.cos(g),math.sin(g);Q=col(n)@np.array([[c,s,0],[-s,c,0],[0,0,1]])+np.array([u,v,z]);I=np.floor((Q-[U0,V0,Z0])/E).astype(int);w=((I>=0)&(I<[NU,NV,NZ])).all(1);V[tuple(I[w].T)]=True;n!='tf_grillage' and VS.__setitem__(tuple(I[w].T),True)
for n,u,v,z,a in PL.EXT:
    l,w_,h_=next(PL.DIM[k] for k in PL.DIM if n.startswith(k));g=math.radians(a);x,y,s=np.meshgrid(np.arange(-l/2,l/2+.01,.12),np.arange(-w_/2,w_/2+.01,.12),np.arange(0,h_,.2));Q=np.stack([x.ravel()*math.cos(g)-y.ravel()*math.sin(g)+u,x.ravel()*math.sin(g)+y.ravel()*math.cos(g)+v,s.ravel()+z],1);I=np.floor((Q-[U0,V0,Z0])/E).astype(int);w=((I>=0)&(I<[NU,NV,NZ])).all(1);V[tuple(I[w].T)]=True;VS[tuple(I[w].T)]=True
gz=np.floor((G-Z0)/E).astype(int);zz=np.arange(NZ)[None,None];V|=zz<gz[...,None];VS|=zz<gz[...,None]
# libre : un corps de 0.5 m de large, de 0.5 a 1.7 m au-dessus du pied
cor=V.copy()
for d in((1,0),(-1,0),(0,1),(0,-1)): cor|=np.roll(V,d,(0,1))
cs=np.cumsum(np.concatenate([np.zeros((NU,NV,1),int),cor],2),2)
def libre(i,j,k): return k+8<NZ and cs[i,j,k+8]-cs[i,j,k+3]==0
def pied(i,j,k):
    for q in range(min(k+2,NZ-9),max(0,k-4),-1):
        if V[i,j,q-1] and not V[i,j,q]: return q if libre(i,j,q) else None
    return None
def va(dep,lim=None):
    vu={dep:0};F=collections.deque([dep])
    while F:
        i,j,k=F.popleft();c=vu[(i,j,k)]
        if lim and c>lim: continue
        for a,b in((1,0),(-1,0),(0,1),(0,-1)):
            x,y=i+a,j+b
            if 2<x<NU-3 and 2<y<NV-3:
                q=pied(x,y,k)
                if q is not None and (x,y,q) not in vu: vu[(x,y,q)]=c+1;F.append((x,y,q))
    return vu
cel=lambda u,v,z:(int((u-U0)/E),int((v-V0)/E),int(round((z-Z0)/E)))
i,j,_=cel(-8,2.,0);dep=(i,j,gz[i,j]);vu=va(dep);P=np.array(list(vu));dq=np.zeros((NU,NV),bool)
for a,b,c,d,z in PL.PADS: dq|=((uu>a)&(uu<b))[:,None]&((vv>c)&(vv<d))[None]
print('cases atteintes',len(P),'surface',round(len(P)*E*E),'m2')
niv=P[:,2]*E+Z0-G[P[:,0],P[:,1]];pads=[('cour nord',0),('terrasse',1),('cour ouest',2),('quai',3),('conteneurs',4)]
for n,k in pads: a,b,c,d,z=PL.PADS[k];m=(uu[P[:,0]]>a)&(uu[P[:,0]]<b)&(vv[P[:,1]]>c)&(vv[P[:,1]]<d);h=P[m,2]*E+Z0-z;print(' ',n,'sol',round((h<.6).sum()*E*E),'m2, au-dessus',round((h>1.8).sum()*E*E),'m2')
for nom,u,v,z in(('mezzanine A',-3+14-6,30-1,PL.ZT),('dalle',11,0,PL.ZT),('galerie B',-44,-20,PL.ZD+2.76),('etage atelier',-38,14.5,PL.ZB+3.5),('toit atelier',-41,16,PL.ZB+6.9),('hangar A',12,18,PL.ZA+.1),('hangar B',-30,-24,PL.ZD+.1),('conteneur traversant',17.6,-21.6,PL.ZC+.17),('toits conteneurs est',29,-22,PL.ZC+2.59),('conteneur en hauteur',17.6,-21.6,PL.ZC+2.59+.17),('toit conteneur centre',9.6,-22,PL.ZC+2.59),('toit conteneur quai',-3.4,-14.8,PL.ZC+2.59),('toit conteneur sud-ouest',.4,-29.4,PL.ZC+2.59)):
    a,b,c=cel(u,v,z);print('  ',nom,'OUI' if any((x,y,q) in vu for x in range(a-4,a+5) for y in range(b-4,b+5) for q in range(c-2,c+3)) else 'NON')
for q in PL.COFFRES: a,b,c=cel(*q[:3]);t=[(x,y,k) for x in range(a-5,a+6) for y in range(b-5,b+6) for k in range(c-2,c+3) if (x,y,k) in vu];print('coffre',q[:3],'ok' if t else 'INACCESSIBLE','libre' if not V[a,b,c+1:c+3].any() else 'DANS UN OBJET')
# abris : un obstacle d'au moins 0.9 m a hauteur de torse, distance ; lignes de tir a 1.5 m
sl=P[(dq[P[:,0],P[:,1]])&(niv<1.)];r=np.random.default_rng(1);R=sl[r.choice(len(sl),900,replace=False)];ang=np.arange(0,6.2831,6.2831/72);ab=[];lo=[];pire=[]
for i,j,k in R:
    dm=99;best=0
    for a in ang:
        t=np.arange(2,260);x=(i+t*math.cos(a)).astype(int);y=(j+t*math.sin(a)).astype(int);w=(x>=0)&(x<NU)&(y>=0)&(y<NV);x,y=x[w],y[w];h=V[x,y,k+3]&(x>0);q=np.argmax(h) if h.any() else 999;dm=min(dm,(q+2)*E) if q<999 else dm
        h=VS[x,y,k+6];q=np.argmax(h) if h.any() else len(x);m=np.nonzero((np.abs(gz[x[:q],y[:q]]-k)<=4)&(dq[x[:q],y[:q]]|(TE.droute(uu[x[:q]],vv[y[:q]])<5)))[0];q=m[-1] if len(m) else 0;best=max(best,(q+2)*E)
        if (q+2)*E>45: pire.append((round((q+2)*E),round(uu[i]),round(vv[j]),round(math.degrees(a))))
    ab.append(dm);lo.append(best)
ab,lo=np.array(ab),np.array(lo);print('abri : moyenne',ab.mean().round(1),'max',ab.max(),'| plus longue vue : mediane',np.median(lo),'max',lo.max(),'part > 45 m',round(float((lo>45).mean()),3));pire.sort(reverse=True);print(pire[:14]);b=np.argsort(-ab)[:8];print('loin de tout',[(round(uu[R[q][0]]),round(vv[R[q][1]]),ab[q]) for q in b])
if 'bots' in sys.argv:
    M=[p for p in vu if dq[p[0],p[1]]];r.shuffle(M);L=[];occ={}
    for p in M:
        z=p[2]*E+Z0
        if p[2]+9<NZ and cs[max(0,p[0]-1),p[1],p[2]+7]-cs[max(0,p[0]-1),p[1],p[2]+3]==0 and cs[p[0]+1,p[1],p[2]+7]-cs[p[0]+1,p[1],p[2]+3]==0 and all(not((q[0]-p[0])**2+(q[1]-p[1])**2<(5.2/E)**2 and abs(q[2]-p[2])<7) for q in L): L.append(p)
    li=[]
    for a,p in enumerate(L):
        v=va(p,9.5/E)
        li+=[[a,b] for b in range(a+1,len(L)) if L[b] in v]
    json.dump(dict(points=[[round(float(c),2) for c in PL.W(uu[p[0]],vv[p[1]])]+[round(p[2]*E+Z0,2),2] for p in L],liens=li),open(D+'donnees/bots31.json','w'));print('bots',len(L),'points',len(li),'liens')
