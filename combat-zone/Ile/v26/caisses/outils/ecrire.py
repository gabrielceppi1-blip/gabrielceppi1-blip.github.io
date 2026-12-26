"""python3 ecrire.py [places.json] [module] : writes the module of the places (neuf/coffres_places2.js): for each model how many chests, then its places in centimetres [x, y, z, quarter turns]."""
import json,re,sys
ENTREE,SORTIE=(sys.argv[1:]+['tmp/places.json','neuf/coffres_places2.js'][len(sys.argv)-1:])[:2]
S='/tmp/claude-0/s/676820219990/scratchpad/';R=json.load(open(S+'v26/caisses/'+ENTREE))
n=lambda a:1 if a<30 else 2 if a<150 else 3 if a<300 else 4 if a<600 else 5
O=[];tot=0
for k in sorted(R):
    v=R[k];L=v['L'] if v else []
    top={'grue_geante':44,'grue_haute':29,'grue_basse':20}.get(k)
    if top:L=[q for q in L if q[2]>top]
    if not L:continue
    m=min(n(v['a']),len(L));L=sorted(L,key=lambda q:-q[5])
    # floor after floor, the best of each first
    z=sorted({q[4] for q in L});F=[[q for q in L if q[4]==w] for w in z];P=[]
    while any(F):
        for f in F:
            if f:P.append(f.pop(0))
    P=P[:max(4,2*m+2)];tot+=len(P);O.append(k+':['+','.join(str(w) for w in [m]+[w for q in P for w in(round(q[0]*100),round(q[1]*100),round(q[2]*100),int(q[3])//90)])+']')
t='''// Where the chests of the Battle Royale can stand in each building: their back against a wall, looking at the room, never before a door, a window one climbs through or a flight of stairs, one metre left to walk (v26/caisses/outils: coffres.py measured the true walls, floor by floor).
// name:[how many, then x, y, z in cm in the frame of the model and quarter turns, place after place]
const M={'''+',\n'.join(O)+'''};
const h=(x,y,i)=>{const v=Math.sin(x*12.9898+y*78.233+i*37.719)*43758.5453;return v-Math.floor(v)},cent=v=>Math.round(v*100)/100;
/** One group for each building of the map: how many chests it holds, and its places in the world, always in the same order for the same building: [x, y, z, turn, better]. A: the models. */
export function emplacements(inst,A){const O=[];for(const n in inst){const k=M[n]?n:A?.[n]?.vieux,P=M[k];if(!P)continue;for(const m of inst[n]){const a=m[3]*Math.PI/180,c=Math.cos(a),s=Math.sin(a),e=m[4]??1,L=[];let haut=-9;for(let i=1;i<P.length;i+=4)haut=Math.max(haut,P[i+2]);
  for(let i=1;i<P.length;i+=4){const x=P[i]/100*e,y=P[i+1]/100*e,z=P[i+2]/100;L.push([cent(m[0]+x*c-y*s),cent(m[2]+z*e),cent(-(m[1]+x*s+y*c)),cent(((P[i+3]*Math.PI/2+a)%(2*Math.PI)+2*Math.PI)%(2*Math.PI)),/^grue_/.test(k)||/^(mirador|controle|phare)/.test(k)&&z>4&&P[i+2]>haut-120?2:/^(cargo|caserne|hangar)/.test(k)?1:0,(i-1)/4*.35+h(m[0],m[1],i)])}
  L.sort((p,q)=>p[5]-q[5]);O.push({n:P[0],k,L})}}return O}
/** One building in five or so has a chest less than usual, never the same from one match to the next: about one place out of five is empty. */
export const absent=(n,rnd=Math.random)=>rnd()<Math.min(1,n*.2)?rnd()*n|0:-1;
/** The golden ones: two or three in each town or great place, drawn from the list of the chests of this match, so that every computer finds the same. L: chests {x,y,z}, V: places [name, x, y]. Answers a Set. */
export function dores(L,V,R=95){const S=new Set,T=[];for(const v of V)if(!T.some(t=>Math.hypot(t[1]-v[1],t[2]-v[2])<75))T.push(v);const C=L.filter(q=>q.y>-1),G=T.map(()=>[]);let g=0;for(const q of C){g=(g*31+Math.round(q.x*100)*7+Math.round(q.z*100)*13)%1000003;let b=-1,d=R;T.forEach((t,i)=>{const e=Math.hypot(t[1]-q.x,t[2]+q.z);if(e<d){d=e;b=i}});if(b>=0)G[b].push(q)}
 g=Math.abs(g)%9973;G.forEach((P,i)=>{if(P.length<4)return;const n=2+(h(g,i,5)<.5?1:0);P.map(q=>[h(q.x+g*.37,q.z-g*.71,i),q]).sort((a,b)=>a[0]-b[0]).slice(0,n).forEach(q=>S.add(q[1]))});return S}
'''
open(S+'v26/caisses/'+SORTIE,'w',encoding='utf8').write(t);print(len(O),'modèles',tot,'places',len(t)//1024,'Ko')
