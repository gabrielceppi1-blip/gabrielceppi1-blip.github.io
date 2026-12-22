// ---------- Weapons ----------
await step('Armes et soldats…',74);
// Grip, front hand, sight height, muzzle: distance to the front, then height, in metres.
const GUNS=[
  {file:'brume9',grip:[-.045,-.055],front:[-.030,-.066],under:0,sight:.054,muzzle:[.142,.028],hip:[.13,-.135,-.52],aim:-.44,kick:1.1},
  {file:'braise71',grip:[-.068,-.062],front:[.280,-.045],under:0,sight:.0985,muzzle:[.562,.030],hip:[.15,-.175,-.42],aim:-.33,kick:.8},
  {file:'titan762',grip:[-.080,-.060],front:[.240,-.030],under:1,sight:.083,muzzle:[.585,.010],hip:[.15,-.155,-.42],aim:-.44,kick:1.15},
  {file:'frelon9',grip:[-.045,-.062],front:[.210,-.045],under:0,sight:.0945,muzzle:[.402,.024],hip:[.15,-.175,-.42],aim:-.33,kick:.6},
  {file:'belier12',grip:[-.097,-.056],front:[.280,-.030],under:1,sight:.078,muzzle:[.562,.030],hip:[.15,-.155,-.42],aim:-.42,kick:2.6},
  {file:'faucon338',grip:[-.102,-.060],front:[.190,-.022],under:1,sight:.096,muzzle:[.788,.034],hip:[.15,-.175,-.42],aim:-.20,kick:2.6}];
for(const g of GUNS){const m=await model(g.file);g.geometry=m.geometry;g.material=new T.MeshStandardMaterial({map:m.map,roughness:.55,metalness:.25});g.far=(await model(g.file+'_loin',false)).geometry;
  // The light version was made from the same picture.
  g.farMaterial=new T.MeshLambertMaterial({map:m.map})}

// ---------- Soldiers ----------
const REST={hips:[0,.95,0],chest:[0,1.10,0],head:[0,1.50,0],uarmR:[.19,1.42,0],farmR:[.46,1.42,0],handR:[.71,1.42,0],uarmL:[-.19,1.42,0],farmL:[-.46,1.42,0],handL:[-.71,1.42,0],
  thighR:[.10,.93,0],shinR:[.10,.50,0],footR:[.10,.09,.02],thighL:[-.10,.93,0],shinL:[-.10,.50,0],footL:[-.10,.09,.02]};
const nearModel=await model('soldat'),farModel=await model('soldat_loin',false);
const clothMaterial=new T.MeshLambertMaterial({map:nearModel.map,color:new T.Color(1.55,1.5,1.45)});
const v3=(x=0,y=0,z=0)=>new T.Vector3(x,y,z);
const m1=new T.Matrix4,m2=new T.Matrix4,t1=v3(),t2=v3(),t3=v3();
/** Rotation that brings (direction, palm) of the spread pose to a new pair. Side: 1 right, -1 left. */
function turnTo(q,d0,r0,d1,r1){
  const basis=(m,d,r)=>{t1.copy(d).normalize();t2.crossVectors(t1,r).normalize();t3.crossVectors(t2,t1);m.makeBasis(t1,t3,t2)};
  basis(m1,d0,r0);basis(m2,d1,r1);return q.setFromRotationMatrix(m2.multiply(m1.transpose()))}
const X1=v3(1,0,0),X_=v3(-1,0,0),Y1=v3(0,1,0),Y_=v3(0,-1,0),Z1=v3(0,0,1),Z_=v3(0,0,-1);
const PALM=v3(.0925,-.024,0);

class Soldier{
  constructor(far){
    const src=far?farModel:nearModel;this.bones=src.bones.map(n=>{const b=new T.Bone;b.name=n;b.position.set(...REST[n]);return b});this.b={};this.bones.forEach(b=>this.b[b.name]=b);
    this.mesh=new T.SkinnedMesh(src.geometry,clothMaterial);this.root=new T.Group;this.root.add(this.mesh);this.bones.forEach(b=>this.root.add(b));this.root.updateMatrixWorld(true);
    this.mesh.bind(new T.Skeleton(this.bones),new T.Matrix4);this.mesh.frustumCulled=false;this.mesh.castShadow=true;this.mesh.receiveShadow=!far;
    this.gun=new T.Mesh(GUNS[0].far,GUNS[0].farMaterial);this.gun.castShadow=true;this.root.add(this.gun);this.root.visible=false;scene.add(this.root);this.phase=Math.random()*6;this.kick=0}
  limb(a,b,c,from,to,pole,l1,l2,rest,flex){ // Two bones that reach a point, elbow or knee towards the pole.
    const d=v3().subVectors(to,from);let l=d.length();const reach=l1+l2-.004;if(l>reach){l=reach}d.normalize();
    const along=(l1*l1-l2*l2+l*l)/(2*l),off=Math.sqrt(Math.max(0,l1*l1-along*along)),p=v3().copy(pole).addScaledVector(d,-pole.dot(d)).normalize();
    const mid=v3().copy(from).addScaledVector(d,along).addScaledVector(p,off),end=v3().copy(from).addScaledVector(d,l);
    a.position.copy(from);turnTo(a.quaternion,rest,flex,t1.clone().subVectors(mid,from),p);b.position.copy(mid);turnTo(b.quaternion,rest,flex,v3().subVectors(end,mid),p);c.position.copy(end);return end}
  /** s: speed forward/sideways, crouch 0-1, pitch (radians, up is positive), mode, weapon, aiming, reload... */
  pose(s,dt){
    const B=this.b,speed=Math.hypot(s.vx,s.vz),run=Math.min(1,speed/7);this.phase+=Math.min(speed,9)*dt*(s.crouch>.5?2.6:1.95);this.kick=Math.max(0,this.kick-dt*9);
    const f=this.phase,air=s.air,sit=s.crouch,sky=s.sky;
    const lean=sky?0:.10*run+.32*sit+(s.sprint?.16:0),hipY=(sky||air?.95:.945-.33*sit-.035*run+Math.abs(Math.sin(f))*.035*run);
    const hq=new T.Quaternion().setFromAxisAngle(X1,-lean*.4),cq=new T.Quaternion().setFromEuler(new T.Euler(-lean+(sky?0:s.pitch*.55),s.armed?-.52+Math.sin(f)*.05*run:Math.sin(f)*.1*run,0,'YXZ'));
    const hips=v3(0,hipY,.10*sit);B.hips.position.copy(hips);B.hips.quaternion.copy(hq);
    const chest=v3(0,.15,0).applyQuaternion(hq).add(hips);B.chest.position.copy(chest);B.chest.quaternion.copy(cq);
    const neck=v3(0,.375,-.01).applyQuaternion(cq).add(chest);B.head.position.copy(neck);B.head.quaternion.setFromEuler(new T.Euler(sky?.2:s.pitch*.75-.04,0,s.armed&&!s.sprint?-.10:0,'YXZ'));
    // Legs
    for(const k of[1,-1]){const n=k>0?'R':'L',from=v3(k*.10,-.02,0).applyQuaternion(hq).add(hips),a=f+(k>0?0:Math.PI);let to;
      if(sky===1)to=v3(k*.30,hipY-.70,.35);else if(sky===2)to=v3(k*.13,hipY-.76,-.10+k*.06);
      else if(air)to=v3(k*.12,hipY-.62+k*.10,-.05-k*.16);
      else{const amp=.40*Math.min(1,speed/3)*(1-.35*sit),dx=speed>.2?s.vx/speed:0,dz=speed>.2?s.vz/speed:-1,w=Math.sin(a)*amp;
        to=v3(k*.115+dx*w+(speed<.3?k*.05:0),.09+Math.max(0,Math.cos(a))*.20*Math.min(1,speed/3),dz*w+(speed<.3?(k>0?.14:-.12)*(1+sit):0)+.02)}
      this.limb(B['thigh'+n],B['shin'+n],B['foot'+n],from,to,v3(k*.12,0,-1),.43,.411,Y_,Z_);
      B['foot'+n].quaternion.setFromAxisAngle(X1,sky||air?-.6:speed>.3?-Math.max(0,-Math.sin(a+.6))*.55:0)}
    // Weapon and arms
    const g=GUNS[Math.max(0,s.gun)];this.gun.visible=s.armed;
    const sr=v3(.19,.315,0).applyQuaternion(cq).add(chest),sl=v3(-.19,.315,0).applyQuaternion(cq).add(chest);
    if(s.armed){
      const w=new T.Quaternion().setFromEuler(s.sprint?new T.Euler(-.35,.75,.25,'YXZ'):new T.Euler(s.pitch+(s.reload?-.35:0),0,s.reload?.35:0,'YXZ'));
      const short=s.gun===0,at=v3(s.sprint?.12:short?.03:.075,neck.y-chest.y+(s.sprint?-.18:short?-.04:.015)-(s.reload?.05:0)-(s.aim?0:.05),s.sprint?-.30:short?-.50:-.33).applyQuaternion(new T.Quaternion().setFromAxisAngle(X1,s.sprint?0:s.pitch*.8)).add(chest);
      at.addScaledVector(Z1,this.kick*.03);this.gun.position.copy(at);this.gun.quaternion.copy(w);
      if(this.gun.geometry!==g.far){this.gun.geometry=g.far;this.gun.material=g.farMaterial}
      const hold=(k,p,dir,palm)=>{const n=k>0?'R':'L',q=B['hand'+n].quaternion;turnTo(q,k>0?X1:X_,Y_,dir.applyQuaternion(w),palm.applyQuaternion(w));
        const wrist=v3(0,p[1],-p[0]).applyQuaternion(w).add(at).sub(v3(k*PALM.x,PALM.y,0).applyQuaternion(q));this.limb(B['uarm'+n],B['farm'+n],B['hand'+n],k>0?sr:sl,wrist,v3(k*.75,-1,.15),.27,.25,k>0?X1:X_,Z_)};
      hold(1,g.grip,v3(0,.25,-1),v3(-1,0,0));
      const load=s.reload?Math.sin(Math.min(1,s.reload)*Math.PI)*.5:0;
      hold(-1,[g.front[0]*(1-load)+.08*load,g.front[1]-.12*load],g.under&&!s.reload?v3(1,.15,-.5):v3(0,.2,-1),g.under&&!s.reload?v3(0,1,0):v3(1,0,0));
    }else for(const k of[1,-1]){const n=k>0?'R':'L';
      const to=sky===1?v3(k*.62,chest.y+.45,-.18):sky===2?v3(k*.22,chest.y+.82,-.08):v3(k*.3,chest.y-.2,-.1);
      this.limb(B['uarm'+n],B['farm'+n],B['hand'+n],k>0?sr:sl,to,v3(k,-.4,.4),.27,.25,k>0?X1:X_,Z_);turnTo(B['hand'+n].quaternion,k>0?X1:X_,Y_,sky===2?v3(0,1,0):v3(k*.8,.4,-.2),sky===2?v3(0,0,-1):v3(0,-.6,-1))}
  }
}
const nearPool=Array.from({length:touchDevice?8:12},()=>new Soldier(false)),farPool=Array.from({length:26},()=>new Soldier(true));
const chutes=[];{const m=await model('parachute');for(let i=0;i<14;i++){const o=new T.Mesh(m.geometry,new T.MeshLambertMaterial({map:m.map,side:T.DoubleSide}));o.visible=false;o.castShadow=true;scene.add(o);chutes.push(o)}}
const plane=new T.Mesh(...(m=>[m.geometry,new T.MeshLambertMaterial({map:m.map})])(await model('avion')));plane.frustumCulled=false;scene.add(plane);

// ---------- The weapon in our hands, drawn after everything else ----------
const hands=new T.Group;camera.add(hands);
const inHand=new T.Mesh(GUNS[1].geometry,GUNS[1].material);hands.add(inHand);
const arms={};
{const m=await model('bras'),g=m.geometry,p=g.attributes.position,ix=g.index.array,mat=new T.MeshStandardMaterial({map:m.map,roughness:.9,metalness:0});
 for(const k of[1,-1]){const keep=[];for(let i=0;i<ix.length;i+=3)if(p.getX(ix[i])*k>0)keep.push(ix[i],ix[i+1],ix[i+2]);
  const h=new T.BufferGeometry();for(const n of['position','normal','uv'])h.setAttribute(n,g.attributes[n].clone());h.setIndex(keep);h.translate(-k*.71,-1.42,0);const o=new T.Mesh(h,mat);hands.add(o);arms[k]=o}}
const flashPicture=(()=>{const c=document.createElement('canvas');c.width=c.height=128;const p=c.getContext('2d');p.translate(64,64);const g=p.createRadialGradient(0,0,2,0,0,60);g.addColorStop(0,'#fffbe8');g.addColorStop(.25,'#ffd27a');g.addColorStop(.6,'#ff8a2055');g.addColorStop(1,'#ff600000');p.fillStyle=g;
  for(let i=0;i<9;i++){p.rotate(.7);p.beginPath();p.moveTo(0,0);p.lineTo(-9,-22);p.lineTo(0,-40-(i%3)*10);p.lineTo(9,-22);p.fill()}p.beginPath();p.arc(0,0,20,0,7);p.fill();const t=new T.CanvasTexture(c);t.colorSpace=T.SRGBColorSpace;return t})();
const flash=new T.Mesh(new T.PlaneGeometry(.26,.26),new T.MeshBasicMaterial({map:flashPicture,transparent:true,blending:T.AdditiveBlending,depthWrite:false,fog:false}));hands.add(flash);flash.visible=false;
const redDot=new T.Mesh(new T.CircleGeometry(.0011,12),new T.MeshBasicMaterial({color:0xff2a1a,fog:false,toneMapped:false}));hands.add(redDot);
hands.traverse(o=>o.layers.set(1));
const view={kick:0,swap:0,bob:0,sprint:0,plate:0,gun:-1,sway:v3(),reload:0};
function drawHands(s,dt,now){
  const kind=s[11],g=GUNS[kind]??GUNS[0];if(view.gun!==kind&&kind>=0){view.gun=kind;inHand.geometry=g.geometry;inHand.material=g.material;view.swap=1}
  const speed=s[17],aim=s[5],mode=s[18],ease=(a,b,k)=>a+(b-a)*Math.min(1,dt*k);
  view.swap=Math.max(0,view.swap-dt*2.4);view.kick=Math.max(0,view.kick-dt*8);view.bob+=Math.min(speed,8)*dt*1.55;
  view.sprint=ease(view.sprint,speed>5.6&&aim<.1&&s[10]<=0&&mode===0&&view.kick<=0?1:0,9);view.plate=ease(view.plate,s[14]>0?1:0,8);view.reload=ease(view.reload,s[10]>0?1:0,10);
  const free=1-aim,move=Math.min(1,speed/6),b=view.bob,sp=view.sprint,r=view.reload,k=view.kick*g.kick;
  const x=g.hip[0]*free,y=g.hip[1]*free-g.sight*aim,z=g.hip[2]*free+g.aim*aim;
  hands.position.set(x+Math.sin(b)*.012*move*free+view.sway.x*free,y+Math.abs(Math.cos(b))*.012*move*free-view.swap*view.swap*.35-view.plate*.32-sp*.03-r*.04+view.sway.y*free+Math.sin(now/900)*.0016*free,z+k*.028+sp*.05);
  hands.rotation.set(k*.022*free-view.swap*.7-r*.18*Math.sin(Math.min(1,s[10]*1.0)*3.1)-sp*.22,sp*.55+view.sway.x*1.5*free,r*.42+sp*.22+Math.sin(b)*.012*move*free,'YXZ');
  // Hands on the grip and at the front; the left one goes to the magazine during a reload.
  const load=s[10]>0?Math.min(1,Math.sin(s[10]*Math.PI)*1.6):0,put=(k,p,dir,palm)=>{const o=arms[k];turnTo(o.quaternion,k>0?X1:X_,Y_,dir,palm);o.position.set(0,p[1],-p[0]).sub(t1.set(k*PALM.x,PALM.y,0).applyQuaternion(o.quaternion))};
  put(1,g.grip,v3(-.22,.42,-1),v3(-1,-.05,.2));
  const mx=.085,my=-.15;put(-1,[g.front[0]+(mx-g.front[0])*load,g.front[1]+(my-.10*Math.sin(load*3)-g.front[1])*load],kind===0?v3(.35,.45,-1):g.under?v3(1,.55,-.75):v3(.42,.55,-1),kind===0?v3(1,0,.3):g.under?v3(-.4,1,.2):v3(1,-.1,.4));
  flash.visible=view.kick>.72;flash.position.set(0,g.muzzle[1],-g.muzzle[0]-.05);flash.rotation.z=now*.7%6;flash.scale.setScalar(kind===3?.45:kind===0?.7:1.1);
  redDot.visible=(kind===1||kind===3)&&aim>.6;redDot.position.set(0,g.sight,-.06);
}
