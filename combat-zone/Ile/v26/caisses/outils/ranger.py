"""python3 ranger.py [model…] : puts the trunks and crates of the houses against their walls and opens the ways narrower than one metre: a piece is pushed, made a tenth smaller, or taken away. Then the places of the chests, in the tidied rooms. → tmp/range.json"""
import sys;sys.path.insert(0,'/tmp/claude-0/s/676820219990/scratchpad/v26/caisses/outils')
from capture import *
from passages import large,termes,etroits,bu
from meubles import dos
from multiprocessing import Pool
CA=re.compile(r'^d_(carton|malle|caisse|coffre|casier)');PETIT=re.compile(r'^d_(chaise|tabouret|seau|poubelle|carton|caisse|casier|malle|valise|lampadaire|plante|bidon|sac|tonneau|coussins|pouf|fauteuil_?[abc]?$|gueridon|table_basse|console|chevet|bac_fleurs|coffre_outils|panier|jerrican|pneu|buste)');HAUT=.46
class Maison:
    def __init__(s,k):
        s.k=k;s.a=modeles()[k][0];s.L=[list(i) for i in s.a['garni']['l']];s.L0=[list(i) for i in s.L];s.own,s.Q0,s.T0=capture(k);s.lv=etages(k,bu=bu) if k in bu else [];s.log=collections_();s.ote=set()
        s.sur={}  # what lies on what
        for n,q in enumerate(s.Q0):
            if not q:continue
            for m,it in enumerate(s.L):
                if m!=n and s.Q0[m] and q[2]-.12<it[3]<q[2]+.08 and dedans(q[0],it[1],it[2]):s.sur.setdefault(n,[]).append(m)
    def T(s,sauf=()):
        T=s.T0.copy();garde=np.ones(len(T),bool)
        for n in range(len(s.L)):
            if n in s.ote or n in sauf:garde&=s.own!=n
            elif s.L[n]!=s.L0[n]:
                m=s.own==n
                if m.any():T[m]=bouge(T[m],s.L0[n],s.L[n])
        return T[garde]
    def pose(s,n,new):
        """moves a piece and what lies on it"""
        old=s.L[n][:]
        for m in s.sur.get(n,[]):
            if m in s.ote:continue
            P=np.array([[[s.L[m][1],s.L[m][2],s.L[m][3]]]*3]);q=bouge(P,old,new)[0,0];s.L[m]=[s.L[m][0],round(float(q[0]),3),round(float(q[1]),3),round(float(q[2]),3),round((s.L[m][4]+new[4]-old[4])%360,1),*s.L[m][5:]]
        s.L[n]=new
    def etat(s):return [i[:] for i in s.L],set(s.ote)
    def rends(s,e):s.L=[i[:] for i in e[0]];s.ote=set(e[1])
def collections_():
    import collections;return collections.Counter()
def dedans(Q,x,y,m=.02):
    P=np.array(Q);u=P[1]-P[0];v=P[3]-P[0];lu,lv=np.linalg.norm(u),np.linalg.norm(v);r=np.array([x,y])-P[0];a,b=r@u/lu,r@v/lv;return -m<a<lu+m and -m<b<lv+m
def bouge(T,o,n):
    """Triangles of a piece at place o taken to place n (turn, size, move)."""
    a,b=math.radians(o[4]),math.radians(n[4]);c,s=math.cos(-a),math.sin(-a);x,y=T[...,0]-o[1],T[...,1]-o[2];u,v=(x*c-y*s)*n[5]/o[5],(x*s+y*c)*n[6]/o[6];c,s=math.cos(b),math.sin(b);return np.stack([n[1]+u*c-v*s,n[2]+u*s+v*c,n[3]+(T[...,2]-o[3])*n[7]/o[7]],-1)
def libre(s,q,m=.012):
    """Is the place of this piece free, on flat ground (s: the room without it)?"""
    P=np.array(q[0]);c=P.mean(0);d=P-c;l=np.linalg.norm(d,axis=1,keepdims=True);R=s.poly(c+d*(1-m*1.4/l));C=s.O[.12]|s.O[.25]|s.O[.4]|s.O[.55]|s.O[.7]|s.O[.9]
    if q[2]-s.z>1.1:C=C|s.O[1.1]|s.O[1.35]
    return not (R&C).any() and not (R&(np.abs(s.F-s.z)>.1)).any()
def note(M,z,pts,T):
    s=Salle(M.k,z,pts,T=T);D=large(s);E,te=etroits(s,D);return s,D,E,te
def un(k):
    try:
        M=Maison(k)
        # ---- 1. trunks and crates against the walls
        for n,it in enumerate(M.L):
            if not CA.match(it[0]) or not M.Q0[n]:continue
            lv=[(z,p) for z,p in M.lv if abs(it[3]-z)<.07]
            if not lv:M.log['caisses posées sur un meuble ou hors d’étage']+=1;continue
            z,pts=lv[0];T=M.T(sauf=(n,*M.sur.get(n,[])));O,(hx,hy)=dos(k,it,T);best=min(O,key=O.get);g=O[best];M.log['caisses']+=1
            if g<=.03:M.log['déjà au mur']+=1;continue
            M.log['mal posées']+=1;s=Salle(k,z,pts,T=T);ok=False
            if g<=.22:
                a=math.radians(it[4]);d={'n':(-math.sin(a),math.cos(a)),'s':(math.sin(a),-math.cos(a)),'e':(math.cos(a),math.sin(a)),'w':(-math.cos(a),-math.sin(a))}[best];new=[it[0],round(it[1]+d[0]*(g-.014),3),round(it[2]+d[1]*(g-.014),3),*it[3:]]
                if libre(s,meuble(new)):M.pose(n,new);M.log['poussées']+=1;ok=True
            for e in(1,.9):
                if ok:break
                b=modeles()[it[0]][0]['box'];lg,pr=(b[3]-b[0])/2*it[5]*e,(b[4]-b[1])*it[6]*e;tour=0
                if pr>2*lg:lg,pr,tour=pr/2,2*lg,90
                P=places(s,lg,pr,most=6,haut=min(.9,max(.4,b[5])));P.sort(key=lambda q:math.hypot(q[0]-it[1],q[1]-it[2]))
                for q in P:
                    g_=(q[2]+tour)%360;a=math.radians(g_);cx,cy=(b[0]+b[3])/2*it[5]*e,(b[1]+b[4])/2*it[6]*e;new=[it[0],round(q[0]-cx*math.cos(a)+cy*math.sin(a),3),round(q[1]-cx*math.sin(a)-cy*math.cos(a),3),it[3],g_,it[5]*e,it[6]*e,it[7]*e]
                    if libre(s,meuble(new)):M.pose(n,new);M.log['menées à un mur'+('' if e==1 else ' (un dixième plus petites)')]+=1;ok=True;break
            if not ok:
                if M.sur.get(n):M.log['laissées (portent quelque chose)']+=1
                else:M.ote.add(n);M.log['enlevées']+=1
        # ---- 2. one metre to walk
        for z,pts in M.lv:
            fait=True;s,D,E,te=note(M,z,pts,M.T());M.log['passages']+=max(0,len(te)-1);M.log['passages étroits avant']+=len([e for e in E if e[0]<HAUT])
            for essai in range(16):
                fort=bool(essai) and not fait
                E=[e for e in E if e[0]<HAUT]
                if not E:break
                deja=fort
                fait=False
                for r,i,j,l in E[:3]:
                    L,_=nd.label((D>=r)&s.pied,np.ones((3,3)));m=(L==l)&(D<r+.05);jj,ii=np.nonzero(m)
                    if not len(jj):continue
                    A_=np.array(s.at(*te[i][1:]));B_=np.array(s.at(*te[j][1:]));d=np.hypot(jj-A_[0],ii-A_[1])+np.hypot(jj-B_[0],ii-B_[1]);C=[]
                    for q in np.argsort(d)[::max(1,len(d)//12)][:10]:
                        x,y=s.x0+ii[q]*PQ,s.y0+jj[q]*PQ
                        for n,it in enumerate(M.L):
                            b=meuble(it) if n not in M.ote and abs(it[3]-z)<.5 else None
                            if not b or b[2]<z+.35 or LEGER.match(it[0]):continue
                            P=np.array(b[0]);e=9
                            for u in range(4):w=P[(u+1)%4]-P[u];t=np.clip(np.dot([x,y]-P[u],w)/max(1e-9,w@w),0,1);e=min(e,float(np.hypot(*(P[u]+w*t-[x,y]))))
                            if e<r+.10:C.append((e+d[q]*.002,n,x,y))
                    vus=set();C.sort();S0=score(E)
                    for e,n,x,y in C:
                        if n in vus or len(vus)>4:continue
                        vus.add(n);it=M.L[n][:];a=math.radians(it[4]);sauve=M.etat();s1=Salle(k,z,pts,T=M.T(sauf=(n,*M.sur.get(n,[]))));dr=np.array([it[1]-x,it[2]-y]);opts=[]
                        for ax in((math.cos(a),math.sin(a)),(-math.sin(a),math.cos(a))):
                            sg=1 if np.dot(dr,ax)>=0 else -1
                            for t in(.06,.12,.18,.25,.35)+((.45,.6,.8) if fort else ()):opts.append((t,[it[0],round(it[1]+ax[0]*sg*t,3),round(it[2]+ax[1]*sg*t,3),*it[3:]]))
                        for sx in(1,-1,0):  # a tenth smaller, one side stays where it is
                            b=modeles()[it[0]][0]['box'];hy=(b[4]-b[1])/2*it[6]*.1*sx;opts.append((.5,[it[0],round(it[1]-math.sin(a)*hy,3),round(it[2]+math.cos(a)*hy,3),it[3],it[4],round(it[5]*.9,4),round(it[6]*.9,4),round(it[7]*.9,4)]))
                        if fort:  # the other way round, smaller and pushed, or against another wall
                            for t,w in list(opts):
                                if w[5]==it[5] and t<.4:opts.append((t+.01,[w[0],round(2*it[1]-w[1],3),round(2*it[2]-w[2],3),*w[3:]]));opts.append((t+.02,[*w[:5],round(w[5]*.9,4),round(w[6]*.9,4),round(w[7]*.9,4)]))
                            b=modeles()[it[0]][0]['box'];lg,pr,tour=(b[3]-b[0])/2*it[5],(b[4]-b[1])*it[6],0
                            if pr<1.2 and lg<1.3:
                                for q in places(s1,lg,pr,most=6,haut=min(.9,max(.4,b[5])))[:6]:
                                    g_=q[2];a2=math.radians(g_);cx,cy=(b[0]+b[3])/2*it[5],(b[1]+b[4])/2*it[6];opts.append((.6+.1*math.hypot(q[0]-it[1],q[1]-it[2]),[it[0],round(q[0]-cx*math.cos(a2)+cy*math.sin(a2),3),round(q[1]-cx*math.sin(a2)-cy*math.cos(a2),3),it[3],g_,*it[5:]]))
                        opts.sort(key=lambda q:q[0]);mieux=None
                        for t,new in opts:
                            if new[5]<M.L0[n][5]*.89 or not libre(s1,meuble(new)):continue
                            M.pose(n,new);s2,D2,E2,te2=note(M,z,pts,M.T());M_e=score(E2)
                            if M_e<S0-.02 and (mieux is None or M_e<mieux[0]-.02):mieux=(M_e,M.etat(),(s2,D2,E2,te2),'réduits' if t==.5 else 'poussés')
                            M.rends(sauve)
                            if mieux and mieux[0]<=S0-(HAUT-r)-.001:break
                        if (mieux is None or mieux[0]>S0-(HAUT-r)*.6) and (PETIT.match(it[0]) and not M.sur.get(n) or fort and mieux is None and r<.41):
                            M.ote|={n,*M.sur.get(n,[])};x2=note(M,z,pts,M.T());v=score(x2[2])
                            if v<S0-.02 and (mieux is None or v<mieux[0]-.03):mieux=(v,M.etat(),x2,'enlevés')
                            M.rends(sauve)
                        if mieux:M.rends(mieux[1]);s,D,E,te=mieux[2];M.log['meubles '+mieux[3]]+=1;fait=True;break
                    if fait:break
                if not fait and deja:break
            M.log['passages étroits après']+=len([e for e in E if e[0]<HAUT])
        # ---- 3. the chests
        O=[];aire=0;T=M.T()
        for z,pts in M.lv:
            s=Salle(k,z,pts,T=T);aire+=float(s.va.sum())*PQ*PQ;O+=[[*q[:2],round(z,3),q[2],round(z,2),round(q[3],2)] for q in (places(s) or places(s,bord=True,most=4))]
        ch={str(n):(None if n in M.ote else M.L[n]) for n in range(len(M.L)) if n in M.ote or M.L[n]!=M.L0[n]}
        return k,dict(change=ch,log=dict(M.log),a=round(aire,1),L=O)
    except Exception as e:
        import traceback;return k,dict(err=traceback.format_exc()[-600:])
def score(E):return sum(HAUT-e[0] for e in E if e[0]<HAUT)+.0
if __name__=='__main__':
    import collections;L=sys.argv[1:] or [k for k,(a,f) in modeles().items() if a.get('garni') and (a.get('col') or {}).get('n')]
    with Pool(3) as p:R=dict(p.imap_unordered(un,L,chunksize=1))
    f=S+'v26/caisses/tmp/range.json'
    if sys.argv[1:] and os.path.exists(f):R={**json.load(open(f)),**R}
    json.dump(R,open(f,'w'),default=float);c=collections.Counter()
    for v in R.values():c.update(v.get('log',{}))
    print(len(R),'maisons');print('\n'.join(f'{k} : {v}' for k,v in sorted(c.items())));print('erreurs',[(k,v['err']) for k,v in R.items() if 'err' in v][:3])
    print('pièces changées',sum(len(v.get('change',{})) for v in R.values()))
