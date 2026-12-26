// the time really passes: many pictures are computed before the one that is kept
const {PP,T,S,cam,gl,acteur}=cz_;gl.toneMappingExposure=1.25;const l=new T.PointLight(0xffffff,2.2,4,1.2);S.add(l);const w=330,h=300,L=[];
for(const[t,k,arm]of A.p){const v=(n,c,u,o={})=>L.push([t+' '+n,k,arm,c,u,o]);
 v('main droite, dehors',[[.80,1.44,-.42],[.10,1.38,-.24],16],-1);v('main droite, dedans',[[-.62,1.30,-.52],[.08,1.36,-.26],15],-1);v('main gauche',[[-.60,1.22,-.95],[.0,1.38,-.56],16],-1);
 for(const u of[.18,.36,.55,.86])v('recharge '+u,[[-.95,1.45,-1.15],[0,1.22,-.30],27],u)}
const col=7,c=document.createElement('canvas'),q=c.getContext('2d');c.width=col*w;c.height=Math.ceil(L.length/col)*h;q.font='bold 13px sans-serif';
for(let i=0;i<L.length;i++){const[t,k,arm,cm,u]=L[i],a=acteur({k,arm,clip:'vise'});a.t=.2;const T0=2;gl.setSize(w,h,false);cam.aspect=w/h;cam.fov=cm[2];cam.position.set(...cm[0]);cam.lookAt(...cm[1]);cam.updateProjectionMatrix();cam.updateMatrixWorld();l.position.set(...cm[0]);
 for(let n=0;n<14;n++){PP.step(a,1/30);PP.draw([a],cam)}
 if(u>=0){a.reload=T0;PP.play(a,'recharge');const m=Math.round(u*T0*30);for(let n=0;n<m;n++){a.reload=T0-n/30;PP.step(a,1/30);PP.draw([a],cam)}}
 gl.render(S,cam);const x=i%col*w,y=(i/col|0)*h;q.drawImage(gl.domElement,x,y);q.fillStyle='rgba(0,0,0,.6)';q.fillRect(x,y,w,18);q.fillStyle='#ffe28a';q.fillText(t+(PP.SQ.rate?' !! '+PP.SQ.rate.message:''),x+4,y+13)}
S.remove(l);return{[A.f]:c.toDataURL('image/jpeg',.88)}
