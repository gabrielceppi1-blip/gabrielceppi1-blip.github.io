import sys
D=sys.path[0]+'/../'
class F:
    def __init__(s,p):s.p=D+p;s.t=open(s.p,encoding='utf8').read()
    def r(s,a,b,n=1):
        assert s.t.count(a)==n,(s.p,s.t.count(a),a[:100]);s.t=s.t.replace(a,b);return s
    def w(s):open(s.p,'w',encoding='utf8').write(s.t)
P=F('neuf/deux_pose.js')
P.r("sol_fonte:['Dalle',[.92,.86,.78],.21,.93]","sol_fonte:['Beton',[.88,.81,.72],.24,.9]")
P.r("brique:['Brique rouge',[.92,.84,.78],.5]","brique:['Brique rouge',[.90,.85,.80],.5]")
P.r("pierre_taille:['Dalle',[1.55,1.36,1.08],.45,.9,0,0,1],enduit:['Dalle',[1.5,1.38,1.16],.3]","pierre_taille:['Beton',[1.42,1.26,1.0],.55,.9,0,0,1]")
P.r("larme:['Acier sombre',[2.7,2.6,2.5],1,.55,.4,0,1]","larme:['Acier sombre',[1.75,1.85,2.1],1,.5,.45,0,1]")
P.r("ocre:['Acier galvanise',[.62,.38,.10],.7,.55,.25,0,1],","ocre:['Acier galvanise',[.62,.38,.10],.7,.55,.25,0,1],rouge:['Acier galvanise',[.46,.085,.055],.7,.5,.25,0,1],")
for a in("planches_mouillees:['Planches de mur',[.62,.56,.48],.7,.45,0,0,1]","planches_grises:['Planches de mur',[1.15,1.05,.92],.6,.9,0,0,1]","volet:['Planches de mur',[.42,.78,.70],.7,.8,0,0,1]"):P.r(a,a[:-2]+"2]")
P.r("suie:['Dalle',","suie:['Beton',")
# the sheets of the game are read from the top
P.r("const a=cel%cote/cote,b=1-((cel/cote|0)+1)/cote,e=.004;","const a=cel%cote/cote,b=(cel/cote|0)/cote,e=.004;")
P.r("b+(j>1?1/cote-e:e))","b+(j>1?e:1/cote-e))")
# beams of sun with soft sides
P.r("voiles(D.rais??[],'rais',null,","{const[c,p]=toile(64,4),g=p.createLinearGradient(0,0,64,0);for(const[k,o]of[[0,0],[.22,.55],[.5,1],[.78,.55],[1,0]])g.addColorStop(k,`rgba(255,255,255,${o})`);p.fillStyle=g;p.fillRect(0,0,64,4);D.rais_=new T.CanvasTexture(c)}voiles(D.rais??[],'rais',D.rais_,")
# the water: clear, a little white only where the wheel beats it
P.r("color:0x7fb0a4,roughness:.10,metalness:0,transparent:true,opacity:.60","color:0x5f958c,roughness:.07,metalness:0,transparent:true,opacity:.50")
P.r("fil=smoothstep(.60,.70,nE(vec2(w.x*3.4,(w.y-tE*.85)*.42)+3.))*.16;","fil=smoothstep(.66,.74,nE(vec2(w.x*4.2,(w.y-tE*.85)*.5)+3.))*.05;")
P.r("roue=exp(-pow(max(0.,abs(w.y)-2.8),2.)*1.1)","roue=exp(-pow(max(0.,abs(w.y)-2.75),2.)*2.6)")
P.r("bord*smoothstep(.56,.66,b)*.35","bord*smoothstep(.60,.70,b)*.16")
P.r("diffuseColor.rgb*(.72+.62*b)","diffuseColor.rgb*(.84+.32*b)")
P.r("*.105,1.,-","*.075,1.,-").r("/e*.105));","/e*.075));")
# paint less rubbed out, stains a little stronger
P.r("for(let i=0;i<9000;i++){q.fillStyle=`rgba(0,0,0,${R(.25,.9)})`","for(let i=0;i<6500;i++){q.fillStyle=`rgba(0,0,0,${R(.2,.8)})`")
P.r("p.globalAlpha=.82;p.drawImage(k,0,0)","p.globalAlpha=.9;p.drawImage(k,0,0)")
P.r("r()*5|0],R(.05,.20));","r()*5|0],R(.08,.27));")
P.w()
C=F('outils/cartes.py')
C.r("""    def flask(s,x,y,n,w,h,col,feu=0):""","""    def palette(s,x,y,z,w,h,yaw=0,ton=0):
        \"\"\"one pallet, 14.5 cm high: boards, three runners, three soles\"\"\"
        a=math.radians(yaw);ca,sa=math.cos(a),math.sin(a);P_=lambda u,v:(x+u*ca-v*sa,y+u*sa+v*ca);m='planches_grises' if ton%3 else 'planches'
        for i in range(6): q=P_((i-2.5)*(w-.12)/5,0);s.face(m if (i+ton)%4 else 'planches_claires',q[0],q[1],z+.120,.12 if i%2 else .145,h,.022,yaw,31)
        for v in (-1,0,1): q=P_(0,v*(h/2-.05));s.face('bois_sombre',q[0],q[1],z+.022,w-.02,.09,.098,yaw,15);s.face(m,q[0],q[1],z,w,.10,.022,yaw,15)
    def drums(s,x,y,w,h):
        \"\"\"four painted drums on a pallet, twice\"\"\"
        L=('bleu','rouge','bleu','vert_machine','ocre','bleu','rouille','rouge')
        for k in range(2):
            z=k*1.11;s.palette(x,y,z,w,h,90*k,k)
            for i in range(4):
                u,v=((-.37,-.35),(.37,-.35),(.37,.35),(-.37,.35))[i];u+=.02*((i*3+k)%3-1);v+=.02*((i+k*2)%3-1);m=L[(i+k*4+int(abs(x)))%8]
                s.cyl(m,x+u,y+v,z+.145,.285,.895,18,f=2)
                for q in (.29,.60,.878): s.cyl(m,x+u,y+v,z+.145+q-.015,.297,.03,18,f=2)
                if k: s.cyl('fer',x+u,y+v,z+1.04,.262,.004,16,f=2);s.cyl('fer_clair',x+u+.15,y+v+.08,z+1.04,.035,.02,8,f=2)
    def flask(s,x,y,n,w,h,col,feu=0):""")
C.r("                    for k in range(2): c.modele('palettes',X_,Y_,k*1.11,w,h_,1.10,k*180)","                    for k in range(15): c.palette(X_+.012*((k*7)%5-2),Y_+.012*((k*3)%5-2),k*.147,w-.06,h_-.04,((k*5)%7-3)*.7+(180 if k%2 else 0),k)")
C.r("                    for k in range(2): c.modele('palette_seule',X_,Y_,k*1.11,w,h_,.17,90*k);c.modele('futs_peints',X_,Y_,.165+k*1.11,w-.06,h_-.1,.94,180*k)","                    c.drums(X_,Y_,w,h_)")
C.r("            for k in range(4-i): c.bx('fer_clair',x,y-.9+k*.6+i*.3,i*.34,1.3,.5,.32)","""            for k in range(4-i):
                with c.seul(): c.bx('fer_clair',x,y-.9+k*.6+i*.3,i*.34,1.3,.5,.32)
                # pigs of iron, eight in the place of each block
                for u in (-.33,.33):
                    for v in (-.125,.125):
                        for e in (0,1): c.face('fonte' if (i+k+e)%3 else 'fer_clair',x+u+.012*((k+e*2)%3-1),y-.9+k*.6+i*.3+v,i*.34+e*.165,.625,.235,.155,((k*3+e*5+i)%5-2)*.8,31)""")
C.r("""            if up in('e','w'): s.wedge('fer',x0,x1,q[0],q[1],z0-.02,z1-.14,up,f=2)
            else: s.wedge('fer',q[0],q[1],y0,y1,z0-.02,z1-.14,up,f=2)""","""            cote='fer' if m=='larme' else 'planches_mouillees'
            if up in('e','w'): s.wedge(cote,x0,x1,q[0],q[1],z0-.02,z1-.14,up,f=2)
            else: s.wedge(cote,q[0],q[1],y0,y1,z0-.02,z1-.14,up,f=2)""")
C.r("c.rais.append([[*[[R(v) for v in q] for q in A_],*[[R(q[0]+sx_*tt),R(q[1]+sy_*tt),.02] for q in A_[::-1]]],[o,o,0,0]])","c.rais.append([[*[[R(v) for v in q] for q in A_],*[[R(q[0]+sx_*tt),R(q[1]+sy_*tt),.02] for q in A_[::-1]]],[o*1.25,o*1.25,0,0]])")
C.r("[*S_(-2.5,4.5),.06,2.6,2.6,0,.55,1]","[*S_(-2.5,4.5),.06,2.6,2.6,0,.30,1]").r("[*S_(-5.2,4.5),.05,5.6,1.3,0,.30,1]","[*S_(-5.2,4.5),.05,5.6,1.3,0,.20,1]")
C.w()
V=F('outils/dm_vues.sh');V.r("['m4',-5,6.65,15,-9.5,7.3,4,78]","['m4',-4,6.65,9.6,-10,7.7,-3,76]");V.w()
