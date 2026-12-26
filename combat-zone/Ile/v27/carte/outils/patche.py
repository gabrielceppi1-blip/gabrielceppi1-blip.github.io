# patche.py: neuf/voirie.js and neuf/ouvrages.js made from v26/voirie/neuf, with what the great island needs. Each text must be found once.
S='/tmp/claude-0/s/676820219990/scratchpad'
def fait(src,dst,L):
    t=open(S+'/v26/voirie/neuf/'+src).read()
    for a,b in L:
        assert t.count(a)==1,(src,t.count(a),a[:70])
        t=t.replace(a,b)
    open(S+'/v27/carte/neuf/'+dst,'w').write(t)
fait('voirie.js','voirie27.js',[
 ("chemin:{l:3.2,","rue:{l:6,acc:.75,pente:.12,prio:5,vide:3.4,doux:10,sol:'sol_asphalte',bordure:.13},\n chemin:{l:3.2,"),
 # heights of the plan: placed along the length, so that a loop that closes on itself is right
 ("const q=w.pts.map(p=>w.P.reduce((b,z,i)=>{const d=hyp(z[0]-p[0],z[1]+p[1]);return d<b[0]?[d,i]:b},[1e9,0])[1]);","let ici=0;const q=w.pts.map((p,j)=>{let b=1e9,k=ici;const v=Math.round(w.n/w.pts.length*4)+14;for(let i=ici;i<min(w.n,ici+v);i++){const d=hyp(w.P[i][0]-p[0],w.P[i][1]+p[1]);if(d<b){b=d;k=i}}if(j===w.pts.length-1)k=w.n-1;return ici=j?max(k,ici):0});"),
 # each crossing for itself: level when the two are near in height, else one goes above
 ("const besoin=c.v.rail||w.rail?6.2:5.0;c.niveau=!(w.passe==='dessus'||w.passe==='dessous');if(!c.niveau){c.cible=z+(w.passe==='dessus'?besoin:-besoin)}else c.cible=null;return true});","c.niveau=abs(e)<2.4;c.cible=null;c.e=e;return c.niveau});"),
 ("for(const[a,b]of w.ponts)w.f.fill(1,a,b+1);for(const[a,b]of w.tunnels)w.f.fill(2,a,b+1)}","if(v_(w).tunnels){/* the plan says where */const pr=p=>w.P.reduce((b,z,i)=>{const d=hyp(z[0]-p[0],z[1]+p[1]);return d<b[0]?[d,i]:b},[1e9,0])[1];w.tunnels=v_(w).tunnels.map(([p,q])=>[pr(p),pr(q)].sort((a,b)=>a-b)).map(([a,b])=>{const c=(o.couvert??3.4)+(w.rail?4.7:1.6);while(a<b&&y(a)-w.h[a]<c)a++;while(b>a&&y(b)-w.h[b]<c)b--;while(a>1&&y(a-1)-w.h[a-1]>=c)a--;while(b<w.n-2&&y(b+1)-w.h[b+1]>=c)b++;return[a,b]}).filter(([a,b])=>b-a>4)}\n  /* on a building that carries the way (the dam): nothing is drawn nor shaped */if(o.porte){const porte=i=>o.porte(...w.P[i]);w.ponts=w.ponts.flatMap(([a,b])=>{const R=[];let s=-1;for(let i=a;i<=b+1;i++){if(i<=b&&!porte(i)){if(s<0)s=i}else if(s>=0){if(i-s>5)R.push([s,i-1]);s=-1}}return R});w.f3=w.P.map((_,i)=>porte(i))}for(const[a,b]of w.ponts)w.f.fill(1,a,b+1);for(const[a,b]of w.tunnels)w.f.fill(2,a,b+1);w.f3?.forEach((q,i)=>{if(q)w.f[i]=3})}"),
 ("w.tunnels=w.tunnel===false?[]:","w.tunnels=w.tunnel===false||v_(w).tunnels?[]:"),
 (" // ---------- bridges and tunnels ----------"," const v_=w=>V[w.i];\n // ---------- bridges and tunnels ----------"),
 ("    if(f===1&&w.f[max(0,","    if(f===3)continue;\n    if(f===1&&w.f[max(0,"),
 ("if((pont)&&(j===0||j===U.length-2))continue;","if((pont)&&(j===0||j===U.length-2)||w.f[i]===3)continue;"),
 # a tunnel wins over the way that passes above it: the ground is dug, the lid carries the way
 ("if(d<w.l/2+2.4){pl=y;pd=0;tr=1}continue}","/* wider behind the gate itself: no tooth of earth comes through the arch */if(d<w.l/2+(w.tunnels.some(([a,b])=>k-a<2.2/w.ds&&k>=a-1||b-k<2.2/w.ds&&k<=b+1)?4.0:2.4)){tv=y;tr=1}continue}"),
 ("let bas=-1e9,top=1e9,pl=null,pd=1e9,tr=0,ro=0;","let bas=-1e9,top=1e9,pl=null,pd=1e9,tr=0,ro=0,tv=0;"),
 ("if(bas<-1e8&&top>1e8&&pl===null)continue;","if(tr){COUV.set(q,pl??(bas>top?top:borne(h,bas,top)));pl=tv}if(bas<-1e8&&top>1e8&&pl===null)continue;"),
 ("masque=new Uint8Array(n*4)","COUV=new Map,masque=new Uint8Array(n*4)"),
 ("if(bout&&!pont&&!tun)y=sol(x,z)+.012;","if(bout&&!pont&&!tun){const g=sol(x,z);y=g>y?min(g+.012,y+.30):max(g+.012,y-.27)}"),
 ("solides,planchers,objets,masque,","solides,planchers,objets,masque,COUV,"),
])
t=open(S+'/v27/carte/neuf/voirie27.js').read()
# the skin of the banks is no longer drawn: the ground itself wears earth and rock
a=t.index(" {const R=tas('talus','talus');");b=t.index("  /* stones on the banks, half in the earth */")
t=t[:a]+" {"+t[b:]
open(S+'/v27/carte/neuf/voirie27.js','w').write(t)
fait('ouvrages.js','ouvrages27.js',[
 ("import {Tas} from './voirie.js';","import {Tas} from './voirie27.js';"),
 # a piece of rail asked for alone, near the eye (o.piece = {w, q}): only what is fine
 ("for(const w of W.filter(w=>w.rail)){const pas=","for(const w of W.filter(w=>w.rail&&(!o.piece||w===o.piece.w))){const pas="),
 ("for(let q=0;q<w.L-.01;q+=TR){const e=","for(let q=o.piece?.q??0;q<(o.piece?o.piece.q+1:w.L-.01);q+=TR){const e="),
 ("for(const p of pas){const P=tas('platelage'","if(!o.piece)for(const p of pas){const P=tas('platelage'"),
 (" for(const p of etat.passages)for(const s of[-1,1]){"," if(o.piece)return G;\n for(const p of etat.passages)for(const s of[-1,1]){"),
 ("const rivet=(p,n,s=.022)=>{","const rivet=(p,n,s=.022)=>{if(!o.rivets)return;"),
 # the lid of a tunnel is a piece of the ground, and it bends under a way that passes there
 ("const tunnel=(w,[a,b])=>{","const dessus=(x,z)=>{const q=(Math.round(z)-G.z0)*G.N+Math.round(x)-G.x0;let y=sol0(x,z),i=Math.floor(z)-G.z0,j=Math.floor(x)-G.x0,s=0,n=0;const fz=z-Math.floor(z),fx=x-Math.floor(x);for(const[a,b,k]of[[0,0,(1-fz)*(1-fx)],[0,1,(1-fz)*fx],[1,0,fz*(1-fx)],[1,1,fz*fx]]){const c=(i+a)*G.N+j+b;s+=(G.COUV.get(c)??G.H[c])*k;n+=k}return s/n};\n const tunnel=(w,[a,b])=>{"),
 ("gx=(sol0(p[0]-e,p[2])-sol0(p[0]+e,p[2]))/(2*e),gz=(sol0(p[0],p[2]-e)-sol0(p[0],p[2]+e))/(2*e)","gx=(dessus(p[0]-e,p[2])-dessus(p[0]+e,p[2]))/(2*e),gz=(dessus(p[0],p[2]-e)-dessus(p[0],p[2]+e))/(2*e)"),
 # one stands on the roof of the train: 7.4 m under the vault
 ("mu=w.rail?2.7:2.5,ha=w.rail?2.75:2.35","mu=w.rail?4.35:2.5,ha=w.rail?3.05:2.35"),
 # the vault is looked at from inside
 ("V.suit(S,R,[.12,.25,.10,0],2,false);","V.suit(S.slice().reverse(),R,[.12,.25,.10,0],2,false);"),
 ("o.push(C.pt(p[0],sol0(p[0],p[2])+.03,p[2],","o.push(C.pt(p[0],dessus(p[0],p[2])+.03,p[2],"),
 ("if(f===2&&m.d<w.l/2+4.1)C.push(sol0(x,z)+.03);","if(f===2&&m.d<w.l/2+4.1)C.push(dessus(x,z)+.03);"),
 # an oblique crossing: lights and barriers go back along the road until they are clear of the rails and of a second road
 ("const r=cadre(p.v,p.kv+s*4.6/p.v.ds),c=a_(r,-s*(p.v.l/2+.75));if(p.kv+s*4.6/p.v.ds<1||p.kv+s*4.6/p.v.ds>p.v.n-2)continue;","let e=4.6,r,c,ok=0;for(const dur of[1,0]){for(e=4.6;e<24;e+=.4){const k=p.kv+s*e/p.v.ds;if(k<1||k>p.v.n-2)break;r=cadre(p.v,k);c=a_(r,-s*(p.v.l/2+.75));const L=[...G.pres(c[0],c[2]),...G.pres(c[0]-r.d[0]*s*.9,c[2]-r.d[2]*s*.9)];if(!L.some(m=>m.w.rail?m.d<3.3:dur&&m.w!==p.v&&m.d<m.w.l/2+.5)){ok=1;break}}if(ok)break}if(!ok)continue;"),
 ("return Object.assign(G,{...etat,debout,","return Object.assign(G,{...etat,debout,dessus,"),
 ("const C=tas('couvercle','talus')","const C=tas('couvercle','terre')"),
 ("if((m.k<=0||m.k>=w.n-1)&&m.d>w.l/2+.5)continue;const la","if((m.k<=0||m.k>=w.n-1)&&m.d>w.l/2+.5||f===3)continue;const la"),
])
print('ok')
