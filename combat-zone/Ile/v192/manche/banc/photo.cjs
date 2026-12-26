// node photo.cjs page.html out.jpg w h [wait ms]
module.paths.push('/tmp/claude-0/s/676820219990/scratchpad/net/node_modules');
const{chromium}=require('playwright');(async()=>{const[,,p,o,w=1100,h=560,t=300]=process.argv;const b=await chromium.launch({args:['--allow-file-access-from-files']});const g=await b.newPage({viewport:{width:+w,height:+h}});g.on('console',m=>console.log(m.text()));g.on('pageerror',e=>console.log('ERR',e.message));await g.goto('file://'+p);await g.waitForTimeout(+t);await g.screenshot({path:o,type:'jpeg',quality:88});await b.close()})();
