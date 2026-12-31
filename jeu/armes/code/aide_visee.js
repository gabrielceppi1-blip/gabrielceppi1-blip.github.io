// A little help for a thumb or a stick: the view turns more slowly when an enemy in sight is near the middle. Never with a mouse, and it never moves the view by itself.
const PORTEE=90,FREIN=.55;
/** ->(now): what the speed of the view is multiplied by. Looked for at most eleven times a second, and only while the view turns. */
export function freinVisee({AI,W,camera,opt}){let k=1,t=-1e9,but=null;return now=>{if(!opt.aideVise)return 1;if(now-t<90)return k;t=now;k=1;const m=camera.matrixWorld.elements,o=camera.position;
 for(const a of AI.actors){if(!a.alive||a.ally||a.hidden||a.state==='avion')continue;const x=a.x-o.x,y=a.y+1.2*(a.size??1)-o.y,z=a.z-o.z,d2=x*x+y*y+z*z;if(d2>PORTEE*PORTEE||d2<1)continue;const u=-(x*m[8]+y*m[9]+z*m[10]);if(u<=0||Math.sqrt(Math.max(0,d2-u*u))>.6+u*.02)continue;but??=o.clone();but.set(a.x,a.y+1.2*(a.size??1),a.z);if(W.sight(o,but)){k=FREIN;break}}
 return k}}
