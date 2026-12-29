"""kit_meubles.py : pret/sf_meubles.json|bin : les vrais meubles, un objet chacun (sf_m_<nom>, avant vers +x, sans collision : les boites sont dans les batiments), et sf_ambulance avec les siennes"""
from lib_sf import *
import lib_sf as LS
AM='ind_tv_sf_ambulance';MATV[AM]=dict(couleur='sf_ambulance_col.webp',rugosite_metal='sf_ambulance_arm.webp',rugosite=.45,metal=0.,verre=False);COTE[AM]=1.;base.SANS=tuple(base.SANS)+(AM,)
def amb(B): fond_(B,'ambulance',AM);B.pres and [B.bloc(SOL,*q) for q in((-2.45,2.45,-1.,1.,.25,1.25),(-2.4,1.35,-.95,.95,1.25,2.1))]
base.SANS=tuple(k for k in base.SANS if k not in(VRM,AM))      # ici ce sont les seules matieres : elles comptent pour les ombres
P=Paquet();[fab(P,'sf_m_'+n,lambda B,n=n:(fond_(B,n),B.bloc(SOL,-.03,.03,-.03,.03,0,.05)),5) for n in sorted({q[0] for L_ in json.load(open(D+'donnees/meubles_pose.json')).values() for q in L_})]      # seulement ceux qui sont poses
fab(P,'sf_ambulance',amb,5);[q.pop('vieux',None) for q in P.assets.values()];ecrit(P,'sf_meubles')
