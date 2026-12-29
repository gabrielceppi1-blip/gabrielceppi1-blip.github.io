f='pose_routes.py';s=open(f).read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(a,s.count(a));s=s.replace(a,b)
r("non=OBJ|ROUTE|EAU|LIEU|PT if quoi not in('ble','tour') else OBJ|ROUTE|EAU|LIEU","mou=quoi in('ble','tour','tour2');non=OBJ|ROUTE|EAU|LIEU|(0 if mou else PT)")
r("m=.05 if quoi in('ble','tour') else .3,non=non,dz=dz) is not None","m=.05 if mou else .3,non=non,dz=dz,liens=not mou) is not None")
r("for ox in range(-24,25,8)","for ox in range(-32,33,8)");r("for oy in range(-24,25,8)","for oy in range(-32,33,8)")
r("e=.40+.06*j() if quoi=='verger' else 1","e=.40+.06*j() if quoi in('verger','verger2') else 1")
r("e,m=.0,non=non,dz=dz)","e,m=.0,non=non,dz=dz,liens=not mou)")
r("ble=[('bo_tracteur',0,0,0),('bo_remorque',5.6,.2,0)]","ble=[('rp_moissonneuse',0,0,-90),('bo_remorque',8.6,.2,0)],tour2=[('rp_tracteur',0,0,-90),('rp_futs',3.2,.4,0)],verger2=[('cm_charrette',0,0,0),('ca_echelle',3.0,0,0),('ca_cageots',4.4,0,12)]")
r("foin=[('bo_remorque',0,0,0),('bo_ballots',5.2,.2,0)]","foin=[('rp_tracteur',0,0,-90),('bo_remorque',4.8,.1,0),('bo_ballots',10.2,.2,0)]")
r("        return a+(b-a)*(.3 if","        if n=='bo_ble': return a-.02\n        return a+(b-a)*(.3 if")
i=s.index("            for D in range(8,46,2):");j=s.index("    # ---- 6. scenes",i)
s=s[:i]+"""            for D in range(8,46,2):
                p=m_+vr*D
                if s.scene(p[0],p[1],ang(*vr)+90,O,'champs cultivés'): break
            if quoi in('ble','foin','verger','verger2','tour2'): s.enclos(X_,cap,'ca_cloture_a' if nv%2 else 'ca_cloture_b',3.4 if quoi!='ble' else 5.2)
    def enclos(s,P,cap,n,mg):
        \"\"\"cloture autour d'un champ : trois morceaux de suite au moins, ouverte la ou passe un chemin\"\"\"
        c,d=math.cos(rad(cap)),math.sin(rad(cap));U=np.c_[P[:,0]*c+P[:,1]*d,-P[:,0]*d+P[:,1]*c];a,b=U.min(0)-mg,U.max(0)+mg;L=4.05 if n[-1]=='a' else 2.7
        for (x0,y0),(x1,y1),t in(((a[0],a[1]),(b[0],a[1]),0),((b[0],a[1]),(b[0],b[1]),90),((b[0],b[1]),(a[0],b[1]),180),((a[0],b[1]),(a[0],a[1]),270)):
            l=math.hypot(x1-x0,y1-y0);k=int(l//L);S_=[]
            for i in range(k+1):
                ok=None
                if i<k:
                    u=x0+(x1-x0)*(i+.5)*L/l;v=y0+(y1-y0)*(i+.5)*L/l;p=(u*c-v*d,u*d+v*c,(cap+t)%360);ok=s.ok(n,*p,m=-.06)
                if ok is not None: S_.append((p,ok));continue
                if len(S_)>=3:
                    for p,z in S_: s.met(n,*p,'clôtures de champ',z=z)
                S_=[]
"""+s[j:]
open(f,'w').write(s)
