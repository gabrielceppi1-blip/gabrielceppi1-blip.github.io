"""pieces.py i n [regex] : les pieces de chaque batiment (comme cuire.py : dedans, plafond, 3 m2 au moins) ; pour chacune : aire, objets deja la, part atteinte a pied (sols/), et pourquoi rien n'y tient. diag_i.json"""
import sys;sys.path.insert(0,'.')
from cuire import *
SO={}
for f in glob.glob(ICI+'sols/*.npz'):
    z=np.load(f);SO.update({k:z[k] for k in z.files})
def pieces(B,N,L,M,F,at):
    """-> [(masque, aire, objets dedans, part atteinte)] : memes regles que cuire.batiment"""
    lib=M&(N.ob>1.75);W15=B.mur(L,1.5);ins=lib&(F<9)&~N.D;l,k=nd.label(nd.binary_opening(ins,np.ones((5,5))));O=[]
    for i,sl in enumerate(nd.find_objects(l)):
        z=l==i+1;a=z.sum()*CEL*CEL
        if a<3: continue
        ij=np.argwhere(z)[::max(1,int(z.sum())//40)]
        if rayons(W15,ij[:,0].astype('i8'),ij[:,1].astype('i8'),16,CEL,25.).mean()<.68: continue
        g=dilate(z,.45);nb=[];c=np.argwhere(z).mean(0)
        for k_ in TP.query_ball_point(monde(*(c*CEL+B.o[:2]),B.q),max(sl[0].stop-sl[0].start,sl[1].stop-sl[1].start)*CEL+2):
            nn,p,_=INST[PETIT[k_]];u=loc(np.array(p[:3],float),B.q);u0,v0=((u[:2]-B.o[:2])/CEL).astype(int)
            if -.4<u[2]-L<1.8 and 0<=u0<z.shape[0] and 0<=v0<z.shape[1]:
                if nn in DI: lo,hi=np.array(DI[nn][:2]);m=loc(tourne(np.array([[*((lo+hi)[:2]/2),0.]]),p),B.q)[0];u0,v0=np.clip(((m[:2]-B.o[:2])/CEL).astype(int),0,np.array(z.shape)-1)
                g[u0,v0] and nb.append((nn,p))
        O.append((z,a,nb,float(at[z].mean())))
    return O
def atteint(B,L,cle):
    """cases ou l'on marche (grille de 20 cm de butin3, elargie de 30 cm : le corps ne touche pas les murs)"""
    p=SO.get(cle);z=np.zeros(B.dim[:2],bool)
    if p is None or not len(p): return z
    p=loc(p.astype(float),B.q);p=p[np.abs(p[:,2]-L)<.35];i,j=((p[:,:2]-B.o[:2])/CEL).astype(int).T;w=(i>=0)&(j>=0)&(i<z.shape[0])&(j<z.shape[1]);z[i[w],j[w]]=True;return dilate(z,.42)
if __name__=='__main__':
    a,n=map(int,sys.argv[1:3]);R=[];t=time.time()
    for m,q,li in json.load(open('liste.json'))[a::n]:
        if len(sys.argv)>3 and not re.search(sys.argv[3],m): continue
        B=Bat(m,q);cle='%s|%.2f|%.2f'%(m,q[0],q[1])
        for L,M,F in B.niveaux():
            N=Niveau(B,L,M,F,None);at=atteint(B,L,cle)
            for z,ar,nb,pa in pieces(B,N,L,M,F,at):
                li_=2*nd.distance_transform_edt(np.pad(z,1)).max()*CEL;R.append([m,li,round(q[0]),round(q[1]),round(L,1),round(ar,1),round(li_,1),len(nb),round(pa,2),round(float((z&~N.X).sum()*CEL*CEL),1),famille(m)])
    json.dump(R,open('diag_%d.json'%a,'w'),ensure_ascii=False);print(a,len(R),'pieces',sum(r[7]==0 for r in R),'vides',round(time.time()-t),'s')
