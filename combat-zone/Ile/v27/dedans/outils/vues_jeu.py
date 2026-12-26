import json,math
P=json.load(open('/tmp/claude-0/s/676820219990/scratchpad/v27/tout/pret/m2_carte.json'))['bat'];R=[]
def v(nom,n,a,b,z,dz,h='11',w='',k=0):
    q=[x for x in P if x['n']==n][k];t=math.radians(q['tour']);f=lambda u,v_:(q['x']+u*math.cos(t)-v_*math.sin(t),q['y']+u*math.sin(t)+v_*math.cos(t));A,B=f(*a),f(*b);R.append('%s|%s|%s|%.2f,%.2f|%.2f,%.2f,%.2f|%.2f'%(nom,h,w,*A,*B,dz,q['z']+z))
v('a_sejour','pavillon_1',(-2.5,.4),(-6.6,-4.2),.10,.8);v('b_chambre','pavillon_1',(-6.6,-4.2),(-3,.2),3.0,.8);v('c_cuisine','mitoyenne_1',(3.3,4.3),(-.5,.8),.1,.8);v('d_parking','immeuble_garage',(12,-7),(-4,1),3.0,1.0)
v('e_vieille','maison_bou_21',(0,0),(3,2),.6,1.0)
R.append('f_sapin|11||232.0,79.0|235.3,82.9,%.1f|%.2f'%(4,22.1));R.append('g_neige|11||57.5,214.0|61.9,215.6,4.5|')
print(';'.join(R))
