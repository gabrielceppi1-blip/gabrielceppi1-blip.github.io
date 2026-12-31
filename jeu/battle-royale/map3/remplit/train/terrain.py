"""terrain.py : taille(HF,W,H1,...) : deblai, remblai, tetes de tunnel et abords des gares de la ligne RAIL, sur le terrain fini (apres montagnes et foret). Talus 1,5 pour 1. Ecrit trous.json (cases ouvertes aux tetes)."""
import json,numpy as np
from scipy.spatial import cKDTree
from scipy.ndimage import gaussian_filter,map_coordinates,uniform_filter1d,minimum_filter1d
T='/tmp/claude-0/s/676820219990/scratchpad/equipes/train/';R_,N=1280,2561;P_=.667;PLAT=3.9
def proj(P,q,dmax=60):
    """pour chaque point : distance laterale, metre le long (au dela des bouts : distance au bout)"""
    k=cKDTree(P);d,i=k.query(q,distance_upper_bound=dmax);ok=np.isfinite(d);i=np.where(ok,i,0);D=np.gradient(P,axis=0);D/=np.hypot(*D.T)[:,None];v=q-P[i];a=(v*D[i]).sum(1);u=v[:,0]*-D[i,1]+v[:,1]*D[i,0];s=i+np.clip(a,-1,1);bout=(i==0)&(a<0)|(i==len(P)-1)&(a>0);return ok,np.where(bout,np.hypot(u,a),np.abs(u))*np.where(u<0,-1,1),np.clip(s,0,len(P)-1),d
def taille(HF,W,eau,pieds,parle=print):
    import sys;sys.path.insert(0,T+'../remplit/gares4');import terrasses4 as T4;GA=T4.GARES
    w=W[0];assert w['nom']=='RAIL';P=np.array(w['P'])*[1,-1];h=np.array(w['h']);f=np.array(list(w['f']));n=len(P)
    a0,a1=int(np.floor(R_-P[:,1].max()-50)),int(np.ceil(R_-P[:,1].min()+50));b0,b1=int(P[:,0].min()+R_-50),int(P[:,0].max()+R_+50);I,J=np.mgrid[a0:a1,b0:b1];q=np.c_[J.ravel()-R_,R_-I.ravel()].astype(float);ok,u,s,_=proj(P,q);I,J,u,s,q=I.ravel()[ok],J.ravel()[ok],u[ok],s[ok],q[ok];cote=u>0;u=np.abs(u)
    k=np.round(s).astype(int);bed=np.interp(s,np.arange(n),h)-.33;fk=f[k];H=HF[I,J].astype('f8');av=H.copy()
    pl=np.full(n,PLAT)
    e=u-pl[k];ou=fk=='0'
    # les autres voies : leur bande garde sa hauteur la ou elles touchent la ligne, et leur talus passe avant le deblai
    rl=np.full(len(u),-1e9);ban=np.zeros(len(u),bool)
    for v in W[1:]:
        if v['rail']: continue
        Q=np.array(v['P'])*[1,-1];fv=np.array(list(v['f']))
        if cKDTree(P).query(Q)[0].min()>60: continue
        o,d,t,_=proj(Q,q,30);d=np.abs(d);t=np.round(t).astype(int);o&=fv[t]=='0';er=d-(v['l']/2+1.7);z=np.array(v['h'])[t]-.05;ban|=o&(er<=0);rl=np.where(o,np.maximum(rl,np.where(er<=0,z,z-P_*er*er/(np.maximum(er,0)+.8))),rl)
    lo=bed-P_*e**2/(np.maximum(e,0)+.8);hi=np.where(e<1.7,bed-.3*np.sin(np.pi*np.clip(e/1.7,0,1)),bed+P_*(e-1.7));sale=(eau[I,J]>H+.05)
    # un batiment ou une route trop pres pour le talus : mur de soutenement au pied, talus au-dessus
    D=np.gradient(P,axis=0);D/=np.hypot(*D.T)[:,None];M=np.c_[-D[:,1],D[:,0]];murs=[];hw2=np.zeros(len(u));hl=np.full(len(u),1.35);hb=np.zeros(len(u));lis=lambda Q:map_coordinates(HF,[R_-Q[:,1],Q[:,0]+R_],order=1)
    for c in(1,-1):
        g=ou&(cote==(c>0))&(e>.9)&(u<32)&(ban|pieds[I,J]);w1=np.zeros(n);np.maximum.at(w1,k[g],(H-(bed+P_*(e-1.5)))[g]);w1[w1<.5]=0;w1=np.max([np.r_[w1[j:],np.zeros(j)]-max(0,j-2)*.25 for j in range(30)]+[np.r_[np.zeros(j),w1[:n-j]]-max(0,j-2)*.25 for j in range(1,30)],0)
        w1=np.minimum(w1,lis(P+M*(c*(pl+1.5))[:,None])-(h-.33)).clip(0);w1[f!='0']=0
        for g in GA.values():      # le cote du quai : la cour de la gare (terrasses4.py) remplace le mur
            if g[0]==c: w1[g[1]-13:g[2]+14]=0
        # la dalle couvre toute la bande ou la trame (1 m) passe du pied au sommet, sinon dents de scie : 1,41 m de part et d'autre du seuil ; etroite la ou un batiment ou une route touche
        bl=np.zeros(n,bool);bl[k[ou&(cote==(c>0))&(e>1)&(e<3.2)&(ban|pieds[I,J])]]=1;lr=np.where(np.convolve(bl,np.ones(7),'same')>0,1.35,2.6)
        v=w1>=.5;ed=np.flatnonzero(np.diff(np.r_[0,v.astype(int),0]))
        w1[~v]=0
        for a,b in zip(ed[::2],ed[1::2]):
            if b-a<5: w1[a:b]=0;continue
            t_=uniform_filter1d(w1[a:b]+h[a:b],7,mode='nearest');w1[a:b]=t_-h[a:b];pi_=t_-.33;pi_=np.repeat([pi_[x:x+3].min() for x in range(0,b-a,2)],2)[:b-a]      # le dessus monte en pente douce ; la pierre, par blocs de 2 m, reste dessous
            murs.append(dict(c=c,a=int(a),b=int(b),u=[round(float(x),2) for x in pl[a:b]],z=[round(float(x),2) for x in w1[a:b]+h[a:b]-.33],p=[round(float(x),2) for x in pi_],l=lr[a:b].tolist()))
        m=cote==(c>0);hw2[m]=w1[k[m]];wb=minimum_filter1d(np.where(w1>0,w1,99),3);hb[m]=wb[k[m]];hl[m]=lr[k[m]]
    json.dump(murs,open(T+'murs.json','w'));parle('   train : murs de soutenement',[(m['a'],m['b'],round(float(max(z-h[m['a']+i]+.33 for i,z in enumerate(m['z']))),1)) for m in murs])
    # ligne ouverte
    haut_=rl-bed>3      # une route qui passe par-dessus : sa bande ne retient pas la terre entre les murs
    m=ou&(e>0)&(~ban|(e<=.9)&haut_)&~pieds[I,J]&~sale;hi=np.where(hw2>0,bed+np.where(e>np.where(hl>2,1.15,.9),np.where(e<2.2,hb-.08,hw2)+np.where(hl>2,np.clip(np.minimum(P_*(e-1.2),e-2.9),0,None),P_*np.maximum(0,e-1.2)),0),np.maximum(hi,rl));hi=np.where((hw2>0)&(e>2.4),np.maximum(hi,rl),hi);H[m]=np.clip(H[m],lo[m],hi[m]);der=m&(hw2>0)&(e>np.where(hl>2,1.15,.9))&(e<8);H[der]=np.maximum(H[der],(bed+np.where(e<2.2,hb-.08,hw2-P_*np.maximum(0,e-2.9)))[der]);p=ou&(e<=0)&(~ban|haut_)&~(pieds[I,J]&(H<bed-1.2));H[p]=bed[p]      # une fosse batie sous la voie (GARE-MINUIT) reste ouverte
    # tunnels : le sol reste, sauf la tete (mur + ailes de 1 pour 1,5) et 6,9 m de terre au moins sur les rails
    trous=[];tetes=[]
    for a,b in w['tunnels']:
        t=(fk=='2')&(s>=a)&(s<=b);d=np.minimum(s-a,b-s);co=np.maximum(P_*(np.hypot(np.maximum(0,u-5.6),d))-.33,7.1-P_*np.maximum(0,u-5)+P_*d);t2=t&~ban&~pieds[I,J];H[t2]=np.minimum(H[t2],(bed+.33+co)[t2]);cou=bed+.33+6.9-P_*np.maximum(0,u-4.6);H[t2]=np.maximum(H[t2],cou[t2])
        bas=t&(d<1.6)&(u<3.7);H[bas]=bed[bas]
        for c,se in((a,1),(b,-1)): tetes.append((c,se))
    HN=HF.copy();HN[I,J]=H
    # la crete des talus s'arrondit
    G=gaussian_filter(HN,1.1);cr=ou&(e>2.2+1.5*(hw2>0))&(np.abs(H-av)<1.2)&(np.minimum(np.abs(av-lo),np.abs(av-hi))<1.2)&~ban&~pieds[I,J]&~sale;HN[I[cr],J[cr]]=G[I[cr],J[cr]]
    # cases ouvertes : celles qui montent du fond au toit, dans la voute
    for c,se in tetes:
        D=(P[min(c+2,n-1)]-P[c-2])/np.hypot(*(P[min(c+2,n-1)]-P[c-2]))*se
        for i in range(int(R_-P[c,1])-9,int(R_-P[c,1])+10):
            for j in range(int(P[c,0]+R_)-9,int(P[c,0]+R_)+10):
                x=np.array([j+.5-R_,R_-i-.5])-P[c];d,l=x@D,abs(x[0]*D[1]-x[1]*D[0]);z=HN[i:i+2,j:j+2]
                if -.4<d<4.5 and l<4.6 and z.max()-h[c]>.9: trous.append(int(i*N+j))
    json.dump(sorted(set(trous)),open(T+'trous.json','w'));E=HN-HF;m=np.abs(E)>.02;q=pieds&m;parle('   train : terrain repris',int(m.sum()),'m2, deblai',int(-E[E<0].sum()),'m3, remblai',int(E[E>0].sum()),'m3, plus creux',round(float(E.min()),1),'plus haut',round(float(E.max()),1),'; pieds de batiment changes',int(q.sum()),'; eau comblee',int((m&(eau>HF+.05)).sum()),'m2 ; cases ouvertes',len(set(trous)))
    HF[:]=T4.terrasse(HN,W);p=cKDTree(P).query(np.c_[J-R_,R_-I])[0]<1.6;g=np.abs(HF-HN);parle('   train : cours des gares',int((g>.02).sum()),'m2 ; sous les rails, ecart au plus',round(float(g[I[p],J[p]].max()),3),'m');return HF
def murs(P,C,W):
    """les murs de murs.json : la pierre et son solide (C['soutiens'], soutiens29.js), la dalle qui les coiffe, un garde-corps"""
    import bords,math;w=W[0];A=np.array(w['P'])*[1,-1];D=np.gradient(A,axis=0);D/=np.hypot(*D.T)[:,None];M=np.c_[-D[:,1],D[:,0]];J,B=bords.lis(P);S=C.setdefault('soutiens',[]);h=np.array(w['h']);G=[];LI=[]
    for m in json.load(open(T+'murs.json')):
        K=np.arange(m['a'],m['b']);z=np.array(m['z'])+.05;o=np.array(m['u']);LI.append(dict(li=np.concatenate([A[K]+M[K]*(m['c']*(o-.5))[:,None],A[K]+D[K]*.5+M[K]*(m['c']*(o-.5))[:,None]])))      # percees.py : ce bord n'est pas « en l'air »
        for i in range(len(K)-1):
            a,b=(i,i+1) if m['c']>0 else (i+1,i);p,q=[A[K[j]]+M[K[j]]*m['c']*(o[j]-.4) for j in(a,b)];S.append([*p.round(3).tolist(),*q.round(3).tolist(),round(m['p'][i]+.05,2),round(float(h[K[a]]-.8),2),round(float(h[K[b]]-.8),2)])
        V=np.concatenate([np.c_[A[K]+M[K]*(m['c']*(o+d))[:,None],z+.02] for d in(-.5,np.array(m['l']))]);L=len(K);I=[]
        for i in range(L-1): I+=[(i,L+i,L+i+1),(i,L+i+1,i+1)] if m['c']<0 else [(i,L+i+1,L+i),(i,i+1,L+i+1)]
        X=np.zeros((len(V),10));X[:,1]=127;X[:,4]=V[:,0]*.5;X[:,5]=V[:,1]*.5;X[:,6:9]=[900,100,9900]
        s=np.r_[m['p'][0],np.minimum(m['p'][:-1],m['p'][1:])]-.05;V=np.concatenate([V,V[:L],np.c_[V[:L,:2],s]]);X=np.concatenate([X,X[:L],X[:L]]);X[2*L:,:3]=np.tile(np.c_[M[K][:,0],0*o,-M[K][:,1]]*-127*m['c'],(2,1));X[2*L:,4]=np.tile(K*.5,2);X[2*L:,5]=V[2*L:,2]*.5;I+=[t_ for i in range(L-1) for a,b,c,d in[(2*L+i,2*L+i+1,3*L+i+1,3*L+i)] for t_ in([(a,c,b),(a,d,c)] if m['c']>0 else [(a,b,c),(a,c,d)])]      # un bandeau devant la dalle, jusqu'a la pierre
        f={'n':'dalle paves','m':'sol_trottoir','lieu':'BORDS'};f['k']=int(math.floor((V[:,0].mean()+R_)/128)*100+math.floor((-V[:,1].mean()+R_)/128));J.append(bords.ferme(f,B,V,np.array(I),X))
        for i in range(4,L-4,9):
            if 1640<K[i]<1765: continue      # GARE-MINUIT : ses quais couvrent ces murs, le garde-corps sortait du quai
            x,y=A[K[i]]+M[K[i]]*m['c']*(o[i]+.9);G.append(['rp_glissiere',round(float(x),2),round(float(y),2),round(float(z[i]),2),round(math.degrees(math.atan2(*D[K[i]][::-1])),1)])
    bords.ecris(P,J,B);json.dump(G,open(T+'garde.json','w'));print('   train : murs',len(json.load(open(T+'murs.json'))),'; garde-corps',len(G));return LI
def controle(HF,W,pieds,eau):
    """marches a pied : le long de la voie et en travers ; hauteur libre des tunnels"""
    from scipy.ndimage import map_coordinates as mc
    w=W[0];P=np.array(w['P'])*[1,-1];h=np.array(w['h']);f=np.array(list(w['f']));D=np.gradient(P,axis=0);D/=np.hypot(*D.T)[:,None];M=np.c_[-D[:,1],D[:,0]];at=lambda q:mc(HF,[R_-q[:,1],q[:,0]+R_],order=1);o=f=='0'
    z=at(P)-h;print('axe : sol - z de la voie (ligne ouverte) mini',z[o].min().round(2),'maxi',z[o].max().round(2),'; tunnel, terre sur le rail mini',z[(f=='2')&(np.convolve(f=='2',np.ones(9),'same')>8)].min().round(2))
    U=np.arange(-26,26.1,.5);S=np.stack([at(P+M*u) for u in U],1);pe=np.abs(np.diff(S,axis=1))/.5;pe[~o]=0;b=pe>1.0;print('travers a plus de 45 degres :',int((b.sum(1)>0).sum()),'metres de voie, pire',pe.max().round(1),'; metres',[(int(x[0]),int(x[-1])) for x in np.split(np.flatnonzero(b.any(1)),np.flatnonzero(np.diff(np.flatnonzero(b.any(1)))>6)+1) if len(x)][:40])
if __name__=='__main__':      # terrain.py <pret> : controle du sol pose
    import sys;sys.path.insert(0,T+'../voies');import percees;C,H,_=percees.charge(sys.argv[1]);controle(H.astype('f8'),json.load(open(sys.argv[1]+'/m2_reseau.json'))['W'],None,None)
