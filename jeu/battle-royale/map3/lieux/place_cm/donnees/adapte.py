A='../../stade/donnees/'
def sub(s):
    for a,b in(('equipes/stade/','equipes/place_cm/'),('plan_cf','plan_cm'),('lieu_cf','lieu_cm'),('entrepot_cf_','entrepot_cm_'),('cf_kit','cm_kit'),('bots_cf','bots_cm'),('avant_cf','avant_cm'),('COUP-FRANC','CENT-MARCHES'),('cf_poses','cm_poses'),('cf_loin_marque','cm_loin_marque'),("('cf_','entrepot_cf')","('cm_','entrepot_cm')"),('verifie_cf','verifie_cm'),('tout_cf','tout_cm'),('/stade/','/place_cm/')): s=s.replace(a,b)
    return s
def r(s,*P):
    for a,b in P: assert s.count(a)==1,(s.count(a),a);s=s.replace(a,b)
    return s
s=sub(open(A+'pose.py').read())
s=r(s,("startswith(('cf_','vt_','tf_'","startswith(('cm_','cf_','vt_','tf_'"),("('bf_','tf_','vt_','cf_')","('bf_','tf_','vt_','cm_')"),("d.polygon([p(*q) for q in PB.PISTE],fill=(204,120,84));d.polygon([p(*q) for q in PB.PELOUSE],fill=(112,176,88));d.line([p(-6,-22),p(-6,22)],fill=(245,245,240))","[d.polygon([p(*q) for q in PB.rc(*PB.MA,a,b)],fill=(250,246,236)) for a,b in PB.VOL]"),("fill={'T':(120,160,204),'B':(236,206,160),'M':(210,210,214)}[q['g']]","fill={'H':(246,242,232)}.get(q['g'],(222,150,110))"),("aj=json.load(open(D+'donnees/ajouts_cf.json')) if os.path.exists(D+'donnees/ajouts_cf.json') else []","aj=[]"))
open('pose.py','w').write(s)
s=sub(open(A+'verifie_cf.py').read())
s=r(s,("NU,NV,NZ=1024,832,166","NU,NV,NZ=880,832,192"),("U0,V0,Z0=-128.,-104.,-6.","U0,V0,Z0=-108.,-104.,-6."),("D+'pret/entrepot_cm_pelouse'","*[D+'pret/entrepot_cm_'+n for n in('marches','ouest','est')]"),("gz[PB.dpoly(u,v,PB.PISTE)<0]=25;",""),("dpi=PB.dpoly(u,v,PB.PISTE);",""),("range(cel(-46,0,0)[0],cel(-20,0,0)[0])","range(cel(-6,0,0)[0],cel(6,0,0)[0])"),("range(cel(0,-28,0)[1],cel(0,-20,0)[1])","range(cel(0,-34,0)[1],cel(0,-24,0)[1])"),("cel(-36,0,0)","cel(1,0,0)"),("cel(0,-25,0)","cel(0,-29,0)"))
i=s.index("    LI=lignes(VT|VF",s.index("ABRI au sol"));j=s.index("    # ou l'on marche");open('verifie_cm.py','w').write(s[:i]+"\n"+s[j:])
open('tout_cm.sh','w').write(sub(open(A+'tout_cf.sh').read()).replace('CENT-MARCHES 175','CENT-MARCHES 130'))
