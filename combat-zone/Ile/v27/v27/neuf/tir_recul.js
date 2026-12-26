// The climb of the eye when a weapon goes off, and the cross in the middle of the screen. A shot throws the eye up at once and gives most of it back before the next one; what a burst has climbed for good is the same as before, so nobody has to learn his weapon again. When the trigger rests, a part of the climb that the player has not already pulled down comes back by itself.
const clamp=(v,a,b)=>Math.min(b,Math.max(a,v)),ang=a=>Math.atan2(Math.sin(a),Math.cos(a));
/** What stays of one shot once the eye has come back: up, and aside (the numbers of the weapons are written for these). */
const NET=.58,COTE=.65;
/** k: how far the eye jumps, for 1 of climb written in the weapon; r: how fast it comes back (1/s); c: the part of a burst given back at rest. */
export const VIF={
 fusil:       {k:1.55,r:13,c:.55},
 pm:          {k:1.50,r:16,c:.50},
 mitrailleuse:{k:1.60,r:12,c:.65},
 pistolet:    {k:1.35,r:12,c:.60},
 gros:        {k:1.15,r:9, c:.60},
 pompe:       {k:1.20,r:9, c:.60},
 precision:   {k:1.20,r:9.5,c:.60},
 verrou:      {k:1.10,r:7, c:.60},
 lance:       {k:1.00,r:7, c:.40}};
/** back: what is still to be given back {x,y} (kept by the match). */
export function recul(back){let q=VIF.fusil,mx=0,my=0,kx=0,ky=0,t=9,att=.15,p0=null,y0=0;const o={p:0,y:0};
return{/** One shot; up, cote: what the weapon says. Returns by how much both are multiplied at once. */
coup(f,up,cote,wait){q=VIF[f]??VIF.fusil;t=0;att=clamp(wait*1.4,.12,.24);back.y+=up*(q.k-NET);back.x+=cote*(q.k-COTE);my=Math.min(.10,my+up*NET*q.c);mx=clamp(mx+cote*COTE*q.c,-.05,.05);ky+=up*q.k;kx+=cote*q.k;return q.k},
/** Once for each picture: where the eye looks now. */
image(dt,pitch,yaw){if(p0!==null){/* what the hand did since the last picture: what it has pulled down is not given back twice; who looks elsewhere keeps his eye there */const dy=pitch-p0-ky,dx=ang(yaw-y0-kx);if(dy<0)my=Math.max(0,my+dy);if(dx*mx<0)mx=Math.abs(dx)>Math.abs(mx)?0:mx+dx;const g=Math.exp(-(Math.abs(dx)+Math.max(0,dy))*6);mx*=g;my*=g}kx=ky=0;t+=dt;
 const a=1-Math.exp(-dt*q.r);let ry=back.y*a,rx=back.x*a;back.y-=ry;back.x-=rx;if(t>att){const b=1-Math.exp(-dt*9),gy=my*b,gx=mx*b;my-=gy;mx-=gx;ry+=gy;rx+=gx}
 p0=o.p=clamp(pitch-ry,-1.5,1.5);y0=o.y=yaw-rx;return o},
zero(){mx=my=kx=ky=0;p0=null},get reste(){return my}}}
/** The cross opens as wide as the bullets really go: more when one runs or jumps, and a little at each shot. Its thickness and its lines never change. */
export function reticule(e){let g=4,n=0;return{coup(k){n=Math.min(1.5,n+k)},
image(dt,T,armed,ecart,fov,haut){n*=Math.exp(-dt*12);const l=5*T,w=armed?clamp(ecart*haut*.5/Math.tan(fov*Math.PI/360),4*T,Math.max(4*T,haut*.055))+n*5*T:4*T;g+=(w-g)*(1-Math.exp(-dt*26));const s=armed?2*Math.round(g+l)+'px':18*T+'px';if(e.style.width!==s){e.style.width=e.style.height=s;e.style.margin=-parseFloat(s)/2+'px'}}}}
