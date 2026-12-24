// The skeleton that every character shares, the man as well as the woman: 22 joints, the weapon, then ten bones that nobody moves by hand. The turn of a hand is not made at the wrist: it runs along the whole forearm, as with the two bones of a true one; the turn of an arm fades towards the shoulder; an elbow and a knee have a bone of their own that makes half of the bend, so that they keep their volume.
import * as T from 'three';
export const OS=['Pelvis','Spine','Spine1','Spine2','Neck','Head',...['L','R'].flatMap(s=>['Clavicle','UpperArm','Forearm','Hand','Thigh','Calf','Foot','Toe0'].map(n=>s+' '+n)),'Arme','L Tors1','L Tors2','R Tors1','R Tors2','L Bras','R Bras','L Coude','R Coude','L Genou','R Genou'],PARENT=[-1,0,1,2,3,4,3,6,7,8,0,10,11,12,3,14,15,16,0,18,19,20,-1,8,8,16,16,7,15,8,16,11,19],NOS=OS.length;
/** Where each joint is at rest, in metres (x right, y up, forward -z). The last ones turn about the joint before them. */
export const REPOS=(p=>PARENT.map((q,i)=>i<22?p[i]:i===22?[0,0,0]:p[q]))('0,.8952,0;0,1.0154,.0016;0,1.1685,.0086;0,1.3212,.0197;0,1.5208,.0122;0,1.5871,-.0081;-.0728,1.4594,.0236;-.2104,1.4281,.0254;-.4162,1.2299,.0192;-.5877,1.0456,-.0809;-.0884,.8952,0;-.1095,.497,-.0163;-.117,.1016,.0145;-.1511,.0024,-.1192;.0728,1.4594,.0236;.2104,1.4281,.0254;.4162,1.2299,.0192;.5876,1.0456,-.0809;.0884,.8952,-0;.1095,.497,-.0163;.117,.1016,.0145;.1511,.0024,-.1192'.split(';').map(p=>p.split(',').map(Number)));
/** The outfits of the matches that are this man, painted each its own way. */
export const HOMMES=['soldat','soldat2','raid','foret','nuit','neige','brique','acier','ocre'];
/** Which bone each of the added ones comes from. */
export const VERS=[8,8,16,16,7,15,8,16,11,19];
const axe=(a,b)=>{const p=REPOS[a],q=REPOS[b],d=[q[0]-p[0],q[1]-p[1],q[2]-p[2]],l=Math.hypot(...d);return d.map(x=>x/l)};
/** One line for each added bone: itself, the bone it lies on, the bone whose turn it shares, how much, the axis. */
const TOURS=[[23,8,8,9,.5],[24,8,8,9,1],[25,16,16,17,.5],[26,16,16,17,1],[27,7,6,7,-.5],[28,15,14,15,-.5]].map(l=>[...l,axe(l[1],l[1]+1)]);
/** The bends: the bone, and the two it stands between. */
const PLIS=[[29,7,8],[30,15,16],[31,10,11],[32,18,19]],qm=(m,o,Q)=>{const a=m[o],b=m[o+1],c=m[o+2],d=m[o+4],e=m[o+5],f=m[o+6],g=m[o+8],h=m[o+9],i=m[o+10],t=a+e+i;if(t>0){const s=2*Math.sqrt(t+1);Q[3]=s/4;Q[0]=(h-f)/s;Q[1]=(c-g)/s;Q[2]=(d-b)/s}else if(a>e&&a>i){const s=2*Math.sqrt(1+a-e-i);Q[3]=(h-f)/s;Q[0]=s/4;Q[1]=(b+d)/s;Q[2]=(c+g)/s}else if(e>i){const s=2*Math.sqrt(1+e-a-i);Q[3]=(c-g)/s;Q[0]=(b+d)/s;Q[1]=s/4;Q[2]=(f+h)/s}else{const s=2*Math.sqrt(1+i-a-e);Q[3]=(d-b)/s;Q[0]=(c+g)/s;Q[1]=(f+h)/s;Q[2]=s/4}},Q1=[0,0,0,1],Q2=[0,0,0,1];
/** m: 33 matrices of 12 numbers (three lines of four, where a point at rest goes), from 0; fills the ten last ones from the others. */
export function torsion(m,o=0){for(const[i,b,p,q,k,d]of TOURS){const B=o+b*12,P=o+p*12,H=o+q*12,I=o+i*12;
 /* the turn of q against p, about the axis at rest */let tr=0,x=0,y=0,z=0,e=0;for(let r=0;r<3;r++){const a=P+r*4,c=H+r*4;tr+=m[a]*m[c]+m[a+1]*m[c+1]+m[a+2]*m[c+2];x+=m[a+2]*m[c+1]-m[a+1]*m[c+2];y+=m[a]*m[c+2]-m[a+2]*m[c];z+=m[a+1]*m[c]-m[a]*m[c+1];const u=m[a]*d[0]+m[a+1]*d[1]+m[a+2]*d[2],v=m[c]*d[0]+m[c+1]*d[1]+m[c+2]*d[2];e+=u*v}
 const t=Math.atan2(x*d[0]+y*d[1]+z*d[2],tr-e)*k,c=Math.cos(t),s=Math.sin(t),n=1-c,[X,Y,Z]=d,a=[c+X*X*n,X*Y*n-Z*s,X*Z*n+Y*s,Y*X*n+Z*s,c+Y*Y*n,Y*Z*n-X*s,Z*X*n-Y*s,Z*Y*n+X*s,c+Z*Z*n],h=REPOS[b];
 for(let r=0;r<3;r++){const l=B+r*4,w=I+r*4,A=m[l],F=m[l+1],G=m[l+2];const u=A*a[0]+F*a[3]+G*a[6],v=A*a[1]+F*a[4]+G*a[7],f=A*a[2]+F*a[5]+G*a[8];m[w]=u;m[w+1]=v;m[w+2]=f;m[w+3]=m[l+3]+(A-u)*h[0]+(F-v)*h[1]+(G-f)*h[2]}}
 for(const[i,a,b]of PLIS){const A=o+a*12,B=o+b*12,I=o+i*12,h=REPOS[b];qm(m,A,Q1);qm(m,B,Q2);const k=Q1[0]*Q2[0]+Q1[1]*Q2[1]+Q1[2]*Q2[2]+Q1[3]*Q2[3]<0?-1:1;let x=Q1[0]+Q2[0]*k,y=Q1[1]+Q2[1]*k,z=Q1[2]+Q2[2]*k,w=Q1[3]+Q2[3]*k;const l=1/(Math.hypot(x,y,z,w)||1);x*=l;y*=l;z*=l;w*=l;
  const R=[1-2*(y*y+z*z),2*(x*y-w*z),2*(x*z+w*y),2*(x*y+w*z),1-2*(x*x+z*z),2*(y*z-w*x),2*(x*z-w*y),2*(y*z+w*x),1-2*(x*x+y*y)];for(let r=0;r<3;r++){const c=I+r*4,e=B+r*4,u=R[r*3],v=R[r*3+1],f=R[r*3+2];m[c]=u;m[c+1]=v;m[c+2]=f;m[c+3]=m[e+3]+(m[e]-u)*h[0]+(m[e+1]-v)*h[1]+(m[e+2]-f)*h[2]}}return m}
/** The movements, as they are read from the file (nb bones wide), with the added bones in each picture. */
export function allonge(raw,images,nb=23){const L=NOS*12,R=new Uint16Array(images*L),m=new Float32Array(L),de=T.DataUtils.fromHalfFloat,vers=T.DataUtils.toHalfFloat,H=new Float32Array(65536);for(let i=0;i<65536;i++)H[i]=de(i);
 for(let f=0;f<images;f++){const a=f*nb*12,o=f*L;for(let i=0;i<276;i++){const v=raw[a+i];R[o+i]=v;m[i]=H[v]}torsion(m);for(let i=276;i<L;i++)R[o+i]=vers(m[i])}return R}
const qa=new T.Quaternion,qb=new T.Quaternion,ax=TOURS.map(l=>new T.Vector3(...l[5]));
/** The same for a skeleton made of turns (vue3.js): R the turn of each bone since the rest, X the joints as they are; os: the bones of three.js. */
export function partage(R,X,os){TOURS.forEach(([i,b,p,q,k],j)=>{const d=ax[j];qa.copy(R[p]).conjugate().multiply(R[q]);let t=2*Math.atan2(qa.x*d.x+qa.y*d.y+qa.z*d.z,qa.w);if(t>Math.PI)t-=2*Math.PI;else if(t<-Math.PI)t+=2*Math.PI;os[i].position.copy(X[b]);os[i].quaternion.copy(R[b]).multiply(qb.setFromAxisAngle(d,t*k))});for(const[i,a,b]of PLIS){os[i].position.copy(X[b]);os[i].quaternion.copy(R[a]).slerp(R[b],.5)}}
/** The bone of the 22 behind any bone. */
export const mere=b=>b>22?VERS[b-23]:b;
/** A body for a skeleton that has fewer bones than this one: its last bones go back to the ones they come from. */
export const reduit=(b,nb)=>b>=nb&&b>22?VERS[b-23]:b;
/** The left wrist of each base, at the end of the sleeve: how far along the forearm (0 the elbow, 1 the wrist), how far the middle of the sleeve is from the bone (back of the hand, thumb), half thickness and half width, in metres. */
const POIGNET={homme:[.93,.002,.003,.0400,.0475],femme:[.93,.001,.0016,.0327,.0398]},PW={};
/** From the bone 24 to a watch of montres.js, already at the size of the arm. */
export const poignetDe=n=>PW[n]??=(()=>{const[t,cy,cz,ry,rz]=POIGNET[n]??POIGNET.homme,a=new T.Vector3(...REPOS[8]),b=new T.Vector3(...REPOS[9]),x=b.clone().sub(a).normalize(),f=new T.Vector3(-.0588,-.06904,-.03033),i=new T.Vector3(.00144,.00854,-.06472),y=f.cross(i).negate();y.addScaledVector(x,-y.dot(x)).normalize();const z=x.clone().cross(y),p=a.lerp(b,t).addScaledVector(y,cy).addScaledVector(z,cz),k=ry/.0415,l=rz/.047;return new T.Matrix4().makeBasis(x.multiplyScalar((k+l)/2),y.multiplyScalar(k),z.multiplyScalar(l)).setPosition(p)})();
