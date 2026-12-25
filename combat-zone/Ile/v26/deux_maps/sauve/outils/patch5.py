import sys,re
sys.path.insert(0,sys.path[0]);D=sys.path[0]+'/..'
class F:
    def __init__(s,p):s.p=D+'/'+p;s.t=open(s.p,encoding='utf8').read()
    def r(s,a,b,n=1):
        assert s.t.count(a)==n,(s.p,s.t.count(a),a[:90]);s.t=s.t.replace(a,b);return s
    def w(s):open(s.p,'w',encoding='utf8').write(s.t)
P=F('neuf/deux_pose.js')
P.r("/** Sparks over the melt","""/** Sand, soot, oil: stains without an edge, laid on the floor. One mesh for each matter. */
function taches(L,mats,dans){const M={};for(const[m,x,y,a,b,yaw,op,z=0]of L){const s=M[m]??={p:[],c:[],i:[],u:[]},k0=s.p.length/3,N=26,c=Math.cos(yaw*D2R),e=Math.sin(yaw*D2R),k=MATS[m][2]??1,h=Y0+z+.009+.0012*(k0/79%9);let g=Math.abs(x*131+y*57+a*17|0)+3;const r=()=>(g=g*16807%2147483647)/2147483647,f=[r()*6,r()*6,r()*6];
 const put=(u,v,o)=>{const X_=x+u*c-v*e,Z_=-(y+u*e+v*c);s.p.push(X_,h,Z_);s.u.push(X_*k,Z_*k);s.c.push(1,1,1,o)};put(0,0,op);for(const[q,o]of[[.55,op],[.8,op*.62],[1,0]])for(let i=0;i<N;i++){const t=i*TAU/N,w=q*(1+.13*Math.sin(t*3+f[0])+.09*Math.sin(t*5+f[1])+.06*Math.sin(t*9+f[2]));put(Math.cos(t)*a*w,Math.sin(t)*b*w,o)}
 for(let i=0;i<N;i++){const j=(i+1)%N;s.i.push(k0,k0+1+i,k0+1+j);for(const q of[1,1+N]){s.i.push(k0+q+i,k0+q+N+i,k0+q+N+j,k0+q+i,k0+q+N+j,k0+q+j)}}}
 for(const m in M){const s=M[m],g=new T.BufferGeometry;g.setAttribute('position',new T.Float32BufferAttribute(s.p,3));g.setAttribute('uv',new T.Float32BufferAttribute(s.u,2));g.setAttribute('color',new T.Float32BufferAttribute(s.c,4));g.setAttribute('normal',new T.Float32BufferAttribute(s.p.map((_,i)=>i%3===1?1:0),3));g.setIndex(s.i);g.computeBoundingSphere();const q=mats[m].clone();q.transparent=true;q.depthWrite=false;q.polygonOffset=true;q.polygonOffsetFactor=-2;q.polygonOffsetUnits=-2;const o=new T.Mesh(g,q);o.name='deux tache '+m;o.receiveShadow=true;o.renderOrder=1;dans.add(o)}}
/** Sparks over the melt""")
P.r("for(const a of D.textes??[])panneau(a,H);","for(const a of D.textes??[])panneau(a,H);taches(D.taches??[],mats,H);")
P.r("[5.5,1.7,.28]","[3.4,1.0,.17]")
P.w()
C=F('outils/cartes.py')
i=C.t.index("        z=0\n        for i in range(n):\n            q=r-");j=C.t.index("    def bell(")
C.t=C.t[:i]+"""        z=0;m=round(n*.54/.43);T=15
        for i in range(m):
            q=(r,r-.16,r-.05)[i%3];k_='fonte' if i%2 else 'fer_rouille';s.cyl(k_,x,y,z,q-.17,.34,24)
            for k in range(T): a=(k+.37*i)*2*math.pi/T;s.bx(k_,x+(q-.09)*math.cos(a),y+(q-.09)*math.sin(a),z+.01,.2,.13,.32,math.degrees(a),f=2)
            s.cyl('fer',x,y,z+.34,.36,.09,18);z+=.43
        s.cyl('fer_clair',x,y,z,.16,.05,16,f=2)
        for k in range(5): a=k*2*math.pi/5+.3;s.cyl('suie',x+.47*math.cos(a),y+.47*math.sin(a),z-.09,.1,.008,12,f=2)
"""+C.t[j:]
i=C.t.index("        for x,y,w,h,a in ((-11,-10.6,5.2");j=C.t.index("        for u in (-1,1):\n            c.box('jaune'")
C.t=C.t[:i]+"""        for x,y,w,h,a in ((-11,-10.6,3.0,1.9,7),(-5.6,-11.8,2.2,1.8,-14),(4.4,-11.4,2.4,1.9,10),(9.4,-11.2,1.9,2.6,-8),(-6,-6.6,2.6,1.5,4),(6,-6.4,1.9,1.7,22),(-13.4,-3.2,1.5,2.0,12),(-10.6,-8.2,1.6,1.0,40),(12.9,-11.6,1.7,1.4,5)):
            q=S_(x,y);c.stain('sable_sol',q[0],q[1],w,h,a+(180 if sx<0 else 0),.95)
        for x,y,w,h,o in ((-6.8,4.5,1.9,2.1,.75),(-9.9,1.6,2.0,1.0,.5),(-2.5,4.5,1.2,1.1,.6),(-2.4,-9.4,1.5,1.4,.6),(-5,-4.4,1.3,.7,.45),(3.0,-9.0,1.0,.7,.4),(-11.6,-6,1.1,.8,.35),(-13.6,-13.2,1.6,1.1,.3),(6.6,-14.2,2.0,.9,.4),(-3.4,1.2,1.2,.9,.35)): q=S_(x,y);c.stain('suie',q[0],q[1],w,h,x*31%180,o)
"""+C.t[j:]
C.r("    # what makes the hall a foundry:","    for i in range(-3,4):   # the joints of the floor\n        c.box('suie',-H,H,i*4-.016,i*4+.016,-.03,.0035,f=2);c.box('suie',i*4-.016,i*4+.016,-H,H,-.03,.0035,f=2)\n    # what makes the hall a foundry:")
C.r("    def text(s,t,x,y","    def stain(s,m,x,y,a,b,yaw,o): s.k.setdefault('_s',[]).append([m,R(x),R(y),a,b,R(yaw),o])\n    def text(s,t,x,y")
C.r("textes=c.k.get('_t',[])","textes=c.k.get('_t',[]),taches=c.k.get('_s',[])").r("if a!='_t'","if a[0]!='_'")
C.t=C.t.replace("c.bx('fer_clair',fx+1.8*math.cos(a)","c.bx('fer_rouille',fx+1.8*math.cos(a)")
# the mill: mud along the water, sawdust, flour
C.r("    c.points=[['gouttes',0,2.35","""    for x,y,w,h,o in ((14,-6,3.4,2.0,.9),(9.5,-8.5,1.8,1.6,.7),(16.5,1.4,2.2,1.5,.7),(11.5,3.2,1.6,1.2,.6),(8.4,-2,1.4,2.4,.5)): c.stain('sciure',x,y,w,h,x*13%60,o)
    for x,y,w,h,o in ((-9.6,-1.2,2.0,1.8,.5),(-9.6,3.4,2.0,1.8,.5),(-7.4,6.8,1.3,1.1,.45)): c.stain('toile',x,y,w,h,x*31%90,o)
    for x,y,w,h,o in ((-17.6,.3,1.4,3.6,.8),(-18.6,-12,2.4,1.6,.7),(-3.6,-8.6,1.0,2.4,.7),(3.8,-7.6,1.1,2.2,.7),(20.7,0,1.2,4.4,.8),(4.2,7.6,1.6,1.2,.6),(-4.3,.8,1.2,2.6,.6),(13,9,3.6,1.4,.6),(4.3,-14.6,1.4,1.5,.6)): c.stain('sable_sol',x,y,w,h,x*7%25,o)
    c.points=[['gouttes',0,2.35""")
C.w()
