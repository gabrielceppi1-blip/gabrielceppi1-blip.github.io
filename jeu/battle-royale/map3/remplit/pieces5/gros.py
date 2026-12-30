"""gros.py sortie "raison1|raison2" depart n : gros plan de face de chaque ensemble juge faux (c.json) ; "NEUFS" : les ensembles poses par corrige.py -> img/g_SORTIE.jpg"""
import sys;AG=sys.argv[:];sys.argv=['x','0','1']
import json as J_;from verif2 import *
c=json.load(open(I5+'c_vue.json'));POSE={a[0]+'%.1f%.1f'%tuple(a[1:3]):(b[0],o) for b,l in json.load(open(I5+'poses_avant5.json')) for _,o in l for a in o[:1]}
if AG[2]=='NEUFS': L=[(b[0],b[1:3],o,t) for b,t,o in c['neufs']]
else:
    AL={(k[0],ty,round(o[0][1],1),round(o[0][2],1)):(k,o) for k,v in lots5().items() for s in(0,1) for ty,o in v[s]};L=[]
    for d in c['detail']:
        if re.search(AG[2],' '.join(d[5])) and (d[1],d[2],round(d[4][0],1),round(d[4][1],1)) in AL: k,o=AL[(d[1],d[2],round(d[4][0],1),round(d[4][1],1))];L.append((d[1],k[1:3],o,d[0]+' '+d[5][0]))
W,H=480,330;I=[];X0=None
for m,q0,ob,txt in L[int(AG[3])::max(1,(len(L)-int(AG[3]))//int(AG[4]))][:int(AG[4])]:
    q=next(p for p in C['inst'][m] if abs(p[0]-q0[0])<.1 and abs(p[1]-q0[1])<.1);a=ob[0];g=math.radians(a[4]+DOS.get(a[0],90));d=np.array([math.cos(g),math.sin(g),0]);e=np.array([-d[1],d[0],0]);z=a[3] if not a[0].startswith(MURAL) else a[3]-1.4;c0=np.array([*np.mean([b[1:3] for b in ob],0),z])
    k0=[k for k in TX.query_ball_point(c0[:2],7) if RA[k]<=4 and abs(INST[k][1][2]-z)<4]+[k for k in voisins(*c0[:2],3) if RA[k]>4 and not re.match('arbre|buisson',INST[k][0])]
    R=[INST[k][:2] for k in set(k0)];R+=[(b[0],b[1:]) for b in ob if not proche([[n,*p[:3]] for n,p in R],b[0],b[1:])];SC=[(m_,T[((T[...,:3].max(1)>c0-6)&(T[...,:3].min(1)<c0+6)).all(1)]) for m_,T in scene(q,R)];SC=[s for s in SC if len(s[1])]
    best=None
    for u in(0,.9,-.9,1.6,-1.6):      # l'oeil dans la piece : le point le plus degage
        for r in(3.,2.2,1.5):
            o=c0-d*r+e*u;s=0
            for b in ob:
                t=np.array([*b[1:3],b[3]+.35]);v=t-(o+[0,0,1.6]);l=np.linalg.norm(v);s+=sum(1 for _,T in SC if len(T) and ray(pres_(T[...,:3],(t+o)/2+[0,0,.8],l),o+[0,0,1.6],v/l,l)<l-.5)==0
            if best is None or s>best[0]: best=(s,o)
    A=Image.fromarray((rendu(SC,best[1]+[0,0,1.6],c0+[0,0,.8 if not a[0].startswith(MURAL) else 1.4],72)*255).astype('u1'));ImageDraw.Draw(A).text((4,3),(m[9:]+' '+txt+' : '+' '.join(b[0].split('_',1)[1] for b in ob))[:78],fill=(255,0,0));I.append(A)
G=Image.new('RGB',(4*482,((len(I)+3)//4)*332))
for k,A in enumerate(I): G.paste(A,((k%4)*482,(k//4)*332))
G.save(I5+'img/g_%s.jpg'%AG[1],quality=82);print(len(L),len(I))
