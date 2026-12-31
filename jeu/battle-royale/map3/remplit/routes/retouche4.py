f='pose_routes.py';s=open(f).read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(a,s.count(a));s=s.replace(a,b)
# champs : la hauteur vient de l'essai (deux carres voisins se touchent, la grille les refusait)
r("m=.05 if mou else .3,non=non,dz=dz,liens=not mou) is not None: L.append((a,b,m,x,y))","m=.05 if mou else .3,non=non,dz=dz,liens=not mou);z is not None and L.append((a,b,m,x,y,z))")
r("                                if s.ok(m,x,y,cap,","                                z=s.ok(m,x,y,cap,")
r("            for a,b,m,x,y in L:","            for a,b,m,x,y,z in L:")
r("e,m=.0,non=non,dz=dz,liens=not mou)","e,z=z)")
# affiches
r("w['h']+3.9)\n","w['h']+4.8)\n")
# bus
r("            if len(s.bu)>=9: break\n","            if len(s.bu)>=9: break\n".replace('9: break','9: break'))
r("        for w,i,c in K:\n            if len(s.bu)>=9: break","        for ec,w,i,c in [(ec,*k) for ec in(230,180,140) for k in K]:\n            if len(s.bu)>=9: break")
r("if any(math.hypot(a-x,b-y)<205","if any(math.hypot(a-x,b-y)<ec")
# stops
r("for dx in(b[1]+1.9,b[1]+2.4):\n                for dr in(h+2.4,h+3.2,h+4.2,h+5.5,h+7):","for dx in(b[1]+1.9,b[1]+2.4,b[1]+3):\n                for dr in(h+2.4,h+3.2,h+4.2,h+5.5,h+7,h+8.5,h+10):")
# scenes : trois profondeurs
r("for st,k in [(1,k) for _,k in T[:230]]:","for st,k in [(d,k) for d in(0,2.8,5.6) for _,k in T[:210]]:")
r("w['h']+1.6-vm+(k%3)*.5)","w['h']+1.6-vm+(k%3)*.5+st)")
r("                s.strict=bool(st)\n","")
# directions : plus large
r("if dv>62 or db>18:","if dv>TD[0] or db>TD[1]:")
r("max(80,.32*d)","max(80,TD[2]*d)")
r("LAMPES=(","TD=[66,22,.4]\nLAMPES=(",1)
# routes sans caractere : une chacune
i=s.index("        for q in('p49'");j=s.index("    # ---- 7. des abris",i)
s=s[:i]+"""        faits={'nord','gare','autoroute','sud','ecole','milieu','corniche','est','ecran','port'};nr=0
        for w in sorted(s.W,key=lambda w:(-len(w['p']),w['n'])):
            if w['rail'] or w['n'] in faits or sum(s.vlieu(*p)>4 and math.hypot(*(p-[JX,JY]))<JR-10 for p in w['p'][::4])*4<42: continue
            nr+=1;k=nr%5;q=w['n']
            if k==0: s.arbres(q,('arbre_peuplier','arbre_bouleau','arbre_erable')[nr//5%3],14,.8)
            elif k in(1,3): s.suite(q,*(('ca_cloture_b',2.7) if k==1 else ('ca_cloture_a',4.05)),(5,7,8),(6,9),1.6,C,maxi=4)
            elif k==2: s.suite(q,'ca_muret_3',3.0,(3,4,5),(5,7),1.4,P,maxi=4)
            else: s.suite(q,'dt_mur_w',2.0,(5,7),(9,12),1.2,P,'dt_pil_w',maxi=3)
        s.nr=nr
"""+s[j:]
r("'scenes',len(s.sc)","'routes a caractere',s.nr,'pub',s.pub,'scenes',len(s.sc)")
open(f,'w').write(s)
