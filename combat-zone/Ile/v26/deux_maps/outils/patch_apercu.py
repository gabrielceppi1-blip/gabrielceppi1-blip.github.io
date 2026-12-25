import sys
p=sys.path[0]+'/apercu.py';t=open(p,encoding='utf8').read()
def r(a,b):
    global t
    assert t.count(a)==1,(t.count(a),a[:80]);t=t.replace(a,b)
r("        if k=='b':\n            _,m,x,y,z,w,h,t,yaw,f=a","        if k in 'bk':\n            _,m,x,y,z,w,h,t,yaw=a[:9];f=a[-1]")
r("vis=f&2\n        elif k=='c':","vis=f&2\n            if k=='k':Q=[q for q,b in zip(Q,(32,16,8,1,4,2)) if a[9]&b]\n        elif k=='e':\n            _,m,x,y,z,w,h,t,yaw,f=a;c,s=math.cos(math.radians(yaw)),math.sin(math.radians(yaw));V=[(x+o[0]+u*w/2*c-v*h/2*s,y+o[1]+u*w/2*s+v*h/2*c,z+o[2]+q*t) for q,e in((.05,.8),(.5,1),(.95,.8)) for u,v in((-e,-e),(e,-e),(e,e),(-e,e))];Q=[(8,9,10,11)]+[(i+j,(i+1)%4+j,(i+1)%4+j+4,i+j+4) for j in(0,4) for i in range(4)];vis=1\n        elif k=='l':\n            _,m,xa,ya,za,xb,yb,zb,w,h,f=a;A,B=np.array([xa,ya,za]),np.array([xb,yb,zb]);d=(B-A)/np.linalg.norm(B-A);s=np.cross(d,(0,0,1));s=s/np.linalg.norm(s) if np.linalg.norm(s)>1e-3 else np.array([1,0,0]);n_=np.cross(s,d);V=[tuple(c+s*u*w/2+n_*v*h/2) for v in(-1,1) for c,u in((A,-1),(B,-1),(B,1),(A,1))];Q=((3,2,1,0),(4,5,6,7),(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7));vis=1\n        elif k=='c':")
r("    T+=list(tris(d['P']))\n","    T+=list(tris(d['P']))\n    for n,x,y,z,yaw,l,w,h in d.get('modeles',[]):T+=list(tris([['b','ocre',x,y,z+h/2,l,w,h,yaw,2]]))\n")
r("mousse=(92,104,60)","mousse=(92,104,60),bleu=(70,92,112),ocre=(160,112,50),rouille=(120,72,50),larme=(96,92,84),zinc=(150,156,160),planches_grises=(150,142,126),braise=(230,110,30)")
r("(168,190,214) if k!='fonderie' else (232,178,132)","(168,190,214)")
open(p,'w',encoding='utf8').write(t)
