"""python3 dehors2.py [dossier de cartes] : tidies the low crates of the small maps, LIGNE 13 and Valbrune: straight, their back to a wall, a shed, a container, or side by side. What was put down on purpose as a shelter stays. → tmp/dehors2.json"""
import sys;sys.path.insert(0,'/tmp/claude-0/s/676820219990/scratchpad/v26/caisses/outils')
from dehors import *
MUR=re.compile(r'^(maison|entrepot|hangar|conteneur|prefa|baraque|mur|muret|palissade|wagon|train|depot|atelier|boutique|commerce|immeuble|serre|stere|garage|halle|usine|cabane|etage|residence|caserne|bunker|bloc|silo|benne|camion|bus|station|epicerie|cloture_bois|l13_(?!bord)|quai_|barriere_beton|palettes|cartons|rayonnage|bus_|eglise|mairie|villa|manoir|chalet|grange|ferme|supermarche|centre|minoterie|caisse|vie_caisse)')
po={k:v for f in('portes.json','portes_2.json') if os.path.exists(D+f) for k,v in json.load(open(D+f)).items()}
def vers(C,k,n,m,b,ground,occ,limite):
    """The nearest straight place for a crate: [x, y, z, deg] or None"""
    e=m[4] if len(m)>4 else 1;hx,hy=(b[3]-b[0])/2*e,(b[4]-b[1])/2*e;H=(b[5]-b[2])*e;long_=hx>=hy;lg,pr=(hx,2*hy) if long_ else (hy,2*hx);z0=m[2]+b[2]*e;S1=C.seg(m[0],m[1],z0+min(.3,H*.5),{(k,n)},R=7.);S2=C.seg(m[0],m[1],z0+.75,{(k,n)},R=7.);tous=np.concatenate([q[2] for q in S1]) if S1 else np.zeros((0,2,2));best=None
    for q,i,sg in S1:
        if not MUR.match(q):continue
        bas=q.startswith(('caisse','vie_caisse','palettes'));w=sg[:,1]-sg[:,0];L=np.linalg.norm(w,axis=1);hauts=[s[2] for s in S2 if s[0]==q and s[1]==i]
        for (p0,p1),d,l in zip(sg[L>.25],w[L>.25],L[L>.25]):
            d=d/l;nn=np.array([-d[1],d[0]]);c=np.array(m[:2]);t0=float(np.clip((c-p0)@d,min(lg*.6,l/2),max(l-lg*.6,l/2)))
            for sd in(1,-1):
                for dt in(0,.4,-.4,.8,-.8,1.3,-1.3,2,-2):
                    t=t0+dt
                    if t<0 or t>l:continue
                    o=p0+d*t+nn*sd*(pr/2+.015);dep=math.hypot(*(o-c))
                    if dep>limite or best and dep>=best[0]:continue
                    # solid behind on the whole width, and high enough
                    if any(rayon(sg,o+d*f*lg,-nn*sd)>pr/2+.05 for f in(-.75,0,.75)):continue
                    if not bas and (not hauts or min(rayon(h,o+d*f*lg,-nn*sd) for h in hauts for f in(0,))>pr/2+.25):continue
                    # free place, on its four sides
                    if any(rayon(tous,o-d*lg*.97+nn*sd*f*pr,d)<lg*1.94 for f in(-.42,-.1,.25,.45)) or any(rayon(tous,o+d*f*lg-nn*sd*pr*.40,nn*sd)<pr*.9+.6 for f in(-.8,0,.8)):continue
                    if any(math.hypot(o[0]-a,o[1]-b_)<lg+pr/2+.25 for a,b_ in occ) or any(math.hypot(o[0]-a,o[1]-b_)<1.35 for a,b_ in C.portes):continue
                    zz=[ground(*(o+d*f*lg+nn*g*pr/2)) for f in(-1,1) for g in(-1,1)]
                    if max(zz)-min(zz)>.16 or abs(np.mean(zz)-z0)>.6:continue
                    # the side with the lock looks away from the wall
                    a=math.degrees(math.atan2(*( -nn*sd)[[1,0]]))-90 if long_ else math.degrees(math.atan2(*(-nn*sd)[[1,0]]));best=(dep,o,a%360,float(np.mean(zz)),q)
    if not best:return None
    dep,o,a,z,q=best;g=math.radians(a);cx,cy=(b[0]+b[3])/2*e,(b[1]+b[4])/2*e;return [round(float(o[0]-cx*math.cos(g)+cy*math.sin(g)),2),round(float(o[1]-cx*math.sin(g)-cy*math.cos(g)),2),round(z-b[2]*e,3),round(a,1)],round(dep,2),q
def un(f):
    C=Carte(f);i=C.id;j=json.load(open(f));h=np.fromfile(f[:-5]+'.h','<f4').reshape(517,517)
    def ground(x,y):
        c,q=x+258,258-y;a,b=int(q),int(c)
        if not(0<=a<515 and 0<=b<515):return -99
        u,v=q-a,c-b;return float((h[a,b]*(1-v)+h[a,b+1]*v)*(1-u)+(h[a+1,b]*(1-v)+h[a+1,b+1]*v)*u)
    C.portes=[]
    for k,n,m,r,b in C.O:
        a=modeles()[k][0]
        for d in (a.get('portes') or po.get(k) or [])+[[*q['d'],q['v']] for q in a.get('battants') or []]:
            dx,dy={'s':(0,-1),'n':(0,1),'e':(1,0),'w':(-1,0)}[d[2]];g=math.radians(m[3])
            for t in(.5,1.3):x,y=d[0]+dx*t,d[1]+dy*t;C.portes.append((m[0]+x*math.cos(g)-y*math.sin(g),m[1]+x*math.sin(g)+y*math.cos(g)))
    C.portes+=[tuple(p[:2]) for p in [j.get('A'),j.get('B'),*(j.get('sites') or []),*(j.get('depart') or [])] if p]
    voulu={(q[0],round(float(q[1]),1),round(float(q[2]),1)) for q in j['o'] if len(q)>2 and all(len(v.split('.')[-1])<2 or '.' not in v for v in q[1:3]) and ('.' not in (q[3] if len(q)>3 else '0'))};lim=np.array([p[:2] for p in j['lim']]) if j.get('lim') else None
    dans=lambda x,y:sum(1 for a in range(len(lim)) if (lim[a][1]>y)!=(lim[a-1][1]>y) and x<(lim[a-1][0]-lim[a][0])*(y-lim[a][1])/(lim[a-1][1]-lim[a][1])+lim[a][0])%2==1 if lim is not None else True
    T={};c=collections.Counter();occ=[]
    for k,n,m,r,b in list(C.O):
        if not RX.match(k):continue
        e=m[4] if len(m)>4 else 1;H=(b[5]-b[2])*e
        if not dans(m[0],m[1]):c['hors de la zone de jeu']+=1;continue
        pile=[1 for q,w,o,rr,bb in C.O if (q,w)!=(k,n) and RX.match(q) and math.hypot(o[0]-m[0],o[1]-m[1])<.9 and abs(o[2]-m[2])>.25]
        if pile:c['en pile (gardées)']+=1;occ.append(m[:2]);continue
        if H>.9:c['hautes, abris (gardées)']+=1;occ.append(m[:2]);continue
        G,H_,hh=cotes(C,k,n,m);s_=min(G,key=lambda q:G[q][0]);g=G[s_][0]
        if g<=.03 and MUR.match(G[s_][1] or ''):c['déjà contre un mur']+=1;occ.append(m[:2]);continue
        if (k,round(m[0],1),round(m[1],1)) in voulu and i!='ligne' and i!='valbrune':c['abris voulus (gardées)']+=1;occ.append(m[:2]);continue
        c['mal posées']+=1;r_=vers(C,k,n,m,b,ground,occ,6. if k!='caisse_armee' else 2.2)
        if r_:
            T[f'{k}|{m[0]:.1f}|{m[1]:.1f}']=r_[0];c['contre '+('un mur ou un hangar' if not r_[2].startswith(('caisse','vie_caisse')) else 'une autre caisse, en rang')]+=1;occ.append(r_[0][:2]);nm=[*r_[0],*m[4:]]
            for w,o in enumerate(C.O):
                if o[0]==k and o[1]==n:C.O[w]=(k,n,nm,r,b)
        elif k=='caisse_armee':c['armurerie, gardée']+=1;occ.append(m[:2])
        elif g>.35:T[f'{k}|{m[0]:.1f}|{m[1]:.1f}']=0;c['seules au milieu, enlevées']+=1
        else:c['à côté de quelque chose, gardées']+=1;occ.append(m[:2])
    return i,T,c
if __name__=='__main__':
    import collections;from multiprocessing import Pool
    d=sys.argv[1] if len(sys.argv)>1 else S+'v26/caisses/tmp/cartes/';F=[f for f in sorted(glob.glob(d+'*.json'))];tot=collections.Counter();R={}
    with Pool(3) as p:
        for i,T,c in p.imap(un,F):
            if c:print(i,dict(c))
            tot.update(c)
            if T:R[i]=T
    f=S+'v26/caisses/tmp/dehors2.json';R0=json.load(open(f)) if len(sys.argv)>1 and os.path.exists(f) else {};json.dump({**R0,**R},open(f,'w'));print('TOUT',dict(tot))
