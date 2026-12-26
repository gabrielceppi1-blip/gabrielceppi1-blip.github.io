cz_.gl.toneMappingExposure=1.12;const P=[],F=[[0,1.35,-4.2],[0,.95,0],27],T=[[1.9,1.6,-2.9],[0,.98,0],32],B=[[1.4,1.5,3.4],[0,.95,0],30],V=[[.45,1.66,-1.35],[0,1.50,-.02],27];
for(const[t,k,a]of A.p)P.push([t+' face',{k,arm:a,tint:[1,1,1]},F],[t+' trois quarts',{k,arm:a},T],[t+' dos',{k,arm:a},B],[t+' de pres',{k,arm:a},V]);
return{[A.f]:await planche(P,4,A.w??440,A.h??640)}
