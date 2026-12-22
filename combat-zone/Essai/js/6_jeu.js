// ---------- Hands of the player ----------
const BTN={Jump:1,Sprint:2,Slide:4,Use:8,Fire:16,Aim:32,Reload:64,Heal:128,Swap:512};
const CODES={Space:BTN.Jump,ShiftLeft:BTN.Sprint,KeyC:BTN.Slide,ControlLeft:BTN.Slide,KeyE:BTN.Use,KeyR:BTN.Reload,KeyF:BTN.Heal,Digit1:BTN.Swap,Digit2:BTN.Swap};
const keys=new Set,fingers=new Map;let mouse=0,tapped=0,lookX=0,lookY=0,usingTouch=touchDevice,last=null,running=false,shopOpen=false;
const match={size:1,names:{}};let menuOn=true,screenPage='play',fps=60,clock=0;
addEventListener('keydown',e=>{
  if(!running)return;if(!/^F\d/.test(e.code))e.preventDefault();if(e.repeat)return;usingTouch=false;
  if(shopOpen){const i=['Digit1','Digit2','Digit3','Digit4'].indexOf(e.code);if(i>=0)$('items').children[i]?.click();if(e.code==='KeyB'||e.code==='Escape')closeShop();return}
  if(e.code==='KeyB'){openShop();return}if(e.key.toLowerCase()==='m'||e.code==='Tab'){mapOpen=!mapOpen;return}if(e.code==='KeyP'){pause();return}
  keys.add(e.code);tapped|=CODES[e.code]||0});
addEventListener('keyup',e=>keys.delete(e.code));
addEventListener('blur',()=>{keys.clear();mouse=0});
addEventListener('contextmenu',e=>e.preventDefault());
const inside=(x,y,r)=>x>=r[0]&&x<=r[0]+r[2]&&y>=r[1]&&y<=r[1]+r[3];
hud.addEventListener('pointerdown',e=>{
  if(!running)return;usingTouch=e.pointerType!=='mouse';
  if(!usingTouch){if(document.pointerLockElement!==hud&&!last?.[51])lock();return}
  e.preventDefault();const x=e.clientX,y=e.clientY;if(mapOpen){mapOpen=false;return}
  if(inside(x,y,pauseRect())){pause();return}
  const [a,b,r]=mapPlace();if(Math.hypot(x-a,y-b)<r){mapOpen=true;return}
  const u=BUTTONS.find(b=>b.label==='use');if(last?.[49]&&last[59]<0&&last[15]===3&&Math.hypot(x-(W-u.right*H),y-u.top*H)<u.r*H*1.1){openShop();return}
  fingers.set(e.pointerId,[x/H,y/H])});
const MOUSE=[BTN.Fire,0,BTN.Aim];
hud.addEventListener('mousedown',e=>{if(running&&!usingTouch&&document.pointerLockElement===hud){mouse|=MOUSE[e.button]||0;tapped|=MOUSE[e.button]||0}});
addEventListener('mouseup',e=>{mouse&=~(MOUSE[e.button]||0)});
addEventListener('wheel',()=>{if(running)tapped|=BTN.Swap},{passive:true});
hud.addEventListener('pointermove',e=>{
  if(e.pointerType!=='mouse'){if(fingers.has(e.pointerId))fingers.set(e.pointerId,[e.clientX/H,e.clientY/H]);return}
  // Some browsers send one huge jump when the mouse is captured: ignore it.
  if(document.pointerLockElement===hud&&Math.hypot(e.movementX,e.movementY)<350){const k=.09*settings.look;lookX+=e.movementX*k;lookY-=e.movementY*k*(settings.invert?-1:1)}});
for(const n of['pointerup','pointercancel'])addEventListener(n,e=>fingers.delete(e.pointerId));
function lock(){if(!usingTouch)hud.requestPointerLock?.()?.catch?.(()=>{})}
let wasLocked=false;
document.addEventListener('pointerlockchange',()=>{const now=document.pointerLockElement===hud;if(wasLocked&&!now&&running&&!shopOpen&&!last?.[51])pause();wasLocked=now});
document.addEventListener('visibilitychange',()=>{if(document.hidden&&running)pause()});

// ---------- Menus ----------
const show=(id,on,how='flex')=>$(id).style.display=on?how:'none';
function openPage(p){screenPage=p;document.querySelectorAll('.page').forEach(e=>e.classList.toggle('on',e.id===p));document.querySelectorAll('#top button').forEach(e=>e.classList.toggle('on',e.dataset.p===p));$('ui').classList.toggle('solid',p==='options')}
document.querySelectorAll('#top button').forEach(b=>b.onclick=()=>{openAudio();beep(900,.03,.05);openPage(b.dataset.p)});
document.querySelectorAll('#play .card').forEach(b=>b.onclick=()=>{match.size=+b.dataset.size;document.querySelectorAll('#play .card').forEach(c=>c.classList.toggle('on',c===b))});
document.querySelector('#play .card').click();
let shownGun=1;
function gunPage(k){shownGun=k;[...$('gunlist').children].forEach((c,i)=>c.classList.toggle('on',i===k));const v=INFO.W[k].map((x,i)=>i?+x:x),bars=[['DÉGÂTS',v[2],120,Math.round(v[2])],['CADENCE',v[3],900,v[3]],['PORTÉE',v[4],300,v[4]+' m'],['CHARGEUR',v[1],32,v[1]],['RECHARGE',4-v[5],3,v[5].toFixed(1)+' s']];
  $('gunstats').innerHTML=`<h2>${v[0].toUpperCase()}</h2>`+bars.map(b=>`<div class="stat"><span>${b[0]}</span><i><u style="width:${Math.min(100,b[1]/b[2]*100)}%"></u></i><em>${b[3]}</em></div>`).join('')}
const TYPES=['Pistolet','Fusil d\'assaut','Fusil lourd','Mitraillette','Fusil à pompe','Sniper'];
$('gunlist').innerHTML=ARMS.map((a,i)=>`<button class="card"><b>${a.name.toUpperCase()}</b><span>${TYPES[i]}</span></button>`).join('');[...$('gunlist').children].forEach((c,i)=>c.onclick=()=>gunPage(i));gunPage(1);
$('q').innerHTML=QUALITY.map(q=>`<button>${q.name}</button>`).join(' ');
function setQuality(k){settings.quality=k;saveSettings();[...$('q').children].forEach((c,i)=>c.classList.toggle('on',i===k));$('p_q').textContent='GRAPHISMES : '+Q().name;const n=Q().shadow;gl.shadowMap.enabled=n>0;sun.castShadow=n>0;if(n){sun.shadow.mapSize.set(n,n);sun.shadow.map?.dispose();sun.shadow.map=null}scene.traverse(o=>{if(o.material)o.material.needsUpdate=true});resize()}
[...$('q').children].forEach((c,i)=>c.onclick=()=>setQuality(i));$('p_q').onclick=()=>setQuality((settings.quality+1)%3);
$('volume').value=settings.sound;$('volume').oninput=e=>{settings.sound=+e.target.value;setVolume();saveSettings()};
$('look').value=settings.look;$('look').oninput=e=>{settings.look=+e.target.value;saveSettings()};
const invertLabel=()=>{$('invert').textContent=settings.invert?'OUI':'NON'};invertLabel();$('invert').onclick=()=>{settings.invert=!settings.invert;saveSettings();invertLabel()};
$('help').innerHTML=touchDevice?'Pouce gauche : bouger (pousse loin pour courir). Pouce droit : viser. Touche la mini-map pour voir la ville.':
 'ZQSD bouger · Souris viser · Clic tirer · Clic droit viser · Maj courir · Espace sauter / parachute · C accroupi / glisser<br>R recharger · E ramasser · F plaque · Molette changer d\'arme · B shop · M carte · Échap pause';
function pause(){if(!running)return;running=false;closeShop(true);fingers.clear();keys.clear();mouse=0;show('pause',1);document.exitPointerLock?.()}
window.czPause=()=>{if(running){pause();return true}return false};
function resume(){show('pause',0);running=true;clock=performance.now();if(!touchDevice)lock()}
$('resume').onclick=resume;
function begin(seed=(Math.random()*1e9)|0){
  openAudio();G.Start(match.size,seed);match.names={};feed=[];notes=[];mapOpen=false;tapped=0;hurt=0;lookX=lookY=0;view.gun=-1;tracers.forEach(t=>t.life=0);last=null;ended=false;first=true;
  if(!stage3.visible)scene.visible=true;menuOn=false;show('ui',0);show('end',0);show('pause',0);running=true;clock=performance.now();if(!touchDevice)lock();else document.documentElement.requestFullscreen?.().then(()=>screen.orientation?.lock?.('landscape').catch(()=>{}),()=>{})}
function toMenu(){running=false;menuOn=true;show('ui',1,'block');show('end',0);show('pause',0);pen.setTransform(1,0,0,1,0,0);pen.clearRect(0,0,hud.width,hud.height);if(wind)wind.gain.value=0;document.exitPointerLock?.()}
$('start').onclick=()=>begin();$('again').onclick=()=>begin();$('home').onclick=toMenu;$('quit').onclick=toMenu;
const ITEMS=[['Ramener ton pote','Il saute à nouveau en parachute'],['Plaque de gilet','+50 de protection'],['Munitions','Refait le plein de tes armes'],['Radar','Montre les ennemis sur la carte']];
function drawShop(){const s=last;$('cash').textContent='$ '+s[46];$('items').innerHTML='';ITEMS.forEach((t,i)=>{const b=document.createElement('button');b.innerHTML=`<div>${usingTouch?'':i+1+'. '}${t[0]}<span>${t[1]}</span></div><em>$ ${PRICES[i]}</em>`;b.disabled=s[46]<PRICES[i]||(i===0&&!s[50]);b.onclick=()=>{if(G.Buy(i)){beep(700,.09,.2,'triangle',1400);s[46]-=PRICES[i];drawShop()}else beep(200,.1,.2,'square')};$('items').append(b)})}
function openShop(){if(!last?.[49]||last[15]!==3)return;shopOpen=true;keys.clear();mouse=0;fingers.clear();drawShop();show('shop',1);document.exitPointerLock?.()}
function closeShop(quiet){if(!shopOpen)return;shopOpen=false;show('shop',0);if(!quiet&&!touchDevice)lock()}
$('close').onclick=()=>closeShop();

// ---------- Menu picture: our soldier in the dark, or the chosen weapon ----------
const stage3=new T.Scene;stage3.background=new T.Color(0x0b0c0d);stage3.fog=new T.Fog(0x0b0c0d,4,11);
const stageCamera=new T.PerspectiveCamera(30,2,.05,30);
{const k=new T.SpotLight(0xfff0dc,130,0,.6,.7);k.position.set(2.4,3.4,2.6);k.target.position.set(0,1.1,0);const r=new T.DirectionalLight(0x9cc4ff,3.2);r.position.set(-3,2.6,-3);const f=new T.HemisphereLight(0x8a97a5,0x2a2522,1.7);stage3.add(k,k.target,r,f);
 const g=new T.Mesh(new T.CircleGeometry(9,40).rotateX(-Math.PI/2),new T.MeshStandardMaterial({color:0x24272a,roughness:.85}));stage3.add(g)}
const hero=new Soldier(false);stage3.add(hero.root);hero.root.visible=true;hero.mesh.castShadow=hero.gun.castShadow=false;
const showGun=new T.Group,showGunMesh=new T.Mesh(GUNS[1].geometry,GUNS[1].material);showGun.add(showGunMesh);stage3.add(showGun);
function drawMenu(now,dt){
  const guns=screenPage==='guns';hero.root.visible=!guns;showGun.visible=guns;stageCamera.aspect=W/H;
  if(guns){const g=GUNS[shownGun];showGunMesh.geometry=g.geometry;showGunMesh.material=g.material;const b=g.geometry.boundingBox,l=b.max.z-b.min.z;b.getCenter(showGunMesh.position).negate();showGun.position.set(.12,1.36,0);showGun.rotation.set(.12,Math.PI/2+Math.sin(now/2600)*.55,0);stageCamera.position.set(.12,1.45,Math.max(1.1,l*2.3));stageCamera.lookAt(.05,1.31,0)}
  else{hero.pose({vx:0,vz:0,crouch:0,pitch:-.18+Math.sin(now/1700)*.015,armed:true,gun:1,air:false,sky:0},dt);hero.gun.geometry=GUNS[1].geometry;hero.root.rotation.y=Math.PI+.38+Math.sin(now/5200)*.08;stageCamera.position.set(0,1.2,4.1);stageCamera.lookAt(0,.98,0)}
  stageCamera.updateProjectionMatrix();gl.setClearColor(0,1);gl.clear();gl.render(stage3,stageCamera)}

// ---------- Things seen in the world ----------
const tracers=Array.from({length:30},()=>{const t=new T.Mesh(new T.BoxGeometry(.018,.018,1),new T.MeshBasicMaterial({color:0xffe2a8,transparent:true,blending:T.AdditiveBlending,depthWrite:false}));t.visible=false;t.life=0;t.frustumCulled=false;scene.add(t);return t});
const puffPicture=(()=>{const c=document.createElement('canvas');c.width=c.height=64;const p=c.getContext('2d'),g=p.createRadialGradient(32,32,2,32,32,31);g.addColorStop(0,'#fff');g.addColorStop(1,'#fff0');p.fillStyle=g;p.fillRect(0,0,64,64);return new T.CanvasTexture(c)})();
const puffs=Array.from({length:40},()=>{const p=new T.Sprite(new T.SpriteMaterial({map:puffPicture,transparent:true,depthWrite:false}));p.visible=false;p.life=0;p.v=v3();scene.add(p);return p});let puffAt=0;
function puff(at,color,size,up){const p=puffs[puffAt++%puffs.length];p.position.copy(at);p.material.color.setHex(color);p.life=1;p.size=size;p.v.set((Math.random()-.5)*.8,up,(Math.random()-.5)*.8);p.visible=true}
const flashes=Array.from({length:8},()=>{const p=new T.Sprite(new T.SpriteMaterial({map:flashPicture,transparent:true,depthWrite:false,blending:T.AdditiveBlending}));p.visible=false;p.life=0;scene.add(p);return p});let flashAt=0;
const lootMeshes=[];
{const caisse=await model('munitions'),plate=new T.BoxGeometry(.28,.34,.05),cash=new T.BoxGeometry(.26,.10,.14);
 const kinds=GUNS.map(g=>[g.far,g.farMaterial]);kinds.push([caisse.geometry,new T.MeshLambertMaterial({map:caisse.map})],[plate,new T.MeshLambertMaterial({color:0x2f5f8f})],[cash,new T.MeshLambertMaterial({color:0x4f8f45})]);
 for(const [g,m] of kinds){const o=new T.InstancedMesh(g,m,40);o.count=0;o.frustumCulled=false;o.castShadow=true;scene.add(o);lootMeshes.push(o)}}
const halo=new T.InstancedMesh(new T.RingGeometry(.34,.40,24).rotateX(-Math.PI/2),new T.MeshBasicMaterial({color:0xffffff,transparent:true,opacity:.75,depthWrite:false,polygonOffset:true,polygonOffsetFactor:-2}),120);halo.count=0;halo.frustumCulled=false;scene.add(halo);
const HALO=[0xffffff,0xffffff,0xffffff,0xffffff,0xffffff,0xe0ae3a,0xb9a06a,0x6db7ff,0x7ed957].map(c=>new T.Color(c));
const wall=new T.Mesh(new T.CylinderGeometry(1,1,1,96,1,true),new T.ShaderMaterial({transparent:true,side:T.DoubleSide,depthWrite:false,fog:false,uniforms:{t:{value:0},r:{value:100}},
  vertexShader:'varying vec2 u;varying float h;varying float far;void main(){u=uv;h=position.y+.5;vec4 p=modelViewMatrix*vec4(position,1.);far=length(p.xyz);gl_Position=projectionMatrix*p;}',
  fragmentShader:`varying vec2 u;varying float h;varying float far;uniform float t,r;void main(){
    float a=u.x*r*.045,w=.5+.5*sin(a+t*.35+sin(h*9.-t*.5)*.8),k=pow(1.-h,2.2),close=smoothstep(140.,10.,far);
    float grid=close*(smoothstep(.96,1.,sin(u.x*r*1.57)*.5+.5)+smoothstep(.96,1.,sin(h*125.*1.57-t)*.5+.5))*.3;
    gl_FragColor=vec4(mix(vec3(1.,.22,.05),vec3(1.,.50,.18),w),(.20+.14*w+grid)*k+.5*smoothstep(.012,0.,h));}`}));
wall.frustumCulled=false;scene.add(wall);

// ---------- One picture ----------
const track=Array.from({length:60},()=>({x:0,z:0,vx:0,vz:0,shot:-9}));let first=true,ended=false,stepAt=0,lotClock=0,shadowClock=0,wasReloading=0,lastSwap=0,myStage=-1;
const rad=Math.PI/180;
function drawActors(s,dt,now){
  const n=s[64],list=[];let chute=0;
  for(let i=0;i<n;i++){const j=65+i*12,t=track[i],x=s[j],z=s[j+2],stage=s[j+5];
    if(first||Math.hypot(x-t.x,z-t.z)>12){t.vx=t.vz=0}else if(dt>.001){const k=Math.min(1,dt*12);t.vx+=((x-t.x)/dt-t.vx)*k;t.vz+=((z-t.z)/dt-t.vz)*k}
    t.x=x;t.z=z;if(i===s[16]||stage===0||stage===4||stage===6)continue;
    // Duels are hidden from those still outside, and the other way round.
    const d=Math.hypot(x-s[0],s[j+1]-s[1],z-s[2]);V.set(x,s[j+1]+1,-z).project(camera);
    list.push({i,j,d,seen:d<Q().far+150&&(d<6||(V.z<1&&Math.abs(V.x)<1.3&&Math.abs(V.y)<1.6))})}
  list.sort((a,b)=>a.d-b.d);let a=0,b=0;
  for(const o of list){if(!o.seen)continue;const {i,j}=o,near=o.d<26&&a<nearPool.length,m=near?nearPool[a]:farPool[b];if(!m)break;near?a++:b++;
    const t=track[i],yaw=-s[j+3]*rad,c=Math.cos(yaw),q=Math.sin(yaw),vx=t.vx,vz=-t.vz,stage=s[j+5],sky=stage===1?1:stage===2?2:0,speed=Math.hypot(vx,vz);
    m.root.visible=true;m.root.position.set(s[j],s[j+1],-s[j+2]);m.root.rotation.set(stage===1?-1.15:0,yaw,0);if(m.who!==i){m.who=i;m.phase=i}
    if(t.shot===now)m.kick=1;
    m.pose({vx:sky?0:vx*c-vz*q,vz:sky?0:vx*q+vz*c,crouch:Math.max(0,Math.min(1,(1.8-s[j+7])/.6)),pitch:-s[j+4]*rad,sky,air:s[j+10]===1||s[j+10]===3,armed:!sky&&s[j+8]>=0,gun:s[j+8],aim:s[j+9]&2,reload:s[j+9]&1?.5+.4*Math.sin(now/190):0,sprint:speed>5.8&&!(s[j+9]&2)&&now-t.shot>500&&!sky},dt);
    if(stage===2&&chutes[chute]){const h=chutes[chute++];h.visible=true;h.position.copy(m.root.position).y+=1.3;h.rotation.set(0,yaw,Math.sin(now/900+i)*.05)}
    // Steps heard around.
    if(!sky&&o.d<22&&speed>2.5&&Math.floor(m.phase/Math.PI)!==m.stepped){m.stepped=Math.floor(m.phase/Math.PI);play('pas'+(m.stepped&3),.30*(1-o.d/22),m.root.position)}}
  for(let k=a;k<nearPool.length;k++)nearPool[k].root.visible=false;for(let k=b;k<farPool.length;k++)farPool[k].root.visible=false;
  if(s[15]===2&&chutes[chute]){const h=chutes[chute++];h.visible=true;h.position.set(s[0],s[1]-.2,-s[2]);h.rotation.set(0,-s[3]*rad,Math.sin(now/900)*.04)}
  for(;chute<chutes.length;chute++)chutes[chute].visible=false}

function drawWorld(s,dt,now){
  const stage=s[15],sky=stage<=2,x=s[0],y=s[1],z=s[2];
  let ex=x,ey=y,ez=-z;const yaw=-s[3]*rad,pitch=-s[4]*rad;
  if(stage===0){ // From behind the plane.
    ex=s[40]-Math.sin(s[3]*rad)*34;ez=-(s[42]-Math.cos(s[3]*rad)*34);ey=s[41]+13}
  camera.position.set(ex,ey,ez);camera.rotation.set(pitch,yaw,view.kick*.004*Math.sin(now));
  const kind=s[11],fov=75+(s[19]-75)*s[5]*(kind===5&&s[5]<.6?.4:1);
  // Wide screens: the field of view is given sideways for 16:9.
  const f=2*Math.atan(Math.tan(fov*rad/2)*.86)/rad;if(Math.abs(camera.fov-f)>.02){camera.fov=f;camera.updateProjectionMatrix()}
  const up=s[61],near=stage<3&&up>70?3:stage<3&&up>25?.8:.06;if(camera.near!==near){camera.near=near;camera.updateProjectionMatrix()}
  camera.updateMatrixWorld();
  const high=stage<3&&up>45,farFog=high?2100:Q().far*2.3;WIND.value=now/1000;sea.material.uniforms.t.value=now/1000;sea.visible=stage!==5;const under=stage===5;sun.intensity=under?1.1:3.3;ambient.intensity=under?3.4:2.15;scene.fog.far+=(farFog-scene.fog.far)*Math.min(1,dt*1.5);scene.fog.near=scene.fog.far*.10;
  sky3(ex,ey,ez);
  const [px,pz]=[stage===0?s[40]:x,stage===0?s[42]:z];
  lotClock-=dt;if(lotClock<=0||first){lotClock=.07;if(up<130||first)updateLots(px,pz,first||Math.hypot(px-lotAt.x,pz-lotAt.z)>40);lotAt.x=px;lotAt.z=pz}
  propClock-=dt;if(propClock<=0||first){propClock=.35;updateProps(px,y,pz);updateDetails(px,y,pz);updatePlants(px,pz,up>40)}
  if(!first&&Math.hypot(px-tuftAt.x,pz-tuftAt.z)<2.2){}else if(up<40||first){tuftAt.x=px;tuftAt.z=pz;updateGrass(px,pz)}
  drawActors(s,dt,now);
  plane.visible=s[45]<1;plane.position.set(s[40],s[41],-s[42]);plane.rotation.y=-Math.atan2(s[43],s[44]);

  // Shots
  const n=s[64];let i=65+n*12;const shots=s[i++];shotsHeard=0;const heard=new Set;
  for(let k=0;k<shots;k++,i+=6){const who=s[i],gk=s[i+1],me=who===s[16],end=t3.set(s[i+2],s[i+3],-s[i+4]).clone(),j=65+who*12;let from;
    if(me){from=hands.localToWorld(v3(0,GUNS[gk].muzzle[1],-GUNS[gk].muzzle[0]));}
    else{const a=-s[j+3]*rad;from=v3(s[j]-Math.sin(a)*.8+Math.cos(a)*.1,s[j+1]+s[j+7]*.8,-s[j+2]-Math.cos(a)*.8)}
    if(!heard.has(who)){heard.add(who);track[who].shot=now;gunSound(gk,me,from);if(me){view.kick=1;if(gk===4||gk===5)setTimeout(()=>play('pompe',.35),380)}
      else if(from.distanceTo(camera.position)<160){const f=flashes[flashAt++%8];f.position.copy(from);f.life=.05;f.visible=true;f.scale.setScalar(.7);f.material.rotation=now}}
    if(from.distanceTo(camera.position)>260)continue;
    const l=from.distanceTo(end),t=tracers.find(t=>t.life<=0);if(t&&l>3&&(k%2===0||!me)){t.a=from;t.b=end;t.life=1;t.speed=Math.max(5,420/l);t.visible=true}
    if(end.distanceTo(camera.position)<90){if(s[i+5])puff(end,0x7a1410,.22,.3);else if(l<340){puff(end,0xb9ae9d,.34,.7);puff(end,0xffd9a0,.10,1.6)}}}
  for(const t of tracers)if(t.life>0){const p=1-t.life;t1.lerpVectors(t.a,t.b,p);const len=Math.min(6,t.a.distanceTo(t.b)*.5);t.position.copy(t1);t.lookAt(t.b);t.scale.set(1,1,len);t.material.opacity=.75;t.life-=dt*t.speed;t.visible=t.life>0}
  for(const p of puffs)if(p.life>0){p.life-=dt*2.6;p.position.addScaledVector(p.v,dt);p.scale.setScalar(p.size*(1.9-p.life));p.material.opacity=Math.max(0,p.life)*.8;p.visible=p.life>0}
  for(const f of flashes)if(f.life>0){f.life-=dt;f.visible=f.life>0}

  // Loot
  const c=s[i++],count=lootMeshes.map(()=>0);let h=0;
  for(let k=0;k<c;k++,i+=4){const g=s[i+3],m=lootMeshes[g],q=count[g];if(q>=40)continue;count[g]++;const a=now/1400+s[i];
    QT.setFromEuler(E3.set(0,a,g<6?.0:0));m.setMatrixAt(q,M4.compose(AT.set(s[i],s[i+1]+(g<6?.42:.28)+Math.sin(now/600+s[i])*.03,-s[i+2]),QT,g<6?ONE:ONE));
    if(h<120){QT.identity();halo.setMatrixAt(h,M4.compose(AT.set(s[i],s[i+1]+.03,-s[i+2]),QT,ONE));halo.setColorAt(h++,HALO[g])}}
  lootMeshes.forEach((m,k)=>{m.count=count[k];m.visible=count[k]>0;m.instanceMatrix.needsUpdate=true});halo.count=h;halo.visible=h>0;halo.instanceMatrix.needsUpdate=true;if(halo.instanceColor)halo.instanceColor.needsUpdate=true;

  wall.visible=s[30]>.5&&stage!==5&&s[35]>=0;wall.position.set(s[28],60,-s[29]);wall.scale.set(s[30],125,s[30]);wall.material.uniforms.t.value=now/700;wall.material.uniforms.r.value=s[30]*6.28;

  // The sun follows the player; its shadow map moves by whole texels, so edges do not crawl.
  if(Q().shadow){shadowClock-=dt;const r=high?0:Math.min(75,Q().near*.55);sun.castShadow=r>0;
    if(r>0){const cam=sun.shadow.camera;if(cam.right!==r){cam.left=cam.bottom=-r;cam.right=cam.top=r;cam.updateProjectionMatrix()}
      const st=2*r/Q().shadow*8;t1.set(-Math.sin(yaw),0,-Math.cos(yaw)).multiplyScalar(r*.55).add(camera.position);t1.x=Math.round(t1.x/st)*st;t1.y=Math.round(t1.y/st)*st;t1.z=Math.round(t1.z/st)*st;sun.target.position.copy(t1);sun.position.copy(t1).addScaledVector(SUN,130);
      if(shadowClock<=0){shadowClock=settings.quality>1?0:.045;gl.shadowMap.needsUpdate=true}}}
  else{sun.target.position.copy(camera.position);sun.position.copy(camera.position).addScaledVector(SUN,130)}

  const fights=(s[15]===3||s[15]===5||s[16]!==0)&&s[65+s[16]*12+5]!==1&&s[65+s[16]*12+5]!==2,scope=kind===5&&s[5]>.75;
  hands.visible=fights&&kind>=0&&!scope&&!s[51];if(hands.visible)drawHands(s,dt,now);else view.gun=-1;
  view.sway.x+=((-lookMove[0]*.004)-view.sway.x)*Math.min(1,dt*9);view.sway.y+=((lookMove[1]*.004)-view.sway.y)*Math.min(1,dt*9);
  gl.setClearColor(HAZE,1);gl.clear();camera.layers.set(0);gl.render(scene,camera);
  // The weapon is drawn after everything else, so it never sinks into a wall.
  if(hands.visible){gl.clearDepth();camera.layers.set(1);const fv=camera.fov,shadows=gl.shadowMap.needsUpdate;gl.shadowMap.needsUpdate=false;camera.fov=50;camera.updateProjectionMatrix();gl.render(scene,camera);camera.fov=fv;camera.updateProjectionMatrix();camera.layers.set(0)}
  first=false}
const E3=new T.Euler,lotAt={x:0,z:0},tuftAt={x:0,z:0},lookMove=[0,0];let propClock=0;
const sky3=(x,y,z)=>sky.position.set(x,y*.9,z);

function noises(s,dt,now){
  const stage=s[15];if(wind){const v=stage===0?.10:stage===1?.32:stage===2?.12:.012;wind.gain.value+=(v-wind.gain.value)*Math.min(1,dt*2);windTone.frequency.value=stage===0?160:stage===1?900:420}
  if(s[20]>0){mark=now;markKind=s[20];if(s[20]===4)beep(1300,.16,.22,'triangle',500);else beep(s[20]===3?2300:s[20]===2?1100:1700,.05,.14,'square')}
  if(s[21]>0){hurt=Math.min(1,hurt+s[21]/45);hurtAt=now;hurtAngle=Math.atan2(s[22]-s[0],s[23]-s[2]);beep(120,.12,.35,'triangle',60)}hurt=Math.max(0,hurt-dt*.9);
  if(s[10]>0&&!wasReloading)play(s[11]===0?'recharge0':'recharge',.5);wasReloading=s[10]>0;
  if(s[13]>0&&!lastSwap)play('pompe',.18,null,1.5);lastSwap=s[13]>0;
  if((stage===3||stage===5)&&s[18]===0&&s[17]>2.2){stepAt+=s[17]*dt;if(stepAt>2.05){stepAt=0;play((Math.abs(s[1]-s[62]*.9)<1&&onGrass(s[0],s[2])?'herbe':'pas')+(Math.random()*(onGrass(s[0],s[2])?2:4)|0),.16+s[17]*.02)}}
  if(stage!==myStage){if(stage===2)play('herbe0',.7,null,.45);if(stage===3&&myStage===2)play('pas0',.8,null,.7);if(stage===5)beep(440,.4,.2,'triangle',880);if(stage>3)closeShop(true);myStage=stage;view.gun=-1}
  if(shopOpen&&!s[49])closeShop()}
const onGrass=(x,z)=>grassAt(x,z)>0;

function tick(dt,now){
  let b=mouse|tapped;for(const k of keys)b|=CODES[k]||0;if(shopOpen)b=0;
  const x=(keys.has('KeyD')||keys.has('ArrowRight'))-(keys.has('KeyA')||keys.has('ArrowLeft')),y=(keys.has('KeyW')||keys.has('ArrowUp'))-(keys.has('KeyS')||keys.has('ArrowDown'));
  const input=[dt,b,x,y,lookX,lookY,W/H];if(!shopOpen)for(const [id,p] of fingers)input.push(id%1e9,p[0],p[1]);
  const y0=last?.[3]??0,p0=last?.[4]??0;lookX=lookY=0;const s=G.Frame(input);if(dt>0)tapped=0;
  lookMove[0]=((s[3]-y0+540)%360-180)/Math.max(dt,.008)*.02;lookMove[1]=(s[4]-p0)/Math.max(dt,.008)*.02;if(window.cz?.fake)for(const k in cz.fake)s[k]=cz.fake[k];last=s;
  const news=G.News();if(news)for(const l of news.trim().split('\n')){const v=l.split('|');if(v[0]==='K')feed.push({a:v[1],b:v[3],gun:v[2]==='z'?-1:parseInt(v[2]),head:v[2].endsWith('h'),at:now});else notes.push({t:v[1],at:now})}
  return s}
function frame(now){
  requestAnimationFrame(frame);const dt=Math.min(Math.max(0,(now-clock)/1000),.25);clock=now;fps+=(1/Math.max(dt,.001)-fps)*.05;
  if(menuOn){drawMenu(now,dt);return}if(!running)return;
  const s=tick(dt,now);noises(s,dt,now);drawWorld(s,dt,now);drawHud(s,now);
  if(s[51]&&!ended){ended=true;show('end',1);document.exitPointerLock?.()}}
function resize(){
  W=innerWidth;H=innerHeight;U=H/100;gl.setPixelRatio(Math.min(devicePixelRatio,2)*(touchDevice?[.5,.72,1][settings.quality]:[.7,1,1][settings.quality]));gl.setSize(W,H,false);
  scale=Math.min(devicePixelRatio,2);hud.width=W*scale;hud.height=H*scale;camera.aspect=W/H;camera.updateProjectionMatrix();safeLeft=touchDevice?W*.03:0}
addEventListener('resize',resize);
await step('Prêt',100);setQuality(settings.quality);openPage('play');show('loading',0);show('ui',1,'block');requestAnimationFrame(frame);
window.cz={heightAt,look:(x,y)=>{lookX+=x;lookY+=y},press:b=>{tapped|=b},hold:b=>{mouse=b},key:(k,on)=>on?keys.add(k):keys.delete(k),G,T,gl,scene,camera,GUNS,updateLots,nearPool,begin,toMenu,openPage,gunPage,match,view,state:()=>last,fps:()=>fps,hands,arms,settings,setQuality,frame:dt=>{const n=clock+dt*1000;clock=n;const s=tick(dt,n);return s},ready:true};
