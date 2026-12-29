"""sol_vue.py : le vrai sol pose (essai/etat) et l eau autour de chaque scene, pour la visionneuse -> essai/ev_sol ; liste des objets poses -> essai/scenes.json"""
from fab_ev import *
import sol_ev as SO
T=D+'essai/etat/pret/';C=json.load(open(T+'m2_carte.json'));H,K=SO.lis_sol(T+'m2_sol.bin.gz',C);H=np.array(H,float);MOI=json.load(open(T+'ev_marque.json'))['inst'];PQ=json.load(open(T+'m2_paquets.json'));PL=json.load(open(D+'PLACES.json'));P_=Paquet();O={}
MATL['ind_ev_sable']=dict(couleur='bf_sable_col.webp',relief='bf_sable_nor.webp',rugosite=.95,metal=0.,verre=False);COTE['ind_ev_sable']=2.4;MATL['ind_ev_eau']=dict(couleur='lc_eau_col.webp',rugosite=.12,metal=0.,verre=False);COTE['ind_ev_eau']=6.;TERR=next(k for k in MATL if k.endswith('pv_terre'))
import shutil;[shutil.copyfile(q,D+'essai/img/'+os.path.basename(q)) for q in[Q+'lac/essai/img/lc_eau_col.webp'] if os.path.exists(q)]
for p in PL:
    s=p['sc'];X0,Y0=p['x'],p['y'];g=rad(p['a']);c,s_=math.cos(g),math.sin(g);W=lambda u,v:(X0+u*c-v*s_,Y0+u*s_+v*c);L=lambda x,y:((x-X0)*c+(y-Y0)*s_,-(x-X0)*s_+(y-Y0)*c);zo=next((q[2] for n,l in MOI.items() if n in('ev_epave','ev_cabane','ev_feu','ev_ballon') for q in l if math.hypot(q[0]-X0,q[1]-Y0)<1),0.);M=46
    def sol(B):
        if not B.pres: return quad(B,[(-1,-1,-5),(1,-1,-5),(1,1,-5),(-1,1,-5)],Z3,TERR)
        for x in range(X0-M,X0+M):
            for y in range(Y0-M,Y0+M):
                i,j=SO.R_-y,x+SO.R_;k=K[:,i,j];m=TERR if k[0]>110 else 'ind_ev_sable' if k[1]>120 else 'ind_herbe2';quad(B,[(*L(a,b_),H[SO.R_-b_,a+SO.R_]-zo) for a,b_ in((x,y),(x+1,y),(x+1,y+1),(x,y+1))],Z3,m)
        if H[SO.R_-Y0-M:SO.R_-Y0+M,X0+SO.R_-M:X0+SO.R_+M].min()<0:
            for x in range(-M,M,6):
                for y in range(-M,M,6): quad(B,[(x,y,-zo),(x+6,y,-zo),(x+6,y+6,-zo),(x,y+6,-zo)],Z3,'ind_ev_eau')
    fab(P_,'sol_'+s,sol,1);O[s]=[]
    for n,l in MOI.items():
        for q in l:
            if math.hypot(q[0]-X0,q[1]-Y0)<40: u,v=L(q[0],q[1]);O[s].append(((PQ.get(n) or ['ev_kit'])[0],n,round(u,3),round(v,3),round(q[2]-zo,3),round((q[3]-p['a'])%360,2)))
    cf=[q for q in C['coffres'] if q[4]=='EVASION' and math.hypot(q[0]-X0,q[1]-Y0)<40];print(s,'zo',round(zo,2),'coffres',[[round(float(k),2) for k in(*L(q[0],q[1]),q[2]-zo)] for q in cf])
[q.pop('vieux',None) for q in P_.assets.values()];P_.ecrit(D+'essai/ev_sol',{**b.MATS,**kit31.MATS31,**kit_bf.MATB,**MATV,**FA.MATN,**MATL});json.dump(O,open(D+'essai/scenes.json','w'))
