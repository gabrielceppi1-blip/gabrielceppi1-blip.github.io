"""pose_vie4.py : pose(X) = A) les meubles de poses.json (cuits par meuble.py, poses par pose_batiments.py) ; B) les points de ce qui bouge, calcules ici sur la map du moment, ranges dans C['vie'] pour vivant30.js."""
import json,os,math,sys,importlib.util,numpy as np
from scipy.spatial import cKDTree
ICI=os.path.dirname(os.path.abspath(__file__))+'/';S='/tmp/claude-0/s/676820219990/scratchpad/equipes/';VENT=-24.
def pose(X):
    f=ICI+'ote_bat.json'      # meubles de l'equipe batiments vus dans un mur, dans le vide ou sur un lit (pieces5/corrige.py) : enterres
    for m,x,y,z in json.load(open(f)) if os.path.exists(f) else []:
        for q in X.C['inst'].get(m,[])+X.PL['inst'].get(m,[]):
            if abs(q[0]-x)<.12 and abs(q[1]-y)<.12 and abs(q[2]-z)<.6: q[2]=-500.
    sp=importlib.util.spec_from_file_location('pb4',ICI+'../batiments/pose_batiments.py');pb=importlib.util.module_from_spec(sp);sp.loader.exec_module(pb);pb.ICI=ICI;pb.MAX=99999;pb.pose(X)
    V=X.C['vie'];I=X.C['inst'];rng=np.random.default_rng(4);TV=cKDTree(next(np.array([p[:2] for p in v],float) for v in json.load(open(S+'train/ligne.json')).values() if isinstance(v,list) and len(v)>3000));n={}
    LX=[(q['nom'],*q['centre'][:2],q in X.PL['quartiers']) for q in X.PL['quartiers']+X.PL['petits']];jeu=lambda x,y,m=0:math.hypot(x-165,y-70)<822-m and TV.query((x,y))[0]>25
    tous=lambda *N:[q for m in N for q in I.get(m,[]) if q[2]>-100 and jeu(*q[:2])];r=lambda *a:[round(float(v),2) for v in a]
    OB=cKDTree(np.array([o[:2] for o in X.O]+[a[:2] for a in X.neufs]));RO=np.array([o[2] for o in X.O]+[a[2] for a in X.neufs]);haut=lambda m:X.DI[m][1][2]
    def loin(L,q,d): return all(math.hypot(q[0]-a[0],q[1]-a[1])>d for a in L)
    def choix(L,d,nb,deja=()):
        """nb places parmi L, a plus de d metres les unes des autres et de celles qui existent ; les plus pres d'un lieu d'abord"""
        o=[]
        for q in sorted(L,key=lambda q:min(math.hypot(q[0]-l[1],q[1]-l[2]) for l in LX)):
            if len(o)<nb and loin(o,q,d) and loin(deja,q,d): o.append(q)
        return o
    def vide(x,y,k): return all(math.hypot(X.O[i][0]-x if i<len(X.O) else X.neufs[i-len(X.O)][0]-x,X.O[i][1]-y if i<len(X.O) else X.neufs[i-len(X.O)][1]-y)>min(RO[i],14)+k for i in OB.query_ball_point((x,y),16))
    def couloir(x,y,a): P=[(x+d*math.cos(a),y+d*math.sin(a)) for d in(0,2.7,5.4,8.)];h=[X.sol(*p) for p in P];return all(vide(*p,1.) and not X.eau(*p) for p in P) and max(abs(h[k]-(h[0]+(h[3]-h[0])*k/3)) for k in(1,2))<.09 and abs(h[3]-h[0])<1.
    # fumees : braseros, barbecues, epaves, blindes brules, cheminees des toits
    F=V['fumees'];a=len(F)
    for N,k,d,nb,dz in((('gu_brasero',),0,8,14,-.1),(('nu_blinde_brule',),1,30,6,-.5),(('rp_epave_a','auto2_berline_epave','auto2_citadine_epave'),0,60,9,-.45),(('rp_barbecue',),0,90,4,-.1),(('nu_cheminee',),1,55,10,.02)):
        L=[(*q[:3],m) for m in N for q in tous(m)];F+=[r(q[0],q[1],q[2]+haut(q[3])+dz)+[k] for q in choix(L,d,nb,F)]
    n['fumees']=len(F)-a
    V['linge']=[l for l in V['linge'] if math.hypot(l[0]+157.62,l[1]+50.89)>.3]      # cette corde traversait une piece de la librairie (vu en image, pieces5)
    # linge : entre deux facades, si les deux batiments sont toujours la
    L=[l for l in json.load(open(ICI+'linge.json')) if all(any(abs(q[0]-b[1])<.03 and abs(q[1]-b[2])<.03 and q[2]>-100 for q in I.get(b[0],[])) for b in l[5:]) and jeu(l[0],l[1])] if os.path.exists(ICI+'linge.json') else [];V['linge']+=[l[:5] for l in L];n['linge']=len(L)
    # un drapeau sur mat, au sol, dans les lieux qui n'en ont pas
    a=len(V['drapeaux'])
    for nom,x,y,_ in LX:
        if len(V['drapeaux'])-a>=10 or not loin(V['drapeaux'],(x,y),85): continue
        for _ in range(300):
            u,v=x+rng.normal()*22,y+rng.normal()*22
            if jeu(u,v,10) and X.libre(u,v,.5) and .8<X.route(u,v)[0]<9 and X.pente(u,v)<.2: V['drapeaux'].append(r(u,v,X.sol(u,v))+[6.5,a%5+len(V['drapeaux'])%5]);break
    n['drapeaux']=len(V['drapeaux'])-a
    # oiseaux : pigeons en ville, mouettes au bord de l'eau, corbeaux dans les champs
    a=len(V['oiseaux']);MER=('MARÉE-BASSE','PORT-ROUILLE','PLEIN-PHARE','LE LAC',"L'ANTENNE");CH=('LA BERGERIE','LE POTAGER',"BOTTE-D'OR",'LE VIEUX MOULIN','BOIS-DEBOUT','LE TERRAIN VAGUE','LE PONT CASSÉ')
    for nom,x,y,gr in LX:
        s='mouette' if nom in MER else 'corbeau' if nom in CH else 'pigeon' if gr else None
        for _ in range(400 if s and len(V['oiseaux'])-a<16 else 0):
            u,v=x+rng.normal()*30,y+rng.normal()*30
            if not(jeu(u,v) and vide(u,v,2.5) and not X.eau(u,v) and X.pente(u,v,4)<.12) or min(math.hypot(o['x']-u,o['y']-v) for o in V['oiseaux'])<45: continue
            p=[]
            for _ in range(120):
                g,h=u+rng.normal()*2.4,v+rng.normal()*2.4
                if len(p)<(12 if s=='pigeon' else 8) and vide(g,h,.3) and loin(p,(g,h),.45): p.append(r(g,h))
            if len(p)>=6: V['oiseaux'].append(dict(s=s,x=round(u,1),y=round(v,1),p=p));break
    n['oiseaux']=len(V['oiseaux'])-a
    # etincelles sur les armoires electriques, les transformateurs et les carcasses ; eau d'une borne d'incendie ou d'un tuyau perce
    B=V['brins']=[];E=[(*q[:3],m) for m in('ht_armoires','br_transfo','pu_transfo','br_carcasses','br_carcasses_b','nu_armoire_b','nu_blinde_brule') for q in tous(m)];E=choix(E,22,14);B+=[r(q[0],q[1],q[2]+haut(q[3])-.03)+[0,0,round(float(q[2]),2)] for q in E];n['etincelles']=len(E)
    E=[]
    for q in choix([q for q in tous('rp_incendie') if abs(q[2]-X.sol(*q[:2]))<.2],75,12):
        D=[(sum(vide(q[0]+d*math.cos(g),q[1]+d*math.sin(g),.1) for d in(.9,1.4)),-abs(math.cos(g-math.radians(X.route(*q[:2])[1]))),g) for g in np.arange(12)*math.pi/6];g=max(D)[2];x,y=q[0]+.1*math.cos(g),q[1]+.1*math.sin(g);E.append(r(x,y,q[2]+.6)+[3,round(g,2),round(X.sol(q[0]+1.4*math.cos(g),q[1]+1.4*math.sin(g)),2)])
    B+=E;V['sons']['fontaine']+=[e[:3] for e in E];n['eau']=len(E)
    # papiers dans les lieux, feuilles pres des arbres : une course de 8 m dans le sens du vent, sol plat et libre
    AR=np.array([q[:2] for m,l in I.items() if m.startswith('arbre') for q in l if q[2]>-100]);TA=cKDTree(AR)
    for k,nb,nom_ in((1,18,'papiers'),(2,14,'feuilles')):
        P=[]
        for l in (LX*2):
            for _ in range(260):
                if len(P)>=nb: break
                e=26 if k==1 else 60;u,v=l[1]+rng.normal()*e,l[2]+rng.normal()*e;g=math.radians(VENT+rng.uniform(-35,35))
                if jeu(u,v,10) and loin(P,(u,v),40) and (k==1 or len(TA.query_ball_point((u,v),13))>2) and couloir(u,v,g): P.append(r(u,v,X.sol(u,v))+[k,round(g,2),round(X.sol(u+8*math.cos(g),v+8*math.sin(g)),2)]);break
        B+=P;n[nom_]=len(P)
    print('vie4, ce qui bouge en plus :',n,'total',sum(n.values()),'; et',len(tous('nu_extracteur')),'extracteurs et',len(I.get('rp_eolienne',[])),'eoliennes qui tournent')
