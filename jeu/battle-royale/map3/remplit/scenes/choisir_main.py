"""choisir_main.py : les places choisies A LA MAIN sur essai/map.png (ANCRES) ; l'ordinateur ne fait que glisser de quelques metres et tracer les acces. Garde ce qui est deja place (pour refaire une scene : enlever ses lignes de sites, cours, acces)."""
from voir_places import *
A={ # nom : points choisis, par ordre d'envie
'station des champs':[(-221,740),(-81,712)],'station du port':[(-393,-500),(-325,-488)],'station de la grande route':[(875,-268),(791,-140),(599,-324),(687,-104),(799,-222),(523,-624),(499,-124)],
'grosse citerne':[(527,208),(-177,-364),(499,-124)],'le camp de toile':[(735,224),(-605,228)],'l helico pose':[(-41,348),(875,-268)],'le radar':[(719,628),(-65,832),(815,516)],'la batterie':[(-605,228),(-177,-364),(499,-124)],
'accident':[(499,-124),(300,-115),(-250,-90),(420,375),(-560,30)],
'la petite dechetterie':[(-177,-364),(-265,-528),(455,500)],'hopital de campagne':[(527,208),(279,824),(523,-624),(-41,712)],'aire de camping car':[(455,500),(523,-624),(279,824)],'marche de bord de route':[(11,76),(-129,640),(523,-624)],
'camion en panne':[(565,-420),(590,-480),(90,-520),(-620,150)],'le char abandonne':[(-313,-36),(-450,-10),(-620,60),(250,690)],'voiture en feu, pompiers':[(-129,640),(-330,690),(-500,600),(300,730)],'poste militaire':[(740,310),(650,395),(-430,680)],'le largage':[(91,-500),(-325,-488),(47,356)]}
E_=lambda f,o:json.dump(o,open(ICI+f,'w',encoding='utf8'),ensure_ascii=False,indent=0)
def cour(s,t,X0,Y0,vus):
    a=s.a;L,P,sol,acs=t['ou'];l=t.get('acl',4.5);u,v=(q.ravel() for q in np.meshgrid(np.linspace(-L/2-.5,L/2+.5,int(L)),np.linspace(-P/2-.5,P/2+.5,int(P))));O=[]
    for dx in range(-24,25,4):
        for dy in range(-24,25,4):
            x,y=X0+dx,Y0+dy;d,c0,n,co=s.X.route(x,y);c0+=0 if co>0 else 180
            if d<P/2+5 or math.hypot(x-JX,y-JY)>JR-24: continue      # 5 m de fondu : ne pas toucher au sol de la route
            for dc in(0,12,-12,25,-25):
                c=rad(c0+dc);p=np.c_[x+u*math.cos(c)-v*math.sin(c),y+u*math.sin(c)+v*math.cos(c)];i,j=a.ij(p)
                if (a.G[j,i]&(DUR|R.ROUTE)).any(): continue
                h=a.sols(p);M=np.c_[p-p.mean(0),np.ones(len(p))];q,*_=np.linalg.lstsq(M,h,rcond=None);pe=math.hypot(q[0],q[1])
                if h.max()-h.min()<4: O.append((pe*100+float(np.abs(h-M@q).max())*2+(d-P/2)*.12,x,y,round((c0+dc)%360,1),round(pe*100,1),round(float(np.abs(h-M@q).max()),2)))
    for _,x,y,cap,pe,bo in sorted(O)[:45]:
        poly=[rep(x,y,cap,*c) for c in coin(L,P)];G0=a.G.copy();H0=X.H.copy();aplat(X.H,poly);vo=[]
        for acs_ in ([acs,[('d',-10.6),('f',-10)],[('g',-10.6),('f',10)],[('f',-12.5),('f',12.5)]] if len(acs)==2 else [acs]):
          a.G[:]=G0;vo=[]
          for c,k in acs_:
            U,V_,h={'f':(k,-P/2+1,90),'g':(-L/2+1,k,0),'d':(L/2-1,k,180)}[c];b=s.voie(*rep(x,y,cap,U,V_),cap+h,l,poly)
            if not b: s.a.rate='acces '+c;break
            vo.append(b);a.disques(np.array(b[1]),l/2+.8,R.ROUTE)
          else:
            for mi in(0,1) if acs in([],[('f',0)]) else (0,):
                o=place(a,t,x,y,cap,mi,True,1)
                if o: return x,y,cap,mi,poly,pe,bo,vo,o,sol,l
        vus[a.rate]=vus.get(a.rate,0)+1;a.G[:]=G0;X.H[:]=H0
def bord(s,t,X0,Y0,vus):
    a=s.a;vm=min(min(a.monde(n,u,v,r)[:,1]) for n,u,v,r,k in t['obj']);K=sorted((math.hypot(w['p'][i][0]-X0,w['p'][i][1]-Y0),j) for j,(w,i,c) in enumerate(s.K) if w['h']>2.6)[:14]
    for st in(0,1.4,2.8):
        for _,j in K:
            w,i,c=s.K[j];x,y,cap=a.ancre(w,i,c,w['h']+1.1-vm+st)
            if any(math.hypot(z['x']-x,z['y']-y)<45 for z in s.S): continue
            for mi in(0,1):
                o=place(a,t,x,y,cap,mi,True,1)
                if o: return round(float(x),2),round(float(y),2),round(float(cap),1),mi,w['n'],o
            vus[a.rate]=vus.get(a.rate,0)+1
if __name__=='__main__':
    t0=time.time();X,a,J=prepare();W={t['nom']:t for t in T};s=Choix.__new__(Choix);s.X,s.a=X,a;s.S=[z for z in J];s.K=[q for q in a.bords(4) if not q[0]['n'].startswith(('entree','rue'))];s.acc=json.load(open(ICI+'acces.json'));s.cou=json.load(open(ICI+'cours.json'))
    for nom,pts in A.items():
        if any(z['nom']==nom for z in s.S): continue
        t=W[nom];vus={};z=None
        for p in pts:
            if any(math.hypot(q['x']-p[0],q['y']-p[1])<40 for q in s.S): continue
            z=(bord if isinstance(t['ou'],str) else cour)(s,t,*p,vus)
            if z: break
        if not z: print('NON',nom,vus,flush=True);continue
        d=dict(nom=nom,x=z[0],y=z[1],cap=z[2],mi=z[3],main=1)
        if len(z)==6: d['route']=z[4];met(a,t,z[5])
        else:
            x,y,cap,mi,poly,pe,bo,vo,o,sol,l=z;d.update(cour=[[round(e,2),round(f,2)] for e,f in poly],pente=pe,bosse=bo);met(a,t,o);s.cou.append(dict(nom=nom,main=1,pts=d['cour'],sol=sol))
            for i,b in enumerate(vo): e=b[1][-1];s.acc.append(dict(nom='acces_%s%s'%(nom.replace(' ','_'),'_%d'%(i+1) if len(vo)>1 else ''),main=1,l=l,pts=[[round(float(f),2),round(float(g),2)] for f,g in b[1][::4]],hb=round(X.sol(*e),2),route=b[2],rayon=b[3],pente=b[4],long=round(b[0])))
        s.S.append(d);print('ok ',nom,d['x'],d['y'],d['cap'],d.get('route') or (d['pente'],d['bosse'],[(q['route'],q['long'],q['pente'],q['hb']) for q in s.acc if nom.replace(' ','_') in q['nom']]),vus or '',round(time.time()-t0),flush=True)
        E_('sites.json',s.S);E_('acces.json',s.acc);E_('cours.json',s.cou)
