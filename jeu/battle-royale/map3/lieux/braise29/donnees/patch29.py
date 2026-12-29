"""patch29.py : refait bat_br.py depuis avant_bat_br.py (ne pas corriger bat_br.py a la main ; tout se regle dans neuf_br.py et ici)"""
t=open('avant_bat_br.py',encoding='utf8').read()
def r(a,b,n=1):
    global t
    assert t.count(a)>=1,a[:80];t=t.replace(a,b)
def bloc(deb,fin,neuf):
    global t
    i=t.index(deb);j=t.index(fin,i);t=t[:i]+neuf+t[j:]
bloc('def env(B,X,Y','def seuil(','exec(open(D+"donnees/neuf_br.py",encoding="utf8").read())\n')
bloc("    X,Y,z0,he,hr,m=23.","    for c,l in(('s',[(5,10)","    X,Y,z0,he,m=23.,13.,.1,HE,4.6;r=halle_murs(B,X,Y,z0,he,m)\n")
bloc("    sg(B,r['s'],'nom',30.,6.1","    # mezzanine et tour","")
r('B.poteau(x,y,z0,m-.14,"x",.18,.15,BLEU)','B.poteau(x,y,z0,m-.14,"x",.18,.15,ROUGE)');r('B.lampe(x,y,9.6,7.2,VERT,7.5,port=20.)','B.lampe(x,y,ZT(x),7.4,VERT,7.5,port=20.)')
# bureaux
r("fe=lambda L_,z,l=1.9:[(a,a+l,z+.95,z+2.45) for a in L_]","fe=lambda L_,z:[(a+.32,a+1.58,z+.95,z+2.62) for a in L_]")
r("(.5,2.2,F[2],F[2]+2.3),(7.5,9.2,10.45,11.4),(6.4,9.6,F[2]+.95,F[2]+2.45)]","(.5,2.2,F[2],F[2]+2.3),(7.2,8.46,F[2]+.95,F[2]+2.62)]");r("(1.,3.,F[1]+.95,F[1]+2.45)","(1.3,2.56,F[1]+.95,F[1]+2.62)")
bloc("    r=env(B,X,Y,[(.2,3.5,MC","    TR=[","""    r=env(B,X,Y,F[3],T,.2,ou,3,S_PI,ENT,.28,.8,sols=F[1:3],bd=(F[1]-.1,F[2]-.1));B.dedans.append((-X,-Y,X,Y,-.2,10.2));MK=(ENT,OCB,SAU)
    for c in'snw': FA.corniche(B,r[c],22. if c in'sn' else 12.,F[3]-.95,PIE,c=(1,1) if c=='w' else (1,0) if c=='n' else (1,0))
    FA.bandeau(B,r['e'],12.,F[3]-.12,S_PI);[pilastre(B,r['s'],x,.2,F[3]-.95,(),.55,.14,PIE) for x in(8.9,12.7)];[FA.chaine(B,r[c],x,s,1.1,F[3]-1.,GRS) for c in'snw' for x,s in((0.,1),(22. if c in'sn' else 12.,-1))] if not B.loin else None
    FA.mansarde(B,(-X,4.2,-Y,Y),F[3]+.06,2.9,1.3,S_PI,dict(S=4,N=4,W=2,E=1),3,t=FA.T_CREME);campanile(B,-2.2,1.8,-Y-.14,-2.2,F[3],16.6)
    q=R((0,-5.8,0),(1,0,0),(0,0,1));FA.balustrade(B,q,4.6,10.8,F[3],m=PIE,pas=.3);q=R((0,5.8,0),(-1,0,0),(0,0,1));FA.balustrade(B,q,-10.8,-4.6,F[3],m=PIE,pas=.3);q=R((10.8,0,0),(0,1,0),(0,0,1));FA.balustrade(B,q,-5.8,1.35,F[3],m=PIE,pas=.3);FA.balustrade(B,q,3.35,5.8,F[3],m=PIE,pas=.3)
""")
r("F[k],.24,(MB,MB,MB)[k-1],0,CT,0","F[k],.24,MB,0,PLF,0");r("z,zt,.12,MC,MC,trous=[((1.2","z,zt,.12,MK[k],MK[k],trous=[((1.2");r("z,zt,.12,(MC,CT,MC)[k],MC,","z,zt,.12,MK[k],MK[k],");r("z,zt,.12,MC,MC,trous=[(1.4","z,zt,.12,MK[k],MK[k],trous=[(1.4")
r("""    B.boite(r['s'],9.,12.6,3.1,3.3,0,1.7,OT,"xXyYzZ",ch=.03);sg(B,r['s'],'nom',10.8,3.95,4.2,.55,.13);sg(B,r['e'],'nordal',8.6,3.55,3.,.7,.13);sg(B,r['n'],'atelier',14.4,1.7,1.5,dz=.02)""","    porche(B,r['s'],10.8,.2,3.5,signe='nom')")
bloc("    B.boite(SOL,3.,5.4,-2.,.2,10.4,11.9","# ---------- 3.","    kt(B,'tf_bloc',8.4,-3.2,10.4,70)\n")
# chaufferie
r(",(10.3,11.9,ht,ht+.92)]","]")
bloc("    r=env(B,X,Y,[(z0,m,MQ","    B.escalier((9.2,6.95","""    r=env(B,X,Y,dict(s=ht+.7,n=ht,e=ht,w=ht),T,z0,[T['s'][1],T['s'][4],T['n'][1],T['n'][3],T['e'][0],T['e'][1],T['w'][1]],2,S_BR,OCB,.32,.9,pil=dict(s=(.45,6.6,11.1,15.55),e=(.45,11.55),w=(.45,11.55)),cor='sn',sols=(m,),bd=(m-.1,));B.dalle(-X+.02,-Y+.02,X-.02,Y-.02,z0,MS,1.4);B.dedans.append((-X,-Y,X,Y,-.2,ht))
    comble(B,-X,X,-Y,2.5,ht,.7,3.4,sud=True);parapet(B,(X,2.5),(X,Y),ht);parapet(B,(X,Y),(-X,Y),ht,trous=[(10.3,11.9)]);parapet(B,(-X,Y),(-X,2.5),ht)
""")
r("ht,.26,MB,0,MB,0,trous=[(-5.7","ht,.26,MB,0,PLF,0,trous=[(-5.7");r("kt(B,'tf_planches',2.6,-1.4,ht,30);kt(B,'tf_bloc',-4.4,-2.6,ht,80);","kt(B,'tf_bloc',4.4,4.6,ht,80);");r("sg(B,r['s'],'n07',12.8,4.,2.2,dz=.05);sg(B,r['w'],'marnac',6.,4.3,4.6,dz=.05)","ens(B,r['w'],6.,4.98,3.7,1)")
r("(m-(a/l)*h)","(m-(a/l)*h)")
r("for a,b_ in E_+[(l,l)]: a-c>.1 and (B.boite(r,c,min(a,l),z,z+h,0,.03,m,\"xXyYZ\"),B.boite(r,c,min(a,l),z+h,z+h+.05,0,.045,PE,\"xXyYzZ\",SOMBRE));c=b_","for a,b_ in E_+[(l-.36,l)]: a-c>.1 and [(B.boite(r,u,v,z,z+h,0,.03,m,'xXyYZ'),B.boite(r,u,v,z+h,z+h+.05,0,.045,PE,'xXyYzZ',SOMBRE)) for u,v in zip(np.linspace(c,min(a,l),(max(1,round((a-c)/1.6)) if B.pres else 1)+1)[:-1],np.linspace(c,min(a,l),(max(1,round((a-c)/1.6)) if B.pres else 1)+1)[1:])];c=b_");r("E_=sorted([w for w in t]);c=.0","E_=sorted([w for w in t]);c=.36")
# quai, citernes, cheminees, tour
r('(BT,YL)[s>0],0,"onde"','RG,0,"onde"');r("((CT,RG),(YL,BW),(CI,BW),(BW,OT),(VT,YL))[i-1]","((BW,RG),(RG,BW),(BW,RG),(RG,BW),(BW,RG))[i-1]")
r("(MQ if g!=1 else BB) if i<k0 else (RG if (i-k0)%2==0 else BW)","BRI if i not in(2*nb-2,1) else PIE");r("ra(b_)+.06,MB,n if B.pres else 12)\n","ra(b_)+.05,PE,n if B.pres else 12,ROX);B.loin or B.tube([(0,0,(a+b_)/2-.07),(0,0,(a+b_)/2+.07)],ra((a+b_)/2)+.05,PE,n if B.pres else 12,ROX)\n")
r("    B.tube([(0,0,H-.4),(0,0,H+.25)],ra(H)+.14,MB,n if B.pres else 12)","    k_=ra(H);B.tour((0,0,H-2.4),[(k_+.03,0),(k_+.2,.3),(k_+.2,.7),(k_+.38,1.),(k_+.38,2.)],BRI,n if B.pres else 12);B.tube([(0,0,H-.4),(0,0,H+.25)],k_+.48,PIE,n if B.pres else 12)")
r("B.boite(SOL,-c-.12,c+.12,-c-.12,c+.12,1.6,1.85,MB","B.boite(SOL,-c-.12,c+.12,-c-.12,c+.12,1.6,1.85,PIE")
i=t.index("        for a in(az((60,-10))");j=t.index('\n',i);t=t[:i]+t[j+1:]
r("sg(B,e,'nom' if s<0 else 'marnac',0,0,8.,.8,.012);[sg(B,e,'n12',x,0,1.3,dz=.012) for x in(-5.2,5.2)]","ens(B,e,0,0,6.2,int(s>0),.02)");r("sg(B,e,'nom',0,0,5.,.6,.01)","ens(B,e,0,0,4.6,0,.02)")
# pompage et chateau d'eau
bloc("r=env(B,X,Y,[(z0,1.05,MQ","    plancher(B,-X+.28","""r=env(B,X,Y,dict(s=ht+.6,n=ht,e=ht,w=ht),T,z0,[T['s'][0],T['n'][1],T['e'][1],T['w'][0]],5,S_BR,SAU,.28,.8,pil=dict(s=(.45,4.7,9.6,13.55),n=(.45,13.55),e=(.45,9.55),w=(.45,9.55)),cor='sn');B.dalle(-X+.02,-Y+.02,X-.02,Y-.02,z0,MS,1.4);B.dedans.append((-X,-Y,X,Y,-.2,ht))
    comble(B,-5.2,X,-Y,2.1,ht,.6,2.9,sud=True,lan=False);chateau(B,2.6,-1.45,ht+.4);parapet(B,(X,2.1),(X,Y),ht);parapet(B,(X,Y),(-X,Y),ht);parapet(B,(-X,Y),(-X,-Y),ht)
""")
r("ht,.26,MB,0,MB,0,trous=[(.2","ht,.26,MB,0,PLF,0,trous=[(.2");i=t.index("[B.boite(r[c],-.06,2*(X if c in'sn' else Y)+.06,ht+.92");j=t.index("\n",i);t=t[:i]+"None"+t[j:]
r("kt(B,'tf_caisse_g',-3.6,1.6,ht,15);kt(B,'br_cuve_v',4.,-1.6,ht,0);kt(B,'tf_planches',-3.4,-2.8,ht,70);","kt(B,'tf_caisse_g',-3.4,3.9,ht,15);");r("sg(B,r['s'],'atelier',7.2,3.75,2.8,.6,.02);sg(B,r['e'],'danger',5.,3.4,.8,dz=.02);","")
# le sol a plat, seulement pour les photos ; les couleurs
r("F.update({'entrepot_br_dalle_'+k:dalle_(k) for k in'abcdef'},entrepot_br_rails=rails_)\nif __name__","""def sol_vue(B):
    for a,b,l in [(a,b,l) for P_,l in PB.RUES for a,b in zip(P_,P_[1:])]: d=N3(V3(b[0]-a[0],b[1]-a[1],0));g=V3(-d[1],d[0],0)*l/2;p,q=V3(*a,.012)-d*1.2,V3(*b,.012)+d*1.2;quad(B,[p-g,q-g,q+g,p+g],(0,0,1),MS)
    for k in'abcdef':
        for q in _DA['T_'+k]: quad(B,[(x,y,.03) for x,y,_ in q],(0,0,1),MB)
F={k:teinte(v) for k,v in F.items()};F.update({'entrepot_br_dalle_'+k:dalle_(k) for k in'abcdef'},entrepot_br_rails=rails_)
if 'vue_sol' in sys.argv: F['vue_sol']=sol_vue
if __name__""")
open('bat_br.py','w',encoding='utf8').write(t)
