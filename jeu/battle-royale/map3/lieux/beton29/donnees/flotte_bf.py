"""flotte_bf.py <pret pose> : pour chaque objet pose sur la terre et chaque batiment, ecart entre son pied et le sol (vide dessous, enterre)"""
import sys,json,math,numpy as np
import lieu_bf as LB,plan_bf as PB
from scipy import ndimage as nd
D='/tmp/claude-0/s/676820219990/scratchpad/equipes/beton29/';P=sys.argv[1].rstrip('/')+'/';C=json.load(open(P+'m2_carte.json'));H,_=LB.lis_sol(P+'m2_sol.bin.gz',C);G=json.load(open(P+'m2_jeu.json'));B=json.load(open(D+'donnees/bots_bf.json'));aj=json.load(open(D+'donnees/ajouts_bf.json'))
sol=lambda x,y:nd.map_coordinates(H,[LB.R_-np.asarray(y,float),np.asarray(x,float)+LB.R_],order=1);A={}
for f in(D+'pret/bf_kit.json',D+'../temoin/pret/tf_kit.json'): A.update(json.load(open(f))['assets'])
vide=[];ent=[];abs_=0;n_=0
for n,u,v,z,a in B['garde']+B['cloture']+aj:
    if z is not None or n not in A: continue
    x,y=PB.W(u,v);q=min(C['inst'].get(n,[]),key=lambda q:math.hypot(q[0]-x,q[1]-y),default=None)
    if q is None or math.hypot(q[0]-x,q[1]-y)>.05: abs_+=1;continue
    t=A[n]['taille'];g=math.radians(q[3]);X,Y=np.meshgrid(np.linspace(t[0],t[3],5)*.9,np.linspace(t[1],t[4],3)*.9);z_=1.2 if n.startswith(LB.PIED) else 0.;s=z_*0+sol(q[0]+X*math.cos(g)-Y*math.sin(g),q[1]+X*math.sin(g)+Y*math.cos(g))-q[2];n_+=1;vide.append((round(float(-s.min())-(1.2 if n in('bf_palis_nu','bf_palis_vert_nu','bf_palis','bf_palis_nom','bf_palis_vert','bf_mur_l','bf_mur_l2') else .85 if n.startswith(LB.PIED) else 0),2),n,round(u),round(v)));ent.append((round(float(s.max()),2),round(t[5],1),n,round(u),round(v)))
vide.sort(reverse=True);ent.sort(key=lambda e:-e[0]/max(.3,e[1]));print('objets controles',n_,'absents',abs_,'| vide sous un coin : plus de 0.5 m',sum(q[0]>.5 for q in vide),'plus de 1 m',sum(q[0]>1 for q in vide),'| enterres a plus de la moitie',sum(e[0]>.5*e[1] for e in ent));print(' vide',vide[:7]);print(' enterre',ent[:7])
for b in LB.BATS: q=C['inst'][b[0]][0];x,y=q[0],q[1];h=next((k[5:7] for k in PB.BAT if k[0]==b[0]),(1,1));r=max(h)+1;w=np.linspace(0,6.283,24);s=sol(x+r*np.cos(w),y+r*np.sin(w))-q[2];print(' ',b[0],'pied a %.2f, sol autour %.1f a %.1f sous/sur le pied'%(q[2],s.min(),s.max()))
