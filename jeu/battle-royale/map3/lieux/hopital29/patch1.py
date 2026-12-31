import re
def ed(f,L):
    t=open(f,encoding='utf8').read()
    for a,b,*n in L:
        assert a in t,(f,a[:90]);t=t.replace(a,b,n[0] if n else 1)
    open(f,'w',encoding='utf8').write(t)
if __name__=="__main__": ed('noms.py',[("t=open(S+'vertige/donnees/'+f","t=open(S+'hopital29/donnees/vt/'+f")])
if __name__=="__main__": ed('lib_sf.py',[
("from base27 import toit2,pignon\n",'''from base27 import toit2,pignon
garde.__defaults__=(1.05,JAUNE,None,True,1.0,True)       # joueur, 28 dec. : un poteau tous les metres, partout
def volees(B,x0,x1,y0,ym,yn,zk,h,w=1.45,m=BB,droite=False,fond=False,xg=None,t=JAUNE):
    """two flights and their landing (which touches the walls: xg, yn); rails with a post every metre follow the steps and meet on the landing. droite, fond: that side is open, it gets its rail too"""
    marches(B,(x0,y0,zk),(0,1),ym-y0,h/2,w,m,m,plein=False,ep=.2);a,b_=(xg if xg is not None else x0-w/2),x1+w/2;zm,zh=zk+h/2,zk+h;dalle_poly(B,rect(a,b_,ym,yn),zm,.2);marches(B,(x1,ym,zm),(0,-1),ym-y0,h/2,w,m,m,plein=False,ep=.2)
    if B.loin: return
    xm=(x0+x1)/2;g=lambda P,bu:garde(B,P,.98,t,bute=bu,plinthe=False);g([(xm-.05,y0+.06,zk+.03),(xm-.05,ym,zm)],False);g([(xm-.05,ym,zm),(xm-.05,ym+.1,zm),(xm+.05,ym+.1,zm),(xm+.05,ym,zm)],False);g([(xm+.05,ym,zm),(xm+.05,y0+.06,zh-.03)],False);B.pres and B.tube([(xm+.05,y0+.06,zh+.95),(xm-.05,y0+.06,zh+1.01)],.024,PE,6,t)
    if droite: e=b_-.04;g([(e,yn-.06,zm),(e,ym,zm),(e,y0+.06,zh-.03)],True)
    if fond: g([(a+.06,yn-.05,zm),(b_-.04,yn-.05,zm)],True)
'''),
("BRQ=_w_('brique'","IN_=_w_('enduit','sf_enduit',2.);INT={Fb:0,Fm:VTENDRE,Fc:CIELP,Fe:OCRE,Fo:21,Fj:JPALE}      # dedans : enduit lisse peint, une seule image, la teinte fait la couleur\nBRQ=_w_('brique'"),
("def cloison(B,p,q,z,zt,T=(),t=VTENDRE,m=Fb,mi=None,ep=.12,main=True):\n    r=mur6(B,p,q,z,zt,ep,m,mi or m,trous=sorted(T));L=math.dist(p,q)",
'''def feuille(B,r,W,h,t):
    """a door leaf that fills its frame: x from the hinge 0 to W, y up, seen from both sides"""
    B.boite(r,0,W,.015,h,-.022,.022,PE,"xXyYzZ",t);u=W*.5;[(B.boite(r.a(0,0,s*.022),u-.2,u+.2,1.15,1.95,*sorted((0,s*.012)),PE,"xXyYzZ",BL_),B.boite(r.a(0,0,s*.034),u-.15,u+.15,1.2,1.9,*sorted((0,s*.004)),PE,"zZ",CIELP),B.boite(r.a(0,0,s*.022),.04,W-.04,.05,.32,*sorted((0,s*.008)),PE,"yYzZ",GRIS),B.boite(r.a(0,0,s*.022),W-.13,W-.10,.92,1.18,*sorted((.0,s*.05)),PE,"xXyYzZ",SOMBRE)) for s in(-1,1)]
def feuille_v(B,r,W,h,t):
    """a glass leaf in its frame"""
    [B.boite(r,*q,-.025,.025,PE,"xXyYzZ",t) for q in((0,.09,.015,h),(W-.09,W,.015,h),(.09,W-.09,.015,.34),(.09,W-.09,h-.1,h),(.09,W-.09,1.0,1.07))];B.face(r,[(.09,.34,0),(W-.09,.34,0),(W-.09,h-.1,0),(.09,h-.1,0)],VE);[B.boite(r,W-.17,W-.13,.85,1.35,*sorted((s*.025,s*.075)),PE,"xXyYzZ",GRIS) for s in(-1,1)]
def cloison(B,p,q,z,zt,T=(),t=VTENDRE,m=Fb,mi=None,ep=.14,main=True,bat=()):
    """an inner wall 14 cm thick, smooth paint on both faces, its frames, and its doors open against the wall (bat: +1 the leaf lies after the opening, -1 before, 0 none)"""
    mi=mi or m;T=list(T);BT={round(o[0],3):(bat[i] if i<len(bat) else None) for i,o in enumerate(T)};r=mur6(B,p,q,z,zt,ep,IN_ if m in INT else m,IN_ if mi in INT else mi,INT.get(m,0),INT.get(mi,0),trous=sorted(T));L=math.dist(p,q)'''),
("    for o in T:\n        if o[2]<z+.3: [B.boite(r,u-.05,u+.05,z,o[3]+.06",'''    for o in T:
        W=o[1]-o[0];s=BT[round(o[0],3)]
        if s is None: s=1 if o[1]+W+.1<L else -1 if o[0]-W-.1>0 else 0
        if s and 1.<W<1.5 and o[2]<z+.3: k=1 if s>0 else -1;feuille(B,r.a(o[1]+.06 if s>0 else o[0]-.06,z,-ep-.075) if s>0 else R(r.p(o[0]-.06,z,-ep-.075),-r.x,r.y),W-.02,o[3]-z-.02,t)
        if o[2]<z+.3: [B.boite(r,u-.05,u+.05,z,o[3]+.06'''),
("u0,v0,u1,v1=(a+1.5)/1024,(b_+1.5)/2048,(a+cw-1.5)/1024,(b_+ch-1.5)/2048;","KW,KH=CLE['_'];u0,v0,u1,v1=(a+1)/KW,(b_+1)/KH,(a+cw-1)/KW,(b_+ch-1)/KH;LARG[k]=max(LARG.get(k,0),w);"),
("def sn(B,r,k,x,y,w,h=None,dz=.012):","LARG={}\ndef sn(B,r,k,x,y,w,h=None,dz=.012):"),
])
t=open('lib_sf.py').read();t=t.replace("CLE=json.load(open(D+'donnees/signes_sf.json'))","CLE={'_':(1024,2048),**json.load(open(D+'donnees/signes_sf.json'))}");open('lib_sf.py','w').write(t)
if __name__=="__main__": ed('bat_sf.py',[
('EP,S[\'m0\'] if k==0 else S[\'m\'](k),Fb,trous=al)','EP,S[\'m0\'] if k==0 else S[\'m\'](k),IN_,trous=al)'),
# portes de facade : deux battants vitres ouverts vers le dedans
("            if c=='D' and B.pres:","            if c in 'db' and B.pres: W_d=(o[1]-o[0])/2-.01;k_a=78 if c=='d' else 84;[feuille_v(B,R(r.p(u,z,-.16),*(lambda c_,s_:(r.x*s*c_-r.z*s_,r.y))(math.cos(math.radians(k_a)),math.sin(math.radians(k_a)))),W_d,o[3]-z-.02,S['tv']) for u,s in((o[0]+.03,1),(o[1]-.03,-1))]\n            if c=='D' and B.pres:"),
# escalier : la tremie et les paliers touchent les murs
("if 'E' in pr: j=pr.index('E');xc=X0+j*w+1.78;ys=min(cw+.25,Y-EP-4.47);T=(xc-1.6,xc+1.6,ys,ys+4.45)","if 'E' in pr: j=pr.index('E');xe=X0+j*w;ys=min(cw+.25,Y-EP-4.47);T=(xe,xe+3.12,ys,Y-EP)"),
("volees(B,T[0]+.825,T[1]-.825,T[2],T[2]+3.,T[3],z,Z[k+1]-z,1.45,BB);k and garde(B,[(T[1]+.05,T[2]+.1,z),(T[1]+.05,T[3],z)],1.05,S['tv'],plinthe=False);B.pres and (B.lampes","volees(B,T[0]+.735,T[1]-.785,T[2],T[2]+3.,T[3]+.02,z,Z[k+1]-z,1.47,BB,droite=True,xg=T[0]-.02,t=S['tv']);k and garde(B,[(T[1]+.05,T[2]+.1,z),(T[1]+.05,T[3],z)],1.05,S['tv'],plinthe=False);B.pres and (B.lampes"),
("ouv.append((dx-.66,dx+.66,z,z+2.28));x1-x0>7 and ouv.append((dx+s*(x1-x0-2.4)-.66,dx+s*(x1-x0-2.4)+.66,z,z+2.28))","ouv.append((dx-.66,dx+.66,z,z+2.28,1));x1-x0>7 and ouv.append((dx+s*(x1-x0-2.4)-.66,dx+s*(x1-x0-2.4)+.66,z,z+2.28,-1))"),
("cloison(B,p,q,z,zt,O,S['ct'] or S['tv'],Fb,(Fb,Fm,Fe,Fc)[(k+g0)%4])","cloison(B,p,q,z,zt,O,S['ct'] or S['tv'],Fb,(Fb,Fm,Fe,Fc)[(k+g0)%4],bat=[t[4] for t in o])"),
("r=mur6(B,p,q,z,zt,EP,Fb,(Fm,Fe,Fc)[k%3],trous","r=mur6(B,p,q,z,zt,EP,IN_,IN_,0,(VTENDRE,OCRE,CIELP)[k%3],trous"),
("volees(B,T[0]+.825,T[1]-.825,T[2],T[2]+3.,T[3],z,Z[k+1]-z,1.45,BB);cloison(B,(T[0]-.02,T[3])","volees(B,T[0]+.825,T[1]-.825,T[2],T[2]+3.,T[3],z,Z[k+1]-z,1.45,BB,droite=True,fond=True,xg=T[0]+.05,t=CT[k]);cloison(B,(T[0]-.02,T[3])"),
("bx(B,SOL,4.,7.,.8,4.4,z,zt,(Fm,Fo,Fc,Fm,Fj)[k],\"xXyY\",0,True)","bx(B,SOL,4.,7.,.8,4.4,z,zt,IN_,\"xXyY\",(VTENDRE,21,CIELP,VTENDRE,JPALE)[k],True)"),
("volees(B,-.775,.775,T[2],T[2]+3.,T[3],z,Z[k+1]-z,1.45,BB)","volees(B,-.775,.775,T[2],T[2]+3.,T[3],z,Z[k+1]-z,1.45,BB,droite=True,fond=True,xg=T[0]+.05,t=(ORANGE,BLEU)[k])"),
("cheminee, rayee" if 0 else "[(4.6,6.4,-5.2,1.0)],6,plus=plus_cent,moi=BB)","[(4.6,6.4,-5.2,1.0)],6,plus=plus_cent,moi=IN_)"),
("NM=6,sol=MS,moi=BB,plus=lambda B:ens(B,mural(0,-5.06,4.05,0),'garage'","NM=6,sol=MS,moi=IN_,plus=lambda B:ens(B,mural(0,-5.06,4.05,0),'garage'"),
("ens(B,o,'hopital',0,0,9.2,VERT,.14,-.07)","ens(B,o,'hopital',0,0,8.1,VERT,.14,-.07)"),
# sous-sol : marches entre deux murs, main courante tenue au mur
("[B.tube([(x,y0,.95),(x,y0+s*6.1,z0+.95)],.024,PE,6,JAUNE) for x in(xm-1.3,xm+1.3)]",
 "[(bx(B,SOL,*sorted((xm+e*.9,x1 if e>0 else x0)),*sorted((y0,y0+s*6.1)),z0,-.04,IN_,'xXyY',OCRE,True),B.tube([(xm+e*.82,y0-s*.02,.95),(xm+e*.82,y0+s*6.1,z0+.95),(xm+e*.82,y0+s*6.5,z0+.95)],.024,PE,6,JAUNE),[B.tube([(xm+e*.82,y0+s*6.1*g/6,z0*g/6+.95),(xm+e*.82,y0+s*6.1*g/6,z0*g/6+.86),(xm+e*.91,y0+s*6.1*g/6,z0*g/6+.86)],.014,PE,5,GRIS) for g in np.arange(1.5,6.1,.9)]) for e in(-1,1)]"),
# la porte du toit remplit son cadre
("e in BATT and fab(P,'tf_porte',KIT['tf_porte'],8)","e in BATT and fab(P,'sf_porte',sf_porte,8)"),
("BATT.pop(e,None);P=Paquet()","BATT.pop(e,None);P=Paquet();LARG.clear()"),
("ecrit(P,e)\n","ecrit(P,e);_j=D+'donnees/larg.json';_l=json.load(open(_j)) if os.path.exists(_j) else {};_l[e]=dict(LARG);json.dump(_l,open(_j,'w'))\n"),
("def style(m0,","def batt(n,x,y,z,a): BATT.setdefault(n,[]).append(dict(x=round(x,3),y=round(y,3),z=z,a=a,w=1.27,h=2.34,s=1,o=95,m='sf_porte',t='metal',d=[round(x+.635*math.cos(math.radians(a)),3),round(y+.635*math.sin(math.radians(a)),3)],v='s'))\ndef sf_porte(B): feuille(B,R((0,0,0),(1,0,0),(0,0,1)),1.27,2.34,ORANGE);sn(B,R((0,0,0),(1,0,0),(0,0,1)),'sortie',.635,2.1,.7,None,.03)\ndef style(m0,"),
("exec(_t[_t.index('def dessus')","import os\nexec(_t[_t.index('def dessus')"),
('.replace("CR[\'blanc\']","Fb").replace("    for p,q,t in(((a-o"','.replace("batt(nm,a-o+1.83,","batt(nm,a-o+1.815,").replace("CR[\'blanc\']","Fb").replace("    for p,q,t in(((a-o"'),
])
if __name__=="__main__": ed('kit_sf.py',[("ecrit(P,'sf_kit')","ecrit(P,'sf_kit');import os;_j=D+'donnees/larg.json';_l=json.load(open(_j)) if os.path.exists(_j) else {};_l['kit']=dict(LARG);json.dump(_l,open(_j,'w'))")])
if __name__=="__main__": ed('matieres_sf.py',[("(1-.09*np.clip(st*2.2-1,0,1))","(1-.025*np.clip(st*2.2-1,0,1))"),("(1-.20*g-.16*tr)","(1-.09*g-.05*tr)"),
("# brique claire\n","# dedans : enduit lisse peint, uni ; un grain tres leger\nsv('sf_enduit_col',petit(np.array([.955,.955,.935])*(.985+.02*B1+.012*(q0-.5))[...,None],320),80)\n# brique claire\n")])
