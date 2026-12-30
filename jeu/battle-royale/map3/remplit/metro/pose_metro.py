"""pose_metro.py : pose(X) ajoute la ligne de metro (modeles, objets, regles de sol, trous). Coffres : coffres.json (lu par remplit/pose.py)."""
import sys,json,math,os
I=os.path.dirname(os.path.abspath(__file__))+'/';sys.path.insert(0,I);import plan_mt as P
# les quatre quais : (station, cote) -> [modele, u, distance a l'axe, hauteur, tour en plus]. Portes des halls : A+ 15, A- -10, B+ -10, B- -15 (2,2 m libres de chaque cote).
AF=lambda k,u:('mo_affiche_%02d'%k,u,7.2,1.31,0);BA=lambda u:('ht_banc',u,6.85,0,0);SI=lambda u:('mt_sieges',u,6.85,0,0);PB=lambda u:('mo_poubelle',u,6.85,0,0);LI=lambda u:('rp_lit_camp',u,6.1,0,0);DB=lambda n,u:('nu_distrib'+n,u,6.65,0,0)
QU={(0,1):[AF(0,-13.),AF(1,-6.6),AF(2,0.),AF(3,9.3),BA(-16.8),DB('',-11.7),SI(-9.6),PB(-7.9),BA(-2.6),SI(1.5),DB('_b',4.),SI(9.3),PB(11.),('dt_sac_b',-14.1,6.9,0,20)],
    (0,-1):[LI(-17.),LI(-15.6),LI(-14.2),('dt_sac_a',-16.3,5.6,0,30),('dt_valise',-13.3,6.9,0,0),('ev_lanterne',-14.9,5.3,0,0),LI(-7.),LI(-5.6),('dt_seau',-6.3,6.9,0,0),('nu_caisse_mil',-4.3,6.9,0,0),('cl_table',-2.2,6.2,0,0),('cl_chaise',-2.5,5.4,0,170),('cl_chaise',-1.1,6.2,0,-80),('ev_lanterne',-2.,6.2,.75,0),AF(4,0.),SI(3.4),('vt_kiosque',9.25,6.35,0,0),PB(14.4),SI(16.)],
    (1,1):[LI(-17.),LI(-15.6),LI(-14.2),('dt_valise',-13.3,6.9,0,0),('ev_lanterne',-16.3,5.6,0,0),('dt_sac_b',-14.9,5.6,0,60),AF(5,-6.6),SI(-5.5),('nu_caisse_mil',-3.3,6.9,0,0),AF(6,0.),BA(.6),DB('',5.2),AF(7,9.3),SI(9.3),PB(11.),BA(17.)],
    (1,-1):[DB('_b',-11.9),SI(-9.6),PB(-8.),AF(2,-6.6),BA(-5.),AF(3,0.),SI(1.5),AF(0,9.3),SI(9.3),PB(11.),BA(13.)]}
def places():
    """(modele, x, y, z, tour) de tout, et les coffres"""
    O=[];K=[];W=lambda c,u,v:P.monde(c,P.AX,u,v);p=lambda n,c,u,v,z,a=0:O.append((n,*W(c,u,v),P.ZR+z,(P.AX+a)%360));Q=P.QZ
    p('mt_station_a',P.A,0,0,0);p('mt_station_b',P.Bc,0,0,0);p('mt_mur_fin',P.A,-19.96,0,0,0);p('mt_mur_fin',P.Bc,19.96,0,0,180)
    for k in range(8): p('mt_tunnel_porte' if k==5 else 'mt_tunnel',P.A,27.5+15*k,0,0)
    for n,u in(('mt_rame',-8.05),('mt_rame_b',8.27)): p(n,P.A,u,1.85,0)          # a quai a SANG-FROID, portes ouvertes cote quai
    for n in P.BOU: b=P.bouche(n);[O.append((m+n,*b['o'],P.ZR,b['cap'])) for m in('mt_hall_','mt_bouche_')]
    for n,c in P.COUL.items():          # deux affiches face a face dans le couloir
        b=P.bouche(n);[O.append((m,*P.monde(b['o'],b['cap'],s*1.5,-c/2),P.ZR+Q+1.31,(b['cap']-90*s)%360)) for m,s in(('mo_affiche_04',1),('mo_affiche_06',-1))]
    for i,c in enumerate((P.A,P.Bc)):
        for s in(1,-1):
            for n,u,v,z,a in QU[i,s]: p(n,c,u,s*v,Q+z,a+(0 if s>0 else 180))
            (i,s) in((0,1),(1,-1)) and p('pt_sacs',c,-s*(6. if i else 4.75),s*4.45,Q,0)
        p('bf_barriere',c,16.5 if i else -16.5,-1.75,0,90)
    for u,v in((33.,-2.6),(108.,2.6),(122.,-2.6)): p('pt_sacs_b',P.A,u,v,0,20)
    p('nu_caisse_mil',P.A,75.,-2.9,0,0);p('nu_caisse_mil',P.A,-10.39,.27,0);p('nu_caisse_mil',P.A,9.66,.27,0)          # marchepieds, sous la porte ouverte cote voie
    # coffres : [x,y,z,cap du mur] ; quais, rame, tunnel, halls
    for c,u,v,z in((P.A,-15.,6.7,Q),(P.A,12.,-6.7,Q),(P.Bc,14.5,6.7,Q),(P.Bc,5.,-6.7,Q),(P.A,-3.2,2.75,1.07),(P.A,90.5,4.1,.02)): K.append([*[round(q,3) for q in W(c,u,v)],round(P.ZR+z,3),round(P.AX,1),'METRO'])
    b=P.bouche('a2');K.append([*[round(q,3) for q in P.monde(b['o'],b['cap'],-3.4,6.5)],round(P.ZR+Q,3),round(b['cap'],1),'METRO']);return O,K
def pose(X):
    X.DI.update(json.load(open(I+'kit/dims_mt.json')));n=0
    for m,x,y,z,a in places()[0]: n+=bool(X.met(m,x,y,a,0,1,True,z=z))
    import mesure_bouches as MB,numpy as np;JV,OV=MB.lis(X.P)
    def rue(x,y):                         # une voie dessinee a moins d'un metre (les rues des lieux ne sont pas dans m2_reseau)
        for f in JV:
            if f['mn'][0]-1<x<f['mn'][0]+f['sz'][0]+1 and f['mn'][2]-1<-y<f['mn'][2]+f['sz'][2]+1 and MB.touche(MB.pts(f,OV)[np.frombuffer(OV,'<u2',f['ni'],f['x']).reshape(-1,3)][...,:2],(x-1,x+1,y-1,y+1)).any(): return True
        return False
    for m in P.BOU:                       # un arbre sur le dallage d'une bouche : replante a la place libre la plus proche ; la bouche est reservee pour les equipes suivantes
        b=P.bouche(m);r=P.tour(b);o=b['P'](0,0);cap=b['cap']+b['E'][1];X.neufs.append((*b['P']((r[0]+r[1])/2,0),math.hypot(r[1]-r[0],r[3]-r[2])/2,'mt_bouche'))
        for a in [a for a in X.C['inst'] if a.startswith(('arbre','sapin'))]:
            for q in [q for q in X.C['inst'][a] if q[2]>-100]:
                l,t=P.monde((0,0),-cap,q[0]-o[0],q[1]-o[1])
                if not(r[0]-.6<l<r[1]+.6 and r[2]-.6<t<r[3]+.6): continue
                L=next(([(x,y)] for d in range(4,40) for k in range(24) for x,y in [P.monde(q[:2],k*15,d/2,0)] if X.libre(x,y,1.1) and not rue(x,y)),[])
                for Z in(X.C['inst'],X.PL['inst']):
                    for w in Z.get(a,[]):
                        if math.dist(w[:2],q[:2])<.05 and w is not q: w[2]=-500.
                print('metro : arbre deplace',m,a,[round(v,1) for v in q[:2]],'->',[round(v,1) for v in L[0]] if L else 'retire');L and X.met(a,*L[0],q[3],0,q[4] if len(q)>4 and q[4] else 1,True);q[2]=-500.
    J,T=P.regles();X.C['souterrains']=J;X.C['trous']=T
    B=X.PL.get('butin_m',{})
    for nom,c in(('SANG-FROID',P.A),('PLEIN-PHARE',P.Bc)):
        if nom in B: B[nom]['butin']+=[[*[round(q,2) for q in P.monde(c,P.AX,u,v)],round(P.ZR+P.QZ,2)] for u,v in((-6,4.6),(4,-4.6),(10,5.),(-13,-5.))]
    print('metro :',n,'objets,',len(J),'regles,',len(T),'cases percees, butin',[k for k in('SANG-FROID','PLEIN-PHARE') if k in B],'refus',X.refus[-3:])
if __name__=='__main__':
    json.dump(places()[1],open(I+'coffres.json','w'));Z=[]
    for n in P.BOU: b=P.bouche(n);g=b['lg']+1.85;Z.append({'nom':'metro '+n,'pts':[[round(q,2) for q in b['P'](l,t)] for l,t in((b['lo']-1.85,-g),(b['L']+1.6,-g),(b['L']+1.6,g),(b['lo']-1.85,g))],'sol':'gravier'})          # plus d'herbe sous le dallage ni au-dessus du trou
    json.dump(Z,open(I+'cours.json','w'))
