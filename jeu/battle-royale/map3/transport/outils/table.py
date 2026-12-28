"""table.py : quel vrai modele, quelle taille, quel sens. tour : degres pour amener l'avant vers +x (rotation du repere)"""
import numpy as np,re
V=(9500,2600,480);G=(12000,3200,600)
def conteneur(doors):
    """conteneur1 : the left door of the +x end stands half open: each door turns on its hinge. doors: (angle of the +x doors, angle of the -x doors), 0 = closed"""
    def f(A,K,mats):
        A=A.copy();p=A[...,:3];c=p.mean(1);mn,mx=p.min(1),p.max(1);yc=.35
        g_=(mn[:,0]>2.335)&(c[:,1]<-.55)            # la porte deja entrouverte : on la referme
        def rot(w,h,a):
            a=np.radians(a);R=np.array([[np.cos(a),np.sin(a),0],[-np.sin(a),np.cos(a),0],[0,0,1]]);A[w,:,:3]=(A[w][...,:3]-h)@R+h;A[w,:,3:6]=A[w][...,3:6]@R
        rot(g_,np.array([2.335,-.615,0]),145.)
        p=A[...,:3];c=p.mean(1);mn,mx=p.min(1),p.max(1);n=np.cross(p[:,1]-p[:,0],p[:,2]-p[:,0]);z=abs(c[:,2])<1.135
        for s,x,a in((1,2.30,doors[0]),(-1,-2.86,doors[1])):
            if not a: continue
            for t in(1,-1):
                h=np.array([x,yc+t*.965,0]);w=(c[:,0]*s>x*s-.06)&(abs(c[:,1]-yc)<.985)&((c[:,1]-yc)*t>0)&z&(abs(mx[:,0]-mn[:,0])<.2)&(abs(mx[:,1]-mn[:,1])<1.05);rot(w,h,s*t*a)
        return A,K
    return f
def iles(A):
    """number of the loose piece of every triangle"""
    from scipy.sparse import coo_matrix;from scipy.sparse.csgraph import connected_components as cc
    u,i=np.unique(np.round(A[...,:3].reshape(-1,3),3),axis=0,return_inverse=True);i=i.reshape(-1,3);e=np.concatenate([i[:,:2],i[:,1:]]);return cc(coo_matrix((np.ones(len(e)),(e[:,0],e[:,1])),shape=(len(u),len(u))),directed=False)[1][i[:,0]]
def cuve(garde):
    """semi5 : the tank apart from its chassis. garde: 1 both (the tank gets a paint of its own), 0 the chassis alone"""
    def f(A,K,mats):
        import bpy
        I=iles(A);z=A[...,2];p=A[...,:3].mean(1);n=np.array([np.ptp(A[I==i][...,0])*np.ptp(A[I==i][...,2]) if (I==i).any() else 0 for i in range(I.max()+1)]);t=I==n.argmax();print('  cuve',t.sum(),'sur',len(A),A[t][...,:3].reshape(-1,3).min(0).round(2),A[t][...,:3].reshape(-1,3).max(0).round(2),flush=True)
        if not garde: return A[~t],K[~t]
        m=bpy.data.materials.new('peinture');m.use_nodes=True;b=m.node_tree.nodes['Principled BSDF'];b.inputs['Base Color'].default_value=(.75,.74,.70,1);b.inputs['Roughness'].default_value=.32;b.inputs['Metallic'].default_value=.55;mats.append(m);K=K.copy();K[t]=len(mats)-1;return A,K
    return f
def pont(A,K,mats):
    """navire_c without its lashing frames: true containers stand there instead"""
    I=iles(A);P=A[...,:3];o=np.ones(len(A),bool);blanc=np.zeros(len(A),bool);nb=0
    for i in range(I.max()+1):
        w=I==i;Q=P[w].reshape(-1,3);a,b=Q.min(0),Q.max(0);d=b-a
        if a[2]>-1.6 and d[1]<2.6 and d[2]<14 and -124<(a[1]+b[1])/2<104: o[w]=0;nb+=1
        elif a[2]>-2.5 and d[2]>11 and d[0]>3: blanc|=w
    import bpy;m=bpy.data.materials.new('blanc');m.use_nodes=True;m.node_tree.nodes['Principled BSDF'].inputs['Base Color'].default_value=(.72,.72,.68,1);mats.append(m);K=K.copy();K[blanc]=len(mats)-1;print('  cadres otes',nb,(~o).sum(),'blanc',blanc.sum(),'sur',len(A),flush=True);return A[o],K[o]
M={
 'berline':dict(src='voiture5',L=4.55,tour=0,n=V,cote=1024),
 'ancienne':dict(src='voiture2',L=4.4,tour=0,n=V,cote=1024),
 'citadine':dict(src='voiture3',L=4.4,tour=0,n=V,cote=1024),
 'suv':dict(src='voiture4',L=4.35,tour=0,n=V,cote=1024),
 'fourgon':dict(src='camionnette1',L=5.0,tour=0,n=V,cote=1024),
 'livraison':dict(src='camionnette3',L=4.7,tour=180,n=(6500,2200,450),cote=1024,fond=('body|361|362',(.52,.54,.55))),
 'pickup':dict(src='pickup5',L=4.7,tour=90,n=(8000,2400,450),cote=1024),
 'depanneuse':dict(src='depanneuse1',L=5.7,tour=0,n=V,cote=1024),
 'glaces':dict(src='foodtruck5',L=5.6,tour=180,n=G,cote=1024),
 'bus':dict(src='bus1',L=11.4,tour=0,n=G,cote=1024),
 'vieuxbus':dict(src='car1',L=9.6,tour=90,n=G,cote=1024),
 'car':dict(src='car2',L=11.8,tour=90,n=(2300,1500,420),cote=512),
 'camion':dict(src='camion1',L=7.4,tour=180,n=G,cote=1024),
 'tracteur':dict(src='semi3',L=6.2,tour=90,n=G,cote=1024,sans='adge|^d75ac7d3'),
 'citerne':dict(src='citerne2',L=17.5,tour=0,n=(8000,2600,500),cote=1024),
 'remorque_citerne':dict(src='semi5',L=8.8,tour=0,n=(3600,1200,250),cote=512,avant=cuve(1)),
 'chassis':dict(src='semi5',L=12.2,tour=0,n=(3000,900,160),cote=512,avant=cuve(0)),
 'station':dict(src='pompe2',L=17.4,tour=0,n=(15000,5200,1300),cote=2048,nor=1,sans='ground|road|^post',sauf='^CABLE_',bas=1),
 'station_sol':dict(src='pompe2',L=17.4,tour=0,n=(900,400,120),cote=1024,sans='material|road|^post',vu=0,bas=1),
 'abribus':dict(src='abribus3',L=4.4,tour=0,n=(3900,1200,300),cote=1024,sans='zzz'),
 'banc':dict(src='banc6',L=1.95,tour=0,n=(1500,500,120),cote=512,vu=0),
 'poubelles':dict(src='poubelle2',L=2.5,tour=90,n=(3300,1000,220),cote=512),
 'fontaine':dict(src='fontaine2',L=5.4,tour=0,n=(6000,1800,420),cote=1024,nor=1),
 'cafe':dict(src='foodtruck3',L=4.0,tour=90,n=(11000,3000,600),cote=1024),
 'etal':dict(src='etal4',L=6.2,tour=0,n=(9000,2600,600),cote=1024),
 'palette':dict(src='palette1',L=1.2,tour=0,n=(400,150,40),cote=512,vu=0),
 'bidons':dict(src='conteneur6',L=1.5,tour=0,n=(3000,900,200),cote=512,boite=((-4.,.2,-1.),(-2.42,1.75,3.))),
 'navire':dict(src='navire_c',L=123.5,tour=90,n=(9000,3600,900),cote=1024,bas=1,avant=pont),
 'loco_jaune':dict(src='loco_j',L=15.0,tour=90,n=(11000,3200,700),cote=1024,nor=1),
 'loco_rouge':dict(src='loco_r',L=16.5,tour=90,n=(15000,4200,800),cote=2048,nor=1),
 'wagon_couvert':dict(src='wagon_c',L=12.7,tour=90,n=(4300,1500,300),cote=1024),
 'wagon_charbon':dict(src='wagon_t',L=10.2,tour=90,n=(4200,1500,300),cote=1024),
 'wagon_bois':dict(src='wagon_b',L=9.2,tour=90,n=(14000,3600,700),cote=1024,nor=1,vu=0),
 'wagon_citerne':dict(src='wagon_k',L=11.0,tour=90,n=(13000,3600,700),cote=2048,nor=1),
 'rail':dict(src='rail_b',L=8.0,tour=90,n=(900,260,60),cote=512,nor=1,vu=0,bas=1),
 'fenwick':dict(src='chariot5',L=3.5,tour=90,n=(6000,1800,350),cote=1024),
 'voiture_train':dict(src='epave5',L=17.5,tour=90,n=(14000,3600,500),cote=2048,nor=1),
 'chalutier':dict(src='chalutier2',L=9.6,tour=90,n=(13000,3600,700),cote=2048,nor=1,bas=1),
 'peche':dict(src='bateau3',L=8.8,tour=90,n=(9000,2800,600),cote=2048,nor=1,bas=1),
 'barque_a':dict(src='barque4',L=6.2,tour=0,n=(6500,1800,300),cote=1024,bas=1),
 'barque_b':dict(src='barque2',L=5.6,tour=90,n=(6000,1700,300),cote=1024,bas=1),
 'grand_chalutier':dict(src='chalutier4',L=25.,tour=0,n=(5400,2400,600),cote=1024,bas=1),
 'conteneur':dict(src='conteneur1',L=6.06,tour=0,n=(2600,420,60),cote=2048,nor=1,avant=conteneur((0,0))),
 'conteneur_ouvert':dict(src='conteneur1',L=7.0,tour=0,n=(5200,900,120),cote=2048,nor=1,avant=conteneur((105,0)),vu=0),
 'conteneur_traversant':dict(src='conteneur1',L=8.0,tour=0,n=(5200,900,120),cote=2048,nor=1,avant=conteneur((105,105)),vu=0),
}
