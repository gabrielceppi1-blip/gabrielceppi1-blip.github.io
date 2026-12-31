t=open('avant/bat_sf_avant_facades.py',encoding='utf8').read()
def rp(a,b,n=1):
    global t
    assert t.count(a)>=1,a[:80];t=t.replace(a,b) if n==0 else t.replace(a,b,n)
rp("exec(_p)\n","exec(_p)\n") if 0 else None
rp("int_gar,(1,5.2)","int_gar,None");rp("int_pha,(4,4.5)","int_pha,None")
rp("r=mural(7.7,-5.6,0,20);B.tube([(7.7,-5.6,-.4),(7.7,-5.6,4.)],.08,PE,8,GRIS);B.bloc(SOL,7.6,7.8,-5.7,-5.5,-.4,4,\"xXyY\")","r=mural(7.3,-5.2,-.9,20);[B.tube([(6.5,-4.6,h),(7.3,-5.2,h)],.035,PE,6,VERT) for h in(3.2,4.6)]")
rp("def aile(n,PR,S","exec(open(D+'donnees/neuf_sf.py',encoding='utf8').read())\ndef aile(n,PR,S")
rp("tv=tv,fin=fin,cas=cas,mot=mot,cour=cour,ct=ct)","tv=VERT,fin=None,cas=False,mot=mot,cour=cour,ct=ct or tv)")
rp("feuille(B,R((0,0,0),(1,0,0),(0,0,1)),1.27,2.34,ORANGE)","feuille(B,R((0,0,0),(1,0,0),(0,0,1)),1.27,2.34,VERT)")
rp("        if pig: pig(B,z,P)\n        else: toit_bords(B,P,z,S['tv'],{3:[(0,99)]} if n.startswith('aile_') else {})\n        dessus(B,n,z,P if not pig else rc(-7.6,7.6,-Y,Y),T or (-99,-98,0,1),dn,OC);","        TOITS[n](B,n,z,P,T)\n        ")
rp("toit_bords(B,P,Z[1],S['tv'],gap);dessus(B,n,Z[1],P,(-99,-98,0,1),dict(tv=S['tv']),list(OC)+([(*tuple(repere(P[sec[0]],P[(sec[0]+1)%len(P)])[0].p(gap[sec[0]][0][0]+.6,0,-1.)[:2]),1.6)] if sec else []),NM)","TOITS[n](B,n,Z[1],P,None,gap)")
rp("mot=['ggggg','fbf','ggggg','']","mot=['ggggg','fbf','gnggg','']",0)
# coeur
rp("EP,IN_,IN_,0,(VTENDRE,BL_,CIELP)[k%3],trous","EP,S_BL['mur'],(SAU,ENT,BLU)[k%3],0,0,trous")
rp("toit_bords(B,P,z,VERT,{3:[(0,99)]});H_=","tour_h(B,P,z);H_=")
rp("'GGG' if i==0 else 'gGg'","('GnG' if k==4 else 'GGG') if i==0 else 'gGg'")
i=t.index("    # l'enseigne sur l'avancee d'entree");j=t.index("def boite_simple");t=t[:i]+"    entree(B,P)\n"+t[j:]
rp("AN(6.0,6.25,ORANGE)","AN(6.0,6.25,ROUGE)");rp("AN(0.01,5.2,BLEU)","AN(0.01,5.2,VERT)")
# enfants
rp("z=Z[2];toit_bords(B,P,z,ORANGE);dessus(B,'enfants',z,P,T,dict(tv=ORANGE),[(6.2,2.8,1.8),(-6.,-3.,1.8)],6);","z=Z[2];TOITS['enfants'](B,'enfants',z,P,T);")
rp("bx(B,sols(x,y,z,25),-1.2,1.2,-1.,1.,0,1.35,Fj,\"xXyY\",0,True)","bx(B,sols(x,y,z,25),-1.2,1.2,-1.,1.,0,1.35,BLB,\"xXyY\",0,True)")
rp("r.y*s*.55+r.z,PE,c)","r.y*s*.55+r.z,ARD)");rp("r.x*s,Fj) for s in(-1,1)]","r.x*s,BLB) for s in(-1,1)]")
rp("plus=plus_urg","plus=auvent_urg");rp("plus=plus_cent","plus=cheminee");rp("'parking':parking,","'parking':parking2,")
rp("BL_,VERT,None,cas=False,mot=['afaaafa','fdf'.replace('d','a'),'aafafaa','faf']),cw=1.15","BL_,VERT,None,cas=False,mot=['afaaafa','faf','aafafaa','faf']),cw=1.15")
rp("mural(-10.5,-5.56,3.75,0),'ancienne',0,0,4.2,OCRE,.08","mural(-7.3,-5.56,3.62,0),'ancienne',0,0,3.6,VERT,.06")
rp(",ens(B,mural(9.06,-1.2,4.9,90),'i_H',0,0,1.5,BL_,.08)","") if ",ens(B,mural(9.06,-1.2,4.9,90),'i_H',0,0,1.5,BL_,.08)" in t else None
# les noms des pavillons bas : debout sur la corniche, devant l'ardoise
rp("mural(0,-5.06,4.05,0),'linge',0,0,4.6,BL_,.1","mural(-2.2,-5.4,5.5,0),'linge',0,0,4.2,VERT,.14");rp("mural(0,-5.06,4.05,0),'garage',0,0,5.6,BL_,.1","mural(-2.2,-5.06,5.0,0),'garage',0,0,3.6,ROUGE,.08")
rp("mural(-.2,-4.56,3.5,0),'pharmacie',0,0,4.6,BL_,.14","mural(-.2,-4.95,4.6,0),'pharmacie',0,0,4.4,VERT,.14")
rp("'cafet',2.98,3.55,3.9,BL_,.1","'cafet',2.98,4.62,3.4,ROUGE,.12");rp("repere(P_[i],P_[(i+1)%8])[0],'cafet'","repere(P_[i],P_[(i+1)%8])[0].a(0,0,.36),'cafet'")
for a in("'maternite',0,0,4.4,BL_","'labo',0,0,4.2,BL_","'admin',0,0,4.,BL_","'ecole',0,0,4.6,BL_"): rp(a,a[:-3]+"VERT")
rp("mural(-6.,-6.62,3.55,0),'maternite',0,0,4.4","mural(1.2,-6.1,3.52,0),'maternite',0,0,3.8");rp("mural(0,-5.06,3.5,0),'admin',0,0,4.","mural(-3.85,-5.06,3.44,0),'admin',0,0,3.")
# passerelle : vert et creme, petit toit d'ardoise
i=t.index("def pont(B)");u=t[i:t.index("_p=noms.lire")];v=u.replace("ORANGE","VERT").replace('B.face(r,[(-h,.18,0),(h,.18,0),(h,2.55,0),(-h,2.55,0)],VE)','FA.vitre(B,r,-h,h,.18,2.55,0,(3,3),FA.CLAIR)').replace("    neon(B,0,0,2.55","    [_tri(B,[(-h,-s*(w+.2),2.72),(h,-s*(w+.2),2.72),(h,0,3.45),(-h,0,3.45)],ARD,0,(0,-s*.5,1.)) for s in(-1,1)]\n    neon(B,0,0,2.55");t=t.replace(u,v)
rp("COL=(VTENDRE,BL_,CIELP,BL_,ORANGE,BL_)","COL=(8,VERT,8,BL_,8,VERT)");rp(".replace('ORANGE,BLEU,BL_','ORANGE,CIELP,BL_')",".replace('ORANGE,BLEU,BL_','VERT,VERT,BL_')")
rp("exec(_p)\n","_p=_p.replace("+repr("g%3==0 and en(B,r,'a%d'%(g%6),x,1.4,1.2)")+","+repr("None")+").replace("+repr("g%3==0 and sn(B,r,'a%d'%(g%6),x,1.4,1.2)")+","+repr("None")+").replace("+repr("COL[(g+j)%6]")+","+repr("(VERT if g%4==0 else 8)")+").replace("+repr("CR['jaune']")+","+repr("FA.ROUGE_B")+").replace('m=(MQ,BL)[(j//3)%2]','m=FA.ROUGE_B')\nexec(_p)\n")
rp("for n in N:\n        e='entrepot_sf_'+n\n        try: ","for n in N:\n        e='entrepot_sf_'+n;CUR[0]=n\n        try: ")
rp("if __name__=='__main__':","F_.update({'mur%d'%k:mur_enc(q) for k,q in enumerate(json.load(open(D+'donnees/enceinte.json')))})\nif __name__=='__main__':")
open('bat_sf.py','w',encoding='utf8').write(t)
