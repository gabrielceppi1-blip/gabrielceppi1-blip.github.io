// Before: every family of weapon, standing, at several turns of the look
const C=[[1.5,1.75,-2.6],[0,.98,0],30],dos=[[-1.6,1.6,2.5],[0,.98,0],30],P=[];
for(const g of['M4A1','M9'])for(const a of[0,60,-60,150])P.push([g+' '+a+'°',{arm:g,pieds:Math.max(-60,Math.min(60,-a)),clip:'vise'},C]);
return{[A?.f??'b0.jpg']:await planche(P,4,300,400)}
