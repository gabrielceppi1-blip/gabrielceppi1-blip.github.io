// two players with the same number have the same sky, whatever the moment they look; every map, a whole match: never dark
globalThis.location={hash:'#g2'};
const{ciel}=await import('../code/temps.js'),L=await import('../code/lieux_g2.js').catch(e=>{console.log('lieux',e.message);return null});
let pire=9,ou='';const lum=e=>{const y=c=>c[0]*.3+c[1]*.59+c[2]*.11;return(y(e.zen)*.6+y(e.hor)*.4)*e.amb*(1+.34*e.nuit)*e.film.expo*(1+.16*e.nuit)+.10*e.force*y(e.sol)*Math.max(.1,e.cap[1])};
for(let n=1;n<400;n++){const s=n*7919331|0,f=[()=>ciel(s,{duree:600}),...(L?['valbrune','ligne'].map(id=>()=>L.recette({id}).ciel(s)):[])];for(const[i,g]of f.entries()){const a=g(),b=g();for(let t=0;t<(i?2700:600);t+=60){const p=a.a(t),q=b.a(t);if(JSON.stringify(p)!==JSON.stringify(q)){console.log('PAS PAREIL',s,t);process.exit(1)}const l=lum(p);if(!(l>=pire)){pire=l;ou=[i,s,t,p.h.toFixed(1),p.nuages.toFixed(2),p.pluie].join(' ')}}}}
console.log('mêmes ciels pour 400 numéros ; le plus sombre',pire.toFixed(3),ou);
