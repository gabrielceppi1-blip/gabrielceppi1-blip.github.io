// Where one can put one's feet inside a building or on the ship: floors, stairs, doorways, tried with the size of a man.
// Each place is measured little by little (a few thousandths of a second for each picture) the first time somebody needs it.
import {v3} from './monde.js';
const F=.5,UP=.44,OFF=[[1,0],[-1,0],[0,1],[0,-1],[1,1],[1,-1],[-1,1],[-1,-1]];
export function steps(W,body){
const all=new Map,todo=[],cap=body.clone();cap.radius=.26;
/** Asks for a place: box in the world, y from y0 to y1; door: a point from which everything must be reached. */
function area(key,o){let a=all.get(key);if(a){a.used=++clock;return a}if(!o)return null;a={key,...o,nx:Math.ceil((o.x1-o.x0)/F),nz:Math.ceil((o.z1-o.z0)/F),k:0,ready:false,x:[],y:[],z:[],used:++clock};a.at=new Array(a.nx*a.nz);all.set(key,a);todo.push(a);if(all.size>60){let b=null;for(const q of all.values())if(q.ready&&!q.keep&&(!b||q.used<b.used))b=q;if(b)all.delete(b.key)}return a}
let clock=0;
function column(a,k){const x=a.x0+(k%a.nx+.5)*F,z=a.z0+((k/a.nx|0)+.5)*F;if(a.in&&!a.in(x,z))return;const g=W.floor(x,z,a.y0+1);let y=a.y1;const h0=a.haut?.(x,z);if(h0>-1e8)y=h0;for(let n=0;n<7;n++){const h=W.under(x,y,z,y-a.y0+2);if(h<a.y0-1.5||h<.15)break;cap.start.set(x,h+.70,z);cap.end.set(x,h+1.38,z);if(!W.touch(cap)){(a.at[k]??=[]).push(a.x.length);a.x.push(x);a.y.push(h);a.z.push(z)}if(h<=g+.02)break;y=h-.06}}
function close(a){const n=a.x.length;a.e=new Int32Array(n*8).fill(-1);const find=(i,dx,dz)=>{const k=Math.round((a.x[i]-a.x0)/F-.5)+dx,j=Math.round((a.z[i]-a.z0)/F-.5)+dz;if(k<0||j<0||k>=a.nx||j>=a.nz)return-1;for(const q of a.at[j*a.nx+k]??[])if(Math.abs(a.y[q]-a.y[i])<UP)return q;return-1};
 for(let i=0;i<n;i++)for(let o=0;o<4;o++)a.e[i*8+o]=find(i,...OFF[o]);
 for(let i=0;i<n;i++)for(let o=4;o<8;o++){const[dx,dz]=OFF[o],p=a.e[i*8+(dx>0?0:1)],q=a.e[i*8+(dz>0?2:3)];if(p>=0&&q>=0){const r=find(i,dx,dz);if(r>=0&&a.e[p*8+(dz>0?2:3)]===r&&a.e[q*8+(dx>0?0:1)]===r)a.e[i*8+o]=r}}
 // Only what is linked to a door counts.
 a.main=new Uint8Array(n);const L=[];for(const[x,z,y]of a.doors){const s=near(a,x,y??a.y0,z,1.6,true);if(s>=0&&!a.main[s]){a.main[s]=1;L.push(s)}}for(let k=0;k<L.length;k++)for(let o=0;o<4;o++){const j=a.e[L[k]*8+o];if(j>=0&&!a.main[j]){a.main[j]=1;L.push(j)}}a.list=L;a.from=new Int32Array(n);a.ready=true}
/** The closest place for the feet, or -1. */
function near(a,x,y,z,most=1.2,any){const i0=Math.floor((x-a.x0)/F),j0=Math.floor((z-a.z0)/F),r=Math.ceil(most/F);let b=-1,bd=most*most;for(let j=j0-r;j<=j0+r;j++)for(let i=i0-r;i<=i0+r;i++){if(i<0||j<0||i>=a.nx||j>=a.nz)continue;for(const q of a.at[j*a.nx+i]??[]){if(!any&&!a.main[q])continue;const dy=a.y[q]-y;if(Math.abs(dy)>1.3)continue;const d=(a.x[q]-x)**2+(a.z[q]-z)**2+dy*dy*2;if(d<bd){bd=d;b=q}}}return b}
const straight=(a,p,q)=>{const dx=a.x[q]-a.x[p],dz=a.z[q]-a.z[p],n=Math.ceil(Math.max(Math.abs(dx),Math.abs(dz))/F*2);let y=a.y[p];for(let i=1;i<=n;i++){const k=near(a,a.x[p]+dx*i/n,y,a.z[p]+dz*i/n,.42);if(k<0||Math.abs(a.y[k]-y)>UP)return false;y=a.y[k]}return Math.abs(y-a.y[q])<.2};
/** The way inside: [[x, z, y], …] or null. */
function path(a,p,x,y,z){if(!a?.ready)return null;const s=near(a,p.x,p.y,p.z,1.7),e=near(a,x,y,z,1.7);if(s<0||e<0)return null;const f=a.from;f.fill(-2);f[e]=-1;const L=[e];for(let k=0;k<L.length&&f[s]===-2;k++)for(let o=0;o<8;o++){const j=a.e[L[k]*8+o];if(j>=0&&f[j]===-2){f[j]=L[k];L.push(j)}}if(f[s]===-2)return null;const P=[];for(let i=s;i>=0;i=f[i])P.push(i);const R=[];let k=0;while(k<P.length-1){let j=Math.min(P.length-1,k+10);while(j>k+1&&!straight(a,P[k],P[j]))j--;k=j;R.push([a.x[P[k]],a.z[P[k]],a.y[P[k]]])}return R.length?R:[[a.x[e],a.z[e],a.y[e]]]}
/** A place at random among those that can be reached; ok(x, y, z) says yes or no. */
function any(a,ok,tries=20){if(!a?.ready||!a.list.length)return null;for(let i=0;i<tries;i++){const k=a.list[Math.random()*a.list.length|0];if(!ok||ok(a.x[k],a.y[k],a.z[k]))return[a.x[k],a.y[k],a.z[k]]}return null}
/** Works on what was asked, for at most ms thousandths of a second. */
function work(ms=1.5){const t=performance.now();while(todo.length&&performance.now()-t<ms){const a=todo[0];for(let i=0;i<8&&a.k<a.nx*a.nz;i++)column(a,a.k++);if(a.k>=a.nx*a.nz){close(a);todo.shift()}}}
const reset=()=>{todo.length=0;all.clear()};
return{area,near,path,any,work,reset,get waiting(){return todo.length},all}}
