// The present pages of the menus, to draw the new ones in the same style. node avant.cjs <url> <folder>
const {chromium}=require('playwright');(async()=>{const F=process.argv[2],O=process.argv[3]+'/';require('fs').mkdirSync(O,{recursive:true});
const b=await chromium.launch({executablePath:'/opt/pw-browsers/chromium',args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist','--mute-audio']}),p=await b.newPage({viewport:{width:1280,height:720}});p.on('pageerror',e=>console.log('ERREUR',e.message.slice(0,200)));
await p.goto(F);await p.waitForFunction(()=>window.cz?.ready,null,{timeout:400000});console.log('prête');
await p.evaluate(()=>{cz.manual=true;if(cz.C.a&&!cz.C.a.nom){cz.C.a.nom='Renard';cz.C.save()}window.D=(n=2)=>{for(let i=0;i<n;i++)cz.V.draw(1/30,performance.now()+i*33)}});
for(const[w,h]of[[1280,720],[1920,1080]]){await p.setViewportSize({width:w,height:h});for(const t of['ligne','arsenal']){await p.evaluate(t=>{cz.MENU.go(t);D(3)},t);await p.waitForTimeout(400);await p.evaluate(()=>D(2));await p.screenshot({path:O+t+'_'+w+'.jpg',type:'jpeg',quality:85,timeout:120000}).catch(e=>console.log('ratée',t));console.log(t,w)}}
await b.close()})().catch(e=>{console.log('ECHEC',e.message.slice(0,300));process.exit(1)})
