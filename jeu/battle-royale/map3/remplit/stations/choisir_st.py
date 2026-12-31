"""choisir_st.py : ecrit sites_st.json, cours.json (avec `appui` : le plan vient de la cour d'origine), acces.json"""
from base_st import *
NEUVES=[('station de l ecran',143,-557,59,32,24),('station du garagiste',-187,-262,12,38,28),('station brulee',128,-217,334,32,24)]
ANNEXES=dict([('station des champs',(15,35,-8,22)),('station du port',(-34,-15,-7,16)),('station de la grande route',(15,35,-6.5,22))])
ANX2={'station de l ecran':(14,30,-9,12),'station du garagiste':(-19,9,12,28)}      # annexes des neuves
X,a,s=prepare();S=[];C=[];V=[];r2=lambda p:[[round(float(x),2),round(float(y),2)] for x,y in p]
for z in json.load(open(ICI+'../scenes/sites.json')):
    if z['nom'] in ANNEXES:
        u0,u1,v0,v1=ANNEXES[z['nom']];k=1.6;q=[(u0,v0),(u1-k,v0),(u1,v0+k),(u1,v1-k),(u1-k,v1),(u0,v1)] if u0>0 else [(u0,v0+k),(u0+k,v0),(u1,v0),(u1,v1),(u0+k,v1),(u0,v1-k)];S.append(dict(nom=z['nom'],x=z['x'],y=z['y'],cap=z['cap'],vieux=1,L=34,P=28))
        C.append(dict(nom=z['nom']+' : parking',pts=r2(rep(z['x'],z['y'],z['cap'],*w) for w in q),sol='asphalte',appui=z['cour']))
for nom,x,y,cp,L,P in NEUVES:
    d,c0,n,co=X.route(x,y);c0+=0 if co>0 else 180;c=min((round((c0+e)%360,1) for e in(0,15,-15)),key=lambda q:abs((q-cp+180)%360-180));poly=[rep(x,y,c,*w) for w in coin(L,P)];PS.aplat(X.H,poly);G0=a.G.copy()
    for acs in([(L/2-1,-P/2+6,180),(-L/2+1,-P/2+6,0)],[(L/2-6,-P/2+1,90),(-L/2+6,-P/2+1,90)],[(L/2-1,-P/2+6,180),(-L/2+6,-P/2+1,90)],[(L/2-6,-P/2+1,90),(-L/2+1,-P/2+6,0)]):
        a.G[:]=G0;vo=[]
        for U,W,h in acs:
            b=s.voie(*rep(x,y,c,U,W),c+h,4.5,poly)
            if not b: break
            vo.append(b);a.disques(np.array(b[1]),3.1,R.ROUTE)
        if len(vo)==2: break
    assert len(vo)==2,nom
    S.append(dict(nom=nom,x=x,y=y,cap=c,L=L,P=P));C.append(dict(nom=nom,pts=r2(poly),sol='asphalte'))
    if nom in ANX2: u0,u1,v0,v1=ANX2[nom];C.append(dict(nom=nom+' : parking',pts=r2(rep(x,y,c,*w) for w in((u0,v0),(u1,v0),(u1,v1),(u0,v1))),sol='asphalte',appui=C[-1]['pts']))
    print(nom,c,'bosse',round(float(np.abs(np.array([X.H[1280-int(q[1]),int(q[0])+1280] for q in poly])).mean()),1))
    for i,b in enumerate(vo):
        t=math.radians(c);lo=[(round(float((e-x)*math.cos(t)+(f-y)*math.sin(t)),1),round(float(-(e-x)*math.sin(t)+(f-y)*math.cos(t)),1)) for e,f in b[1][::8]]
        dd=X.TV.query(b[1][0])[1];h=X.V[dd][4];print('  acces',i+1,b[2],'long',round(b[0]),'rayon',b[3],'pente',b[4],'route',round(float(h),2),'champ',round(X.sol(*b[1][0]),2),'local',lo)
        V.append(dict(nom='acces_%s_%d'%(nom.replace(' ','_'),i+1),main=1,l=4.5,pts=r2(b[1][::4]),hb=round(X.sol(*b[1][-1]),2),route=b[2],rayon=b[3],pente=b[4],long=round(b[0])))
for f,o in(('sites_st.json',S),('cours.json',C),('acces.json',V)): json.dump(o,open(ICI+f,'w',encoding='utf8'),ensure_ascii=False,indent=0)
