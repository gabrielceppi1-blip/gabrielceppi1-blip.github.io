import re
f='pose_routes.py';s=open(f).read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(a,s.count(a));s=s.replace(a,b)
def bloc(deb,fin,neuf):
    global s
    i=s.index(deb);j=s.index(fin,i);s=s[:i]+neuf+s[j:]
# ---- ok : un objet dur de plus de 60 cm ne barre jamais un chemin de bot ; les champs (liens=None) sont a part
r("dz=None,liens=False):","dz=None,liens=True):")
r("        if liens and (g&LIEN).any(): return None\n","")
r("        if s.strict and T>1.2 and (g&LIEN).any(): return None      # strict : pas sur un chemin de bot\n","        if liens and not n.startswith(('buisson','ca_buisson')) and (n not in s.X.DI or s.X.DI[n][1][2]*e>.62) and (g&LIEN).any(): return None      # pas sur un chemin de bot\n")
# ---- carrefours : trouver, puis 4 vrais carrefours a feux, puis le reste
r("        for ic,q in enumerate(JP):\n            B=[]\n","        BR=[]\n        for q in JP:\n            B=[]\n")
r("            if len(B)<3: continue\n            B.sort();co=[]\n","""            if len(B)>=3: B.sort();BR.append((q,B))
        vieux=[(z[0],z[1]) for z in s.X.C['inst'].get('mo_feu',[]) if z[2]>-100]
        def place(q,B,b,n):   # au bord droit de la branche b, face a celui qui arrive
            u=rad(b[0]);h=max(z[1] for z in B if z is not b)
            for dx in(b[1]+1.9,b[1]+2.4):
                for dr in(h+2.4,h+3.2,h+4.2,h+5.5,h+7):
                    p=(q[0]+dr*math.cos(u)-dx*math.sin(u),q[1]+dr*math.sin(u)+dx*math.cos(u),(b[0]+90)%360)
                    if s.ok(n,*p) is not None: return p
        CF=[]
        for q,B in BR:
            if sum(z[1]>=2.75 for z in B)<3 or max(z[1] for z in B)<3.2 or any(math.hypot(q[0]-x,q[1]-y)<60 for x,y in vieux): continue
            pl=[place(q,B,b,'mo_feu') for b in B]
            if all(pl): CF.append((len(B)*3+sum(z[1] for z in B)-s.vlieu(*q)/25,q,pl))
        s.cand_feux=len(CF)
        for _,q,pl in sorted(CF,key=lambda c:-c[0]):
            if len(s.feux)<4 and all(math.hypot(q[0]-x,q[1]-y)>220 for x,y in s.feux):
                for p in pl: s.met('mo_feu',*p,'feux tricolores')
                s.feux.append(tuple(q))
        s.PD,s.T_,s.NO=PD,T_,NO
        for ic,(q,B) in enumerate(BR):
            co=[]
""")
bloc("            best=None\n            for P in PD:","            # le mobilier change","""            best=s.fleches(q,B)
            if best and s.dirs<20:
                for g,a,d in co[::-1]:
                    if any(s.met(best[1],*pos(a+da,d+dd),best[2],'panneaux de direction') for dd in(0,.8,2,3.4) for da in(0,8,-8)): s.dirs+=1;break
""")
bloc("            # stop : sur la plus petite","    # ---- 1 bis.","""            # stop : la branche qui debouche (sans vis-a-vis), sinon la plus petite ; pas la ou il y en a deja un
            if tuple(q) not in s.feux:
                seule=[b for b in B if all(ecart(b[0]+180,c[0])>32 for c in B if c is not b)] or [min(B,key=lambda b:b[1])]
                for b in(seule if len(B)>3 else sorted(seule,key=lambda b:b[1])[:1]):
                    u=rad(b[0]);x,y=q[0]+9*math.cos(u),q[1]+9*math.sin(u)
                    if not s.loin('mo_stop',x,y,14): s.deja=getattr(s,'deja',0)+1;continue
                    p=place(q,B,b,'mo_stop')
                    if p: s.met('mo_stop',*p,'stops')
                    else: s.sans=getattr(s,'sans',0)+1
            s.car.append(tuple(q))
    dirs=0
    def fleches(s,q,B):
        \"\"\"le poteau dont les fleches (lieu, distance, cote) tombent juste en q : (note, nom, tour)\"\"\"
        best=None
        for P in s.PD:
            if not s.loin(P['nom'],*q,350): continue
            D=[]
            for i,dk,rot in P['L']:
                l=s.NO.get(s.T_.LIEUX[i]);d=math.hypot(l[0]-q[0],l[1]-q[1]) if l else 1e9
                if abs(d-(dk+1)*100)>max(80,.32*d): break
                D.append((rot,ang(l[0]-q[0],l[1]-q[1]),abs(d-(dk+1)*100)/8))
            if len(D)<len(P['L']): continue
            for t in {round((b[0]-D[0][0]+k)%360) for b in B for k in(-10,-4,0,4,10)}:
                e=0
                for rot,a,c in D:
                    dv=ecart(rot+t,a);db=min(ecart(rot+t,b[0]) for b in B)
                    if dv>62 or db>18: e=999;break
                    e+=dv+db+c
                if e<900 and (best is None or e/len(D)-8*len(D)<best[0]): best=(e/len(D)-8*len(D),P['nom'],t)
        return best
    def directions(s):
        \"\"\"le reste des panneaux de direction : le long des routes, a la sortie des villes\"\"\"
        K=[k for k in s.bords(14,5.4) if 4<s.vlieu(*k[0]['p'][k[1]])<120];s.r.shuffle(K);K.sort(key=lambda k:-k[0]['h']);D=[(p[0],p[1]) for n in s.X.C['inst'] if n.startswith('mo_dir') for p in s.X.C['inst'][n] if p[2]>-100]
        for w,i,c in K:
            if s.dirs>=20: break
            x,y,_=s.ancre(w,i,c,w['h']+2.0)
            if any(math.hypot(a-x,b-y)<130 for a,b in D): continue
            b=s.fleches((x,y),[(w['th'][i],),(w['th'][i]+180,)])
            if b and s.met(b[1],x,y,b[2],'panneaux de direction'): D.append((x,y));s.dirs+=1
    def affiches(s):
        \"\"\"12 grands panneaux publicitaires, le long des grandes routes\"\"\"
        K=s.bords(9,6.4);s.r.shuffle(K);D=[(p[0],p[1]) for p in s.X.C['inst'].get('ca_panneau',[]) if p[2]>-100];s.pub=0
        A_=[('ca_banc',-3.9,-.9,10),('ca_muret_3',3.9,.9,-6),('ca_lettres',3.6,-1.9,0),('mo_jardiniere',-3.6,-1.2,0),('ca_laitiers',3.5,-1.2,0),('rocher_2',-3.6,.3,40,dict(s=.5))]
        for ec in(210,150):
            for w,i,c in K:
                if s.pub>=12: return
                x,y,cap=s.ancre(w,i,c,w['h']+3.9)
                if s.vlieu(x,y)<12 or any(math.hypot(a-x,b-y)<ec for a,b in D): continue
                t=cap+(24 if (s.pub+(c>0))%2 else -24);z=s.ok('ca_panneau',x,y,t)
                if z is None: continue
                im=sorted(range(8),key=lambda k:(len(s.quoi['ca_affiche_duo_%d'%k]),(k*5+s.pub)%8));im=[k for k in im if s.loin('ca_affiche_duo_%d'%k,x,y,365)]
                if not im: continue
                s.met('ca_panneau',x,y,t%360,'panneaux publicitaires',z=z);s.met('ca_affiche_duo_%d'%im[0],x,y,t%360,'panneaux publicitaires',z=z);s.pub+=1;D.append((x,y));s.sc.append((x,y))
                o=A_[s.pub%6];s.scene(x,y,cap,[o],'panneaux publicitaires')
    def tris(s):
        \"\"\"bacs de tri a 3 endroits de campagne, au bord d'une petite route\"\"\"
        K=[k for k in s.bords(7) if 25<s.vlieu(*k[0]['p'][k[1]])<170 and k[0]['h']<3.6];s.r.shuffle(K);D=[(p[0],p[1]) for n,l in s.X.C['inst'].items() if n.startswith(('rp_tri','rp_bac')) for p in l];n=0
        V=[[('rp_tri_rang',0,0,0),('rp_bacs_rang',5.6,.1,0)],[('rp_tri_vert',-1.7,0,0),('rp_tri_jaune',0,0,0),('rp_tri_bleu',1.7,0,0),('mo_benne',5.2,.4,0)],[('rp_tri_rang',0,0,0),('rp_bac_vert',4.2,0,0),('rp_bac_jaune',5.0,.05,0),('ca_banc',-5.2,.2,0)]]
        for w,i,c in K:
            if n>=3: return
            x,y,cap=s.ancre(w,i,c,w['h']+2.2)
            if any(math.hypot(a-x,b-y)<330 for a,b in D) or any(math.hypot(a-x,b-y)<26 for a,b in s.sc): continue
            if s.scene(x,y,cap,V[n],'bacs de tri'): n+=1;D.append((x,y));s.sc.append((x,y))
""")
r("w['h']+1.9)): return True","w['h']+1.9)): return True")
r("            for k in ks:\n                if f(*pt(k,c,w['h']+1.9)): return True","            for k in ks:\n                for dk in(0,1,-1,2,-2):\n                    if f(*pt(k+dk,c,w['h']+1.9)): return True")
r("for kk in(36,40,32,20):","for kk in(36,37,40,38,32,34,28,44,20,24):")
r("(3,6,9,13)","(3,4,6,7,9,11,13)");r("(31,34,27)","(31,32,34,29,27,25,22,38)");r("for kk in(15,18,12,36,21):","for kk in(15,16,18,20,12,36,38,21,23):")
r("            x,y,cap=s.ancre(w,i,c,w['h']+2.1)\n            if any(math.hypot(a-x,b-y)<230","            x,y,cap=s.ancre(w,i,c,w['h']+2.1+.5*(i%3))\n            if any(math.hypot(a-x,b-y)<205")
r("s.bords(5,5.4) if 6<s.vlieu(*w['p'][i])<75]","s.bords(4,5.4) if 6<s.vlieu(*w['p'][i])<95]")
r("for st,k in [(1,k) for _,k in T[:120]]+[(0,k) for _,k in T[:80]]:","for st,k in [(1,k) for _,k in T[:230]]:")
r("            if q['fam']=='panneau': c=[","            if q['fam']=='panneau': continue\n            if 0: c=[")
r("for f in('carrefours','entrees','bus','champs','scenes','rythme','abris')","for f in('carrefours','entrees','bus','directions','affiches','champs','tris','scenes','rythme','abris')")
r("'feux',len(s.feux)","'feux',len(s.feux),'sur',s.cand_feux,'stops deja la',getattr(s,'deja',0),'sans place',getattr(s,'sans',0)")
# ---- champs
r("G_=dict(ble=('bo_ble',8.0,4.45,5,6,.6)","G_=dict(ble=('bo_ble',8.0,4.45,7,7,.75),verger2=('arbre_chene',7.,7.,5,5,1.4),tour2=('ca_tournesols',6.15,4.3,5,5,.75)")
r("plan=[(5,'ble'),(11,'vigne'),(17,'foin'),(21,'potager'),(22,'tour'),(23,'foin'),(14,'verger'),(25,'potager'),(3,'verger')]","plan=json.load(open(ICI+'plan.json'))")
open(f,'w').write(s)
