// A small ground to try the ways on: 150 m, hills, a river, a pond. Never delivered in the game.
export function terrain(){const N=151,H=new Float32Array(N*N),b=(x,z,X,Z,r,h)=>h*Math.exp(-((x-X)**2+(z-Z)**2)/(r*r)),riv=z=>14+13*Math.sin(z*.045)+4*Math.sin(z*.11+1);for(let i=0;i<N;i++)for(let j=0;j<N;j++){const x=j-75,z=i-75;let y=6+b(x,z,-44,-20,21,13.5)+b(x,z,-62,44,26,7)+b(x,z,56,-46,24,9)+b(x,z,60,34,20,6)+b(x,z,-8,64,20,4)+.35*Math.sin(x*.21+z*.13)+.25*Math.sin(z*.31-x*.17)+.12*Math.sin(x*.9)*Math.cos(z*.8);const d=Math.abs(x-riv(z)),k=Math.max(0,1-Math.max(0,d-5)/9);y=y*(1-k*k*(3-2*k))+(-1.7)*k*k*(3-2*k);H[i*N+j]=y}
 return{H,N,pas:1,x0:-75,z0:-75,eau:.2}}
/** [x, y north] */
export const VOIES=[
 {genre:'rail',nom:'voie',pts:[[-74,6],[-52,17],[-30,20],[-6,14],[18,8],[42,10],[74,2]]},
 {genre:'route',nom:'grande route',pts:[[-74,-24],[-48,-28],[-22,-22],[2,-24],[30,-30],[50,-14],[52,10],[46,36],[56,56],[74,62]]},
 {genre:'paves',nom:'rue de l église',pts:[[-20,-22],[-26,-44],[-46,-52],[-64,-44],[-70,-60]]},
 {genre:'paves',nom:'rue du pont',pts:[[51,2],[68,-14],[72,-40],[50,-58]]},
 {genre:'chemin',nom:'chemin du haut',pts:[[-6,-23],[-8,-4],[-10,14],[-12,34],[-28,48],[-56,52],[-74,46]]},
 {genre:'chemin',nom:'chemin du col',pts:[[-26,-45],[-10,-56],[-4,-70]]}];
