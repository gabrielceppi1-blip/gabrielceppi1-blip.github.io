// Close to the wrists: right hand from the right, left hand from the left, from above
const P=[],W=A?.w??['M4A1','MP5','M870','L96A1','M249','M9'];
for(const w of W){const o={arm:w,clip:A?.clip??'vise',n:4,dt:.06,...(A?.o??{})};
 P.push([w+' droite',o,[[1.25,1.42,.05],[.12,1.38,-.12],24]],[w+' gauche',o,[[-1.35,1.5,-.35],[0,1.40,-.33],24]],[w+' dessus',o,[[.25,2.6,-.55],[.02,1.40,-.22],24]],[w+' face',o,[[.10,1.52,-2.1],[.02,1.38,0],24]])}
return{[A?.f??'mains.jpg']:await planche(P,8,235,220)}
