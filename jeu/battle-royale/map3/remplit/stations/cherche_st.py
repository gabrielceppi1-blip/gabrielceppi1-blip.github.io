from base_st import *
t0=time.time();X,a,s=prepare();print('pret',round(time.time()-t0));bad=(a.G&(DUR|R.ROUTE))!=0
if 'annexe' in sys.argv:
    for z in json.load(open(ICI+'../scenes/sites.json')):
        if 'station' not in z['nom']: continue
        x,y,c=z['x'],z['y'],z['cap'];pl=np.array([rep(x,y,c,u,v) for u in(-8,0,8) for v in(-6,0,6)]);pl=np.linalg.lstsq(np.c_[pl,np.ones(9)],a.sols(pl),rcond=None)[0]
        for co in('fond','gauche','droite'):
            for L,P in((40,18),(34,18),(28,17),(22,17),(34,13)):
                for g in range(-14,15,4):
                    U,V=(g,14+P/2) if co=='fond' else ((-1 if co=='gauche' else 1)*(17+P/2),g);A,B=(L,P) if co=='fond' else (P,L);u,v=(q.ravel() for q in np.meshgrid(np.linspace(U-A/2+.5,U+A/2,int(A)),np.linspace(V-B/2+.5,V+B/2,int(B))));p=np.array(rep(x,y,c,u,v)).T;i,j=a.ij(p);k=bad[j,i];d=a.sols(p)-np.c_[p,np.ones(len(p))]@pl
                    if k.mean()<.02 and np.abs(d).max()<2.6: print(z['nom'][11:],co,(L,P),'glisse',g,'occupe',round(k.mean(),3),'ecart sol %.1f %.1f'%(d.min(),d.max()))
    sys.exit()
o=[]
for L,P in((46,34),(38,28),(32,24)):
    u,v=(q.ravel() for q in np.meshgrid(np.linspace(-L/2,L/2,int(L/1.5)),np.linspace(-P/2,P/2,int(P/1.5))))
    for x in np.arange(JX-JR+30,JX+JR-29,5.):
        for y in np.arange(JY-JR+30,JY+JR-29,5.):
            if math.hypot(x-JX,y-JY)>JR-32 or min(math.hypot(x-e,y-f) for e,f in STATIONS)<250: continue
            d,c0,n,co=X.route(x,y);
            if not P/2+5<d<P/2+24 or n.startswith(('entree','rue','tole','acces')): continue
            c0+=0 if co>0 else 180
            for dc in(0,15,-15):
                p=np.array(rep(x,y,c0+dc,u,v)).T;i,j=a.ij(p)
                if bad[j,i].mean()>.004: continue
                h=a.sols(p);M=np.c_[p-p.mean(0),np.ones(len(p))];q=np.linalg.lstsq(M,h,rcond=None)[0];pe=math.hypot(q[0],q[1]);bo=float(np.abs(h-M@q).max())
                if pe<.075 and bo<2.6: o.append((pe*60+bo+(46-L)*.12,x,y,(c0+dc)%360,L,P,n,round(pe*100,1),round(bo,2),round(d-P/2)))
o.sort();print(len(o),'places plates');k=[];n0=0
for q in o:
    if time.time()-t0>50 or n0>400: break
    if any(math.hypot(q[1]-z[1],q[2]-z[2])<60 for z in k): continue
    n0+=1;x,y,c,L,P=q[1:6];poly=[rep(x,y,c,*w) for w in coin(L,P)];G0=a.G.copy();best=None
    for acs in([(L/2-1,-P/2+6,180),(-L/2+1,-P/2+6,0)],[(L/2-6,-P/2+1,90),(-L/2+6,-P/2+1,90)],[(L/2-1,-P/2+6,180),(-L/2+6,-P/2+1,90)],[(L/2-6,-P/2+1,90),(-L/2+1,-P/2+6,0)]):
        a.G[:]=G0;vo=[]
        for U,V,h in acs:
            b=s.voie(*rep(x,y,c,U,V),c+h,4.5,poly)
            if not b: break
            vo.append((b[2],round(b[0]),b[3],b[4]));a.disques(np.array(b[1]),3.1,R.ROUTE)
        if len(vo)==2: best=vo;break
    a.G[:]=G0
    rate=globals().setdefault('RT',{});rate[(int(x)//60*60,int(y)//60*60)]=rate.get((int(x)//60*60,int(y)//60*60),0)+(0 if best else 1)
    if best: k.append(q);n0+=0;print(int(x),int(y),round(c),(L,P),q[6],'pente',q[7],'bosse',q[8],'recul',q[9],best,'station a',round(min(math.hypot(x-e,y-f) for e,f in STATIONS)))

print('zones plates sans acces',sorted(RT.items(),key=lambda q:-q[1])[:24])
