import sys,json,math,numpy as np
from scipy import ndimage as nd
S='/tmp/claude-0/s/676820219990/scratchpad/equipes/';sys.path.insert(0,S+'remplit');import outil
X=outil.Map('essai/pret','essai/data');H=X.H;R=np.load('raster.npz');O=nd.binary_dilation(R['O'],iterations=1);B=R['B']
sol=lambda x,y:nd.map_coordinates(H,[1280-np.asarray(y),np.asarray(x)+1280],order=1)
ij=lambda x,y:(np.clip(((np.asarray(x)+685)*2).astype(int),0,3399),np.clip(((np.asarray(y)+780)*2).astype(int),0,3399))
eau=lambda x,y:X.E[np.clip(np.round(1280-np.asarray(y)).astype(int),0,2560),np.clip(np.round(np.asarray(x)+1280).astype(int),0,2560)]
def voie(x,y): d,k=X.TV.query(np.c_[np.ravel(x),np.ravel(y)]);return d-X.V[k,2]
OPT=[(s,uh,Lc,d) for s in(1,-1) for uh in(-15,-10,-5,0,5,10,15) for Lc in(0,4,8,12,16) for d in('u+','u-','v')]
def bouche(s,uh,Lc,d,De):
    n=math.ceil(De/.178);L=Lc+n*.28+1.2
    if d=='v': return (uh,s*(14.3+L)),(0,s),L,n
    e=1 if d=='u+' else -1;return (uh+e*(4+L),s*11),(e,0),L,n          # haut de l'escalier, sens de la montee
gu,gv=np.meshgrid(np.arange(-7.,4.6,.5),np.arange(-2.8,2.9,.5))        # le long de la montee (0 = derniere marche), en travers
def mouths(c,a,Zr,De0):
    ca,sa=math.cos(a),math.sin(a);W=lambda u,v:(c[0]+u*ca-v*sa,c[1]+u*sa+v*ca);r=[]
    for o in OPT:
        De=De0
        for _ in range(2):
            (u,v),(du,dv),L,n=bouche(*o,De);z=float(sol(*[[q] for q in W(u,v)])[0]);De=z-Zr-.9
        if not 4.8<De<10: continue
        (u,v),(du,dv),L,n=bouche(*o,De);x,y=W(u+gu*du-gv*dv,v+gu*dv+gv*du);h=sol(x,y)
        if h.max()-h.min()>1. or O[ij(x,y)].any() or (eau(x,y)>h).any(): continue
        w=voie(x,y)
        if w.min()<.3: continue
        # rien d'enterre au-dessus de l'escalier et du couloir : terrain assez haut
        r.append((L+max(0,w.min()-10)*.5+(h.max()-h.min())*18+(4 if d_=='x' else 0) if (d_:=o[3]) else 0,o,round(De,1),round(float(w.min()),1),[round(float(q),1) for q in W(u,v)],round(float(h.max()-h.min()),2)))
    return r
if __name__=='__main__':
    D={}
    for n,x,y,*_ in X.C['panneaux']: D.setdefault(n,[]).append((x,y))
    D={n:np.mean(v,0) for n,v in D.items()}
    PA=[p.split('/') for p in sys.argv[1].split(',')];pas=int(sys.argv[2]) if len(sys.argv)>2 else 12;K=np.arange(-60,61,pas);G=[(i,j) for i in K for j in K];tab=[]
    for A,B_ in PA:
        a0,b0=D[A],D[B_];best=[];memo={}
        for ga in G:
            for gb in G:
                a=a0+ga;b=b0+gb;d=math.hypot(*(b-a))
                if not 140<d<270: continue
                an=math.atan2(*(b-a)[::-1]);ca,sa=math.cos(an),math.sin(an);t=np.arange(-20,d+20.1,4.);h=[];lo=[]
                for v in(-6,-3,0,3,6): p=(a[0]+t*ca-v*sa,a[1]+t*sa+v*ca);h.append(sol(*p));lo.append(h[-1]+B[ij(*p)])
                h=np.array(h);st=(t<21)|(t>d-21);Zr=min(h[:,st].min()-6.3,h[:,~st].min()-5.8)
                if Zr<.8 or np.min(lo)<Zr+5.6: continue
                da=sol([a[0]],[a[1]])[0]-Zr;db=sol([b[0]],[b[1]])[0]-Zr
                if da>10 or db>10: continue
                x,y=a[0]+t*ca,a[1]+t*sa
                if (eau(x,y)>sol(x,y)).any(): continue
                best.append((da+db-(d-150)*.02,tuple(a),tuple(b),an,Zr,d))
        best.sort();ok=0
        for q in best[::max(1,len(best)//1500)]:
            _,a,b,an,Zr,d=q
            ma=mouths(a,an,Zr,6.5);
            if len({m[1][0] for m in ma})<2: continue
            mb=mouths(b,an,Zr,6.5)
            if len({m[1][0] for m in mb})<2: continue
            L=[min((m for m in M if m[1][0]==s),key=lambda m:m[0]) for M in(ma,mb) for s in(1,-1)];tab.append((sum(m[0] for m in L)-d*.05,A,B_,[round(float(v),1) for v in(*a,*b)],round(math.degrees(an),1),round(Zr,2),round(d),L));ok+=1
        print(A,B_,len(best),'lignes possibles,',ok,'avec 4 bouches',flush=True)
    tab.sort(key=lambda q:q[0]);vus={}
    for q in tab:
        k=(q[1],q[2]);vus[k]=vus.get(k,0)+1
        if vus[k] in(1,8,25): print(*[str(v) for v in q[:7]]);[print('   ',*m) for m in q[7]]
