// node poste.mjs '<json>' [file of code] : speaks to the workshop, without a limit of time.
import http from 'node:http';import fs from 'node:fs';const o=JSON.parse(process.argv[2]);if(process.argv[3])o.code=fs.readFileSync(process.argv[3],'utf8');
const q=http.request({host:'127.0.0.1',port:+process.env.PORT,method:'POST',timeout:0},r=>{let t='';r.setEncoding('utf8');r.on('data',c=>t+=c);r.on('end',()=>console.log(t))});q.on('error',e=>{console.log('POSTE',e.message);process.exit(1)});q.end(JSON.stringify(o));
