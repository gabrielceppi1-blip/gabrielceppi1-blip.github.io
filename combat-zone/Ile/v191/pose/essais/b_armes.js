// Every weapon, seen from the front left and from the right side: hands on it?
const {ARMS}=cz_,P=[],Q=[];ARMS.forEach(a=>{P.push([a.n,{arm:a.n,clip:'vise',n:3,dt:.05},[[1.05,1.62,-1.55],[-.0,1.34,-.22],34]]);Q.push([a.n,{arm:a.n,clip:'vise',n:3,dt:.05},[[1.75,1.5,-.15],[0,1.36,-.25],32]])});
return{'armes_g.jpg':await planche(P,9,210,190),'armes_d.jpg':await planche(P.map((p,i)=>[p[0],p[1],[[-1.35,1.62,-.95],[0,1.36,-.18],34]]),9,210,190)}
