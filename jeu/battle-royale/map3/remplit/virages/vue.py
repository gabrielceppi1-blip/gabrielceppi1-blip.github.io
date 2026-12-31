"""vue.py <pret> <sortie.png> [rayon] [x,y ...] : chaque virage vu de dessus (vraies formes des routes, pieds des batiments, boites des objets, axes). voies/vue_portes.py, plus les objets."""
import sys,json,gzip,math,os,numpy as np
from PIL import Image,ImageDraw
S='/tmp/claude-0/s/676820219990/scratchpad/equipes/'
LX=[('rue_10',455,231),('rue_10',505,302),('rue_12',-186,114),('entree_23_3',-468,-395),('entree_0_1',-479,495),('rue_4',662,426),('rue_1',-237,440),('entree_12_1',-290,161),('entree_18_2',-174,56),('rue_0',-289,524),('rue_21',626,-174),('tole',837,-70)]
CO={'chaussee':(96,98,104),'bordure':(205,205,200),'platelage':(150,110,70)}
def dessins(A,LX,R=26,L=500,sel=lambda n:True,trace=None):
    A=A.rstrip('/')+'/';Z=L/(2*R);J=json.load(open(A+'m2_voies.json'));B=gzip.open(A+'m2_voies.bin.gz').read();P0=np.array([p[1:3] for p in LX],float);T_=[]
    for f in J:
        c=CO.get(f['n'].split()[0]) or (f.get('lieu') and {'sol_asphalte':(78,80,92),'sol_paves':(170,150,130)}.get(f['m'],(188,184,176)))
        if not c: continue
        mn,sz=f['mn'],f['sz']
        if (np.hypot(np.clip(P0[:,0],mn[0],mn[0]+sz[0])-P0[:,0],np.clip(-P0[:,1],mn[2],mn[2]+sz[2])+P0[:,1])>R*1.42).all(): continue
        w=4 if f['nv']>65535 else 2;V=np.frombuffer(B,'<u2',f['nv']*3,f['p']).reshape(-1,3)/65535*np.array(sz)+np.array(mn);X=np.frombuffer(B,'<u%d'%w,f['ni'],f['x']).reshape(-1,3);T_.append((V[:,[0,2]]*[1,-1],X,c,f['n'][0]=='c'))
    T_.sort(key=lambda t:t[3]);C=json.load(open(A+'m2_carte.json'));DI=json.load(open(S+'plein/dims.json'));W=json.load(open(A+'m2_reseau.json'))['W'];pi=np.load(S+'voies/tenu_exact.npz')['pieds'];OB=[(n,q) for d in(C['inst'],C['details31']) for n,l in d.items() for q in l if q[2]>-100];OX=np.array([q[:2] for _,q in OB]);O=[]
    for nom,x0,y0 in LX:
        I=Image.new('RGB',(L,L),(150,170,120));d=ImageDraw.Draw(I);px=lambda x,y:((x-x0+R)*Z,(y0+R-y)*Z)
        for V,X,c,_ in T_:
            q=V[X].mean(1);m=(np.abs(q[:,0]-x0)<R+3)&(np.abs(q[:,1]-y0)<R+3)
            for t in X[m]: d.polygon([px(*V[v]) for v in t],fill=c)
        for i in range(1280-y0-R-1,1280-y0+R+2):
            for j in range(x0-R+1279,x0+R+1282):
                if pi[i,j]: a,b=px(j-1280.5,1280.5-i);d.rectangle((a,b,a+Z,b+Z),outline=(200,60,40))
        for k in np.flatnonzero(np.abs(OX-[x0,y0]).max(1)<R+8):
            n,q=OB[k];D=DI.get(n);a,b=(D[:2] if D else ([-.4,-.4,0],[.4,.4,1]));e=q[4] if len(q)>4 and q[4] else 1;t=math.radians(q[3]);c,s=math.cos(t),math.sin(t)
            if n.startswith(('arbre','sapin')): u,v=px(*q[:2]);d.ellipse((u-6,v-6,u+6,v+6),fill=(20,120,30));continue
            if n.startswith(('buisson','rocher','herbe','fleur')): u,v=px(*q[:2]);d.ellipse((u-3,v-3,u+3,v+3),fill=(60,160,60));continue
            d.polygon([px(q[0]+(u*c-v*s)*e,q[1]+(u*s+v*c)*e) for u,v in((a[0],a[1]),(b[0],a[1]),(b[0],b[1]),(a[0],b[1]))],outline=(120,40,160))
            if R<20 and not n.startswith('entrepot'): d.text(px(*q[:2]),n[:14],fill=(90,0,120))
        for w in W:
            p=np.array(w['P'])*[1,-1];m=np.abs(p-[x0,y0]).max(1)<R
            if not m.any(): continue
            for i in np.flatnonzero(m): u,v=px(*p[i]);r=2 if i%10 else 4;d.ellipse((u-r,v-r,u+r,v+r),fill=(255,230,0) if w['nom'][0] in'ret' else (0,230,255))
            i=np.flatnonzero(m);i=i[len(i)//2];u,v=px(*p[i]);d.text((u+5,v),'%s:%d/%d'%(w['nom'],i,len(p)),fill=(255,0,0))
        if trace: trace(d,px,nom,x0,y0)
        d.text((5,4),'%s (%d,%d)'%(nom,x0,y0),fill=(255,255,0));O.append(I)
    return O
def planche(O,f,k=4):
    L=O[0].size[0]+4;W_=Image.new('RGB',(k*L,(len(O)+k-1)//k*L));[W_.paste(I,(j%k*L,j//k*L)) for j,I in enumerate(O)];W_.save(f)
if __name__=='__main__':
    if len(sys.argv)>4: LX=[('?',*map(int,a.split(','))) for a in sys.argv[4:]]
    planche(dessins(sys.argv[1],LX,int(sys.argv[3]) if len(sys.argv)>3 else 26),sys.argv[2])
