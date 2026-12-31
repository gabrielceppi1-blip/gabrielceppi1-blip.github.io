"""arrondi.py : apres train/fait_neuf.py, avant prep.py. Les vieux coudes des rues de ville sont coupes (coupes.json) et la route neuve voisine va chercher la rue par UNE courbe douce (comme seuils.py). Relancable : neuf.json vient d'etre refait par fait_neuf.py, coupes.json repart de virages/avant/coupes.json.
arrondi.py --cherche : cherche les courbes (objets de final/etat) et ecrit choix.json, relu ensuite tel quel : la chaine ne depend pas de la pose d'avant."""
import sys,os,json,math,numpy as np
from scipy.spatial import cKDTree
D=os.path.dirname(os.path.abspath(__file__))+'/';V=os.environ.get('VOIES') or D+'../../voies/'
RB=9.     # rayon d'axe voulu au moins ; 12 si la place le permet
# (route neuve, son bout, vieille rue, sens du coude dans la rue, plage ou la quitter, bouts de rue qui s'en vont)
T=[('p47',0,'rue_10',1,(350,404),[]),('passage',0,'rue_12',1,(236,276),[]),('p77',0,'rue_0',1,(270,297),[('entree_0_1',0,16)]),('p8',0,'rue_4',-1,(8,45),[]),('p9',0,'rue_1',-1,(8,45),[]),('p78',0,'entree_12_1',1,(6,17),[]),('passage',-1,'rue_18',-1,(9,30),[('entree_18_2',0,16)]),('p19',0,'rue_0',-1,(8,45),[])]
def pas1(p):
    d=np.r_[0,np.cumsum(np.hypot(*np.diff(p,axis=0).T))];u=np.linspace(0,d[-1],max(2,int(round(d[-1]))+1));return np.stack([np.interp(u,d,p[:,0]),np.interp(u,d,p[:,1])],1)
def rayon(p):      # celui de voies/controle.py : le plus petit sur 4 m
    q=pas1(p);t=np.unwrap(np.arctan2(*np.diff(q,axis=0).T[::-1]));return min(99.,4/max(1e-3,np.abs(t[4:]-t[:-4]).max())) if len(t)>4 else 99.
def courbe(a,ta,b,tb,k1,k2):      # la courbe de raccord.py (qui ecrit des qu on l importe), tangentes plus ou moins longues
    u=np.linspace(0,1,40)[:,None];L=np.hypot(*(b-a));ta=ta/np.hypot(*ta)*L*k1;tb=tb/np.hypot(*tb)*L*k2;return pas1((2*u**3-3*u**2+1)*a+(u**3-2*u**2+u)*ta+(3*u**2-2*u**3)*b+(u**3-u**2)*tb)
def cherche(Q,s,J,p,l,libre,avant=1.2):
    """Q : la vieille rue ; s : sens vers le coude ; p : la route neuve, du coude vers dehors. -> la moins chere : assez ronde, loin des murs, courte"""
    best=None;L=np.r_[0,np.cumsum(np.hypot(*np.diff(p,axis=0).T))];A=cKDTree(np.concatenate([Q[max(0,min(J)-50):max(J)+50],p]))
    for j in range(J[0],J[1]+1,2):
        ta=Q[j]-Q[j-4*s] if 0<=j-4*s<len(Q) else Q[j+s]-Q[j]
        for d in range(4,46,3):
            k=int(np.searchsorted(L,d))
            if k>len(p)-3: break
            for k1 in(.6,.8,1.,1.25,1.5):
                for k2 in(.6,.8,1.,1.25,1.5):
                    n=courbe(Q[j],ta,p[k],p[k+1]-p[k-1],k1,k2);r=rayon(np.concatenate([Q[j-10*s:j:s] if 0<=j-10*s<len(Q) else Q[j:j],n,p[k+1:k+12]]));c=max(0,RB+.5-r)*6+max(0,12-r)*.5+len(n)*.08+A.query(n)[0].max()*.7      # assez ronde, courte, pres de l'ancienne
                    if best is not None and c>=best[0]: continue
                    li,ge=libre(n,l);c+=max(0,avant-li)*14+ge*.4
                    if best is None or c<best[0]: best=(c,j,k,r,li,ge,n)
    return best
def obstacles():
    """murs et gros objets : distance (m) ; petits objets et arbres sous la chaussee : combien. Depuis la map posee."""
    S=D+'../../';C=json.load(open(S+'final/etat/pret/m2_carte.json'));DI=json.load(open(S+'plein/dims.json'));pi=np.load(S+'voies/tenu_exact.npz')['pieds'];i,j=np.nonzero(pi);G=[np.c_[j-1280.,1280.-i]];P=[]
    for d in(C['inst'],C['details31']):
        for n,l in d.items():
            if n.startswith(('buisson','herbe','fleur','rocher','souche','fougere','entrepot')): continue
            a,b=(DI.get(n) or ([-.4,-.4,0],[.4,.4,1]))[:2];gros=max(b[0]-a[0],b[1]-a[1])>=2.2 and b[2]>.35 and not n.startswith(('arbre','sapin'))
            for q in l:
                if q[2]<-100: continue
                if not gros: P.append(q[:2]);continue
                e=q[4] if len(q)>4 and q[4] else 1;t=math.radians(q[3]);u,v=np.meshgrid(np.linspace(a[0],b[0],max(2,int((b[0]-a[0])*e/.5))),np.linspace(a[1],b[1],max(2,int((b[1]-a[1])*e/.5))));u,v=u.ravel()*e,v.ravel()*e;G.append(np.c_[q[0]+u*math.cos(t)-v*math.sin(t),q[1]+u*math.sin(t)+v*math.cos(t)])
    G,P=cKDTree(np.concatenate(G)),cKDTree(np.array(P));return lambda n,l:(float(G.query(n)[0].min())-l/2,len(set(sum(P.query_ball_point(n,l/2+.6),[]))))
def vieilles():
    import tisse as TS;return {w['nom']:(w,np.stack(TS.T(*(np.array(w['P'])*[1,-1]).T),1)) for w in json.load(open(D+'../../serre/etat_31/pret/m2_reseau.json'))['W'] if w['nom'][0] in 'reat'}
def main():
    sys.path.insert(0,D+'../../serre');NE=json.load(open(V+'neuf.json'));N={r['nom']:r for r in NE};assert 'evase' not in N['p2'],'neuf.json deja arrondi : relancer fait_neuf.py avant';W=vieilles();CO=json.load(open(D+'avant/coupes.json'));CH=[]
    if '--cherche' in sys.argv:
        lib=obstacles()
        for nom,b,rue,s,J,ote in T:
            r=N[nom];p=np.array(r['pts'],float)[:,:2][::1 if b==0 else -1];w,Q=W[rue];p1=pas1(p);c,j,k,R,li,ge,n=cherche(Q,s,J,p1,r['l'],lib);CH.append(dict(route=nom,bout=b,rue=rue,j=j,h=round(w['h'][j],3),coupe=[[rue,j+1,25 if rue=='entree_12_1' else len(Q)-1] if s>0 else [rue,0,j-1],*ote],pts=np.concatenate([n,p1[k+1:]]).round(2).tolist()));print(nom,rue,'quitte a',j,'courbe',len(n)-1,'m, rayon',round(R,1),'mur a',round(li,1),'petits objets dessus',ge)
            if nom=='passage' and b==0: r['pts']=CH[-1]['pts']      # son autre bout change aussi
        for nom,rue,J,Z in(('virage_10','rue_10',(128,152),(172,200)),('virage_12','rue_12',(16,36),(44,72))):      # les coudes au milieu d'une rue
            w,Q=W[rue];best=None
            for z in range(*Z,2): x=cherche(Q,1,J,Q[z-3:z+60],5.5,lib);best=min([y for y in(best,(x[0]+(z-Z[0])*.06,z,x)) if y],key=lambda y:y[0])
            _,z,(c,j,k,R,li,ge,n)=best;e=z-3+k;CH.append(dict(route=nom,genre='route',l=5.5,ha=round(w['h'][j],3),hb=round(w['h'][e],3),coupe=[[rue,j+1,e-1]],pts=n.round(2).tolist()));print(nom,j,e,'courbe',len(n)-1,'rayon',round(R,1),'mur a',round(li,1),'dessus',ge)
        w,Q=W['rue_21'];A=np.array(N['autoroute']['pts'],float)[:,:2];A=pas1(A);z=int(np.hypot(*(A-Q[0]-(Q[0]-Q[10])*1.).T).argmin());t=A[z+1]-A[z-1];m=np.array([-t[1],t[0]]);m*=np.sign(m@(A[z]-Q[0]));n=next(n for o in sorted(range(-14,15),key=abs) for n in[courbe(Q[4],Q[4]-Q[12],A[z+o],m,1.,1.)] if lib(n[:-6],5.5)[0]>1);CH.append(dict(route='virage_21',genre='route',l=5.5,ha=round(w['h'][4],3),coupe=[['rue_21',0,3]],pts=n.round(2).tolist()));print('virage_21',len(n)-1,'m, rayon',round(rayon(np.concatenate([Q[14:4:-1],n])),1),'mur, dessus',lib(n[:-6],5.5))
        w,Q=W['rue_23'];p=pas1(np.array(N['port']['pts'],float)[:,:2]);best=None      # HANGAR : la route du port rejoint le cote de la rue, elle ne lui court plus parallele
        for i in range(4,30):
            t=Q[i+2]-Q[i-2];t/=np.hypot(*t);m=np.array([-t[1],t[0]]);m*=np.sign(m@(p[0]-Q[i]))
            for d in range(4,40,3):
                for mel in(0.,.4,.8,1.2):
                    for sg in(1,-1):
                        for kk in(.7,1.,1.3):
                            ta=m+t*sg*mel;n=courbe(Q[i]+ta/np.hypot(*ta)*2.3,ta,p[d],p[d+1]-p[d-1],kk,1.);r=rayon(np.concatenate([n,p[d+1:d+12]]));c=max(0,9-r)*6+max(0,12-r)+len(n)*.12+mel*2
                            if best is not None and c>=best[0]: continue
                            li,ge=lib(n,6.);c+=max(0,1.2-li)*14+ge*.4
                            if best is None or c<best[0]: best=(c,i,d,r,li,ge,n)
        c,i,d,R,li,ge,n=best;CH.append(dict(route='port',bout=0,rue='rue_23',j=i,h=round(w['h'][i],3),coupe=[['entree_23_3',0,26]],pts=np.concatenate([n,p[d+1:]]).round(2).tolist()));print('port rue_23 a',i,'courbe',len(n)-1,'rayon',round(R,1),'mur a',round(li,1),'dessus',ge);n=np.r_[Q[7:0:-1],[Q[0]+(Q[0]-Q[3])*.4]];CH.append(dict(route='virage_23',genre='route',l=5.5,ha=round(w['h'][7],3),hb=round(w['h'][0],3),coupe=[['rue_23',0,6]],pts=n.round(2).tolist()))      # le bout de la rue, au parking : ses morceaux venaient du coude ote
        q=np.array(N['p2']['pts'],float)[:,:2];q[0]-=(q[1]-q[0])/np.hypot(*(q[1]-q[0]));CH.append(dict(route='p2',bout=0,h=N['p2']['ha'],coupe=[],evase=7.,pts=q.round(2).tolist()));json.dump(CH,open(D+'choix.json','w'))      # sort de « tole », large de 7 m : elle s'affine sur 16 m (neuf/voirie27.js)
    for c in json.load(open(D+'choix.json')):
        CO+=c['coupe']
        if c['route'] not in N: NE.append(dict(nom=c['route'],**{k:c[k] for k in('genre','l','pts','ha','hb') if k in c}));continue
        r=N[c['route']];r['pts']=c['pts'][::1 if c['bout']==0 else -1];r['ha' if c['bout']==0 else 'hb']=c['h'];r.update({k:c[k] for k in['evase'] if k in c})
    for f,R in(('prep.py',[("for k in('ha','hb'):","for k in('ha','hb','evase'):")]),('neuf/voirie27.js',[      # p2 sort de « tole », large de 7 m : elle s'affine sur 16 m. Ces deux fichiers viennent d'etre refaits par fait_neuf.py
      ("const r=rep(w,min(i,w.n-1.0001)),pont=w.f[i]===1","const l_=w.evase?mix(w.evase,w.l,lisse(0,16/w.ds,i)):w.l/* wider where it leaves a wide street */,r=rep(w,min(i,w.n-1.0001)),pont=w.f[i]===1"),("o=U.map((u,j)=>{const x=","o=U.map((u,j)=>{u+=(l_-w.l)/2*borne(2*u/w.l,-1,1);const x="),
      ("(1-(2*u/w.l)**2)*(abs(u)<=w.l/2?1:0)-(abs(u)>w.l/2?.012:0)","(1-(2*u/l_)**2)*(abs(u)<=l_/2?1:0)-(abs(u)>l_/2?.012:0)"),("let d=w.l/2-abs(u);","let d=l_/2-abs(u);")])):
        x=open(V+f,encoding='utf8').read()
        for a,b in R: assert x.count(a)==1,(f,a);x=x.replace(a,b)
        open(V+f,'w',encoding='utf8').write(x)
    json.dump(NE,open(V+'neuf.json','w'));json.dump(CO,open(V+'coupes.json','w'));print('arrondi :',len(NE),'voies,',len(CO),'coupes')
if __name__=='__main__': main()
