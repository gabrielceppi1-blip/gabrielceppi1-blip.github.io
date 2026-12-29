"""patch_bat.py : refait bat_pr.py depuis avant/bat_pr_avant.py. Ne pas corriger bat_pr.py a la main."""
t=open('avant/bat_pr_avant.py',encoding='utf8').read()
def rp(a,b,n=1):
    global t
    assert a in t,a[:90];t=t.replace(a,b) if n==0 else t.replace(a,b,n)
def cut(a,b,new):      # de a (compris) a b (non compris)
    global t
    i=t.index(a);j=t.index(b,i);t=t[:i]+new+t[j:]
def dans(f,L):
    global t
    i=t.index('\ndef '+f);j=t.index('\ndef ',i+5);u=t[i:j]
    for a,b in L: assert a in u,(f,a);u=u.replace(a,b)
    t=t[:i]+u+t[j:]
rp("def trou_sol(","exec(open(D+'donnees/neuf_pr.py',encoding='utf8').read())\ndef trou_sol(")
# docks
cut("r=murs(B,X,Y,z0,he,T,BL2","    plancher(B,-X+.05,X-.05,-Y+.05,Y-.05,z0,.3,MS)","r=murs_docks(B,X,Y,z0,he,T)\n")
cut(";[(b3(B,x-2.2,x+2.2,-6.,3.,hr","    pose(B,lambda K:(zig(K,0,0,0,z1,2,3.2","\n    toit_docks(B,X,Y,hr)\n")
dans('hangar',[("6.5,8.2,z1,92","6.6,8.9,z1,2"),("-6.4,-8.4,z0,4)","-2.4,-8.9,z0,2)"),("tour_z(K,0,0,-.3,hr,2,3.2)","tour_z(K,0,0,-.3,hr,2,3.2,1.35,VB)"),("TU2,0,SOMBRE","TOLE,VB,VB"),("TUR,0,SOMBRE","TOLE,VB,VB"),("B.boite(rr" if 0 else "MAR,PT['creme'],.3","TO_,'ind_planches',.3"),("BLC,BLC,trous","SAU,ENT,trous"),("'h4',17.8,3.4,5.","'h4',18.,4.12,4.4"),("'h4',3.,5.8,3.6","'h4',10.5,4.12,3.4"),("'q3',26.,3.,1.6","'q3',26.,3.9,1.4"),("W_,PE,.22","W_,PLF,.22"),("JAUNE","VB"),("ORANGE","VB"),("TUR and VERT","VB")])
# halle aux poissons
cut("    if not B.loin: [B.boite(r['s'],a+X-.22","    [B.boite(q,0,28. if c in'sn'","    if not B.loin: [store(B,r['s'],a+X-.1,b_+X+.1,3.06,(BLEU,BL_)[i%2],1.3,i) for i,(a,b_) in enumerate(A) if 0]\n")
cut("trou_sol(B,-X-.35,X+.35,-Y-.35,Y+.35,zr,(),QUA,BLC,.26)","    B.tablier(7.9,Y+.0,9.7,Y+1.2,z1,LM)","trou_sol(B,-X-.1,X+.1,3.2,Y+.2,zr,(),QUA,PLF,.26);halle_verre(B,X,Y,zr)\n")
cut("    b3(B,-9.,-4.,-2.,2.,zr,zr+1.5,BLC)","    if B.pres:","    enseigne(B,rr['s'],'criee',14.,zr+.68,5.4,.12);enseigne(B,rr['w'],'criee',7.5,z1+3.2,3.4)\n")
dans('criee',[("[v,(8.3,12.75,-7.02,-4.1)],CA,BLC","[v,(8.3,12.75,-7.02,-4.1)],CA,PLF"),("CR['blanc'],\"xXyY\")","PIB,\"xXyY\")"),("BB,\"xXyYZ\") for c,q in r.items()]","PIB,\"xXyYZ\") for c,q in r.items()]")])
# capitainerie
cut("    for p,q in(((-X-.3,-Y-.3),(X+.3,-Y-.3))","    [B.tablier(4.,Y,5.7,Y+1.2,z,LM) for z in Z[1:]]","    toit_capi(B,X,Y,Z[3]);consoles(B,r2['s'],14.,Z[2],1.6);consoles(B,r2['e'],11.,Z[2],1.6)\n")
cut(";b3(B,2.2,5.4,-3.4,.4,Z[3],Z[3]+2.5,BLC)","    if B.pres:","\n")
dans('capi',[("enseigne(B,r1['s'],","enseigne(B,r1['s'].a(0,0,1.76),"),("'capi',7.,Z[1]+2.85,5.4,.1","'capi',7.,Z[2]+.5,3.9,.08"),("PQ_,BLC","PQ_,PLF"),("QUA,BLC","QUA,PLF"),("CR['jaune'],CR['blanc']","SAU,ENT"),("CR['menthe'],CR['blanc']","SAU,BLU"),("1.05,BL_","1.05,VB")])
# bar des marins
cut("    for p,q in(((-X-.25,-Y-.25),(X+.25,-Y-.25))","    [B.tablier(5.2,Y,7.,Y+1.2,z,LM) for z in Z[1:]]","    toit_bar(B,X,Y,Z[2]);B.loin or [FA.store(B,r['s'],a,b_,Z[0]+3.02,VB,CB,1.2,.7) for a,b_ in((9.1,13.2),(14.2,17.6))]\n")
cut("tub(B,[(-1.,-Y+.3,Z[2]-.4)","    if B.pres:","enseigne(B,r['s'].a(0,0,1.44),'filets',8.5,Z[1]+.52,3.1,.07);B.pres and [FA.lanterne_mur(B,r['s'],u,2.95) for u in(3.3,7.7)]\n")
dans('filets_',[("Z[1],[hole],W_,W_,.24","Z[1],[hole],W_,PLF,.24"),("QUA,W_,.24","QUA,PLF,.24"),("VERT","VB")])
# douanes
cut("[b3(B,x-.08,x+.08,-Y-1.3","[(B.boite(r[c],a,b_,-.4","")
cut("    for p,q in(((-X-.85,-Y-1.35),(X+.85,-Y-1.35))","    B.tablier(-3.7,Y+.2","    toit_douane(B,X,Y,Z[1])\n")
cut(";b3(B,1.6,3.2,.4,2.,Z[1],Z[1]+1.1","    if B.pres: comptoir(B,-1.6","\n")
dans('douane',[("QUA,BLC,.26","QUA,PLF,.26"),("'douane',0,Z[1]+.36,3.6","'douane',0.9,Z[1]-.12,2.6")])
# phare : pierre et brique, chapeau bleu
dans('phare',[("4.6,BLC,{180","4.6,PIB,{180"),("9.,ROU,{90","9.,PIR,{90"),("13.,BLC,{0","13.,PIB,{0"),("mi=CR['blanc']","mi=ENT"),("QUA,BLC)","QUA,PLF)"),("(0,2.1)],ROU,16 if B.pres else 8)","(0,2.1)],PEI,16 if B.pres else 8,VB)"),("(4.6,.0)],BLC,12)","(4.6,.0)],PIB,12);B.loin or [B.tour((0,0,h_),[(3.62,0),(3.95,.05),(3.95,.28),(3.62,.34)],PIB,8 if 0 else 24) for h_ in(4.45,8.85)]"),("ROUGE","VB"),("JAUNE","VB"),("BB,\"xXyYZ\"","PIB,\"xXyYZ\"")])
# cale couverte
i=t.index("def chalutier(B)");t=t[:i].rstrip('\n')+"\n    toit_cale(B)\n"+t[i:]
rp("        try: P=Paquet();","        CUR[0]=n\n        try: P=Paquet();")
rp("ecrit(P,'entrepot_pr_'+n)","P.ecrit(D+'pret/entrepot_pr_'+n,{**b.MATS,**kit31.MATS31,**kit_bf.MATB,**MATV,**FA.MATN})")
if '\nimport batir as b' not in t: rp("import plan_pr as PL\n","import plan_pr as PL\nimport batir as b\n")
open('bat_pr.py','w',encoding='utf8').write(t)
