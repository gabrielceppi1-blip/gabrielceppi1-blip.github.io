f='pose_routes.py';s=open(f).read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(a,s.count(a));s=s.replace(a,b)
# directions : poteau a fleches libres, chaque fleche vise son lieu a moins de 38 degres
r("            for t in {round((b[0]-D[0][0]+k)%360) for b in B for k in(-10,-4,0,4,10)}:","""            t0=ang(sum(math.cos(rad(a-rot)) for rot,a,c in D),sum(math.sin(rad(a-rot)) for rot,a,c in D))
            for t in(t0,t0+8,t0-8):
                dv=[ecart(rot+t,a) for rot,a,c in D]
                if max(dv)<TD[3]: e=sum(dv)+sum(c for _,_,c in D);k=e/len(D)-8*len(D);best=min(best or (99,),(k,P['nom'],round(t)%360))
            for t in {round((b[0]-D[0][0]+k)%360) for b in B for k in(-10,-4,0,4,10)}:""")
r("TD=[66,22,.4]","TD=[66,22,.4,38]")
r("bords(14,5.4) if 4<s.vlieu(*k[0]['p'][k[1]])<120]","bords(7,5.4) if 4<s.vlieu(*k[0]['p'][k[1]])<200]")
# affiches
r("K=s.bords(9,6.4);s.r.shuffle(K);D=","K=s.bords(6,5.9);s.r.shuffle(K);K.sort(key=lambda k:k[0]['h']<3.2);D=")
i=s.index("        for ec in(210,150):");j=s.index("                im=sorted(range(8)",i)
s=s[:i]+"""        for ec,dp in((210,4.8),(210,6.6),(150,4.8),(150,6.6),(125,5.6)):
            for w,i,c in K:
                if s.pub>=12: return
                x,y,cap=s.ancre(w,i,c,w['h']+dp)
                if s.vlieu(x,y)<12 or any(math.hypot(a-x,b-y)<ec for a,b in D): continue
                for t in(cap+24,cap-24)[::1 if (s.pub+(c>0))%2 else -1]:
                    z=s.ok('ca_panneau',x,y,t,dz=.95)
                    if z is not None: break
                if z is None: continue
                z-=.1
"""+s[j:]
r("im=[k for k in im if s.loin('ca_affiche_duo_%d'%k,x,y,365)]","im=[k for k in im if s.loin('ca_affiche_duo_%d'%k,x,y,330)]")
open(f,'w').write(s)
