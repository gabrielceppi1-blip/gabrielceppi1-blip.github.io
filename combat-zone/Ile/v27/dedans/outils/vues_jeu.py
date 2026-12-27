import json,math
P=json.load(open('/tmp/claude-0/s/676820219990/scratchpad/v27/v27/pret/m2_carte.json'))['bat'];R=[]
def v(nom,n,a,b,z,dz,h='11',w='',k=0):
    q=[x for x in P if x['n']==n][k];t=math.radians(q['tour']);f=lambda u,v_:(q['x']+u*math.cos(t)-v_*math.sin(t),q['y']+u*math.sin(t)+v_*math.cos(t));A,B=f(*a),f(*b);R.append('%s|%s|%s|%.2f,%.2f|%.2f,%.2f,%.2f|%.2f'%(nom,h,w,*A,*B,dz,q['z']+z))
import sys
if len(sys.argv)<2 or sys.argv[1]=='1':
    v('a_vieille','maison_bou_21',(0,0),(3,2),.6,1.0);v('b_sejour','pavillon_1',(-2.5,.4),(-6.6,-4.2),.10,.8);v('c_chateau','chateau_logis',(-7.4,8.8),(4,14),.1,1.2);v('d_tour','immeuble_arcades',(-8.7,-.9),(-2,-.9),7.5,1.0)
else:
    v('a_chateau','chateau_logis',(-7.4,8.8),(4,14),.1,1.2);v('b_parking','immeuble_garage',(-13.5,.5),(0,-5.5),3.0,.9);v('c_vestiaire','stade_sud',(-11.6,-35.6),(-5,-38.2),.1,.9);v('d_tour','chateau_sud',(19.7,-15.4),(19.7,-19.4),.1,1.0);v('e_chambre','chateau_logis',(13.9,15.7),(8,9),5.0,.8);v('f_sejour','mitoyenne_3',(1,-1),(-2,-4.5),.1,.8)
print(';'.join(R))
