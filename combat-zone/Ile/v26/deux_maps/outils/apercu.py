#!/usr/bin/env python3
"""apercu.py <map> <out.jpg> x,y,z,tx,ty,tz,fov … : rough pictures without any page (map axes: x east, y north, z above the floor); shapes, colours, shadows of the sun, no texture."""
import sys,json,math,numpy as np
from PIL import Image
D=sys.path[0]+'/..';t=open(D+'/neuf/deux_data.js',encoding='utf8').read();DX=json.loads(t.split('DEUX=',1)[1].split(';\nexport')[0])
COL=dict(sol_fonte=(120,108,98),brique=(140,78,60),brique_noire=(88,62,54),pierre=(150,140,124),pierre_taille=(182,174,156),fer=(70,70,74),fer_clair=(150,152,154),fer_rouille=(124,80,54),sable=(60,50,42),tole=(120,118,116),planches=(160,122,82),planches_claires=(206,168,116),planches_mouillees=(86,78,68),bois_sombre=(92,64,44),plancher=(142,106,72),tuiles=(158,84,62),toile=(204,188,152),ecorce=(80,62,46),paves=(140,134,124),sciure=(214,180,124),lit=(70,74,62),herbe_terre=(112,110,66),fonte_vive=(255,150,50),vitre_soir=(250,196,120),bronze=(150,108,52),bronze_vif=(206,160,84),cuivre=(176,104,66),jaune=(206,158,44),suie=(58,52,48),sable_sol=(92,74,58),vert_machine=(66,96,78),volet=(72,104,92),mousse=(92,104,60),bleu=(70,92,112),ocre=(160,112,50),rouille=(120,72,50),larme=(96,92,84),zinc=(150,156,160),planches_grises=(150,142,126),braise=(230,110,30),fonte=(76,74,74),paille=(214,176,92),bout=(196,164,120),lampe=(255,226,160))
def tris(L,o=(0,0,0)):
    for a in L:
        k=a[0]
        if k in 'bk':
            _,m,x,y,z,w,h,t,yaw=a[:9];f=a[-1]
            if min(w,h,t)<=0:continue
            c,s=math.cos(math.radians(yaw)),math.sin(math.radians(yaw));V=[(x+o[0]+u*w/2*c-v*h/2*s,y+o[1]+u*w/2*s+v*h/2*c,z+o[2]+q*t/2) for u,v,q in((-1,-1,-1),(1,-1,-1),(1,1,-1),(-1,1,-1),(-1,-1,1),(1,-1,1),(1,1,1),(-1,1,1))]
            Q=((3,2,1,0),(4,5,6,7),(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7));vis=f&2
            if k=='k':Q=[q for q,b in zip(Q,(32,16,8,1,4,2)) if a[9]&b]
        elif k=='e':
            _,m,x,y,z,w,h,t,yaw,f=a;c,s=math.cos(math.radians(yaw)),math.sin(math.radians(yaw));V=[(x+o[0]+u*w/2*c-v*h/2*s,y+o[1]+u*w/2*s+v*h/2*c,z+o[2]+q*t) for q,e in((.05,.8),(.5,1),(.95,.8)) for u,v in((-e,-e),(e,-e),(e,e),(-e,e))];Q=[(8,9,10,11)]+[(i+j,(i+1)%4+j,(i+1)%4+j+4,i+j+4) for j in(0,4) for i in range(4)];vis=1
        elif k=='l':
            _,m,xa,ya,za,xb,yb,zb,w,h,f=a;A,B=np.array([xa,ya,za]),np.array([xb,yb,zb]);d=(B-A)/np.linalg.norm(B-A);s=np.cross(d,(0,0,1));s=s/np.linalg.norm(s) if np.linalg.norm(s)>1e-3 else np.array([1,0,0]);n_=np.cross(s,d);V=[tuple(c+s*u*w/2+n_*v*h/2) for v in(-1,1) for c,u in((A,-1),(B,-1),(B,1),(A,1))];Q=((3,2,1,0),(4,5,6,7),(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7));vis=1
        elif k=='c':
            _,m,x,y,z,r,r2,h,n,ax,f=a;n=min(n,16);V=[];z0=0 if ax=='z' else -h/2
            for e,q in((z0,r),(z0+h,r2)):
                for i in range(n):
                    u,v=q*math.cos(2*math.pi*i/n),q*math.sin(2*math.pi*i/n);p={'z':(u,v,e),'x':(e,u,v),'y':(u,e,v)}[ax] if isinstance(ax,str) else (e*math.cos(math.radians(ax))-u*math.sin(math.radians(ax)),e*math.sin(math.radians(ax))+u*math.cos(math.radians(ax)),v);V.append((x+o[0]+p[0],y+o[1]+p[1],z+o[2]+p[2]))
            Q=[(i,(i+1)%n,n+(i+1)%n,n+i) for i in range(n)]+[tuple(range(n-1,-1,-1)),tuple(range(n,2*n))];vis=f&2
        elif k=='a':
            _,m,x,an,r,rad,axw,tg,f=a;V=[]
            for u,v,q in((-1,-1,-1),(1,-1,-1),(1,1,-1),(-1,1,-1),(-1,-1,1),(1,-1,1),(1,1,1),(-1,1,1)):
                R,T=r+q*rad/2,v*tg/2;V.append((x+u*axw/2+o[0],R*math.cos(an)-T*math.sin(an)+o[1],R*math.sin(an)+T*math.cos(an)+o[2]))
            Q=((3,2,1,0),(4,5,6,7),(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7));vis=f&2
        else:
            _,m,x0,x1,y0,y1,z0,z1,up,f=a
            if not f&2:continue
            vis=1;hi={'e':(0,1,1,0),'w':(1,0,0,1),'n':(0,0,1,1),'s':(1,1,0,0)}[up];C=((x0,y0),(x1,y0),(x1,y1),(x0,y1));V=[(*p,z0-.02) for p in C]+[(*p,z1 if q else z0) for p,q in zip(C,hi)];Q=((4,5,6,7),(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7))
        if not vis:continue
        col=COL.get(m,(200,0,200))
        for q in Q:
            for i in range(1,len(q)-1):yield V[q[0]],V[q[i]],V[q[i+1]],col,m in('fonte_vive','vitre_soir','lampe')
def scene(k):
    d=DX[k];T=[]
    for x0,x1,y0,y1,z,m in d['sol']:
        for i in np.arange(x0,x1,3):
            for j in np.arange(y0,y1,3):
                a,b=min(i+3,x1),min(j+3,y1);c=COL[m];c=tuple(v*(1.05 if (int(i//3)+int(j//3))%2 else 1) for v in c);T+=[((i,j,z),(a,j,z),(a,b,z),c,0),((i,j,z),(a,b,z),(i,b,z),c,0)]
    for i,(x0,x1,y0,y1,m) in enumerate(d['decals']):T+=list(tris([['b',m,(x0+x1)/2,(y0+y1)/2,.0,x1-x0,y1-y0,.03+i*.002,0,2]]))
    T+=list(tris(d['P']))
    for n,x,y,z,yaw,l,w,h in d.get('modeles',[]):T+=list(tris([['b','ocre',x,y,z+h/2,l,w,h,yaw,2]]))
    for g in d['G']:T+=list(tris(g['P'],(g['a'][0]+(g['b'][0]-g['a'][0])*g['phase'],g['a'][1],0) if g['type']=='slide' else g['c']))
    return np.array([t[:3] for t in T],float),np.array([t[3] for t in T],float),np.array([t[4] for t in T],bool)
def rend(P,W,H,f,cam,R,ortho=0):
    """depth and triangle of each point"""
    Q=(P-cam)@R.T;Z=np.full((H,W),1e9);I=np.full((H,W),-1)
    for n,q in enumerate(Q):
        if ortho:pol=q
        else:
            if (q[:,2]<.08).all():continue
            pol=[]
            for i in range(3):
                a,b=q[i],q[(i+1)%3]
                if a[2]>=.08:pol.append(a)
                if (a[2]>=.08)!=(b[2]>=.08):t=(.08-a[2])/(b[2]-a[2]);pol.append(a+(b-a)*t)
            pol=np.array(pol)
        w=np.ones(len(pol)) if ortho else pol[:,2];X=W/2+pol[:,0]*f/w;Y=H/2-pol[:,1]*f/w;iz=pol[:,2] if ortho else 1/w
        for i in range(1,len(pol)-1):
            x,y,z=X[[0,i,i+1]],Y[[0,i,i+1]],iz[[0,i,i+1]];x0,x1=max(0,int(x.min())),min(W-1,int(x.max())+1);y0,y1=max(0,int(y.min())),min(H-1,int(y.max())+1)
            if x0>x1 or y0>y1:continue
            d=(y[1]-y[2])*(x[0]-x[2])+(x[2]-x[1])*(y[0]-y[2])
            if abs(d)<1e-9:continue
            gx,gy=np.meshgrid(np.arange(x0,x1+1)+.5,np.arange(y0,y1+1)+.5);a=((y[1]-y[2])*(gx-x[2])+(x[2]-x[1])*(gy-y[2]))/d;b=((y[2]-y[0])*(gx-x[2])+(x[0]-x[2])*(gy-y[2]))/d;c=1-a-b;ok=(a>=0)&(b>=0)&(c>=0)
            v=a*z[0]+b*z[1]+c*z[2];v=v if ortho else 1/np.maximum(v,1e-9);s=(slice(y0,y1+1),slice(x0,x1+1));ok&=v<Z[s];Z[s][ok]=v[ok];I[s][ok]=n
    return Z,I
def base(d):
    d=d/np.linalg.norm(d);r=np.cross(d,(0,0,1));r=r/np.linalg.norm(r);return np.array([r,np.cross(r,d),d])
if __name__=='__main__':
    k,out,*V=sys.argv[1:];P,C,E=scene(k);N=np.cross(P[:,1]-P[:,0],P[:,2]-P[:,0]);N/=np.linalg.norm(N,axis=1)[:,None]+1e-12
    sun=np.array([-.55,-.42,.56] if k=='fonderie' else [.62,-.52,.44]);sun/=np.linalg.norm(sun);RS=base(-sun);SW=900;sf=SW/62;ZS,_=rend(P,SW,SW,sf,sun*60,RS,1);W,H=640,360;ims=[]
    for v in V:
        x,y,z,a,b,c,fov=map(float,v.split(','));cam=np.array([x,y,z]);R=base(np.array([a-x,b-y,c-z]));f=H/2/math.tan(math.radians(fov)/2);Z,I=rend(P,W,H,f,cam,R);gx,gy=np.meshgrid(np.arange(W)+.5,np.arange(H)+.5)
        pt=np.stack([(gx-W/2)/f*Z,-(gy-H/2)/f*Z,Z],-1)@R+cam;n=N[I];n=np.where(((pt-cam)*n).sum(-1,keepdims=True)>0,-n,n);l=(n*sun).sum(-1);q=(pt+n*.06-sun*60)@RS.T;u=np.clip((SW/2+q[...,0]*sf).astype(int),0,SW-1);w=np.clip((SW/2-q[...,1]*sf).astype(int),0,SW-1);lit=(q[...,2]<ZS[w,u]+.12)&(l>0)
        s=.42+.16*n[...,2]+.08*n[...,0]+np.where(lit,.75*l,0);im=C[I]*s[...,None];im=np.where(E[I][...,None],C[I],im);im=np.where((I<0)[...,None],(168,190,214),im);ims.append(np.clip(im,0,255).astype(np.uint8))
    n=2 if len(ims)>1 else 1;rows=[np.hstack(ims[i:i+n]+[np.zeros_like(ims[0])]*(n-len(ims[i:i+n]))) for i in range(0,len(ims),n)];Image.fromarray(np.vstack(rows)).save(out,quality=88)
