const {chromium}=require('playwright');(async()=>{const T0=Date.now(),say=(...a)=>console.log(((Date.now()-T0)/1000).toFixed(0)+' s',...a);
const b=await chromium.launch({executablePath:'/opt/pw-browsers/chromium',args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist','--mute-audio']}),p=await b.newPage({viewport:{width:960,height:540}});
p.on('response',r=>{if(r.status()>=400)say(r.status(),r.url())});p.on('requestfailed',r=>say('raté',r.url().slice(0,120),r.failure()?.errorText));p.on('pageerror',e=>say('ERREUR',e.message.slice(0,200)));
for(const ile of ['1','2']){await p.addInitScript(i=>{try{localStorage.cz_ile=i}catch{}},ile);await p.goto(process.argv[2]);await p.waitForFunction(()=>window.cz?.ready,null,{timeout:300000});say('prête, map',ile,await p.evaluate(()=>cz.W.PL.ile??1))}
await b.close();say('fini')})().catch(e=>{console.log('ECHEC',e.message.slice(0,300));process.exit(1)})
