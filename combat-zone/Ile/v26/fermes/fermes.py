"""python3 fermes.py [code=<folder of the game>] [data=<folder of the data>] [seulement=code|data] : puts the farms, the manor, the chalets, the log houses and the shops of V2.6 on the big map.
After « maisons » (its packages plus_maison_*, plus_cour_*, plus_parc_* must be in data) and after « lieux » (pose.py). Data files are hard links: never written in place. Run twice: the second time it says so and changes nothing. Exit code 1 when something does not fit."""
import json,os,sys,math,glob,re,shutil
import numpy as np
from PIL import Image,ImageDraw,ImageFilter
S='/tmp/claude-0/s/676820219990/scratchpad/';ICI=S+'v26/fermes/';A=dict(x.split('=',1) for x in sys.argv[1:] if '=' in x);mal=[];J=lambda p:json.load(open(p,encoding='utf8'))
if not A.get('code') and not A.get('data'):sys.exit('fermes.py code=<jeu> data=<donnees>')
PL_=J(ICI+'places.json');INV=J(S+'v26/maisons/inventaire_v26.json');rad=math.radians;cos,sin=math.cos,math.sin
if A.get('code') and A.get('seulement')!='data':
    O=A['code'].rstrip('/')+'/';n=0;T={}
    for f,a,b in J(ICI+'corr.json'):
        T.setdefault(f,open(O+f,encoding='utf8').read());k=T[f].count(a)
        if b in T[f]:n+=1
        elif k==1:T[f]=T[f].replace(a,b);n+=1
        else:mal.append(f'{f} : texte trouvé {k} fois : '+a[:90])
    if not mal:
        for f,t in T.items():os.remove(O+f);open(O+f,'w',encoding='utf8').write(t)
        for f in glob.glob(ICI+'neuf/*.js'):shutil.copy(f,O)
    print(f'code : {n} corrections')
ROUTE_=4.4  # nothing of the ground changes this close to the middle of a road
TOITS={'kit_ardoise':(104,112,120),'kit_tuile':(186,92,64),'kit_tuile_vieille':(168,112,76),'kit_planches':(140,104,70),'kit_zinc':(176,182,184)}
def donnees(D):
    def ecrit(o,n):t=D+n+'.n';json.dump(o,open(t,'w',encoding='utf8'),ensure_ascii=False,separators=(',',':'));os.replace(t,D+n)
    pl=J(D+'placements_2.json');I=pl['inst']
    if 'maison_man_21' in I:print('données : déjà posé');return
    # ---------- the pieces, one by one ----------
    P=[];  # neuf x y tour z (None: the ground's), group
    for g,e in enumerate(PL_['ensembles']):
        a=rad(e['tour'])
        for p in INV['ensembles'][e['e']]:P.append(dict(neuf=p['neuf'],x=round(e['x']+p['x']*cos(a)-p['y']*sin(a),2),y=round(e['y']+p['x']*sin(a)+p['y']*cos(a),2),tour=(e['tour']+p['tour'])%360,g=g))
    for i,(n,k,x,y,*sup) in enumerate(PL_['echanges']):
        q=[v for v in I.get(k,[]) if math.hypot(v[0]-x,v[1]-y)<.4]
        if len(q)!=1:mal.append(f'{k} vers {x}, {y} : {len(q)} trouvé');return
        P.append(dict(neuf=n,x=q[0][0],y=q[0][1],z=q[0][2],tour=q[0][3],g=100+i,vieux=k,sol=sup[0] if sup else None))
    for p in P:
        f=D+'plus_'+p['neuf']+'.json'
        if not os.path.exists(f) or not os.path.exists(f[:-5]+'.bin'):mal.append('paquet absent : plus_'+p['neuf']);continue
        j=J(f);a=j['assets'][p['neuf']];p['pied'],p['taille']=a['pied'],a['taille'];p['mats']=[(q['m'],q['mn'][2]+q['sz'][2],q['i']) for q in a['parts']['near']];p['cour']=p['neuf'].startswith(('cour_','parc_'))
        if p['cour'] and not a.get('decor'):a['decor']=1;ecrit(j,'plus_'+p['neuf']+'.json')  # a place, not a block: the bots feel its walls one by one (ia.js)
    # loot that would lie inside a stall or a stack of hay; doors whose landing stands high above the ground
    bu,po=J(D+'butin_2.json'),J(D+'portes_2.json')
    for k,L in PL_.get('butin_oter',{}).items():
        n=len(bu.get(k,[]));bu[k]=[v for v in bu.get(k,[]) if v[:3] not in L]
        if len(bu[k])!=n-len(L):mal.append(f'{k} : {len(L)} butins à ôter, {n-len(bu[k])} trouvés')
    for k,L in PL_.get('portes_h',{}).items():po[k]=[[*v[:3],q] if q is not None else v[:3] for v,q in zip(po[k],L)]
    # the kitchen cupboard that 24 houses of the map ask for (8 of ours) had been left out of the pack of furniture since V1.8: one bumped into nothing, and the light of all the pieces after it was read at the wrong place
    j=J(D+'plus_dedans_meubles.json');q=J(ICI+'meuble/armoire.json')
    if 'd_cuisine_armoire' not in j['assets']:
        B=open(D+'plus_dedans_meubles.bin','rb').read();B+=b'\0'*(-len(B)%4)
        for p in q['d_cuisine_armoire']['parts']['near']:
            for k in'prux':p[k]+=len(B)
        open(D+'m.n','wb').write(B+open(ICI+'meuble/armoire.bin','rb').read());os.replace(D+'m.n',D+'plus_dedans_meubles.bin');j['assets'].update(q);ecrit(j,'plus_dedans_meubles.json')
    if mal:return
    G=[dict(e,z=e.get('z'),L=[p for p in P if p['g']==g]) for g,e in enumerate(PL_['ensembles'])]+[dict(L=[p],z=p['z'],x=p['x'],y=p['y'],tour=p['tour'],e=p['neuf'],fondu=5) for p in P if p['g']>=100]
    def loc(p,x,y):c,s=cos(rad(p['tour'])),sin(rad(p['tour']));return (x-p['x'])*c+(y-p['y'])*s,-(x-p['x'])*s+(y-p['y'])*c
    def boite(p,x,y,b,m=0):u,w=loc(p,x,y);return np.hypot(np.maximum(0,np.maximum(b[0]-m-u,u-b[2]-m)),np.maximum(0,np.maximum(b[1]-m-w,w-b[3]-m)))
    def monde(p,u,w):c,s=cos(rad(p['tour'])),sin(rad(p['tour']));return p['x']+u*c-w*s,p['y']+u*s+w*c
    def loin(g,x,y,m=1.3):
        """Metres from the flat ground of a group."""
        d=1e9
        for p in g['L']:d=np.minimum(d,boite(p,x,y,p['pied'],.25 if p['cour'] else m));d=np.minimum(d,boite(p,x,y,p['sol'],0)) if p.get('sol') else d  # and as far as the foot of its steps
        return d
    murs=lambda g,x,y:float(g['mur'].query((x,y))[0])  # metres from the walls, steps and porches of its houses
    # ---------- the ground as it is ----------
    N=897;b0,h0=pl['bas'],pl['haut'];H=np.frombuffer(open(D+'hauteur_2.bin','rb').read(),'<u2').reshape(N,N).astype(float)/65535*(h0-b0)+b0;H1=H.copy()
    ii,jj=np.mgrid[0:N,0:N];X=jj-448.;Y=448.-ii;s_=lambda t:(lambda u:u*u*(3-2*u))(np.clip(t,0,1))
    h=lambda Z,x,y:(lambda i,j,a,b:(Z[i,j]*(1-b)+Z[i,j+1]*b)*(1-a)+(Z[i+1,j]*(1-b)+Z[i+1,j+1]*b)*a)(int(448-y),int(x+448),448-y-int(448-y),x+448-int(x+448))
    RT=np.concatenate([np.array([q[:3] for q in r]) for r in pl['routes']]);RA=np.array(pl['rail']['voie'])[:,:3]
    AS={}
    for f in glob.glob(D+'plus_*.json')+glob.glob(D+'*.json')+glob.glob(S+'v15/donnees/beau/*.json'):
        if open(f,'rb').read(10)!=b'{"assets":':continue
        for k,a in J(f)['assets'].items():
            if k in I and k not in AS:
                t=a.get('taille');near=a['parts'].get('near') or a['parts'].get('far') or []
                AS[k]=a.get('pied') or (([t[0],t[1],t[3],t[4]] if len(t)==6 else None) if t else None) or ([min(q['mn'][0] for q in near),min(q['mn'][1] for q in near),max(q['mn'][0]+q['sz'][0] for q in near),max(q['mn'][1]+q['sz'][1] for q in near)] if near and 'mn' in near[0] else None)
    VEG=('sapin','arbre','buisson','rocher','bois_mort','souche');MOU=re.compile(r'^(sapin|arbre|buisson|rocher|bois_mort|souche|dir_|voie|caisse|botte|muret$|cloture|palissade|epouvantail|tonneau|jerrican|carton|pneu|sac|bac_|poubelle|parpaing|tas_|stere|banc|table|linge|outils|fut|bidon|touret|velo|tricycle|cone|grumes|rang_|chariot|terre_|groupe|marches|barriere|armoire|grillage|pile|tonneau|palettes|camion|break|voiture|auto_|fourgon|tracteur|benne|bloc_beton|herisson|projecteur|composteur|lampadaire|mat_route|pan_|entree_)')
    for n,x,y,X_,Y_ in PL_.get('pousser',[]):
        q=[v for v in pl[n] if math.hypot(v[0]-x,v[1]-y)<.4]
        if len(q)!=1:mal.append(f'{n} vers {x}, {y} : {len(q)} trouvé')
        for v in q:v[0],v[1]=X_,Y_
    vieux={(p['vieux'],p['x'],p['y']) for p in P if p.get('vieux')}|{tuple(o) for o in PL_['oter']};ote={}
    def prend(k,v,why):ote.setdefault(why,{}).setdefault(k,[]).append((round(v[0],1),round(v[1],1)))
    est_vieux=lambda k,v:any(k==a and math.hypot(v[0]-x,v[1]-y)<.4 for a,x,y in vieux)
    anc=[]  # the old houses that go
    for k in list(I):
        L=[]
        for v in I[k]:
            if est_vieux(k,v):anc.append((k,v));prend(k,v,'vieilles maisons')
            else:L.append(v)
        I[k]=L
    if len(anc)!=len(vieux):mal.append(f'{len(vieux)} vieilles maisons à ôter, {len(anc)} trouvées')
    # what stays and must keep its ground: true buildings, posts of the wires
    fixe=[]
    for k,L in I.items():
        if MOU.match(k) or not L or re.match(r'cour_\w+_ind|allee_|aire_\w_sol',k):continue
        b=AS.get(k) or [-.5,-.5,.5,.5]
        for v in L:fixe.append((k,v,b))
    for q in pl['dalles']:fixe.append(('dalle '+q[0],[q[1],q[2],0,q[5] if len(q)>5 else 0,1],[-q[3]/2,-q[4]/2,q[3]/2,q[4]/2]))
    def garde(x,y,r,cx,cy):
        """How far from what stays (up to r)."""
        m=np.full(np.shape(x),float(r))
        for k,v,b in fixe:
            R=math.hypot(max(-b[0],b[2]),max(-b[1],b[3]))*v[4]
            if math.hypot(v[0]-cx,v[1]-cy)>R+75:continue
            m=np.minimum(m,boite(dict(x=v[0],y=v[1],tour=v[3]),x,y,[q*v[4] for q in b]))
        return m
    dist=lambda L,x,y:np.sqrt(((x[...,None]-L[:,0])**2+(y[...,None]-L[:,1])**2).min(-1))
    bandes=[]
    for g in G:
        i0,j0=int(448-g['y']),int(g['x']+448);r=62 if g['e']=='domaine_21' else 44 if 'portail' in g else 20;c=np.s_[max(0,i0-r):min(N,i0+r+1),max(0,j0-r):min(N,j0+r+1)];x,y=X[c],Y[c];g['c']=c
        d=loin(g,x,y);dr,da=dist(RT[np.hypot(RT[:,0]-g['x'],RT[:,1]-g['y'])<130],x,y),(dist(RA,x,y));dedans=d<.01;h0_=H1[c].copy()
        if g['z'] is None:g['z']=round((h0_[dedans].min()+h0_[dedans].max())/2,2)
        ec=max(h0_[dedans].max()-g['z'],g['z']-h0_[dedans].min());gd=garde(x,y,9,g['x'],g['y']);g['ec']=ec;loge=(dr<ROUTE_)|(gd<.6)|(da<4.5)  # what keeps its ground
        g['trace']=[]
        if g.get('portail'):
            a=[monde(g,*g['portail'])]+[tuple(q) for q in g['allee']];z1=float(h(H,*a[-1]));Lg=[0]
            for q,w in zip(a,a[1:]):Lg.append(Lg[-1]+math.dist(q,w))
            g['trace']=[(*q,g['z']+(z1-g['z'])*l/Lg[-1]) for q,l in zip(a,Lg)]
        best=np.full(x.shape,1e9);zb=np.zeros(x.shape)
        for (x0,y0,z0),(x1,y1,z1) in zip(g['trace'],g['trace'][1:]):
            l2=(x1-x0)**2+(y1-y0)**2;u=np.clip(((x-x0)*(x1-x0)+(y-y0)*(y1-y0))/l2,0,1);e=np.hypot(x-x0-u*(x1-x0),y-y0-u*(y1-y0));m=e<best;best=np.where(m,e,best);zb=np.where(m,z0+(z1-z0)*u,zb)
        # banks of an even slope; nothing changes where the ground already lies between them; close to what stays they die out
        from scipy.ndimage import gaussian_filter as gf,distance_transform_edt as edt
        pk=0;Z=h0_.copy();gy0,gx0=np.gradient(h0_);avant=np.hypot(gx0,gy0);bon=1e9;el=s_(edt(~loge)/3.4) if loge.any() else 1
        def raide(Z):gy,gx=np.gradient(Z);pe=np.hypot(gx,gy);return np.where((np.abs(Z-h0_)>.08)&(pe>avant+.15),pe,0)
        for k_ in (.3,.42,.55,.7,.85) if ec>.45 or g['trace'] else ():
            for po_ in (6,9,13,18):  # where the hill is steeper than the bank it is met this far away
                q=np.maximum(0,best-2.3);z_=np.clip(h0_,g['z']-k_*d,g['z']+k_*d);z_=np.where(best<30,np.clip(z_,zb-k_*q,zb+k_*q),z_);De=(np.where(dedans,g['z'],z_)-h0_)*s_((po_+4-np.minimum(d,np.maximum(0,best-2.3)))/5);De=gf(De,1.2)*el;z_=np.where(dedans,g['z'],h0_+De);no=raide(z_).max()+.00006*(np.abs(De)>.08).sum()
                if no<bon:bon,Z,pk=no,z_,k_
        if (gd[loin(g,x,y,.1)<.01]<.2).any():
            q=[(k,round(v[0]),round(v[1])) for k,v,b in fixe if math.hypot(v[0]-g['x'],v[1]-g['y'])<70 and (boite(dict(x=v[0],y=v[1],tour=v[3]),x[dedans],y[dedans],[w*v[4] for w in b])<.3).any()];mal.append(f"{g['e']} : quelque chose qui reste est dessous : {q}")
        if (dr[dedans]<ROUTE_).any():mal.append(f"{g['e']} : sur une route ({dr[dedans].min():.1f} m)")
        if g['trace']:print(f"   allée {Lg[-1]:.1f} m, pente {abs(g['trace'][-1][2]-g['z'])/Lg[-1]*100:.0f} %")
        H1[c]=Z;plus=raide(Z);ch=np.abs(Z-h0_)>.08;w=np.unravel_index(plus.argmax(),plus.shape)
        print(f"{g['e']:14} x {g['x']} y {g['y']} tour {g['tour']} : sol de {h0_[dedans].min():.2f} à {h0_[dedans].max():.2f}, mis à {g['z']}, talus de {pk:.2f}, {int(ch.sum())} m² changés, le plus raide {plus.max():.2f} en {x[w]:.0f}, {y[w]:.0f} (avant {avant[w]:.2f})")
        if ec>4.6 and g['e']!='domaine_21' or plus.max()>1.1:mal.append(f"{g['e']} : terrain trop raide (écart {ec:.1f} m, pente {plus.max():.2f})")
        for p in g['L']:p['z']=g['z']
    # ---------- what stands in the way ----------
    def geste(p):
        """Where the walls, hedges, wells… of a yard are, half a metre by half a metre."""
        f=D+'plus_'+p['neuf'];a=J(f+'.json')['assets'][p['neuf']];B=open(f+'.bin','rb').read();c=a['col'];v=np.frombuffer(B,'<f4',c['n']*9,c['p']).reshape(-1,3,3).astype(float);n=np.clip((np.ptp(v,1).max(1)/.35).astype(int)+2,2,60);M=set()
        for T_,m in zip(v,n):
            u,w=[q.ravel() for q in np.meshgrid(np.linspace(0,1,m),np.linspace(0,1,m))];u,w=u[u+w<=1.001],w[u+w<=1.001];q=T_[0]+u[:,None]*(T_[1]-T_[0])+w[:,None]*(T_[2]-T_[0]);q=q[(q[:,2]>.12)&(q[:,2]<(3 if p['cour'] else 4.5))];M|=set(map(tuple,np.round(q[:,:2]*4).astype(int)))
        return [(a/4,b/4) for a,b in M]
    from scipy.spatial import cKDTree
    for g in G:
        co=[p for p in g['L'] if p['cour']];g['obs']=np.array([monde(p,u,w) for p in co for u,w in geste(p)]) if co else None;g['mur']=cKDTree([monde(p,u,w) for p in g['L'] if not p['cour'] for u,w in geste(p)])
    for k in list(I):
        L=[];b=AS.get(k) or [-.4,-.4,.4,.4]
        for v in I[k]:
            r=min(6,math.hypot(max(-b[0],b[2]),max(-b[1],b[3]))*v[4]);ok=True
            for g in G:
                if math.hypot(v[0]-g['x'],v[1]-g['y'])>60:continue
                m=murs(g,v[0],v[1]);d=float(loin(g,v[0],v[1],0));ob=float(np.hypot(g['obs'][:,0]-v[0],g['obs'][:,1]-v[1]).min()) if g['obs'] is not None else 99;tr=99
                if g.get('trace'):tr=min(math.hypot(v[0]-(a[0]+(b_[0]-a[0])*u),v[1]-(a[1]+(b_[1]-a[1])*u)) for a,b_ in zip(g['trace'],g['trace'][1:]) for u in np.linspace(0,1,12))
                if k.startswith('sapin'):bad=m<2.6*v[4]+.4 or ob<1.7 or tr<3.2 or d<.1 and g['e']!='domaine_21'
                elif k.startswith('arbre'):bad=m<4.2*v[4] or ob<2.2 or tr<3.4 or d<.1 and g['e']!='domaine_21'
                elif k.startswith(VEG):bad=m<r+.3 or ob<r+.2 or tr<2.4+r*.6 or d<.1
                elif MOU.match(k):
                    p0=dict(x=v[0],y=v[1],tour=v[3]);bb=[q*v[4] for q in b];pts=[monde(p0,u,w) for u in np.linspace(bb[0],bb[2],5) for w in np.linspace(bb[1],bb[3],5)]
                    bad=d<.1 and g['e'][:3] in('fer','dom') or min(murs(g,*q) for q in pts)<(.12 if 'portail' not in g else .5) or tr<2.3+r*.5 or ob<r*.7
                    if not bad:  # not in front of a door either
                        for p in g['L']:
                            for e in INV['maisons'][p['neuf']]['portes']:
                                dx,dy={'s':(0,-1),'n':(0,1),'e':(1,0),'w':(-1,0)}[e[2]];
                                for t in(1.,2.,3.):
                                    q=monde(p,e[0]+dx*t,e[1]+dy*t)
                                    if min(math.hypot(q[0]-a,q[1]-b_) for a,b_ in pts)<.75:bad=True
                else:continue
                if bad:ok=False;prend(k,v,g['e']);break
            if ok and k.startswith('marches') and any(math.hypot(v[0]-a[0],v[1]-a[1])<11 and boite(dict(x=a[0],y=a[1],tour=a[3]),v[0],v[1],AS[n_] if n_ in AS else [-6,-6,6,6])<2 for n_,a in anc):ok=False;prend(k,v,'marches des vieilles maisons')
            if ok:L.append(v)
        I[k]=L
    for w,q in ote.items():print('  ôté',w,':',' '.join(f'{k}×{len(L)}' for k,L in q.items()))
    # ---------- what stays follows the ground ----------
    su=0
    for k,L in I.items():
        for v in L:
            if max(abs(v[0]),abs(v[1]))<445:
                a,b=h(H,v[0],v[1]),h(H1,v[0],v[1])
                if abs(a-b)>.01 and abs(v[2]-a)<2.5:v[2]=round(v[2]+b-a,3);su+=1
                if abs(a-b)>.12 and not MOU.match(k):mal.append(f'{k} vers {v[0]:.0f}, {v[1]:.0f} : le sol change de {b-a:.2f} dessous')
    print('  suivent le sol :',su)
    for n in('vehicules','cibles','quads','helis','shops','balancoires','grues','fils'):
        for v in pl.get(n,[]):
            o=1 if n=='vehicules' else 0
            for q in ([v] if isinstance(v,list) and not isinstance(v[0],list) else [v['sol']] if isinstance(v,dict) else v[:2]):
                x,y=q[o],q[o+1];a,b=h(H,x,y),h(H1,x,y);near=min((float(loin(g,x,y,.8)),g['e']) for g in G)
                if near[0]<.5 or abs(a-b)>.1:
                    print('  ',n,'vers',round(x),round(y),f'sol {b-a:+.2f}, à {near[0]:.1f} m de',near[1])
                    if n in('cibles','balancoires') and len(q)>o+2:q[o+2]=round(q[o+2]+b-a,2)
                    if near[0]<.5 and n!='cibles':mal.append(f'{n} vers {x}, {y} dans {near[1]}')
                    if near[0]<.5 and n=='cibles':q.append('ôter')
    pl['cibles']=[v for v in pl['cibles'] if v[-1]!='ôter']
    z=np.clip(np.round((H1-b0)/(h0-b0)*65535),0,65535).astype('<u2');open(D+'h.n','wb').write(z.tobytes());os.replace(D+'h.n',D+'hauteur_2.bin')
    for p in P:I.setdefault(p['neuf'],[]).append([p['x'],p['y'],p['z'],p['tour'],1,0])
    pl['noms']+=[g['nom'] for g in G if g.get('nom')];pl['fins']=pl.get('fins',[])+[g['fin'] for g in G if g.get('fin')]
    for k in [k for k in I if not I[k]]:del I[k]
    # ---------- the pictures ----------
    def image(n,f,q_):im=f(Image.open(D+n).convert('RGB'));im.save(D+n+'.n','WEBP',quality=q_,method=5);os.replace(D+n+'.n',D+n)
    def champ(im,f):
        """f(x, y) in metres on every point of a picture, only around our places."""
        n=im.size[0];k=n/N
        for g in G:
            r=62 if g['e']=='domaine_21' else 44 if 'portail' in g else 18;i0,i1=[int(np.clip((448.5-g['y']+q)*k,0,n)) for q in(-r,r)];j0,j1=[int(np.clip((g['x']+448.5+q)*k,0,n)) for q in(-r,r)];jj_,ii_=np.meshgrid(np.arange(j0,j1),np.arange(i0,i1));yield g,np.s_[i0:i1,j0:j1],(jj_+.5)/k-448.5,448.5-(ii_+.5)/k
    br=lambda x,y:np.sin(x*.9+1.7*np.sin(y*.37))*.5+np.sin(y*1.3+2.1*np.sin(x*.29))*.5
    def ligne(L,x,y):
        d=np.full(x.shape,1e9)
        for a,b in zip(L,L[1:]):
            l2=(b[0]-a[0])**2+(b[1]-a[1])**2;u=np.clip(((x-a[0])*(b[0]-a[0])+(y-a[1])*(b[1]-a[1]))/l2,0,1);d=np.minimum(d,np.hypot(x-a[0]-u*(b[0]-a[0]),y-a[1]-u*(b[1]-a[1])))
        return d
    def sol(im):
        a=np.asarray(im).astype(float)
        for g,c,x,y in champ(im,None):
            if 'portail' not in g:continue
            w=np.zeros(x.shape);n=br(x,y)
            if g['e']=='domaine_21':  # a drive of gravel from the gate round the fountain to the steps, the lawn stays
                q=[monde(g,*v) for v in((0,-25),(0,-11))];f=np.hypot(*(np.array(monde(g,0,-7))[:,None,None]-np.stack([x,y])));w=np.maximum(w,s_((2.7+.15*n-ligne(q,x,y))/.8));w=np.maximum(w,s_((5.4+.2*n-f)/.9));w=np.maximum(w,s_((2.4-ligne([monde(g,0,-3),monde(g,0,4.5)],x,y))/.8));w=np.maximum(w,s_((1.5+.2*n-ligne([monde(g,-14.8,.2),monde(g,-6,2.4),monde(g,6,2.4),monde(g,14.8,.2)],x,y))/.8));w=np.maximum(w,s_((1.2-ligne([monde(g,6,15),monde(g,6,20),monde(g,0,26)],x,y))/.8))
                for p in g['L']:
                    if not p['cour']:w=np.maximum(w,s_(1-boite(p,x,y,[-15,-6,15,5.6])/1.))
            else:
                for p in g['L']:
                    b=p['pied'];d=boite(p,x,y,[b[0]+1,b[1]+.6,b[2]-1,b[3]-1.5] if p['cour'] else b,0 if p['cour'] else .4);w=np.maximum(w,np.where(d<.01,.86+.10*n,s_((1.5+.8*n-d)/2.2)*.9))
            w=np.maximum(w,s_((2.1+.25*n-ligne([q[:2] for q in g['trace']],x,y))/1.1));w=w[...,None];a[c]=a[c]*(1-w)+np.array((208,14,14.))*w
        return Image.fromarray(a.round().clip(0,255).astype(np.uint8))
    def ombre(im):
        a=np.asarray(im).astype(float);k=im.size[0]/N;d_=np.zeros(a.shape[:2]);
        for kk,v in anc:
            i,j=int((448.5-v[1])*k),int((v[0]+448.5)*k);r=int(13*k);c=np.s_[i-r:i+r,j-r:j+r];jj_,ii_=np.meshgrid(np.arange(j-r,j+r),np.arange(i-r,i+r));x,y=(jj_+.5)/k-448.5,448.5-(ii_+.5)/k;w=s_(1-boite(dict(x=v[0],y=v[1],tour=v[3]),x,y,AS.get(kk) or [-7,-7,7,7])/1.2);a[c][...,0]+=(255-a[c][...,0])*w
        ab=[v for q in ote.values() for kk,L in q.items() if kk.startswith(('sapin','arbre')) for v in L]
        for vx,vy in ab:
            i,j=int((448.5-vy)*k),int((vx+448.5)*k);r=int(5*k);y,x=np.mgrid[-r:r,-r:r];w=s_(1.5-np.hypot(x,y)/r*1.5)*.85;c=np.s_[i-r:i+r,j-r:j+r]
            if a[c].shape[:2]==w.shape:a[c][...,0]+=(255-a[c][...,0])*w
        for g,c,x,y in champ(im,None):
            for p in g['L']:
                for b in [] if p['cour'] else [p['pied']]+([[-14.6,-7,-8.4,2.6],[8.4,-7,14.6,2.6]] if p['neuf']=='maison_man_21' else []):w=s_(1-boite(p,x,y,b,.1)/.9);a[c][...,0]=np.minimum(a[c][...,0],255-(255-72)*w)
        return Image.fromarray(a.round().clip(0,255).astype(np.uint8))
    def carte(im):
        k=im.size[0]/N;a=np.asarray(im).astype(float)
        # the old houses go: the colour of what lies around them
        for kk,v in anc:
            i,j=int((448.5-v[1])*k),int((v[0]+448.5)*k);r=int(13*k);c=np.s_[i-r:i+r,j-r:j+r];jj_,ii_=np.meshgrid(np.arange(j-r,j+r),np.arange(i-r,i+r));x,y=(jj_+.5)/k-448.5,448.5-(ii_+.5)/k;d=boite(dict(x=v[0],y=v[1],tour=v[3]),x,y,AS.get(kk) or [-7,-7,7,7]);an=(d>1.6)&(d<4.5);w=s_(1.8-d/1.2)[...,None];a[c]=a[c]*(1-w)+np.median(a[c][an],0)*w
        for g,c,x,y in champ(im,None):
            if 'portail' not in g:continue
            w=s_(1.2-loin(g,x,y)/1.2)[...,None]*(.75 if g['e']!='domaine_21' else .55);a[c]=a[c]*(1-w)+np.array((186,164,120.) if g['e']!='domaine_21' else (122,150,84.))*w;w=s_((3.0-ligne([q[:2] for q in g['trace']],x,y))/1.)[...,None]*.9;a[c]=a[c]*(1-w)+np.array((196,176,134.))*w
        im=Image.fromarray(a.round().clip(0,255).astype(np.uint8)).resize((3072,3072),Image.LANCZOS);d=ImageDraw.Draw(im);k*=3;TR=(40,34,30)
        def pts(p,Q):return [((q[0]+448.5)*k,(448.5-q[1])*k) for q in(monde(p,*v) for v in Q)]
        rec=lambda b:[(b[0],b[1]),(b[2],b[1]),(b[2],b[3]),(b[0],b[3])]
        for g in G:
            for p in sorted(g['L'],key=lambda p:not p['cour']):
                b=p['pied']
                if p['neuf']=='parc_man_21':
                    d.line(pts(p,[(-3.4,-24),(-26,-24),(-26,26),(26,26),(26,-24),(3.4,-24)]),fill=(110,96,80),width=5)
                    for q in((-18,-19.5,-6.5,-13),(6.5,-19.5,18,-13)):d.polygon(pts(p,rec(q)),fill=(84,118,62),outline=(60,86,46))
                    d.line(pts(p,[(0,-24),(0,4)]),fill=(214,196,152),width=14);x,y=pts(p,[(0,-7)])[0];d.ellipse([x-20,y-20,x+20,y+20],fill=(214,196,152));d.ellipse([x-9,y-9,x+9,y+9],fill=(96,176,190),outline=TR,width=2)
                elif p['cour']:
                    q=dict(ferme_21=(0,2.6),ferme_22=(-4.5,2.6),ferme_23=(2,2.6),ferme_24=(0,2.6),ferme_25=(-2.5,2.4),ferme_26=(0,2.6))[g['e']];d.line(pts(p,[(q[0]-q[1],b[1]+.4),(b[0]+.4,b[1]+.4),(b[0]+.4,5)]),fill=(110,96,80),width=4);d.line(pts(p,[(q[0]+q[1],b[1]+.4),(b[2]-.4,b[1]+.4),(b[2]-.4,1)]),fill=(110,96,80),width=4)
                else:
                    t=max((m for m in p['mats'] if m[0] in TOITS and m[2]>4500 or m[0] in('kit_ardoise','kit_tuile','kit_tuile_vieille') and m[2]>2500),key=lambda m:(m[0]!='kit_planches',m[0]!='kit_zinc',m[2]),default=('kit_planches',0,0));co=TOITS[t[0]] if p['neuf'][7:13] not in('gra_23','bou_23') else TOITS['kit_zinc'];co=(70,128,148) if p['neuf']=='maison_bou_22' and 0 else co
                    if p['neuf']=='maison_man_21':
                        for s in(-1,1):d.polygon(pts(p,rec([min(s*8.4,s*14.6),-7,max(s*8.4,s*14.6),2.6])),fill=co,outline=TR,width=4)
                    Q=rec(b);d.polygon(pts(p,Q),fill=co,outline=TR,width=5);l=b[2]-b[0]>b[3]-b[1];m=((b[0]+b[2])/2,(b[1]+b[3])/2);d.line(pts(p,[(b[0]+.5,m[1]),(b[2]-.5,m[1])] if l else [(m[0],b[1]+.5),(m[0],b[3]-.5)]),fill=tuple(int(q*.78) for q in co),width=4)
        return im.resize((1024,1024),Image.LANCZOS)
    if A.get('sec'):return
    image('sol_2.webp',sol,91);image('ombre_2.webp',ombre,90);image('carte_2.webp',carte,88)
    if not mal:ecrit(pl,'placements_2.json');ecrit(bu,'butin_2.json');ecrit(po,'portes_2.json')
    print('données :',len(P),'pièces posées,',len(anc),'vieilles maisons ôtées')
if A.get('data') and A.get('seulement')!='code':donnees(A['data'].rstrip('/')+'/')
print('RIEN À REPRENDRE' if not mal else 'À REPRENDRE :\n  '+'\n  '.join(dict.fromkeys(mal)));sys.exit(1 if mal else 0)
