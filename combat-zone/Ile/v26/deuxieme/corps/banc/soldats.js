cz_.gl.toneMappingExposure=1.15;const P=[],F=[[.9,1.35,-4.0],[0,.94,0],28],B=[[1.5,1.5,3.5],[0,.94,0],29],V=[[.50,1.68,-1.45],[0,1.47,-.02],27];
for(const[t,k,a]of A.p)P.push([t,{k,arm:a,clip:'marche',t:.05,v:1.4},F]);
for(const[t,k,a]of A.p)P.push([t+' : dos',{k,arm:a,clip:'vise'},B]);
for(const[t,k,a]of A.p)P.push([t+' : de près',{k,arm:a,clip:'repos',vise:0},V]);
return{[A.f]:await planche(P,A.p.length,480,600)}
