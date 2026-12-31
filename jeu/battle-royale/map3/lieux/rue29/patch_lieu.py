t=open('lieu_vt.py.rue',encoding='utf8').read().replace('equipes/rue/','equipes/rue29/')
def rp(a,b):
    global t
    assert t.count(a)==1,(t.count(a),a[:90]);t=t.replace(a,b)
i=t.index('def formes(G):');j=t.index('FO={};NIV={}')
t=t[:i]+'''import un_sol as US
FOSSES=[(-35.5,-6.5),(-19.,-9.5),(-17.,15.),(-45.,7.5)]      # les quatre arbres de la place : chacun dans son rond de terre borde
def formes(G):
    """one ground (rule 11): street, pavement, square and lawns share the whole town, no hole, no overlap, up to the walls"""
    w=lambda P:[W(*q) for q in P];AX=[w(P) for P,_ in PB.RUES];ba={n:sh.Polygon(w(PB.contour_b(n))) for n in PB.BAT};ro=[w(P) for P in PB.routes(G,175)];RO=sh.union_all([sh.LineString(p).buffer(.01) for p in ro]);pl=sh.Polygon(w(PB.PLACE)).buffer(-2.5).buffer(5.).buffer(-2.5)
    fo=sh.union_all([sh.Point(*W(*q)).buffer(1.1,quad_segs=5) for q in FOSSES]);cl=sh.union_all([*[b.buffer(4.2) for b in ba.values()],*[sh.LineString(a).buffer(l+2.1,quad_segs=8) for a,(_,l) in zip(AX,PB.RUES)],pl.buffer(2.)]).buffer(PB.SERRE).buffer(-PB.SERRE).difference(RO.buffer(8.5));cl=max(sh.get_parts(cl),key=lambda g:g.area);cl=sh.Polygon(cl.exterior).difference(RO.buffer(8.5));cl=max(sh.get_parts(cl),key=lambda g:g.area) if cl.geom_type!='Polygon' else cl
    o=US.zones([(a,l) for a,(_,l) in zip(AX,PB.RUES)],ba,cl,ro,pl,[sh.Polygon(w(q)) for q in PB.BAIES],[sh.Polygon(w(q)) for q in PB.PAVES]);o['place']=o['place'].difference(fo);o['vert']=o['vert'].union(fo);o['trot']=o['trot'].difference(fo);o['axes']=AX;o['clos']=cl;o['dehors']=cl.buffer(30.).difference(cl).difference(RO.buffer(6.5)).difference(o['rue'].buffer(1.));return o
'''+t[j:]
rp("n1,n2=bruit(5.,1),bruit(2.2,2);cible=hs+.10*n1*s01((RU-1.)/3.)*s01((DBM-4)/4.)*(~pl)","ZB.update({n:v for n,v in PB.ZFIX.items() if n in ZB});n1,n2=bruit(5.,1),bruit(2.2,2);cible=hs.copy()")
i=t.index("    for n,d in DB.items(): e=1-s01((d-(2.6");j=t.index("    # the streets lie 12 cm lower")
t=t[:i]+'''    for n,d in DB.items(): pp=.3+1.9*s01((dr-7.)/4.);e=1-s01((d-pp)/8.);w=e**2/(np.maximum(d-pp,0)+.12)**2;poi=np.maximum(poi,e);som+=w;gr['_']=gr.get('_',0)+w*(ZB[n]+.07)      # the visible ground comes to 5 cm under the door sills (floor at +0.13), flat on 2.2 m
    cible=cible*(1-poi)+gr['_']/np.maximum(som,1e-9)*poi;g_=nd.gaussian_filter(cible,2.6);w=s01((DBM-.2-pp)/2.2);cible=cible*(1-w)+g_*w
    m=s01((dr-4.4)/4.)*np.where(De,1.,0.);m=nd.gaussian_filter(np.maximum(s01((nd.distance_transform_edt(co))/7.),1-s01((DBM-4.)/5.))*m,1.)*(dr>4.4);HB=np.where(m>1e-3,h*(1-m)+cible*m+ZL,h0)
'''+t[j:]
rp("json.load(open(D+'donnees/hauts.json')) if not PB.ZONE(q[1],q[2])]+(","[]]+0*(")
rp("[q for q in []]","[]")
rp("f(dT,1.3)","f(dT,.7)");rp("{0:nu*(28+150*te)","{0:nu*(26+40*te)");rp("8:nu*np.where(ha>.5,150+50*ha,104+16*n2)*(1-.75*te)+","8:nu*(138+14*n2)+");rp("11:nu*200*ga*(1-ha)}","11:nu*14}")
rp("K[3][mm>.4]=ton[mm>.4].astype('u1')","vq=(mm>.4)&(voie>.3);K[3][vq]=ton[vq].astype('u1')")
rp("ARB.append([ES[len(T)%6],u,v,round(q.uniform(0,360))])\n","FO['vert'].union(FO['dehors']).buffer(-1.3).contains(sh.Point(*W(u,v))) and ARB.append([ES[len(T)%6],u,v,round(q.uniform(0,360))])\n") if t.count("ARB.append([ES[len(T)%6],u,v,round(q.uniform(0,360))])\n")==1 else None
open('lieu_vt.py','w',encoding='utf8').write(t)
