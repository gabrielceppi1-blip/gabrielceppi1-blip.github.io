// What the hand feels: how a weapon kicks and comes back, how heavy it is when one turns, runs or lands, how it comes up to the eye, what the scope of a long rifle does while the bolt is worked. Nothing here changes a bullet: neither its damage, nor its way, nor the rate of fire.
import * as T from 'three';
import {sonsTir,voix} from './tir_sons.js';
import {impacts,deNom} from './impacts.js';
import {calibre} from './munitions.js';
import {marques,TIR} from './tir_marque.js';
const clamp=(v,a,b)=>Math.min(b,Math.max(a,v)),R=Math.random,ang=a=>Math.atan2(Math.sin(a),Math.cos(a)),doux=t=>t*t*(3-2*t);
/** Seconds between the shot and the bolt (or the pump) all the way back: the case leaves then. In the rhythm of each weapon: never later than the round after it. */
export const OUVRE=a=>a.pump?a.wait*.47:Math.min(.62,a.wait*.46);
/** What a weapon does when it goes off. z: back, y: up (metres), x: the muzzle rises, l: aside, r: rolls (radians); w: how fast the spring is, d: how soon it dies; cr: roll of the eye, cf: how much the picture widens; f: seconds of flame, n: size of the flame; s: smoke, one shot in so many. */
const K={
 fusil:       {z:.030,y:.0040,x:.034,l:.010,r:.020,w:35,d:.62,cr:.0032,cf:.006,f:.040,n:1,s:4},
 pm:          {z:.021,y:.0028,x:.022,l:.009,r:.017,w:41,d:.60,cr:.0022,cf:.004,f:.034,n:.82,s:5},
 mitrailleuse:{z:.034,y:.0050,x:.026,l:.013,r:.024,w:31,d:.60,cr:.0042,cf:.007,f:.042,n:1.18,s:3},
 pistolet:    {z:.024,y:.0060,x:.135,l:.018,r:.030,w:31,d:.58,cr:.0030,cf:.005,f:.040,n:.90,s:3},
 gros:        {z:.040,y:.0110,x:.250,l:.026,r:.050,w:22,d:.56,cr:.0085,cf:.014,f:.052,n:1.32,s:1},
 pompe:       {z:.078,y:.0100,x:.115,l:.020,r:.046,w:19,d:.56,cr:.0120,cf:.020,f:.056,n:1.50,s:1},
 precision:   {z:.058,y:.0070,x:.070,l:.014,r:.030,w:23,d:.58,cr:.0095,cf:.016,f:.050,n:1.40,s:1},
 verrou:      {z:.098,y:.0120,x:.098,l:.016,r:.040,w:17,d:.56,cr:.0150,cf:.028,f:.060,n:1.65,s:1},
 lance:       {z:.050,y:.0080,x:.050,l:.012,r:.030,w:20,d:.60,cr:.0090,cf:.014,f:.045,n:1.10,s:0}};
/** The climb of an ordinary weapon of each family: the others kick more or less than it. */
const REF={fusil:.0064,pm:.0048,mitrailleuse:.0062,pistolet:.0088,gros:.028,pompe:.028,precision:.021,verrou:.031,lance:.030};
export const famille=a=>a.obus?'lance':a.hand2?'verrou':a.loin?'precision':a.shot?'pompe':a.small?(a.six||a.n==='Desert Eagle'?'gros':'pistolet'):a.spin||a.size>=70&&!a.small&&(a.base?.size??0)>=70?'mitrailleuse':a.cal==='9'?'pm':'fusil';
/** A group of springs that share the same strength. The exact answer, whatever the time between two pictures: it can neither explode nor depend on the machine. */
class Ressort{constructor(n,w,d){this.x=new Float32Array(n);this.v=new Float32Array(n);this.b=new Float32Array(n);this.w=w;this.d=d;this.vit=false}
 /** A blow: half of the way at once, the rest in two pictures. */
 coup(i,k){this.x[i]+=k*.5;this.v[i]+=k*this.w;this.vit=true}
 pas(dt){const{x,v,b,w,d}=this,o=w*Math.sqrt(1-d*d),e=Math.exp(-d*w*dt),c=Math.cos(o*dt),s=Math.sin(o*dt)/o;for(let i=0;i<x.length;i++){const y=x[i]-b[i],u=v[i];x[i]=b[i]+e*(y*c+(u+d*w*y)*s);v[i]=e*(u*c-(d*w*u+w*w*y)*s)}}
 zero(){this.x.fill(0);this.v.fill(0);this.b.fill(0)}}
const X=0,Y=1,Z=2,RX=3,RY=4,RZ=5;
/** The flame at the muzzle: never twice the same, and it dies away instead of going out. */
const FLAMME='varying vec2 u;uniform vec3 c;uniform float f,g;void main(){float r=length(u)*2.,a=atan(u.y,u.x)+g,j=.5+.5*sin(a*3.+g*7.)*sin(a*5.-g*3.),s=max(0.,1.-r/(.26+.66*pow(j,1.7))),n=max(0.,1.-r*2.9);gl_FragColor=vec4((c*s*s+vec3(4.2,3.4,2.2)*n*n)*f,clamp((s+n)*f,0.,1.));}';
/** c: what the match lends: {$,opt,hands,camera,flash,glow,puff,phone,loops, and getters: audio, sourd, arm, sol, yaw, pitch, speed, MV, dehors (zombies or not), toit}. */
export function ressenti(c){const{opt,hands,flash,glow}=c,CAL=!!globalThis.matchMedia?.('(prefers-reduced-motion: reduce)')?.matches,SO=sonsTir(c),MA=marques({$:c.$,opt,calme:CAL}),k_=new Ressort(6,30,.6),m_=new Ressort(6,11,.62),o_=new Ressort(3,17,.52),e_=new Ressort(2,20,.72),t1=new T.Vector3,t2=new T.Vector3,t3=new T.Vector3;
flash.material.fragmentShader=FLAMME;Object.assign(flash.material.uniforms,{f:{value:1},g:{value:0}});flash.material.needsUpdate=true;
let vif=false,roul=0,feu=0,feuT=.04,feuS=1,feuL=34,rafale=0,dernier=9,fam='fusil',arme=null,s=0,yaw0=null,pitch0=0,ry=0,rp=0,sol0=true,vy=0,note=null,noteF=1,suite=0,suiteT=0,visee=false,ouvert=0;
/** The voice of a weapon (tir_sons.js), asked for once. */
const sa=a=>()=>voix(a.n,famille(a),calibre(a),a.base?.muzzle?.[0]??a.muzzle?.[0]??.4,a.wait);let loinT=0,main_=1,fume=0,fumeT=0,aPret=null,aT=0;const IM=c.scene?impacts({scene:c.scene,puff:c.puff,SO,camera:c.camera,phone:c.phone,clair:()=>c.clair??1}):null;
/** How much of the shaking the player wants. */
const se=()=>opt.secousse*(CAL?.35:1);
const F=v=>doux(Math.pow(clamp(v,0,1),.8)),inv=a=>Math.pow(clamp(.5-Math.sin(Math.asin(clamp(1-2*a,-1,1))/3),0,1),1.25);
const T_={
/** The weapon goes off. up, cote: what the aim itself has just moved (the springs of weight do not count it twice). */
coup(a,main,aim,up,cote){const f=fam=famille(a),q=K[f],b=clamp((a.up??.006)/(a.base?.up??a.up??.006),.55,1.4)*clamp(Math.pow((a.base?.up??.006)/REF[f],.5),.75,1.5)*(a.quiet?.86:1),v=1-aim,m=.62+.38*v,al=(rafale&1?1:-1)*(.45+.55*R());k_.w=q.w;k_.d=q.d;/* a long burst sits down in the shoulder instead of shaking more and more */const h=1/(1+.05*Math.min(8,rafale));
 k_.coup(Z,q.z*b*m);k_.coup(Y,q.y*b*(.25+.75*v));k_.coup(RX,q.x*b*(.20+.80*v)*h);k_.coup(RY,q.l*b*al*(.22+.78*v));k_.coup(RZ,q.r*b*-al*(.35+.65*v));k_.coup(X,q.l*.10*al*v);
 const g=se();e_.coup(0,q.cr*b*al*g*(.7+.3*v));e_.coup(1,q.cf*b*g);if(a.scope&&aim>.7){const n=f==='verrou'?1:f==='precision'?.62:.16;o_.w=f==='verrou'?15:f==='precision'?21:34;/* the glass jumps up and comes back; an automatic one only breathes: its cross stays where the bullets go */if(n>.5){o_.coup(1,-3.4*n*g);o_.coup(0,1.1*n*al*g)}o_.coup(2,.115*n*Math.max(.3,g))}
 main_=main;pitch0+=up;if(yaw0!==null)yaw0+=cote;rafale++;dernier=0;feu=feuT=q.f;feuS=1.22*q.n*(a.quiet?.24:1)*(.88+.24*R());feuL=a.quiet?0:26+16*q.n;flash.material.uniforms.g.value=R()*6.283;flash.visible=true;vif=!CAL;
 const big=f==='verrou'||f==='precision'||f==='pompe'||f==='gros';if(!a.quiet&&!a.obus&&(!a.spin||rafale%2))SO.tire(a.n,sa(a),c.S?.[a.snd],a.rate??1,rafale,f);if(!a.quiet&&!a.obus){if(big)fume=f==='verrou'||f==='pompe'?1.25:.9;else if(rafale>6)fume=.85}if(big&&!a.obus)SO.queue(f,a.quiet,c.toit);
 /* a little smoke, thin: one must see through it */if(q.s&&!a.quiet&&(rafale-1)%q.s===0&&!c.sourd&&!(a.scope&&aim>.5)){t1.set(main<0&&a.two?-c.ecart:0,a.tip[1],-a.tip[0]-.06).applyMatrix4(hands.matrixWorld);t2.set(0,0,-1).transformDirection(hands.matrixWorld);const n=big?2:1;for(let i=0;i<n;i++)c.puff(t1,t3.copy(t2).multiplyScalar(1.6+i*1.7).add(ALIZE),.50+.24*q.n*(1+i*.4),.34*q.n*(1+i*.55),0xd9d6cf,0,(big?.34:.22)*(1-.55*aim))}},
/** The aim key and the bolt: while the hand works it, the eye leaves the glass, then goes back by itself. */
veut(w,a,bolt){ouvert=0;if(!(bolt>0)||!a.hand2)return w;const u=1-bolt/a.wait,o=OUVRE(a)/a.wait;if(u>.13&&u<o+.27){ouvert=doux(clamp(Math.min((u-.13)*9,(o+.27-u)*8),0,1));if(w&&a.scope&&!opt.verrou)return Math.min(w,.30)}return w},
/** The weapon comes up to the eye and goes down. r: how lively it is (the same number as before): it starts softly, arrives, and stops there. */
vise(dt,aim,w,r){if(!Number.isFinite(aim))aim=0;if(Math.abs(F(s)-aim)>.002)s=inv(aim);const q=inv(w),d=dt*r/2.35;/* it goes down a little faster than it came up */s=s<q?Math.min(q,s+d):Math.max(q,s-d*1.25);const n=F(s);if(n>.985&&!visee){visee=true;m_.coup(Z,-.0050);m_.coup(RX,-.0045)}else if(n<.6)visee=false;return w===s?w:s===q?w:n},
/** Once for each picture, after the weapon has been put in its place. */
image(dt,aim,run,armed,mode,now){dt=Math.min(.1,dt);const a=c.arm;if(a!==arme){arme=a;k_.zero();rafale=0;feu=0;fume=0;aPret=a.none||a.quiet||a.obus?null:a}if(aPret&&(aT-=dt)<0){aT=.09;if(SO.arme(aPret.n,sa(aPret)))aPret=null}IM?.image(dt);
 /* what still comes out of a hot barrel, once it has stopped */if(fume>0&&dernier>.10){fume-=dt;if(armed&&!c.sourd&&!(a.scope&&aim>.5)&&(fumeT-=dt)<0){fumeT=.065;const q=K[fam];t1.set(main_<0&&a.two?-c.ecart:0,a.tip[1],-a.tip[0]-.01).applyMatrix4(hands.matrixWorld);t2.copy(c.speed).multiplyScalar(.75);t2.y+=.42+.2*R();t2.x+=(R()-.5)*.16;t2.z+=(R()-.5)*.16;c.puff(t1,t2,.62,.085+.075*q.n,0xd2cfc8,0,.20*Math.min(1,fume*1.6)*(1-.6*aim))}}dernier+=dt;
 /* the end of a burst: what comes back from the walls and the hills */if(rafale&&dernier>Math.max(.13,(a.wait??.1)*1.7)){if(fam!=='verrou'&&fam!=='precision'&&fam!=='pompe'&&fam!=='gros'&&!a.obus)SO.queue(fam,a.quiet,c.toit,clamp(.55+rafale*.07,.6,1));rafale=0}
 k_.pas(dt);e_.pas(dt);o_.pas(dt);/* the eye leans with each stride, more when one sprints; never on the sights, and the middle of the picture does not move */{const q=mode==='sol'&&c.sol&&!c.MV?.on&&!CAL?Math.min(1,Math.hypot(c.speed.x,c.speed.z)/6)*opt.balance*(1-.93*aim):0;roul+=(Math.sin(c.bob||0)*(.0032+.0058*(run??0))*q-roul)*(1-Math.exp(-dt*20))}
 const yaw=c.yaw,pitch=c.pitch,sp=c.speed,cy=Math.cos(yaw),sy=Math.sin(yaw),sol=c.sol;if(yaw0===null||mode!=='sol'){yaw0=yaw;pitch0=pitch}const i=1/Math.max(dt,.004),dy=clamp(ang(yaw-yaw0)*i,-7,7),dp=clamp((pitch-pitch0)*i,-6,6);yaw0=yaw;pitch0=pitch;const l=1-Math.exp(-dt*22);ry+=(dy-ry)*l;rp+=(dp-rp)*l;
 if(mode==='sol'){const v=1-.90*aim,w=a.small?.72:.80+.55*(1-(a.mob??.6)),cote=cy*sp.x-sy*sp.z,av=-sy*sp.x-cy*sp.z,b=m_.b,marche=(1-.65*(run??0))*v;/* turned: the weapon follows a moment later. Aside: it leans. Ahead: it comes back to the chest. */
  b[RY]=-ry*.0165*w*v;b[RX]=-rp*.0145*w*v;b[X]=ry*.0040*w*v-cote*.0011*marche;b[Y]=-rp*.0032*w*v+(sol?0:clamp(-sp.y*.0022,-.012,.016))*v;b[Z]=av*.0016*marche;b[RZ]=(-cote*.0075-ry*.006)*w*(marche*.85+.15*(1-aim));
  if(sol&&!sol0&&vy<-2.2){const n=clamp((-vy-1.6)*.0052,0,.040)*(1-.6*aim);m_.v[Y]-=n*13;m_.v[RX]-=n*20;m_.v[RZ]+=n*9*(R()<.5?-1:1)}else if(!sol&&sol0&&sp.y>2){m_.v[Y]-=.10*v;m_.v[RX]+=.35*v}sol0=sol;vy=sp.y;/* somebody who holds his breath still breathes */const n=now/1000,g=(1-.72*aim)*opt.balance;b[RX]+=Math.sin(n*1.15)*.0042*g;b[RY]+=Math.sin(n*.73+1)*.0036*g;b[RZ]+=Math.sin(n*.91+2)*.0034*g;/* each step rocks it a little */if(sol&&!c.MV?.on){const q=Math.min(1,Math.hypot(sp.x,sp.z)/6)*opt.balance*(1-.93*aim);b[RZ]+=Math.sin(c.bob||0)*.021*q;b[RY]+=Math.sin((c.bob||0)+.5)*.009*q}}else m_.b.fill(0);
 m_.pas(dt);
 if(armed){const x=k_.x,y=m_.x,rx=clamp(x[RX],-.4,.5)+y[RX],rl=x[RY]+y[RY],rz=x[RZ]+y[RZ]+.17*ouvert*(1-aim),d=a.dot?.p[0]??a.muzzle[0]*.30,h=a.sight??0;/* on the sights it turns about them, not about the hand: the dot stays on what one shoots at */
  hands.position.x+=x[X]+y[X]+(d*rl+h*rz)*aim;hands.position.y+=x[Y]*(1-.8*aim)+y[Y]-d*rx*aim;hands.position.z+=Math.min(x[Z],.115-.075*aim)+y[Z];hands.rotation.x+=rx;hands.rotation.y+=rl;hands.rotation.z+=rz}
 /* the first picture has the whole flame, whatever the machine; then it dies fast */if(vif)vif=false;else feu-=dt;const on=feu>0&&armed;flash.visible=on;if(on){const u=Math.pow(clamp(feu/feuT,0,1),1.4);flash.material.uniforms.f.value=u*(1-.30*aim);flash.scale.setScalar(feuS*(1.18-.34*u)*(1-.42*aim));glow.intensity=feuL*u*(1-.35*aim)}else glow.intensity=0;
 if(note){const l=(fam==='verrou'||fam==='precision')&&dernier<1.2,m=note==='elim'||note==='elimtete'||note==='elimz';MA.montre(note,noteF,l?m?1.30:1.14:1);/* a heavy round does not answer like a small one */SO.touche(note,(noteF<1?.6:1)*(l&&!m?1.35:1),(note==='corps'||note==='plaque'?1+.045*Math.min(6,suite):1)*(m?1:HAUT[fam]??1));if(l&&m&&noteF===1&&!loinT){SO.touche('loin',fam==='verrou'?1:.7);loinT=.5;e_.coup(1,-.016*se())}note=null;suite++;suiteT=.7}else if((suiteT-=dt)<0)suite=0;loinT=Math.max(0,loinT-dt);MA.image(dt)},
/** What the eye does: never aside, never up: the middle of the picture does not move by a hair. */
get roulis(){return e_.x[0]+roul},get champ(){return e_.x[1]},
/** The glass of the long rifles: it comes instead of appearing, jumps at the shot, settles. True: one looks through it and the weapon is hidden. */
lunette(e,a,aim,armed){const on=!!(a.scope&&armed&&aim>.70);if(!on){if(e.style.display!=='none')e.style.display='none';return false}if(e.style.display!=='block')e.style.display='block';const u=clamp((aim-.70)/.18,0,1),o=doux(u),x=o_.x;e.style.opacity=o.toFixed(3);e.style.transform=`translate(${x[0].toFixed(2)}vh,${x[1].toFixed(2)}vh) scale(${(1.22-.22*o+x[2]).toFixed(4)})`;return aim>.84},
/** A bullet of the player has met something. who: {a, head}, avant: what was left of its plates before. Several in one picture: the strongest speaks. */
touche(n,f=1){const P={corps:0,plaque:1,tete:2,brise:3,elimz:4,elim:5,elimtete:6};if(note&&P[note]>P[n])return;note=n;noteF=f},
/* fin: one pellet in three draws something */balle(who,avant,p,d,fin=true){const a=who.a,z=a.team==='z',B=a.armor>0;T_.touche(!a.alive?z?'elimz':who.head?'elimtete':'elim':avant>0&&!B&&avant<900?'brise':B&&!who.head?'plaque':who.head?'tete':'corps',z?.72:1);if(!fin)return;
 if(avant>0&&!z){/* the plate: dust of cloth and a few sparks */c.puff(p,t1.set(-d.x*1.6,.9,-d.z*1.6),.15,avant>0&&!B?.62:.34,0xbfe4ff,1,.9);c.puff(p,t1.set(-d.x*.7,.4,-d.z*.7),.32,.55,0xa59f94,0,.5)}
 if(!B){c.puff(p,t1.set(-d.x*1.1,.7,-d.z*1.1),.17,.34,0x8e1a10,0,.85);if(who.head)c.puff(p,t1.set(d.x*2.6,.8,d.z*2.6),.30,.62,0x6d120b,0,.8)}},
/** Somebody is down by the player's hand: said by the match (series.js), here or at a friend's. */
elimine(a,head,mots){mots??=[];T_.touche(head?'elimtete':'elim');/* the long shot is told in metres */if((fam==='verrou'||fam==='precision')&&dernier<1.2&&c.camera&&a.x!==undefined){const d=Math.round(Math.hypot(a.x-c.camera.position.x,a.z-c.camera.position.z));if(d>=30)mots=[d+' m',...mots]}MA.note(a.name??'Ennemi',mots.slice(0,2));e_.coup(1,-.010*se())},
marque:(n,f)=>MA.montre(n,f),/** A bullet of the player has met something that is not alive: matter by what the shape knows (m), or by the names. */
impact(p,n,d,hit,i,nb){const k=T_.matiere(hit);IM?.coup(p,n,d,k,fam,i,nb);return IM?.trou(k)},matiere(hit){if(hit.ground)return hit.dur?0:3;if(hit.m>0)return hit.m-1;const k=deNom(hit.e?.n);return k<0?0:k},IM,
efface(){IM?.efface();fume=0;MA.efface();k_.zero();m_.zero();e_.zero();o_.zero();rafale=0;feu=0;note=null},get etat(){return{k:[...k_.x],m:[...m_.x],e:[...e_.x],o:[...o_.x],feu,rafale,s,fam,ouvert,sons:SO.faits+'/'+SO.total,marque:MA.en}},SO,MA,famille};
/* the sounds are computed one by one as soon as the player has clicked, while the map loads: nothing is left to do in a fight */{const n=setInterval(()=>{if(SO.prepare())clearInterval(n)},90)}TIR.elimine=T_.elimine;TIR.marque=T_.marque;return T_}
const ALIZE=new T.Vector3(0,.35,0);
/** How high the answer to a hit speaks: low for a heavy round. */
const HAUT={pm:1.10,pistolet:1.05,mitrailleuse:.94,gros:.84,pompe:.86,precision:.80,verrou:.72};
{const s=globalThis.document?.createElement('style');if(s){s.textContent='#lunette{inset:-16vmax!important;will-change:transform,opacity;background:radial-gradient(circle at 50% 50%,#ff4a2c 0 .20vh,rgba(255,74,44,0) .30vh),radial-gradient(circle at 50% 50%,rgba(255,255,255,0) 0 34vh,rgba(8,12,14,.10) 36.5vh,rgba(10,13,15,.55) 39.6vh,#0c0f11 41.2vh 42.4vh,rgba(16,20,22,.95) 47vh)!important}#lunette:before{left:calc(50% - 41vh)!important;width:82vh!important;top:50%!important;height:1px!important;background:linear-gradient(90deg,#0a0a0a 0 38%,rgba(10,10,10,.85) 38% 48.6%,transparent 48.6% 51.4%,rgba(10,10,10,.85) 51.4% 62%,#0a0a0a 62%)!important;box-shadow:none}#lunette:after{top:calc(50% - 41vh)!important;height:82vh!important;left:50%!important;width:1px!important;background:linear-gradient(#0a0a0a 0 38%,rgba(10,10,10,.85) 38% 48.6%,transparent 48.6% 51.4%,rgba(10,10,10,.85) 51.4% 62%,#0a0a0a 62%)!important}';document.head.append(s)}}
