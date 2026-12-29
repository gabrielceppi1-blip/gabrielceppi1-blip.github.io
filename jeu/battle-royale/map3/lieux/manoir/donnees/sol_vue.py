"""sol_vue.py : herbe et allees a plat, seulement pour juger dans la visionneuse -> essai/vue/ml_solvue.json (jamais pose)"""
import re
from manoir_ml import *
exec(open(D+'donnees/facade_ml.py',encoding='utf8').read());MATM['ind_ml_vpaves']=dict(couleur='sol_paves_col.webp',teinte=[1.35,1.3,1.22],rugosite=.95,metal=0.,verre=False);COTE['ind_ml_vpaves']=2.
CH=[(float(w),[tuple(map(float,q)) for q in re.findall(r'\((-?[\d.]+),(-?[\d.]+)\)',P)]) for w,P in re.findall(r'_L\(([\d.]+),(.*?\))\)',open(D+'donnees/plan_ml.py').read().split('\nCHEMINS=[')[1].split('\n')[0])]
def sol(B):
    quad(B,[(-75,-75,-.012),(100,-75,-.012),(100,70,-.012),(-75,70,-.012)],(0,0,1),PE,VERT)
    for i,(w,P) in enumerate(CH): (x0,y0),(x1,y1)=P[0],P[-1];quad(B,[(min(x0,x1)-w,min(y0,y1)-w,.004+i*.002),(max(x0,x1)+w,min(y0,y1)-w,.004+i*.002),(max(x0,x1)+w,max(y0,y1)+w,.004+i*.002),(min(x0,x1)-w,max(y0,y1)+w,.004+i*.002)],(0,0,1),'ind_ml_vpaves')
P=Paquet();fab(P,'ml_solvue',sol,4);P.ecrit(D+'essai/vue/ml_solvue',{**b.MATS,**kit31.MATS31,**MATB,**V_.MATV,**MATM});print(len(CH),'allees')
