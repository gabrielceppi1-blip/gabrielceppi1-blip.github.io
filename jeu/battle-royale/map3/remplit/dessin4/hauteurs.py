"""hauteurs.py <pret> <data> : hauteurs.json [modele,x,y,z avant,dz,raison] -> z change dans m2_carte et m2_placements. Relancable : un objet qui n'est plus a « z avant » n'est pas touche."""
import sys,os,json,math
P,D=(a.rstrip('/')+'/' for a in sys.argv[1:3]);H=json.load(open(os.path.dirname(os.path.abspath(__file__))+'/hauteurs.json'));n=deja=0;vus=set()
for f in(P+'m2_carte.json',D+'m2_placements.json'):
    j=json.load(open(f,encoding='utf8'))
    for i,(m,x,y,z,d,_) in enumerate(H):
        for q in j['inst'].get(m) or []:
            if isinstance(q,list) and math.hypot(q[0]-x,q[1]-y)<.02:
                if abs(q[2]-z)<.004: q[2]=round(z+d,3);n+=1;vus.add(i)
                elif abs(q[2]-z-d)<.004: vus.add(i)
    with open(f+'.tmp','w',encoding='utf8') as h: json.dump(j,h,ensure_ascii=False,separators=(',',':'))
    os.replace(f+'.tmp',f)
print('hauteurs :',n,'changements (carte + placements) ;',len(H)-len(vus),'objets introuvables sur',len(H))
