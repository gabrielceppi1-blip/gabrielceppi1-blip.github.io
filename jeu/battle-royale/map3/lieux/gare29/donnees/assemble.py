"""assemble.py : fabrique neuf_gm.py = tete (gm_tete.py) + fonctions du kit de l'hopital (neuf_sf.py) + formes de la gare (gm_formes.py). Et refait bat_gm.py / imm_gm.py depuis avant/."""
import re
H=open('../../hopital/donnees/neuf_sf.py',encoding='utf8').read();L=open('../../hopital/donnees/lib_sf.py',encoding='utf8').read()
def bout(t,n):
    i=t.index('\ndef '+n+'(')+1;m=re.search(r'\n(?=[^ \n#])',t[i+4:]);j=i+4+(m.start() if m else len(t));m2=re.search(r'\n# -----',t[i:j]);return t[i:i+m2.start()] if m2 else t[i:j]
o=[open('gm_tete.py',encoding='utf8').read(),bout(L,'feuille_v')]
for n in('fen2','porche','fronton','toit_p','chem','lanterneau','edicule','bords','halle','fac','reste'): o.append(bout(H,n))
t='\n'.join(o[1:]).replace('entrepot_sf_','entrepot_gm_').replace('PV_.rc','PG.rc')
def rp(a,b,must=True):
    global t
    if a not in t: assert not must,a[:70];return
    t=t.replace(a,b)
rp("            elif k==0:\n                y=o[3]+.42","            elif k==0 and n_[:4]!='aile':\n                y=o[3]+.42")
rp("    if B.pres and k==0:      # un peu","    if False:      # un peu")
i=t.index("        if c=='v' and H and not any(");j=t.index('\n',i);t=t[:i]+"        if c=='v' and H and k==0 and n_ in STORE and j%2==STORE[n_]: FA.store(B,r,H[0][0]-.25,H[-1][1]+.25,H[0][3]+.36,VB,CB,1.15,.62)"+t[j:]
open('neuf_gm.py','w',encoding='utf8').write(o[0]+'\n'+t+'\n'+open('gm_formes.py',encoding='utf8').read()+'\n'+open('dedans_gm.py',encoding='utf8').read())
b=open('avant/bat_gm.py',encoding='utf8').read();k="F={**{'entrepot_gm_'+n:imm(n)"
b=b.replace(k,"exec(open(D+'donnees/neuf_gm.py',encoding='utf8').read())\n"+k)
def rb(a,c,n=0):
    global b
    assert a in b,a[:80];b=b.replace(a,c)
rb("BR,BLC,trous=","BR,ENT,trous=");rb("mur6(B,q,p,zf-.1,zc,.22,FA,BB","mur6(B,q,p,zf-.1,zc,.22,FA_,BB");b=b.replace(',FA,',',FA_,').replace(',FA)',',FA_)')
rb("(),BB,BLC,2.4)","(),BB,PLF,2.4)")
# hall : les deux grandes facades sont refaites dans gm_formes.py
i=b.index("            C=[L/2-5.4*(1 if i==0");j=b.index("        else:            # sides : doors");b=b[:i]+"            front_hall(B,r,L,i,H,X,Y)\n"+b[j:]
rb('B.boite(r,-.1,L+.1,H-.25,H+.25,-.1,.2,BLC,"xXyYzZ");i==3 and [fen(B,r,o,VERT,False,.4,3,None,2) for o in O[2:]]','FA.corniche(B,r,L,H-.5,PIB,h=.75);i==3 and [fen2(B,r,o,S_GA,(int(o[0]),1),False) for o in O[2:]]')
rb("dalle_poly(B,Q,zm,.24,(),PQ_,BLC,2.4)","dalle_poly(B,Q,zm,.24,(),PQ_,PLF,2.4)")
# tour
rb("BR if k<4 else BLC,BLC,trous=O);[fen(B,r,o,VERT,(k+i)%2==0,.35,k,None,1) for o in O if o[2]>z+.5]","BR if k<4 else PIB,ENT,trous=O);[fen2(B,r,o,S_GA,(k*3+i,k+1),(k+i)%2==0) for o in O if o[2]>z+.5]")
rb("PQ_ if k<n else DL,BLC,2.6)","PQ_ if k<n else DL,PLF,2.6)")
rb('B.boite(r,0,w,z,z+1.,-.3,0,BLC,"xXzZ");B.boite(r,-.1,w+.1,z+1.,z+1.1,-.38,.1,BB,"xXyYzZ")','FA.balustrade(B,r.a(0,0,-.16),.5,w-.5,z,1.1,pas=.32)')
rb('B.boite(r,-.25,w+.25,z+3.4,z+3.9,-.6,.25,BLC,"xXyYzZ")','(B.boite(r,0,w,z+3.4,z+3.9,-.6,.0,BLC,"yYzZ"),FA.corniche(B,r,w,z+3.2,PIB,h=.75,pas=.6),coiffe(B,r,w,z,i))')
i=b.index("        a,b_=r.p(-.35,z+3.9,.35)");j=b.index("\n",i);b=b[:i]+b[j+1:]
rb("k==4 and horloge(B,r,w/2,z+1.75,2.9,.02)","k==4 and (horloge(B,r,w/2,z+1.75,2.9,.02),FA.corniche(B,r,w,z-.35,PIB,h=.7,pas=.6))")
rb("z+8.4),(0,0,z+10.2)],.05","z+10.3),(0,0,z+12.6)],.05");rb("B.tour((0,0,z+9.),[(0,0),(.22,.18),(0,.42)]","B.tour((0,0,z+11.),[(0,0),(.22,.18),(0,.42)]")
# halle des quais, passerelle
rb("else:\n                (c,e)","else:\n                (c,e)") if "else:\n                (c,e)" in b else None
rb("PT[('vert','creme')[k]],\"xXyYZz\",0,True)","PEI,\"xXyYZz\",VERT,True)");rb("VE if i in(2,3) else PE,CREME,True)","VE if i in(2,3) else PEI,VERT,True)")
# poste
rb("dalle_poly(B,rc(-5.2,5.2,-3.1,2.62),Z[2],.3,(),TO_,BLC,2.6);","toit_poste(B,Z);");i=b.index("[garde_c(B,p,q,Z[2],VERT,'fer')");j=b.index('\n',i);b=b[:i]+b[j:]
i=b.index("B.escalier((1.2,3.35,z),(-1,0)");j=b.index('\n',i);b=b[:i]+"garde(B,[(1.05,3.95,z),(1.05,2.7,z)],1.05,VERT,plinthe=False);[B.tube([(x,3.9,0),(x,3.9,z)],.05,PE,6,VERT) for x in(2.6,1.25)]"+b[j:]
rb("z,zt,.16,PT['vert'],PT['creme'],trous=O)","z,zt,.16,PT['vert'],ENT,trous=O)");rb("[fen(B,r,o,VERT,i==2,.28,i,None,1) for o in O if o[2]>.5];B.boite(r,0,L,z-.3","[fen2(B,r,o,S_AT,(i,1),i==2) if o[2]>.5 else porte_p(B,r,o,i==0) for o in O];B.boite(r,0,L,z-.3")
# rotonde
rb("[fen(B,r,o,VERT,(j+k)%4==0,.35,j,None,2) for j,o in enumerate(O) if o[2]>.5];[B.boite(r,x-.28,x+.28,-.6,H1,0,.2,BR,\"xXZ\")","[fen_i(B,r,o,j) for j,o in enumerate(O)];[B.boite(r,x-.28,x+.28,-.6,H1,0,.2,PIB,\"xXZ\")")
rb("[fen(B,r,o,VERT,j==1,.35,j,None,2) for j,o in enumerate(O) if o[2]>.5]","[fen_i(B,r,o,j) for j,o in enumerate(O)]")
rb("c=PT[('vert','bleu','orange','vert','bleu')[k]]","c=PT['vert'];fronton(B,r,.25,L0-.25,H0-.02,1.7,S_AT,1.,.45);B.loin or sn(B,r,'q%d'%(k+1) if k<4 else 'atelier',L0/2,H0+.95,.95 if k<4 else 1.9,None,.03)")
rb(",VE if v else MT,0,True,VE if v else W_)\n        for a_ in",",VE if v else PEI,0 if v else VERT,True,VE if v else W_)\n        for a_ in")
rb("e=(H1,H0+.1)","B.boite(r,-.05,L+.05,-.6,.62,-.02,.06,PIB,'xXYZ') if s>0 else None;e=(H1,H0+.1)")
# depot
rb("(CR['jaune'],BR)[i%2],ENT","BR,ENT") if "(CR['jaune'],BR)[i%2],ENT" in b else rb("(CR['jaune'],BR)[i%2],BLC,trous=sorted(O));[fen(B,r,o,BL_,j%3==0,.3,j,None,1)","BR,ENT,trous=sorted(O));[fen2(B,r,o,S_AT,(j,1),j%3==0)")
rb("[B.boite(r,x-.22,x+.22,0,H,0,.14,BR,\"xXZ\")","[B.boite(r,x-.26,x+.26,0,H,0,.16,PIB,\"xXZ\")");rb("BR if i%2==0 else BLC,\"yYZ\")","PIB,\"yYZ\")")
rb("VE if v else MT,0,True,VE if v else W_)\n    for x in np.arange(-15","VE if v else PEI,0 if v else VERT,True,VE if v else W_)\n    toit_depot(B,X,Y,H)\n    for x in np.arange(-15")
i=b.index("def depot(B):");b=b[:i]+b[i:].replace('BLEU','VERT').replace("PT['bleu']","PT['vert']").replace("-r.z,BLC)","-r.z,ENT)")
i=b.index('def depot(B):');rb("for x in(-15.,-11.,-6.,8.,12.)]","for x in(-15.9,-13.7,-9.9,-7.7,-3.9,-1.8,1.2,7.4,9.6,13.6,15.8)]");rb("sale2(B,r,L,0,H,i+2,sorted(O))","murs_depot(B,r,L,i)")
# dedans (dedans_gm.py)
rb("verriere(B,X,4.2,H+.2,-Y,Y,12 if not B.loin else 6,VERT)","verriere_h(B,X,4.2,H+.2,-Y,Y,12 if not B.loin else 6,VERT)")
rb("marches(B,(-7.35,8.6,0),(0,-1),7.2,zm,2.1,CA,BLC,True)","escalier_hall(B,zm)")
i=b.index("    for j,y in enumerate((-.6,1.9,4.4)):");j=b.index("    plaque(B,R((xi-.08",i);b=b[:i]+"    guichets_hall(B)\n"+b[j:]
i=b.index("def hall(B):");j=b.index("def tour(B):");h_=b[i:j];print('bancs du hall otes',h_.count('banc('));h_=h_.replace(' banc(',' SANSB(').replace('[banc(','[SANSB(').replace(';banc(',';SANSB(');b=b[:i]+h_+b[j:]
rb("(4.4,-5.)","(4.6,-8.6)")
rb("if __name__=='__main__':","SANSB=lambda *a,**k:None\nF={n:nomme(n,f) for n,f in F.items()}\nif __name__=='__main__':")
rb("PQ_,BLC,2.","PQ_,PLF,2.");open('bat_gm.py','w',encoding='utf8').write(b)
m=open('avant/imm_gm.py',encoding='utf8').read()
for a,c in(("CL=CR[('blanc','jaune','blanc','menthe','rose')[(g+k)%5]] if u!='atelier' else BL","CL=(ENT,SAU,OCB,ENT,SAU)[(g+k)%5]"),("/2/(21 if k<4 else 34)))","/2/34))"),(".14,g+k,CR['blanc'],lint",".14,g+k,CL,lint")):
    if a in m: m=m.replace(a,c)
    else: print('absent',a[:50])
open('imm_gm.py','w',encoding='utf8').write(m)
