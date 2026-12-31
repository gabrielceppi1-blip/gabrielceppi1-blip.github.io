import sys;sys.path.insert(0,'.')
from lieu_tf import *
H,S=terrain()
for n,u,v,t in PL.REM:
    a,b=coins(n,u,v,t);h=lit(H,*W(a,b))-DZ;dr=axe(a,b)[0];sl=[q[5] for q in RECT if ((a>q[0])&(a<q[1])&(b>q[2])&(b<q[3])).any()];print(n,u,v,'sol sous lui',h.min().round(2),h.max().round(2),'mord sur la dalle',sl,'chaussee libre',round(max(RW+ (dr*np.sign(b-axe(a,b)[2])).min(),RW-(dr*np.sign(b-axe(a,b)[2])).max()),1),'m')
o=objets(H);print('plus grand ecart sous un objet hors dalle',sorted([(round(float(np.ptp(lit(H,*W(*coins(n,u,v,a))))),2),n,u,v) for n,u,v,z,a in o if z<10.5 and not n.startswith(('tf_pal','tf_mur_','tf_passerelle')) and not any(q[0]-.3<u<q[1]+.3 and q[2]-.3<v<q[3]+.3 for q in RECT)],reverse=True)[:9])
