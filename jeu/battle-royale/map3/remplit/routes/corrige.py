import re,glob
s=open('avant.py').read();rate=[]
def r(a,b):
    global s
    if a not in s: rate.append(a[:70]);return
    s=s.replace(a,b)
r("MONT={0,19,24,4,7,8};FORET={1,2,6,16}","MONT={0,19,24,4,7,8};FORET={1,2,6,16};SCENES={9,10,12,13,15,18,20};AUTRES=MONT|FORET|SCENES   # vides des autres equipes : rien au milieu\nPIED=('mo_potence','mo_poteau','mo_feu','mo_stop','mo_s_','mo_dir','mo_reverbere','mo_globes','ca_arret','arbre','sapin')   # seul le pied touche le sol")
r("if n.startswith(('arbre','sapin')): r=.8+m;return -r,-r,r,r","if n.startswith(PIED): r=(.8 if n[0] in 'as' else .3)+m;return -r,-r,r,r")
r("""h=s.sols(s.monde(n,x,y,t,0,e));a,b=float(h.min()),float(h.max());c=s.boite(n,0,e);T=max(c[2]-c[0],c[3]-c[1])
        if b-a>(min(.55,.12+.11*T) if dz is None else dz): return None""","""c=s.boite(n,0,e);T=max(c[2]-c[0],c[3]-c[1])
        if s.strict and T>1.2 and (g&LIEN).any(): return None      # strict : pas sur un chemin de bot
        h=s.sols(np.array([[x+a,y+b] for a in(-.35,0,.35) for b in(-.35,0,.35)]) if n.startswith(PIED) else s.monde(n,x,y,t,0,e));a,b=float(h.min()),float(h.max())
        if b-a>(min(.6,.12+.13*T) if dz is None or n.startswith(PIED) else dz): return None""")
r("s.lampes=0;","s.lampes=0;s.strict=False;")
r("if not s.X.met(n,x,y,t,0,e,True,z): return False","x,y,t,z,e=float(x),float(y),float(t),float(z),float(e) if e!=1 else 1\n        if not s.X.met(n,x,y,t,0,e,True,z): return False")
r("[('mo_borne',-1.6,.4,0),('mo_borne',0,.6,0),('mo_borne',1.6,.4,0)]","[('ca_muret_2',-1.2,1.0,4),('ca_muret_2',1.2,1.0,-4),('mo_journaux',2.9,.7,0)]")
r("            b=min(B,key=lambda b:b[1])\n            if len(B)==3","""            if sum(z[1]>=3 for z in B)>=2 and s.vlieu(*q)<90 and len(s.feux)<12 and all(math.hypot(q[0]-x,q[1]-y)>90 for x,y in s.feux) and s.loin('mo_feu',*q,25):   # feux : un par branche, a droite, face a celui qui arrive
                m=0
                for b in B:
                    u=rad(b[0]);dx=b[1]+1.25;h=max(z[1] for z in B)
                    for dr in(h+3.,h+4.5,h+6.5):
                        if s.met('mo_feu',q[0]+dr*math.cos(u)-dx*math.sin(u),q[1]+dr*math.sin(u)+dx*math.cos(u),(b[0]+90)%360,'feux tricolores'): m+=1;break
                if m: s.feux.append(tuple(q));s.car.append(tuple(q));continue
            b=min(B,key=lambda b:b[1])
            if len(B)==3""")
r("s.car=[];JP=","s.car=[];s.feux=[];JP=")
r("ic%3!=2 and s.loin('mo_stop',*q,20)","s.loin('mo_stop',*q,20)")
r("s.lampes<92","s.lampes<62");r("s.lampes<108","s.lampes<112")
L=[l for f in glob.glob('../../mobilier/donnees/*.py')+['../../mobilier/CREDITS_AJOUT.txt','../../mobilier/MISSION.md'] for l in open(f,encoding='utf8') if 'borne' in l.lower()];hyd=any(re.search('hydrant|incendie',l,re.I) for l in L);print('mo_borne = bouche d incendie :',hyd,[re.sub(r'\s+',' ',l)[max(0,l.lower().find('borne')-40):][:130] for l in L][:3])
r("        V=[[('ca_banc',0,.8,0),('mo_corbeille',1.7,.7,0)]","        for f,ks,nn in((('mo_borne',(3,6,9,13),\"bouches d'incendie\"),) if "+str(hyd)+""" else ())+(('mo_poubelle',(31,34,27),'poubelles'),):
            c=-cote if f=='mo_borne' else cote
            for kk in ks:
                x,y,v=pt(kk,c,w['h']+1.1)
                if s.loin(f,x,y,40) and s.met('mo_borne_j' if f=='mo_borne' and ne%4==0 else f,x,y,v+90,nn): break
        V=[[('ca_banc',0,.8,0),('mo_corbeille',1.7,.7,0)]""")
r("plan=[(5,'ble'),(9,'tour'),(10,'verger'),(11,'vigne'),(13,'potager'),(15,'verger'),(17,'foin'),(18,'ble'),(20,'potager'),(21,'vigne'),(22,'tour'),(23,'foin'),(12,'foin')]","plan=[(5,'ble'),(11,'vigne'),(17,'foin'),(21,'potager'),(22,'tour'),(23,'foin'),(14,'verger'),(25,'potager'),(3,'verger')]")
r("foin=('botte_ronde',12,10.5,4,4,.4)","foin=('botte_ronde',12,10.5,4,4,.5)")
r("SV=[[V_[0],V_[1],V_[2]*.9] for v,V_ in s.V.items() if v in MONT|FORET];ordre=[]","SV=[V_ for v,V_ in s.V.items() if v in AUTRES];lib=np.ones(len(P),bool);ordre=[]\n        for a,b,c in SV: lib&=np.hypot(P[:,0]-a,P[:,1]-b)>c+4")
r("k.sort(key=lambda n:-Z[n]['neuf'])","k.sort(key=lambda n:-Z[n]['neuf']-2*bool(Z[n].get('pan')))")
r("np.nonzero((da>40)&(ds>365))[0]","np.nonzero((da>34)&(ds>365)&lib)[0]")
r("            for _,k in T[:170]:\n","            for st,k in [(1,k) for _,k in T[:120]]+[(0,k) for _,k in T[:80]]:\n                s.strict=bool(st)\n")
r("            else: s.nonpl=","            else: s.strict=False;s.nonpl=")
r("                    break\n            else: s.strict","                    s.strict=False;break\n            else: s.strict")
r("ang(*(b-a)),m=0) is not None for","ang(*(b-a)),m=-.06) is not None for")
r("s.ok(esp,q[0],q[1],0,m=.5)","s.ok(esp,q[0],q[1],0,m=.1)")
r("SV=[V_ for v,V_ in s.V.items() if v in MONT|FORET];G=","SV=[V_ for v,V_ in s.V.items() if v in AUTRES];G=")
r("    def rythme(s):\n","    def rythme(s):\n        s.strict=True;s.rythme_();s.strict=False\n    def rythme_(s):\n")
r("T=cKDTree(np.array(B));TA","s.strict=True;T=cKDTree(np.array(B));TA");r("        s.ab=neufs","        s.ab=neufs;s.strict=False")
r("for f in('carrefours','entrees','stations','bus',","a.sta=[]\n    for f in('carrefours','entrees','bus',")
r("'stations',s.sta,'scenes'","'feux',len(s.feux),'scenes'")
i=s.index("    # ---- 4. stations");j=s.index("    # ---- 5. les champs");s=s[:i]+s[j:]
open('pose_routes.py','w').write(s);print('remplacements rates',rate)
t=open('scenes_routes.py').read().replace("'mo_bois'","'dt_pil_w'");open('scenes_routes.py','w').write(t)
