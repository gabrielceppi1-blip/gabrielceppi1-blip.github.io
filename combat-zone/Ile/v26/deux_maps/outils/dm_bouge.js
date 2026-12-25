// the moving things: the wheel opens and shuts the view, the covers slide; a man put in their way is pushed, never caught; knee-deep water slows
const zz=ms=>new Promise(r=>setTimeout(r,ms)),out=[],W=cz.W,AI=cz.AI,T=[];
const va=async k=>{if(cz.BR.G.on)cz.BR.quit();await zz(300);cz.begin('h24',undefined,k);for(let i=0;i<500;i++){await zz(150);if(cz.BR.G.on&&document.getElementById('charge').style.display==='none')break}cz.BR.G.safe=9999;for(let i=0;i<30;i++)cz.tick(1/30)};
const P=()=>cz.body.start,met=(x,y,z)=>{const b=cz.body,h=b.end.y-b.start.y;b.start.set(x,y+b.radius,z);b.end.set(x,y+b.radius+h,z)},pris=()=>{const c=cz.body.clone();c.radius*=.6;return!!W.touch(c)},tic=()=>{try{cz.tick(1/30)}catch(e){T.push(e.message)}};
const calme=()=>{for(const a of AI.actors){a.alive=false;a.hidden=true;a.x=0;a.z=-300}};
await va('moulin');{const v=(x,z)=>({x,y:5+1.65,z});for(const z of[1.4,-1.4,.5]){let s='',n=0;for(let i=0;i<180;i++){calme();met(-12,5,-12);tic();if(i%6===0){const o=W.sight(v(-3.4,z),v(3.4,z));s+=o?'o':'x';n+=o}}out.push(`roue, à ${z} m de l’axe, un relevé par 0,2 s : ${s} (vu ${Math.round(n/.3)} %)`)}
 // under water
 met(0,4.46,-13);for(let i=0;i<20;i++){calme();tic()}out.push('dans le bief : sol '+(P().y-cz.body.radius).toFixed(2)+' gue '+W.here.K.gue(P().x,P().z,P().y-cz.body.radius)+' coincé '+pris())}
await va('fonderie');{const C=()=>W.solids.filter(e=>/couvercle/.test(e.n)),x0=C().map(e=>+e.x.toFixed(2));for(let i=0;i<150;i++){calme();met(0,5,14);tic()}out.push('couvercles : '+x0+' -> '+C().map(e=>+e.x.toFixed(2)));
 let caught=0,hors=0,n=0,maxy=0;for(const e of C())for(const dx of[-1.2,1.2,0]){met(e.x+dx,6.1,e.z);for(let i=0;i<150;i++){calme();tic();const p=P();if(!(Math.abs(p.x)<15.9&&Math.abs(p.z)<15.9&&p.y>4.8&&p.y<9))hors++;maxy=Math.max(maxy,p.y)}n++;if(pris())caught++}out.push(`posé sur le tapis devant un couvercle : ${n} essais, pris à la fin ${caught}, hors de la carte ${hors} images, au plus haut ${maxy.toFixed(1)}`)}
out.push('erreurs '+T.length+' '+[...new Set(T)].slice(0,3));return out.join('\n')
