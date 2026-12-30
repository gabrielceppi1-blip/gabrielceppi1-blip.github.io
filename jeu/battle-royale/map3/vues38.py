"""vues38.py g|p : photos a pied, V3.7 suite : g = cours des gares, voie morte, passages ; p = pieces meublees (vie4). Ecrit jeu/sortie/v34.vues"""
import sys,json,math
P=json.load(open('etat/data/m2_placements.json'));I=P['inst'];O=[]
def v(nom,x,y,vx,vy,dz=1.5,z=None): O.append(f'{nom}|11|clair|{x:.1f},{y:.1f}|{vx:.1f},{vy:.1f},{dz}'+(f'|{z:.2f}' if z is not None else ''))
def loc(q,u,w): a=math.radians(q[3]);return q[0]+u*math.cos(a)-w*math.sin(a),q[1]+u*math.sin(a)+w*math.cos(a)
k=sys.argv[1]
if k[0]=='g':
    n=0
    for m in('g4_gare_p','g4_gare_b','g4_gare_w'):
        for q in I[m]:
            if q[2]<-100: continue
            v('g%d_cour'%n,*loc(q,9,-15),*loc(q,-1,0),2.2);n+=1
    q=[q for q in I['g4_poste'] if q[2]>-100][0];v('g%d_poste'%n,*loc(q,8,-12),q[0],q[1],2);n+=1
    q=[q for q in I['g4_wagon'] if q[2]>-100][0];v('g%d_wagon'%n,*loc(q,9,8),q[0],q[1],1.6);n+=1
else:
    J=json.load(open('../remplit/vie4/poses.json'));n=0
    for b,L in J[::max(1,len(J)//7)]:
        for nom,obj in L:
            if len(obj)<5: continue
            x=sum(o[1] for o in obj)/len(obj);y=sum(o[2] for o in obj)/len(obj);z=min(o[3] for o in obj);v('p%d_%s'%(n,b[0][-10:]),x,y,obj[0][1],obj[0][2],.8,z);n+=1;break
s=sys.argv[2].split(',') if len(sys.argv)>2 else None;L=[o for o in O if not s or o.split('_')[0] in s];open('jeu/sortie/v34.vues','w').write(';'.join(L));print([o.split('|')[0] for o in L])
