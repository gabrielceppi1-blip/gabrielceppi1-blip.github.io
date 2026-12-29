"""vue_gu.py SORTIE "scene:u,v,h>u,v,h,champ;…" [colonnes] : les scenes posees dans ../essai/etat, a pied. (scene = son nom court, ou f0..f4 pour les cachettes de fixes.json ; ombre comprise)"""
import sys,os,math,json,subprocess;A_=sys.argv[:];sys.argv=['x'];sys.path.insert(0,'/tmp/claude-0/s/676820219990/scratchpad/equipes/guerre/donnees')
HA=lambda s:5. if s in('cave','bunker','passage','tranchee') or s[0]=='f' and s[1:].isdigit() else 0.
def liste():
    D='/tmp/claude-0/s/676820219990/scratchpad/equipes/guerre/';PL={p['sc']:p for p in json.load(open(D+'donnees/places.json'))};[PL[k].__setitem__('sous',v) for k,v in dict(cave=3.12,bunker=3.12,passage=3.12,tranchee=1.86).items() if k in PL];f=D+'donnees/fixes.json'
    for i,q in enumerate(json.load(open(f)) if os.path.exists(f) else []): PL['f%d'%i]=dict(x=q['coffre'][0],y=q['coffre'][1],a=q['coffre'][3],z=q['coffre'][2])
    return PL
if A_[1]=='SOL':
    from fab_gu import *;from sol_gu import lis_sol,haut,R_;import shapely as sh;from commun_gu import Etat
    P=D+'essai/etat/pret/';C=json.load(open(P+'m2_carte.json'));H,K=lis_sol(P+'m2_sol.bin.gz',C);ETA=Etat(P);PK=Paquet();PL=liste();t=open(D+'donnees/pose.py').read();exec(t[t.index('def nappes('):t.index('for p in PL:')])
    P3=json.load(open(Q+'terrain3/donnees/plan3.json'))['routes'];RT=[(sh.LineString(np.array(r)[:,:2]),q['largeur']) for r,q in zip(json.load(open(P+'m2_jeu.json'))['routes'],P3) if len(r)>1]
    for s in A_[2].split(','):
        p=PL[s];x0,y0=round(p['x']),round(p['y']);z0=p.get('z',haut(H,p['x'],p['y']))+p.get('sous',0);m=44 if s=='avion' else 32;gx=np.arange(-m,m+1);xx,yy=np.meshgrid(x0+gx,y0+gx,indexing='ij');hh=haut(H,xx.ravel(),yy.ravel()).reshape(xx.shape)-z0;NA=nappes(x0,y0,m+2.);hn=np.array([[NA(a,b_) for b_ in y0+gx] for a in x0+gx])-z0;xc,yc=xx[:-1,:-1]+.5,yy[:-1,:-1]+.5;k0=K[0][np.clip(np.round(R_-yc).astype(int),0,2560),np.clip(np.round(xc+R_).astype(int),0,2560)];d=np.full(xc.shape,99.)
        for r,l in RT:
            if r.distance(sh.Point(x0,y0))<m*1.5: d=np.minimum(d,sh.distance(r,sh.points(xc,yc))-l/2)
        def f(B):
            for i in range(2*m):
                for j in range(2*m):
                    I_=((i,j),(i+1,j),(i+1,j+1),(i,j+1));N_=all(hn[a]>hh[a]-.25 for a in I_);quad(B,[(gx[a]+x0-p['x'],gx[b_]+y0-p['y'],(max(hn[a,b_],hh[a,b_]) if N_ else hh[a,b_])) for a,b_ in I_],Z3,BIT if d[i,j]<0 else PIB if N_ else TER if k0[i,j]>150 else 'ind_herbe2')
        fab(PK,'gu_herbe_'+s,f,2)
    [q.pop('vieux',None) for q in PK.assets.values()];PK.ecrit(D+'essai/gu_herbe',{**b.MATS,**kit31.MATS31,**kit_bf.MATB,**MATV,**FA.MATN,**MATL});sys.exit()
import planche as PLN;from planche import *;from sol_gu import lis_sol,haut
P=D+'essai/etat/pret/';PLN.DOS=P.rstrip('/')+','+PLN.DOS;C=json.load(open(P+'m2_carte.json'));PQ=json.load(open(P+'m2_paquets.json'));PQ.update({n:[k] for k in('tv_kit','tv_kit2') for n in json.load(open(S+'transport/pret/%s.json'%k))['assets'] if n not in PQ});H,_=lis_sol(P+'m2_sol.bin.gz',C);PL=liste()
V=[v for v in [v.split(':') for v in A_[2].split(';')] if v[0] in PL];NU=list(dict.fromkeys(n for n,_ in V));dd=PLN.DOS.split(',');M=[];VU=[];ab=set()
print(subprocess.run(['bash',D+'donnees/py.sh',D+'donnees/vue_gu.py','SOL',','.join(NU)],capture_output=True,text=True).stdout[-300:])
for i,s in enumerate(NU):
    p=PL[s];x0,y0=p['x'],p['y'];z0=p.get('z',haut(H,x0,y0))+p.get('sous',0);M.append('gu_herbe:gu_herbe_%s:near:%d,0,%g,0'%(s,i*400,HA(s)));lim=44 if s=='avion' else 30
    for a,L in list(C['inst'].items())+[(b['n'],[[b['x'],b['y'],b['z'],b['tour'],1]]) for b in C['bat'] if b['n'] not in C['inst']]:
        for q in L:
            r=math.hypot(q[0]-x0,q[1]-y0)
            if r>(lim+30 if a.startswith('entrepot') else lim+4): continue
            f=next((k for k in PQ.get(a,[a]) if any(os.path.exists(d+'/'+k+'.bin') for d in dd)),None)
            if not f: ab.add(a);continue
            M.append('%s:%s:%s:%s,%s,%s,%s,%s'%(f,a,'near,in' if r<lim else 'moyen',round(q[0]-x0+i*400,3),round(q[1]-y0,3),round(q[2]-z0+HA(s),3),q[3],q[4] if len(q)>4 else 1))
for i,s in enumerate(NU):
    for q in C['coffres']:
        if math.hypot(q[0]-PL[s]['x'],q[1]-PL[s]['y'])<30 and any(os.path.exists(d+'/armes.bin') for d in dd): M.append('armes:coffre:near:%s,%s,%s,%s,1'%(round(q[0]-PL[s]['x']+i*400,3),round(q[1]-PL[s]['y'],3),round(q[2]-(PL[s].get('z',haut(H,PL[s]['x'],PL[s]['y']))+PL[s].get('sous',0))+HA(s),3),q[3]))
for n,v in V:
    p=PL[n];i=NU.index(n);a,t=v.split('>');u0,v0,h0=map(float,a.split(','));u1,v1,h1,fo=map(float,t.split(','));g=math.radians(p['a']);z0=p.get('z',haut(H,p['x'],p['y']))+p.get('sous',0);W=lambda u,v:(u*math.cos(g)-v*math.sin(g),u*math.sin(g)+v*math.cos(g));ab_='z' in p
    q=lambda u,v,h:(lambda w:'%.2f,%.2f,%.2f'%(w[0]+i*400,w[1],HA(n)+(h if ab_ or h<0 else max(haut(H,p['x']+w[0],p['y']+w[1])-z0,-.3 if n!='tranchee' else -9)+h)))(W(u,v));VU.append(q(u0,v0,h0)+'>'+q(u1,v1,h1)+',%g'%fo)
print(len(M),'objets ; sans modele :',sorted(ab)[:8]);photos(A_[1],M,VU,w=1000,h=600,col=int(A_[3]) if len(A_)>3 else 3,ww=640)
