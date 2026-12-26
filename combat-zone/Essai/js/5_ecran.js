// ---------- Head-up display ----------
const hud=$('hud'),pen=hud.getContext('2d');
let W=1,H=1,scale=1,U=1;
const FONT='"Roboto Condensed","Arial Narrow",system-ui,Roboto,sans-serif';
const GOLD='#e0ae3a',GREEN='#7ed957',RED='#ff4a3a',BLUE='#6db7ff',ZONE='#ff7a3a';
const text=(t,x,y,size,color='#fff',align='center',weight=700)=>{pen.font=`${weight} ${size}px ${FONT}`;pen.textAlign=align;pen.fillStyle='#0009';pen.fillText(t,x+1.2,y+1.2);pen.fillStyle=color;pen.fillText(t,x,y)};
const rect=(x,y,w,h,c)=>{pen.fillStyle=c;pen.fillRect(x,y,w,h)};
const disc=(x,y,r,c,line)=>{pen.beginPath();pen.arc(x,y,r,0,7);if(c){pen.fillStyle=c;pen.fill()}if(line){pen.strokeStyle=line;pen.stroke()}};
const time=t=>{t=Math.max(0,Math.ceil(t));return Math.floor(t/60)+':'+String(t%60).padStart(2,'0')};

// White silhouettes of the weapons, taken from the real models.
const ICONS=await (async()=>{
  const w=320,h=128,target=new T.WebGLRenderTarget(w,h),s=new T.Scene,cam=new T.OrthographicCamera(-1,1,1,-1,.1,10),m=new T.Mesh(GUNS[0].geometry,new T.MeshBasicMaterial({color:0xffffff}));s.add(m);
  const data=new Uint8Array(w*h*4),out=[];
  for(const g of GUNS){m.geometry=g.geometry;g.geometry.computeBoundingBox();const b=g.geometry.boundingBox,c=b.getCenter(v3()),half=Math.max((b.max.z-b.min.z)/2,(b.max.y-b.min.y)/2*w/h)*1.03;
    cam.left=-half;cam.right=half;cam.top=half*h/w;cam.bottom=-half*h/w;cam.updateProjectionMatrix();cam.position.set(3,c.y,c.z);cam.lookAt(0,c.y,c.z);
    gl.setRenderTarget(target);gl.setClearColor(0,0);gl.clear();gl.render(s,cam);gl.readRenderTargetPixels(target,0,0,w,h,data);
    const k=document.createElement('canvas');k.width=w;k.height=h;const p=k.getContext('2d'),im=p.createImageData(w,h);
    for(let y=0;y<h;y++)for(let x=0;x<w;x++){const i=(y*w+x)*4,a=((h-1-y)*w+x)*4;im.data[i]=im.data[i+1]=im.data[i+2]=255;im.data[i+3]=data[a+3]}
    p.putImageData(im,0,0);out.push(k)}
  gl.setRenderTarget(null);target.dispose();return out})();
const gunIcon=(k,x,y,w,alpha=1)=>{if(k<0)return;pen.globalAlpha=alpha;pen.drawImage(ICONS[k],x,y,w,w*.4);pen.globalAlpha=1};

/** Small white drawings on the round touch buttons. */
function icon(name,x,y,r){
  pen.save();pen.translate(x,y);pen.scale(r,r);pen.strokeStyle=pen.fillStyle='#fff';pen.lineWidth=.1;pen.lineCap=pen.lineJoin='round';const line=(...p)=>{pen.beginPath();pen.moveTo(p[0],p[1]);for(let i=2;i<p.length;i+=2)pen.lineTo(p[i],p[i+1]);pen.stroke()};
  if(name==='fire'){pen.rotate(.7);for(const d of[-.26,0,.26]){pen.beginPath();pen.moveTo(d-.09,.34);pen.lineTo(d-.09,-.12);pen.quadraticCurveTo(d,-.5,d+.09,-.12);pen.lineTo(d+.09,.34);pen.fill()}}
  if(name==='aim'){pen.beginPath();pen.arc(0,0,.38,0,7);pen.stroke();line(-.6,0,-.2,0);line(.2,0,.6,0);line(0,-.6,0,-.2);line(0,.2,0,.6)}
  if(name==='jump'){line(-.36,.02,0,-.34,.36,.02);line(-.36,.38,0,.02,.36,.38)}
  if(name==='crouch'){line(-.36,-.02,0,.34,.36,-.02);line(-.36,-.38,0,-.02,.36,-.38)}
  if(name==='reload'){pen.beginPath();pen.arc(0,0,.4,.5,5.6);pen.stroke();line(.34,-.56,.33,-.22,-.0,-.24)}
  if(name==='use'){line(-.3,.05,-.3,.3,.3,.3,.3,.05);line(0,-.45,0,.08);line(-.2,-.12,0,.1,.2,-.12)}
  if(name==='plate'){pen.beginPath();pen.moveTo(0,-.45);pen.lineTo(.36,-.28);pen.lineTo(.32,.16);pen.lineTo(0,.46);pen.lineTo(-.32,.16);pen.lineTo(-.36,-.28);pen.closePath();pen.stroke();line(-.14,0,.14,0);line(0,-.14,0,.14)}
  if(name==='swap'){line(-.4,-.16,.38,-.16,.2,-.34);line(.4,.18,-.38,.18,-.2,.36)}
  pen.restore()}

const pauseRect=()=>{const [x,,r]=mapPlace();return[x+r+U*2.5,U*2.5,U*8,U*7]},mapPlace=()=>{const r=15*U,x=Math.max(U*2,safeLeft)+r;return[x,r+2*U,r]};
let safeLeft=0,feed=[],notes=[],mapOpen=false,hurt=0,hurtAngle=0,hurtAt=-9999,mark=0,markKind=0,hits=[];
const V=new T.Vector3;

function mapMarks(s,X,Y,k,u,big){ // k: pixels per metre.
  const ring=(x,z,r,c,w,dash)=>{pen.beginPath();pen.arc(X(x),Y(z),r*k,0,7);pen.strokeStyle=c;pen.lineWidth=w;pen.setLineDash(dash??[]);pen.stroke();pen.setLineDash([])};
  if(s[35]>=0){ring(s[31],s[32],s[33],'#fff',.3*u);ring(s[28],s[29],s[30],ZONE,.45*u)}
  for(const p of SHOPS){disc(X(p.x),Y(p.z),(big?1.25:1.1)*u,'#1c2a16',GREEN);text('$',X(p.x),Y(p.z),(big?1.9:1.6)*u,GREEN)}
  if(big)for(const p of PLACES)text(p.name.toUpperCase(),X(p.x),Y(p.z)-2*u,2.2*u,'#fff');
  if(s[15]===0||s[45]<1){pen.save();pen.translate(X(s[40]),Y(s[42]));pen.rotate(Math.atan2(s[43],s[44]));pen.fillStyle='#fff';pen.beginPath();pen.moveTo(0,-2*u);pen.lineTo(1.8*u,1.2*u);pen.lineTo(0,.5*u);pen.lineTo(-1.8*u,1.2*u);pen.fill();pen.restore()}
  const n=s[64];for(let i=1;i<n;i++){const j=65+i*12,stage=s[j+5];if(stage<1||stage>3)continue;const mate=s[j+6]===s[71]&&match.size>1,seen=s[j+9]&4;if(!mate&&!seen)continue;disc(X(s[j]),Y(s[j+2]),(mate?1:.9)*u,mate?BLUE:RED)}}
function mapArrow(x,y,yaw,u){pen.save();pen.translate(x,y);pen.rotate(yaw*Math.PI/180);pen.fillStyle='#fff';pen.strokeStyle='#0009';pen.lineWidth=.2*u;pen.beginPath();pen.moveTo(0,-1.5*u);pen.lineTo(1.05*u,1.2*u);pen.lineTo(0,.6*u);pen.lineTo(-1.05*u,1.2*u);pen.closePath();pen.fill();pen.stroke();pen.restore()}
function drawMini(s){
  const [cx,cy,r]=mapPlace(),span=s[15]===0||s[61]>40?260:130,k=r/span*2/2,size=MAPSPAN*k;
  pen.save();pen.beginPath();pen.arc(cx,cy,r,0,7);pen.clip();rect(cx-r,cy-r,2*r,2*r,'#30352c');
  pen.translate(cx,cy);pen.rotate(-s[3]*Math.PI/180);pen.globalAlpha=.92;pen.drawImage(mapPicture,-size/2-s[0]*k,-size/2+s[2]*k,size,size);pen.globalAlpha=1;
  mapMarks(s,x=>(x-s[0])*k,z=>(s[2]-z)*k,k,U,false);pen.restore();
  pen.lineWidth=.3*U;disc(cx,cy,r,null,'#ffffff70');mapArrow(cx,cy,0,U);
  const a=-s[3]*Math.PI/180;text('N',cx+Math.sin(a)*(r-1.6*U),cy-Math.cos(a)*(r-1.6*U),2.1*U,GOLD)}
const bigRect=()=>{const s=H*.9;return[W/2-s/2,H*.05,s]};
function drawBig(s){const [a,b,z]=bigRect(),k=z/MAPSPAN;rect(0,0,W,H,'#08090ab8');pen.save();pen.beginPath();pen.rect(a,b,z,z);pen.clip();pen.drawImage(mapPicture,a,b,z,z);
  const X=x=>a+z/2+x*k,Y=q=>b+z/2-q*k;mapMarks(s,X,Y,k,U,true);if(s[15]!==5)mapArrow(X(s[0]),Y(s[2]),s[3],U*1.2);pen.restore();pen.strokeStyle='#ffffff40';pen.lineWidth=1;pen.strokeRect(a,b,z,z)}

function crosshair(s,now){
  const kind=s[11],fights=s[15]===3||s[15]===5;if(!fights||kind<0||s[14]>0)return;
  const aim=s[5],x=W/2,y=H/2;
  if(kind===5&&aim>.75){ // Sniper sight.
    const r=H*.44;pen.beginPath();pen.rect(0,0,W,H);pen.moveTo(x+r,y);pen.arc(x,y,r,0,7,true);pen.fillStyle='#000';pen.fill();pen.strokeStyle='#000c';pen.lineWidth=.22*U;pen.beginPath();pen.moveTo(x-r,y);pen.lineTo(x+r,y);pen.moveTo(x,y-r);pen.lineTo(x,y+r);for(let i=-6;i<7;i++){pen.moveTo(x+i*5*U,y-.8*U);pen.lineTo(x+i*5*U,y+.8*U);pen.moveTo(x-.8*U,y+i*5*U);pen.lineTo(x+.8*U,y+i*5*U)}pen.stroke();pen.lineWidth=1.2*U;disc(x,y,r,null,'#000')}
  else if(aim<.7){const g=((kind===4?2.6:1)+s[17]*.22+view.kick*1.4)*U;pen.globalAlpha=1-aim;for(const [a,b] of[[1,0],[-1,0],[0,1],[0,-1]]){const w=a?1.5*U:.28*U,h=b?1.5*U:.28*U;rect(x+a*(g+.75*U)-w/2-1,y+b*(g+.75*U)-h/2-1,w+2,h+2,'#0007');rect(x+a*(g+.75*U)-w/2,y+b*(g+.75*U)-h/2,w,h,'#fff')}pen.globalAlpha=1}
  if(now-mark<190){pen.strokeStyle=markKind===4?RED:markKind===3?GOLD:markKind===2?BLUE:'#fff';pen.lineWidth=(markKind===4?.5:.35)*U;pen.beginPath();for(const [a,b] of[[1,1],[1,-1],[-1,1],[-1,-1]]){pen.moveTo(x+a*1.3*U,y+b*1.3*U);pen.lineTo(x+a*3*U,y+b*3*U)}pen.stroke()}}

function vitals(s){
  const x=usingTouch?W/2-20*U:3*U,y=H-(usingTouch?6.5:8)*U,w=40*U,hp=Math.max(0,s[6]);
  for(let i=0;i<3;i++){const f=Math.max(0,Math.min(1,(s[7]-i*50)/50));rect(x+i*(w/3),y-2.1*U,w/3-.5*U,1.3*U,'#0009');rect(x+i*(w/3),y-2.1*U,(w/3-.5*U)*f,1.3*U,BLUE)}
  rect(x,y,w-.5*U,2.2*U,'#0009');rect(x,y,(w-.5*U)*hp/100,2.2*U,hp>35?'#f1f3f3':RED);
  text(Math.ceil(hp),x+w+.8*U,y+1.1*U,2.8*U,'#fff','left');
  text(`$ ${s[46]}`,x,y-4.2*U,2.5*U,GREEN,'left');text(`PLAQUES ${s[47]}`,x+w-.5*U,y-4.2*U,2.3*U,s[47]>0?BLUE:'#fff9','right');
  if(s[14]>0)text('PLAQUE EN COURS…',W/2,H*.62,2.6*U,BLUE)}
function weapon(s){
  const x=W-3*U,y=usingTouch?3*U:H-13*U;if(s[11]<0){text('SANS ARME',x,y+4*U,2.6*U,'#fffb','right');return}
  gunIcon(s[11],x-21*U,y,21*U);const low=s[8]<=ARMS[s[11]].mag*.25;
  text(s[8],x-7.2*U,y+10.2*U,5.4*U,low?RED:'#fff','right');text('/ '+s[9],x-6.6*U,y+10.7*U,2.8*U,'#ffffffb0','left');text(ARMS[s[11]].name.toUpperCase(),x-14.5*U,y+10.7*U,2.1*U,'#ffffffb0','right');
  if(s[12]>=0)gunIcon(s[12],x-33*U,y+2*U,10*U,.5);
  if(s[10]>0){rect(W/2-8*U,H*.57,16*U,.7*U,'#0009');rect(W/2-8*U,H*.57,16*U*(1-s[10]),.7*U,'#fff');text('RECHARGE',W/2,H*.57-1.8*U,2*U)}
  else if(s[8]===0&&s[9]===0)text('PLUS DE BALLES',W/2,H*.58,2.6*U,RED)}

const press=(touch,key)=>usingTouch?touch:'['+key+']';
function messages(s,now){
  const stage=s[15],me=stage===3;
  if(stage===0){text('AVION EN APPROCHE',W/2,H*.24,3.4*U);text(press('Touche SAUTER','ESPACE')+' pour sauter',W/2,H*.30,2.8*U,GOLD)}
  else if(stage===1){text(Math.round(s[61])+' m',W/2,H*.24,4*U);text(press('Touche SAUTER','ESPACE')+' pour ouvrir le parachute',W/2,H*.30,2.4*U,GOLD)}
  else if(stage===2)text(Math.round(s[61])+' m',W/2,H*.24,3.4*U);
  if(me){
    const d=Math.hypot(s[0]-s[28],s[2]-s[29]);if(d>s[30]){text('HORS ZONE',W/2,H*.21,4*U,RED);text('Rentre vite : tu perds de la vie',W/2,H*.255,2.3*U)}
    if(s[59]>=0){const y=H*.655;gunIcon(s[59],W/2-9*U,y,8*U);text(press('Prendre','E')+' '+ARMS[s[59]].name,W/2+.5*U,y+1.7*U,2.5*U,'#fff','left')}
    else if(s[49])text(press('Prendre : ouvrir le shop','B')+(usingTouch?'':' ouvrir le shop'),W/2,H*.67,2.6*U,GREEN);
    if(s[48]>0)text('RADAR '+Math.ceil(s[48])+' s',W/2,H*.165,2.2*U,GREEN);
    if(s[50])text('Ton pote est mort : ramène-le au shop ($ '+PRICES[0]+')',W/2,H*.165,2.4*U,GOLD)}
  if(stage===5){
    text('DUEL',W/2,H*.10,4.4*U,GOLD);text(time(s[54]),W/2,H*.155,3*U);if(s[53]>0)text(Math.ceil(s[53]),W/2,H*.34,13*U,GOLD);else if(s[54]>43)text('FEU !',W/2,H*.34,8*U,RED);
    text('Gagne et tu reviens. Perds et c\'est fini.',W/2,H*.205,2.2*U,'#ffffffc0')}
  if(stage===4){rect(0,H*.40,W,H*.17,'#08090aa8');text(match.size>1?'TU ES MORT':'DUEL À VENIR',W/2,H*.455,5*U);text(match.size>1?'Ton pote peut te ramener au shop':'Tu passes dans un instant. En attente : '+s[56],W/2,H*.52,2.6*U,GOLD)}
  if(stage===6&&!s[51]){rect(0,H*.10,W,H*.12,'#08090a90');text('ÉLIMINÉ  ·  '+s[39]+'e',W/2,H*.14,4*U,RED);text('Tu regardes la partie',W/2,H*.19,2.2*U)}
  if(s[51]){const won=s[52]===s[71];rect(0,H*.28,W,H*.30,'#08090ab8');text(won?'VICTOIRE':'PARTIE TERMINÉE',W/2,H*.37,won?10*U:7*U,won?GOLD:'#fff');text(`${won?1:s[39]||'-'}${won||s[39]===1?'er':'e'} sur ${match.size>1?30:60}   ·   ${s[38]} élimination${s[38]>1?'s':''}`,W/2,H*.49,3.4*U)}}

function drawHud(s,now){
  pen.setTransform(scale,0,0,scale,0,0);pen.clearRect(0,0,W,H);pen.textBaseline='middle';pen.lineWidth=.25*U;
  crosshair(s,now);
  // Names of the places, floating over them while we are in the sky.
  if(s[15]<3&&s[61]>35){pen.letterSpacing=.35*U+'px';for(const p of PLACES){V.set(p.x,p.y+34,-p.z).project(camera);if(V.z>=1||Math.abs(V.x)>1.05||Math.abs(V.y)>.95)continue;const x=(V.x+1)/2*W,y=(1-V.y)/2*H,m=Math.hypot(p.x-s[0],p.z-s[2]);
    pen.globalAlpha=Math.max(.45,Math.min(1,1.25-m/900));text(p.name.toUpperCase(),x,y,2.5*U);text(Math.round(m)+' m',x,y+2.3*U,1.6*U,'#ffffffb0');rect(x-.1*U,y+3.6*U,.2*U,2.4*U,'#ffffff80');pen.globalAlpha=1}pen.letterSpacing='0px'}
  if(hurt>0){const g=pen.createRadialGradient(W/2,H/2,H*.34,W/2,H/2,W*.62);g.addColorStop(0,'#a000');g.addColorStop(1,`rgba(170,10,0,${hurt*.6})`);pen.fillStyle=g;pen.fillRect(0,0,W,H)}
  if(now-hurtAt<1100){const a=hurtAngle-s[3]*Math.PI/180;pen.strokeStyle=`rgba(255,60,40,${1-(now-hurtAt)/1100})`;pen.lineWidth=1.1*U;pen.beginPath();pen.arc(W/2,H/2,17*U,a-Math.PI/2-.28,a-Math.PI/2+.28);pen.stroke()}
  // Mates: name above the head.
  if(match.size>1)for(let i=1;i<s[64];i++){const j=65+i*12,st=s[j+5];if(s[j+6]!==s[71]||st<1||st>3||i===s[16])continue;V.set(s[j],s[j+1]+2.15,-s[j+2]).project(camera);if(V.z<1&&Math.abs(V.x)<1.1){const x=(V.x+1)/2*W,y=(1-V.y)/2*H,m=Math.round(Math.hypot(s[j]-s[0],s[j+2]-s[2]));text(match.names[i]??'POTE [BOT]',x,y,1.9*U,BLUE);if(m>12)text(m+' m',x,y+2*U,1.6*U,'#fffc')}}
  drawMini(s);const [mx,my,mr]=mapPlace(),ty=my+mr+2.6*U;
  text(`${s[36]}`,mx-8*U,ty,3*U,'#fff','right');text('EN VIE',mx-7.4*U,ty+.2*U,1.7*U,'#ffffffa0','left');text(`${s[38]}`,mx+5*U,ty,3*U,GOLD,'right');text('ÉLIM.',mx+5.6*U,ty+.2*U,1.7*U,'#ffffffa0','left');
  if(s[15]!==5)text(s[34]>0?'ZONE '+time(s[34]):'LA ZONE AVANCE',mx,ty+3.4*U,2.2*U,s[34]>0?'#fff':ZONE);
  text(Math.round(fps)+' i/s',mx-mr,ty+6.4*U,1.6*U,'#ffffff80','left');
  // Compass
  if(s[15]!==5&&!usingTouch||s[15]<3){const y=2.6*U;for(let a=0;a<360;a+=15){let d=((a-s[3])%360+540)%360-180;if(Math.abs(d)>48)continue;const x=W/2+d*U*.6,n={0:'N',45:'NE',90:'E',135:'SE',180:'S',225:'SO',270:'O',315:'NO'}[a];text(n??a,x,y,(n?2.5:1.6)*U,n?'#fff':'#ffffff90')}rect(W/2-.12*U,4.2*U,.24*U,1.2*U,GOLD)}
  const inPlay=s[15]===3||s[15]===5;if(inPlay||(s[15]>=4&&!s[51]&&s[16]!==0)){vitals(s);weapon(s)}
  messages(s,now);
  // Kill feed
  feed=feed.filter(f=>now-f.at<6500).slice(-5);feed.forEach((f,i)=>{let x=W-3*U;const y=(usingTouch?17:3.5)*U+i*3.5*U,z=2.05*U,w=t=>{pen.font=`700 ${z}px ${FONT}`;return pen.measureText(t).width};pen.globalAlpha=Math.min(1,(6500-(now-f.at))/800);
    const a=w(f.b);rect(x-a-(f.gun>=0?9*U:0)-w(f.a)-(f.gun<0?7*U:2*U),y-1.6*U,a+(f.gun>=0?9*U:0)+w(f.a)+(f.gun<0?8*U:3*U),3.2*U,'#0a0c0d99');text(f.b,x,y,z,f.b==='Toi'?RED:'#fff','right');x-=a+1*U;
    if(f.gun>=0){gunIcon(f.gun,x-7*U,y-1.4*U,7*U,f.head?1:.85);if(f.head)disc(x-.2*U,y-1*U,.45*U,GOLD);x-=8*U}else{text('ZONE',x,y,z*.85,ZONE,'right');x-=5*U}if(f.gun>=0)text(f.a,x,y,z,f.a==='Toi'?GOLD:'#fff','right');pen.globalAlpha=1});
  notes=notes.filter(f=>now-f.at<4200).slice(-2);notes.forEach((f,i)=>text(f.t,W/2,H*.755+i*3*U,2.1*U,'#fffc'));
  if(usingTouch)drawTouch(s);if(mapOpen)drawBig(s)}
function drawTouch(s){
  const fight=s[15]===3||s[15]===5,sky=s[15]<3;
  if(!s[51])for(const b of BUTTONS){if(!(fight||(sky&&b.label==='jump')))continue;if(b.label==='use'&&s[59]<0&&!s[49])continue;const x=W-b.right*H,y=b.top*H,on=s[27]&b.action;pen.lineWidth=.25*U;disc(x,y,b.r*H,on?'#ffffff66':b.label==='use'?'#5b9a3aa0':'#1a1d1f66','#ffffff66');icon(b.label,x,y,b.r*H)
    if(b.label==='plate')text(s[47],x+b.r*H*.7,y-b.r*H*.7,2.2*U,BLUE)}
  if(fight||s[15]===1||s[15]===2){if(s[24]){const x=s[25]*H,y=s[26]*H;disc(x,y,.12*H,'#1a1d1f44','#ffffff66');for(const p of fingers.values())if(p[0]<W/H*.45){const dx=p[0]-s[25],dy=p[1]-s[26],l=Math.hypot(dx,dy);if(l<.45){const k=Math.min(1,.12/Math.max(.001,l));disc(x+dx*k*H,y+dy*k*H,.05*H,'#ffffff99');break}}}else{disc(.3*H,.72*H,.12*H,'#1a1d1f44','#ffffff44');disc(.3*H,.72*H,.05*H,'#ffffff44')}}
  const p=pauseRect();rect(...p,'#1a1d1f66');rect(p[0]+p[2]/2-1.3*U,p[1]+2*U,.8*U,3*U,'#fff');rect(p[0]+p[2]/2+.5*U,p[1]+2*U,.8*U,3*U,'#fff')}
