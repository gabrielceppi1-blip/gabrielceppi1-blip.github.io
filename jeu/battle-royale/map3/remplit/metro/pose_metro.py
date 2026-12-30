"""pose_metro.py : pose(X) ajoute la ligne de metro (modeles, objets, regles de sol, trous). Coffres : coffres.json (lu par remplit/pose.py)."""
import sys,json,math,os
I=os.path.dirname(os.path.abspath(__file__))+'/';sys.path.insert(0,I);import plan_mt as P
def places():
    """(modele, x, y, z, tour) de tout, et les coffres"""
    O=[];K=[];W=lambda c,u,v:P.monde(c,P.AX,u,v);p=lambda n,c,u,v,z,a=0:O.append((n,*W(c,u,v),P.ZR+z,(P.AX+a)%360));Q=P.QZ
    p('mt_station_a',P.A,0,0,0);p('mt_station_b',P.Bc,0,0,0);p('mt_mur_fin',P.A,-20.05,0,0,0);p('mt_mur_fin',P.Bc,20.05,0,0,180)
    for k in range(8): p('mt_tunnel_porte' if k==5 else 'mt_tunnel',P.A,27.5+15*k,0,0)
    for u in(48.,62.8): p('mt_rame',P.A,u,1.75,0)
    for n in P.BOU: b=P.bouche(n);[O.append((m+n,*b['o'],P.ZR,b['cap'])) for m in('mt_hall_','mt_bouche_')]
    for i,(c,po) in enumerate(((P.A,{1:15.,-1:-10.}),(P.Bc,{1:-10.,-1:-15.}))):
        for s in(1,-1):
            a=0 if s>0 else 180;libre=lambda u,r:abs(u-po[s])>1.8+r and abs(u)<18.2-r
            L=[('ht_banc',1.1,6.85),('nu_distrib' if (i+(s>0))%2 else 'nu_distrib_b',.7,6.75),('mo_affiche_%02d'%((i*4+(s>0)*2)%8),.8,7.2),('mo_poubelle',.4,6.9),('ht_banc',1.1,6.85),('mo_affiche_%02d'%((i*4+(s>0)*2+1)%8),.8,7.2)]
            if (i,s) in((0,-1),(1,1)): L=[('rp_lit_camp',.5,6.1),('rp_lit_camp',.5,6.1),('dt_valise',.4,6.9),('rp_lit_camp',.5,6.1),('nu_caisse_mil',.7,6.9)]+L[:1]+L[2:4]
            u=-17.4
            for n,r,v in L:
                while not libre(u+r,r) and u<18: u+=.3
                if u+r>18: break
                p(n,c,u+r,s*v,Q+(.35 if 'affiche' in n else 0),a);u+=2*r+1.5
            (i,s) in((0,1),(1,-1)) and p('pt_sacs',c,-s*(6. if i else 3.),s*4.15,Q,0)
        p('bf_barriere',c,16.5 if i else -16.5,-1.75,0,90)
    for u,v in((33.,-2.6),(108.,2.6),(122.,-2.6)): p('pt_sacs_b',P.A,u,v,0,20)
    p('nu_caisse_mil',P.A,75.,-2.9,0,0);p('nu_caisse_mil',P.A,40.2,1.75,0,90);p('nu_caisse_mil',P.A,70.6,1.75,0,90)          # marchepieds de la rame
    # coffres : [x,y,z,cap du mur] ; quais, rame, tunnel, halls
    for c,u,v,z in((P.A,-15.,6.7,Q),(P.A,12.,-6.7,Q),(P.Bc,14.5,6.7,Q),(P.Bc,5.,-6.7,Q),(P.A,69.,1.75,.94),(P.A,90.5,4.1,.02)): K.append([*[round(q,3) for q in W(c,u,v)],round(P.ZR+z,3),round(P.AX,1),'METRO'])
    b=P.bouche('a2');K.append([*[round(q,3) for q in P.monde(b['o'],b['cap'],-3.4,6.5)],round(P.ZR+Q,3),round(b['cap'],1),'METRO']);return O,K
def pose(X):
    X.DI.update(json.load(open(I+'kit/dims_mt.json')));n=0
    for m,x,y,z,a in places()[0]: n+=bool(X.met(m,x,y,a,0,1,True,z=z))
    J,T=P.regles();X.C['souterrains']=J;X.C['trous']=T
    B=X.PL.get('butin_m',{})
    for nom,c in(('SANG-FROID',P.A),('PLEIN-PHARE',P.Bc)):
        if nom in B: B[nom]['butin']+=[[*[round(q,2) for q in P.monde(c,P.AX,u,v)],round(P.ZR+P.QZ,2)] for u,v in((-6,4.6),(4,-4.6),(10,5.),(-13,-5.))]
    print('metro :',n,'objets,',len(J),'regles,',len(T),'cases percees, butin',[k for k in('SANG-FROID','PLEIN-PHARE') if k in B],'refus',X.refus[-3:])
if __name__=='__main__':
    json.dump(places()[1],open(I+'coffres.json','w'));Z=[]
    for n in P.BOU: b=P.bouche(n);g=b['lg']+1.85;Z.append({'nom':'metro '+n,'pts':[[round(q,2) for q in b['P'](l,t)] for l,t in((b['lo']-1.85,-g),(b['L']+1.6,-g),(b['L']+1.6,g),(b['lo']-1.85,g))],'sol':'gravier'})          # plus d'herbe sous le dallage ni au-dessus du trou
    json.dump(Z,open(I+'cours.json','w'))
