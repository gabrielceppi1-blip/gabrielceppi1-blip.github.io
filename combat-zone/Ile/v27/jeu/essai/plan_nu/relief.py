from elements import *
import os
g=z[::2,::2].astype('<f4');h_,w=g.shape
hb=[]
FN=open('dessin.py').read();ns={}
src=FN[FN.index("TUILE="):FN.index("SPE=")];exec(src,globals())
for i,b in enumerate(BAT):
    if b['n'] in SOLS or b['n'] in('stade_est','stade_ouest','barrage_malrive') or b['h']<2: continue
    n=b['n'];c=(CAT.get(n) or dict(b=NEUF[n][0]))['b'];m=.6;H=b['h']
    if n.startswith('chateau'): H=[('chateau_sud',9),('chateau_est',7),('chateau_logis',11),('chateau_ouest',8)];H=dict(H).get(n,4)
    if n.startswith(('grue','mat_radio')): hb.append([b['x'],b['y'],b['z'],b['tour'],-1.2,-1.2,1.2,1.2,H,'#ffc531' if 'grue' in n else '#e0574a',0]);continue
    if n=='grue_quai_ind': continue
    zb=max(b['z'],float(lire(z,[(b['x'],b['y'])])[0])) if not b['mer'] else max(b['z'],0)
    plat=n.startswith(('immeuble','conteneur','entrepot','depot','hangar','usine','hall_','chantier','supermarche','cargo','navire','chateau','caserne','verriere','cimetiere','citerne','cheminee')) or b['h']>19
    if n.startswith(('eglise','hotel_de','chapelle')): plat=False
    if n in('cargo_ind','navire_quai'): H=7
    if n=='cimetiere': continue
    if n.startswith('stade'): H=6
    hb.append([b['x'],b['y'],zb,b['tour'],c[0]+m,c[1]+m,c[2]-m,c[3]-m,H,toitc(b,i) if not n.startswith(('cargo','navire')) else '#b5482a',0 if plat else 1])
b=[b for b in BAT if b['n']=='chateau_cour'][0]
for (dx,dy,r_,H) in((-21,-18,5,11),(21,-18,5,11),(21,17,5,11),(-19,14,6,20),(-5,-20,3,12),(5,-20,3,12)):
    u,v=tourne(dx,dy,b['tour']);hb.append([b['x']+u,b['y']+v,b['z'],r_,0,0,0,0,H,'#8d929c',2])
ar=[[x,y,round(float(lire(z,[(x,y)])[0]),1),k,(2 if g_=='sapin' and neige(x,y)>.4 else 1 if g_=='sapin' else 0)] for x,y,g_,k in ARBRES]
pts=[[float(RP[i][0]),float(RP[i][1]),float(RZ[i])] for i in range(len(RP))]
ponts=[]
for P,Z,m,l,c in [(v['P'],v['z'],v['pont'],v['l']/2+1,'#fbf4e2') for v in VOIES if v['g']!='chemin']+[(RP,RZ,PR,2.6,'#4a4038')]:
    for i,j in troncons(m,P): ponts.append([[ [float(P[k][0]),float(P[k][1]),float(Z[k])] for k in range(max(i-2,0),min(j+3,len(P)))],float(l),c])
NM=[(q['id'],*(lambda c:(c.x,c.y,float(lire(z,[(c.x,c.y)])[0])))(unary_union([b['poly'] for b in BAT if b['lieu']==q['id']]).convex_hull.centroid)) for q in Q]
NM=[(a_,x_,y_,z_+{'buildings':66,'chateau':38,'neige':30,'fonderie':44,'port':40,'gare':20}.get(q['g'],26)) for (a_,x_,y_,z_),q in zip(NM,Q)]
NM=[(a_,x_+(150 if a_=='VERTIGE' else -34 if a_=='GARE-MINUIT' else -84 if a_=='MIDI-PILE' else 0),y_,z_) for a_,x_,y_,z_ in NM]
ty=[[t['de'],t['a']] for t in TYRO]
json.dump(dict(w=w,h=h_,z=[round(float(v),2) for v in g.ravel()],b=hb,ar=ar,ponts=ponts,noms=NM,ty=ty),open('relief.json','w'))
